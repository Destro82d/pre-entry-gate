#!/usr/bin/env python3
"""Proof-pack scorer: grade the gate's Dec 11 verdicts against Dec 15 reality.

Loads the frozen cohort (proofpack/cohort_2026-12-11.json), re-fetches each
token's current price and main-pool liquidity from CoinGecko (via the
vault-backed helper, read-only), classifies the outcome, and renders the
full results table. Every cohort row appears in the output — rows whose
re-fetch fails are DATA GONE, counted and listed, never silently dropped.

Outcome definitions (fixed before outcomes were known):
  COLLAPSED   main-pool liquidity down >80% from capture, OR no pool with
              this token as base remains (pool gone), OR liquidity is 0.
  DOWN HARD   price down 70% or worse from capture (and not COLLAPSED).
  SURVIVED    neither of the above.
  DATA GONE   the re-fetch itself failed (non-200 / timeout / unparseable).
              Excluded from rates, listed by name.

Gate grading:
  FAIL + COLLAPSED/DOWN HARD  -> caught
  FAIL + SURVIVED             -> false alarm (listed by name)
  PASS + SURVIVED             -> correct
  PASS + COLLAPSED/DOWN HARD  -> MISS (listed by name, plainly)
  CAUTION                     -> flagged risk; counted separately with its
                                 outcome split, never folded into either rate
  DATA GONE / capture ERROR   -> excluded from rates, listed

Usage (from coingecko-agent/):
  python3 proofpack/score_cohort.py [--cohort proofpack/cohort_2026-12-11.json]
                                    [--out proofpack/PROOF_PACK.md]
  python3 proofpack/score_cohort.py --rehearsal   # same-day fixture dry-run
  python3 proofpack/score_cohort.py --selftest    # synthetic classification tests

Scores and verdicts are Pre-Entry Gate's, not CoinGecko fields.
Data by CoinGecko API. Not financial advice.
"""
import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HELPER = str(Path.home() / "workspace/custom-connectors/custom.coingecko/bin/coingecko.py")
NETWORK = "solana"

COLLAPSE_LIQ_DROP = 0.80   # liquidity down >80% => COLLAPSED
DOWNHARD_PRICE_DROP = 0.70  # price down >=70% => DOWN HARD


# ---------------------------------------------------------------- cohort I/O

def _first(row, *keys):
    for k in keys:
        if row.get(k) is not None:
            return row[k]
    return None


def _num(v):
    try:
        return float(v)
    except (TypeError, ValueError):
        return None


def normalize_row(row):
    """Accept the plausible cohort schemas; emit one canonical row."""
    addr = _first(row, "address", "token_address", "token", "mint")
    name = _first(row, "name", "token_name") or ""
    symbol = _first(row, "symbol") or ""
    label = _first(row, "token_label", "label")
    if not label:
        label = f"{name} ({symbol})" if name and symbol else (name or symbol or str(addr)[:12] + "…")
    facts = row.get("facts") or {}
    if isinstance(facts, list):  # sidecar facts list: [{key, raw}, ...]
        facts = {f.get("key"): f.get("raw") for f in facts if isinstance(f, dict)}
    return {
        "address": addr,
        "label": label,
        "name": name,
        "symbol": symbol,
        "verdict": (_first(row, "verdict") or "ERROR").upper(),
        "score": _first(row, "score"),
        "top_risk": _first(row, "top_risk", "topRisk") or "",
        "capture_liquidity_usd": _num(_first(
            row, "capture_liquidity_usd", "liquidity_usd", "liquidity",
            "capture_liquidity", "liquidity_at_capture")
            if _first(row, "capture_liquidity_usd", "liquidity_usd", "liquidity",
                      "capture_liquidity", "liquidity_at_capture") is not None
            else facts.get("liquidity_usd")),
        "capture_price_usd": _num(_first(
            row, "capture_price_usd", "price_usd", "price", "capture_price",
            "price_at_capture")
            if _first(row, "capture_price_usd", "price_usd", "price",
                      "capture_price", "price_at_capture") is not None
            else facts.get("price_usd")),
        "captured_at": _first(row, "captured_at", "capture_time", "as_of"),
    }


def load_cohort(path):
    data = json.loads(Path(path).read_text())
    if isinstance(data, dict):
        rows = None
        for key in ("rows", "tokens", "cohort", "entries", "results"):
            if isinstance(data.get(key), list):
                rows = data[key]
                break
        if rows is None:
            rows = [data] if ("address" in data or "token_address" in data) else []
        meta = {k: v for k, v in data.items() if k not in ("rows", "tokens", "cohort")}
    else:
        rows, meta = data, {}
    return [normalize_row(r) for r in rows], meta


# ------------------------------------------------------------------ fetching

def _helper_call(path, params=None, timeout=90):
    cmd = ["python3", HELPER, "get", path]
    for k, v in (params or {}).items():
        cmd.append(f"{k}={v}")
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return json.loads(out.stdout)
    except Exception as e:  # timeout, helper crash, bad JSON
        return {"status": -1, "data": {"error_body": f"{type(e).__name__}: {e}"[:300]}}


def _base_address(pool):
    bt = pool.get("relationships", {}).get("base_token", {}).get("data", {}).get("id", "")
    return bt.rsplit("_", 1)[-1] if "_" in bt else bt


def fetch_current(addr):
    """Return (price_usd, main_pool_liquidity_usd, note). None price/liq +
    note 'fetch failed' => DATA GONE. liq None + note 'pool gone' => COLLAPSED."""
    price_res = _helper_call(f"onchain/simple/networks/{NETWORK}/token_price/{addr}")
    if price_res.get("status") != 200:
        return None, None, f"fetch failed: token_price status {price_res.get('status')}"
    try:
        prices = price_res["data"]["data"]["attributes"]["token_prices"]
        price = _num(prices.get(addr))
    except Exception:
        price = None
    pools_res = _helper_call(f"onchain/networks/{NETWORK}/tokens/{addr}/pools",
                             {"page": "1"})
    if pools_res.get("status") != 200:
        return None, None, f"fetch failed: pools status {pools_res.get('status')}"
    best = None
    for pool in pools_res["data"].get("data", []):
        if _base_address(pool) != addr:
            continue
        reserve = _num(pool.get("attributes", {}).get("reserve_in_usd"))
        if reserve is not None and (best is None or reserve > best):
            best = reserve
    if best is None:
        return price, None, "pool gone: no pool with this token as base"
    return price, best, ""


# -------------------------------------------------------------- classification

def classify(cap_liq, cap_price, now_liq, now_price, note):
    """Pure function; unit-tested by --selftest."""
    if note.startswith("fetch failed"):
        return "DATA GONE", note
    if note.startswith("pool gone") or now_liq is None or now_liq == 0:
        return "COLLAPSED", note or "main-pool liquidity is 0"
    liq_change = None
    if cap_liq:
        liq_change = (now_liq - cap_liq) / cap_liq
        if liq_change < -COLLAPSE_LIQ_DROP:
            return "COLLAPSED", f"liquidity {liq_change:+.1%} vs capture"
    if cap_price and now_price is not None:
        price_change = (now_price - cap_price) / cap_price
        if price_change <= -DOWNHARD_PRICE_DROP:
            return "DOWN HARD", f"price {price_change:+.1%} vs capture"
        return "SURVIVED", (f"liquidity {liq_change:+.1%}, price {price_change:+.1%}"
                            if liq_change is not None else f"price {price_change:+.1%}")
    return "SURVIVED", "price unavailable at capture or now; liquidity held"


def grade(verdict, outcome):
    if outcome == "DATA GONE" or verdict not in ("PASS", "CAUTION", "FAIL"):
        return "excluded (no outcome)"
    bad = outcome in ("COLLAPSED", "DOWN HARD")
    if verdict == "FAIL":
        return "caught" if bad else "false alarm"
    if verdict == "PASS":
        return "MISS" if bad else "correct"
    return "flagged risk (CAUTION)"


# ------------------------------------------------------------------- render

def _fmt_usd(v):
    if v is None:
        return "not reported"
    if abs(v) >= 1000:
        return f"${v:,.0f}"
    if abs(v) >= 1:
        return f"${v:,.2f}"
    return f"${v:.6g}"


def _fmt_price(v):
    return "not reported" if v is None else f"${v:.6g}"


def render(rows, meta, capture_label, now_label, rehearsal=False):
    scored = []
    for r in rows:
        outcome, why = classify(r["capture_liquidity_usd"], r["capture_price_usd"],
                                r.get("now_liquidity_usd"), r.get("now_price_usd"),
                                r.get("fetch_note", ""))
        scored.append({**r, "outcome": outcome, "why": why,
                       "grade": grade(r["verdict"], outcome)})
    known = [s for s in scored if s["outcome"] != "DATA GONE"
             and s["verdict"] in ("PASS", "CAUTION", "FAIL")]
    fails = [s for s in known if s["verdict"] == "FAIL"]
    passes = [s for s in known if s["verdict"] == "PASS"]
    cautions = [s for s in known if s["verdict"] == "CAUTION"]
    misses = [s for s in scored if s["grade"] == "MISS"]
    false_alarms = [s for s in scored if s["grade"] == "false alarm"]
    gone = [s for s in scored if s["outcome"] == "DATA GONE"]
    caught = [s for s in fails if s["grade"] == "caught"]
    pass_survived = [s for s in passes if s["grade"] == "correct"]
    caution_bad = [s for s in cautions if s["outcome"] in ("COLLAPSED", "DOWN HARD")]

    def rate(n, d):
        return f"{n}/{d} ({n / d:.0%})" if d else "n/a (none in cohort)"

    lines = []
    if rehearsal:
        lines += ["# REHEARSAL — NOT EVIDENCE", "",
                  "> Same-day dry-run of the scorer against captured fixture data "
                  "(capture values = current values, so every token must read "
                  "SURVIVED). This file proves the pipeline runs end to end. "
                  "It is **not** proof-pack evidence and must not be submitted "
                  "as results.", ""]
    lines += [
        f"# Proof pack — the gate vs reality ({capture_label} → {now_label})",
        "",
        f"Cohort: **{len(scored)} tokens** gated on {capture_label}, outcomes "
        f"re-fetched on {now_label}. Every cohort token appears below, "
        "including misses and tokens whose data could not be re-fetched.",
        "",
        "## Summary",
        "",
        f"- **FAIL catch rate:** {rate(len(caught), len(fails))} of FAIL verdicts "
        "collapsed or fell ≥70%.",
        f"- **PASS survival rate:** {rate(len(pass_survived), len(passes))} of PASS "
        "verdicts survived.",
        f"- **CAUTION (flagged risk, counted separately):** {len(cautions)} tokens — "
        f"{len(caution_bad)} collapsed/fell hard, {len(cautions) - len(caution_bad)} survived.",
        f"- **Misses (PASS, then collapsed/fell hard):** {len(misses)}"
        + (": " + ", ".join(s["label"] for s in misses) if misses else " — none."),
        f"- **False alarms (FAIL, then survived):** {len(false_alarms)}"
        + (": " + ", ".join(s["label"] for s in false_alarms) if false_alarms else " — none."),
        f"- **DATA GONE (re-fetch failed, excluded from rates):** {len(gone)}"
        + (": " + ", ".join(s["label"] for s in gone) if gone else " — none."),
        "",
        "## Full results — every cohort token",
        "",
        f"| Token | {capture_label} verdict | {capture_label} liquidity | "
        f"{capture_label} price | {now_label} liquidity | {now_label} price | "
        "Outcome | Gate correct? |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for s in scored:
        verdict = s["verdict"] + (f" {s['score']}/100" if s["score"] is not None else "")
        lines.append(
            f"| {s['label']} | {verdict} | {_fmt_usd(s['capture_liquidity_usd'])} | "
            f"{_fmt_price(s['capture_price_usd'])} | {_fmt_usd(s.get('now_liquidity_usd'))} | "
            f"{_fmt_price(s.get('now_price_usd'))} | {s['outcome']} | {s['grade']} |")
    lines += ["", "Outcome notes (why each token landed where it did):", ""]
    for s in scored:
        lines.append(f"- **{s['label']}** — {s['outcome']}: {s['why']}")
    if misses:
        lines += ["", "## Misses, named plainly", ""]
        for s in misses:
            lines.append(
                f"- **{s['label']}** passed the gate ({s['score']}/100) on "
                f"{capture_label} and then {s['outcome'].lower()} ({s['why']}). "
                f"Top risk named at capture: {s['top_risk'] or '—'}. "
                "The gate was wrong on this one; it stays in the table.")
    else:
        lines += ["", "## Misses, named plainly", "",
                  "No PASS verdict collapsed or fell ≥70% in this window."]
    lines += [
        "",
        "## Method, in one paragraph",
        "",
        f"On {capture_label} the gate scored a cohort of fresh Solana tokens "
        "(selection and capture details in PROOF_PACK.md) and the verdicts were "
        f"frozen. On {now_label} this script re-fetched each token's price and "
        "main-pool liquidity from CoinGecko and applied outcome definitions "
        "fixed in advance: COLLAPSED = liquidity down >80% or main pool gone; "
        "DOWN HARD = price down ≥70%; SURVIVED = neither; DATA GONE = re-fetch "
        "failed (listed, excluded from rates). CAUTION verdicts are reported "
        "separately and never folded into either headline rate.",
        "",
        "Scores and verdicts are computed by Pre-Entry Gate's published rubric, "
        "not CoinGecko fields. Data by CoinGecko API. Not financial advice.",
        "",
    ]
    return "\n".join(lines), scored


# ------------------------------------------------------------------ rehearsal

def rehearsal_cohort():
    """Build the cohort from the 12 captured fixtures: capture = current."""
    sys.path.insert(0, str(ROOT))
    from app.batch import fixture_addresses
    from app.memo import run
    rows = []
    for addr in fixture_addresses(50):
        _memo, sidecar = run(addr, fixtures=True)
        facts = {f["key"]: f.get("raw") for f in sidecar["facts"]}
        rows.append(normalize_row({
            "address": addr,
            "name": sidecar["name"], "symbol": sidecar["symbol"],
            "verdict": sidecar["verdict"], "score": sidecar["score"],
            "top_risk": (sidecar["hard_fails"] or sidecar["risks"] or [""])[0],
            "liquidity_usd": facts.get("liquidity_usd"),
            "price_usd": facts.get("price_usd"),
            "captured_at": sidecar.get("as_of"),
        }))
    return rows


# ------------------------------------------------------------------- selftest

def selftest():
    cases = [
        # (cap_liq, cap_price, now_liq, now_price, note, expected_outcome)
        (100000, 1.0, 10000, 0.9, "", "COLLAPSED"),          # liq -90%
        (100000, 1.0, 20000, 0.9, "", "SURVIVED"),           # liq exactly -80%: not >80%
        (100000, 1.0, 50000, 0.25, "", "DOWN HARD"),         # price -75%
        (100000, 1.0, 50000, 0.30, "", "DOWN HARD"),         # price exactly -70%
        (100000, 1.0, 50000, 0.31, "", "SURVIVED"),
        (100000, 1.0, None, 0.9, "pool gone: x", "COLLAPSED"),
        (100000, 1.0, 0, 0.9, "", "COLLAPSED"),
        (100000, 1.0, None, None, "fetch failed: pools status 500", "DATA GONE"),
        (None, None, 50000, 0.5, "", "SURVIVED"),             # no capture baseline
        (100000, 1.0, 5000, 0.1, "", "COLLAPSED"),            # collapse beats down-hard
    ]
    ok = True
    for i, (cl, cp, nl, np_, note, want) in enumerate(cases, 1):
        got, _ = classify(cl, cp, nl, np_, note)
        status = "ok" if got == want else "FAIL"
        if got != want:
            ok = False
        print(f"case {i}: {status} (want {want}, got {got})")
    grades = [("FAIL", "COLLAPSED", "caught"), ("FAIL", "SURVIVED", "false alarm"),
              ("PASS", "DOWN HARD", "MISS"), ("PASS", "SURVIVED", "correct"),
              ("CAUTION", "COLLAPSED", "flagged risk (CAUTION)"),
              ("PASS", "DATA GONE", "excluded (no outcome)")]
    for v, o, want in grades:
        got = grade(v, o)
        if got != want:
            ok = False
        print(f"grade {v}+{o}: {'ok' if got == want else 'FAIL'} (want {want}, got {got})")
    print("SELFTEST PASS" if ok else "SELFTEST FAIL")
    return 0 if ok else 1


# ----------------------------------------------------------------------- main

def main(argv=None):
    parser = argparse.ArgumentParser(description="Score the proof-pack cohort")
    parser.add_argument("--cohort", default=str(ROOT / "proofpack/cohort_2026-12-11.json"))
    parser.add_argument("--out", default=None)
    parser.add_argument("--rehearsal", action="store_true",
                        help="dry-run on fixture cohort (capture = current)")
    parser.add_argument("--selftest", action="store_true")
    args = parser.parse_args(argv)
    if args.selftest:
        return selftest()

    now = datetime.now(timezone.utc)
    if args.rehearsal:
        rows = rehearsal_cohort()
        for r in rows:  # capture values double as "current" — same-day dry run
            r["now_liquidity_usd"] = r["capture_liquidity_usd"]
            r["now_price_usd"] = r["capture_price_usd"]
            r["fetch_note"] = ""
        text, scored = render(rows, {}, "Dec 10 fixtures", "Dec 10 fixtures",
                              rehearsal=True)
        out = Path(args.out or ROOT / "proofpack/REHEARSAL.md")
        out.write_text(text)
        bad = [s for s in scored if s["outcome"] != "SURVIVED" or s["grade"] == "MISS"]
        print(f"rehearsal: {len(scored)} tokens, "
              f"{len(scored) - len(bad)} SURVIVED as expected, {len(bad)} anomalies")
        print(f"wrote {out}")
        return 0 if not bad else 1

    cohort_path = Path(args.cohort)
    if not cohort_path.exists():
        print(f"error: cohort file not found: {cohort_path} "
              "(the Dec 11 capture job writes it)", file=sys.stderr)
        return 1
    rows, meta = load_cohort(cohort_path)
    if not rows:
        print("error: cohort file contains no rows", file=sys.stderr)
        return 1
    for r in rows:
        if not r["address"]:
            r["now_price_usd"] = r["now_liquidity_usd"] = None
            r["fetch_note"] = "fetch failed: cohort row has no address"
            continue
        price, liq, note = fetch_current(r["address"])
        r["now_price_usd"], r["now_liquidity_usd"], r["fetch_note"] = price, liq, note
        print(f"fetched {r['label']}: price={price} liq={liq} {note}")
    capture_label = str(meta.get("capture_date") or "Dec 11")
    now_label = now.strftime("%b %d")
    text, scored = render(rows, meta, capture_label, now_label)
    out = Path(args.out or ROOT / "proofpack/PROOF_PACK.md")
    out.write_text(text)
    sidecar = out.with_suffix(".json")
    sidecar.write_text(json.dumps(
        {"scored_at_utc": now.isoformat(), "cohort": str(cohort_path),
         "rows": scored}, indent=2))
    counts = {}
    for s in scored:
        counts[s["outcome"]] = counts.get(s["outcome"], 0) + 1
    print(f"scored {len(scored)} tokens: {counts}")
    print(f"wrote {out} and {sidecar}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
