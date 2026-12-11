#!/usr/bin/env python3
"""One-page web UI for the pre-entry gate. Python standard library only.

Run (from the coingecko-agent/ folder):
  python3 -m app.server            # http://127.0.0.1:8765

Demo mode works with no API key: pick one of the captured example tokens and
the gate runs on real CoinGecko responses captured 2026-12-10 (app/fixtures/).
Live mode: set COINGECKO_API_KEY in the server environment and paste any
Solana token address; the key stays server-side and is never sent to the
browser. No funds move; the gate only reads.
"""
import html
import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

from .client import CoinGeckoError, GateInputError, fixture_slug_for, validate_solana_address
from .fetch import fmt_pct, fmt_usd
from .memo import run
from .rubric import RUBRIC_TEXT

APP_DIR = Path(__file__).resolve().parent
EXAMPLES = APP_DIR / "examples"
HOST = os.environ.get("HOST", "127.0.0.1")
PORT = int(os.environ.get("PORT", "8765"))
LIVE = bool(os.environ.get("COINGECKO_API_KEY"))

DEMO_TOKENS = [
    ("wsol", "Wrapped SOL (SOL) — PASS"),
    ("funny", "FUNNY — CAUTION (thin liquidity, young pool)"),
    ("ant", "ANT — FAIL (permanent delegate, chain-verified)"),
    ("stonk", "STONK — PASS"),
    ("weirdcat", "WEIRDCAT — FAIL (brand-new pool)"),
]
DEMO_ADDR = {}
for _slug, _label in DEMO_TOKENS:
    _man = APP_DIR / "fixtures" / _slug / "manifest.json"
    if _man.exists():
        DEMO_ADDR[_slug] = json.loads(_man.read_text())["token_address"]

CSS = """
:root{--bg:#0b0f14;--panel:#121922;--panel2:#171f2a;--line:#243144;--text:#e8eef5;
--muted:#93a5ba;--green:#22c55e;--amber:#f59e0b;--red:#ef4444;--accent:#38bdf8}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--text);
font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;line-height:1.5}
.wrap{max-width:960px;margin:0 auto;padding:28px 20px 60px}
header h1{font-size:30px;margin:0 0 4px;letter-spacing:-.5px}
header p{color:var(--muted);margin:0 0 22px;font-size:15px}
.card{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:20px;margin-bottom:18px}
label{display:block;font-size:13px;color:var(--muted);margin:10px 0 5px}
input[type=text],select{width:100%;padding:11px 12px;border-radius:9px;border:1px solid var(--line);
background:var(--panel2);color:var(--text);font-size:14px}
button{margin-top:16px;background:var(--accent);color:#06222f;border:0;border-radius:9px;
padding:12px 26px;font-size:15px;font-weight:700;cursor:pointer}
button:hover{filter:brightness(1.1)}
.mode{font-size:13px;color:var(--muted);margin-top:10px}
.verdict{border-radius:14px;padding:22px;text-align:center;margin-bottom:18px;border:2px solid}
.verdict .v{font-size:44px;font-weight:800;letter-spacing:1px;line-height:1}
.verdict .s{font-size:17px;margin-top:6px}
.verdict .t{color:var(--muted);font-size:13px;margin-top:8px}
.PASS{border-color:var(--green);background:rgba(34,197,94,.08)} .PASS .v{color:var(--green)}
.CAUTION{border-color:var(--amber);background:rgba(245,158,11,.08)} .CAUTION .v{color:var(--amber)}
.FAIL{border-color:var(--red);background:rgba(239,68,68,.08)} .FAIL .v{color:var(--red)}
h2{font-size:18px;margin:4px 0 12px}
.bar-row{display:grid;grid-template-columns:190px 1fr 60px;gap:12px;align-items:center;margin:8px 0;font-size:14px}
.bar{height:12px;background:var(--panel2);border-radius:6px;overflow:hidden;border:1px solid var(--line)}
.bar i{display:block;height:100%}
table{width:100%;border-collapse:collapse;font-size:13.5px}
th,td{text-align:left;padding:7px 8px;border-bottom:1px solid var(--line);vertical-align:top}
th{color:var(--muted);font-weight:600}
td.src{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:11.5px;color:var(--muted);word-break:break-all}
ul{margin:6px 0;padding-left:20px}
.hardfail{background:rgba(239,68,68,.1);border:1px solid var(--red);border-radius:10px;padding:12px 16px;margin-bottom:14px}
details pre{white-space:pre-wrap;font-size:12.5px;color:var(--muted)}
footer{color:var(--muted);font-size:12.5px;text-align:center;margin-top:26px}
.err{background:rgba(245,158,11,.1);border:1px solid var(--amber);border-radius:10px;padding:14px 16px}
a{color:var(--accent)}
"""

def esc(v):
    return html.escape("" if v is None else str(v), quote=True)

def page(body, title="Pre-Entry Gate"):
    return (f"<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'>"
            f"<meta name='viewport' content='width=device-width,initial-scale=1'>"
            f"<title>{esc(title)}</title><style>{CSS}</style></head><body>"
            f"<div class='wrap'><header><h1>⛔ Pre-Entry Gate</h1>"
            f"<p>Paste a Solana token address. Get a verdict first — PASS, CAUTION, or FAIL — "
            f"then the evidence, every figure traced to its CoinGecko source. "
            f"Prevention is better than cure.</p></header>{body}"
            f"<footer>Data by <a href='https://www.coingecko.com/en/api'>CoinGecko API</a> · "
            f"A risk screen, not financial advice · Missing data is shown as “not reported” and scored 0 — never guessed.</footer>"
            f"</div></body></html>")

def form_html(selected="", address="", wallet="", error=None):
    opts = "".join(
        f"<option value='{esc(s)}'{' selected' if s == selected else ''}>{esc(lbl)}</option>"
        for s, lbl in DEMO_TOKENS if s in DEMO_ADDR)
    mode = ("Live mode is ON (server key set): any Solana token address works."
            if LIVE else
            "Demo mode (no key needed): the five captured tokens run on real CoinGecko "
            "responses from 2026-12-10. Set COINGECKO_API_KEY on the server for live checks of any token.")
    err = f"<div class='err'>{esc(error)}</div>" if error else ""
    return f"""{err}
<div class='card'>
<form method='post' action='/gate'>
<label for='demo'>Demo tokens (captured real data, no key needed)</label>
<select id='demo' name='demo'><option value=''>— or paste any address below —</option>{opts}</select>
<label for='address'>Solana token address</label>
<input type='text' id='address' name='address' value='{esc(address)}' placeholder='e.g. So11111111111111111111111111111111111111112'>
<label for='wallet'>Wallet address (optional, read-only context)</label>
<input type='text' id='wallet' name='wallet' value='{esc(wallet)}' placeholder='optional'>
<button type='submit'>Run gate</button>
<div class='mode'>{esc(mode)}</div>
</form></div>"""

def bar_color(frac):
    return "var(--green)" if frac >= 0.7 else ("var(--amber)" if frac >= 0.45 else "var(--red)")

def result_html(sidecar):
    v = sidecar["verdict"]
    parts = [f"<div class='verdict {v}'><div class='v'>{esc(v)}</div>"
             f"<div class='s'>{esc(sidecar['verdict_line'])} Score {sidecar['score']}/100.</div>"
             f"<div class='t'>{esc(sidecar.get('name'))} ({esc(sidecar.get('symbol'))}) · "
             f"<code>{esc(sidecar['token_address'])}</code><br>As of {esc(sidecar['as_of'])} · Mode: {esc(sidecar['mode'])}</div></div>"]
    if sidecar.get("hard_fails"):
        parts.append("<div class='hardfail'><h2>Hard FAIL triggers</h2><ul>"
                     + "".join(f"<li>{esc(h)}</li>" for h in sidecar["hard_fails"]) + "</ul></div>")
    bars = []
    for c in sidecar["components"]:
        frac = c["points"] / c["max"] if c["max"] else 0
        bars.append(f"<div class='bar-row'><div>{esc(c['name'])}</div>"
                    f"<div class='bar'><i style='width:{frac*100:.0f}%;background:{bar_color(frac)}'></i></div>"
                    f"<div>{c['points']}/{c['max']}</div></div>")
    parts.append("<div class='card'><h2>Score breakdown</h2>" + "".join(bars) + "</div>")
    rows = "".join(f"<tr><td>{esc(f['label'])}</td><td>{esc(f['display'])}</td>"
                   f"<td class='src'>{esc(f['source'])}</td></tr>" for f in sidecar["facts"])
    parts.append(f"<div class='card'><h2>Evidence — every figure sourced</h2>"
                 f"<table><tr><th>Figure</th><th>Value</th><th>Source (CoinGecko endpoint → field)</th></tr>{rows}</table></div>")
    if sidecar.get("risks"):
        parts.append("<div class='card'><h2>Risks</h2><ul>"
                     + "".join(f"<li>{esc(r)}</li>" for r in sidecar["risks"]) + "</ul></div>")
    if sidecar.get("comparables"):
        crows = "".join(f"<tr><td>{esc(c['name'])}</td><td>{esc(fmt_usd(c['reserve_in_usd']))}</td>"
                        f"<td>{esc(fmt_usd(c['volume_h24_usd']))}</td><td>{esc(fmt_pct(c['price_change_h24_pct']))}</td></tr>"
                        for c in sidecar["comparables"])
        parts.append(f"<div class='card'><h2>Comparables — screened Solana pools (good GT Score, by 24h volume)</h2>"
                     f"<table><tr><th>Pool</th><th>Liquidity</th><th>24h volume</th><th>24h change</th></tr>{crows}</table></div>")
    if sidecar.get("wallet_facts"):
        wby = {f["key"]: f for f in sidecar["wallet_facts"]}
        exposure = wby.get("wallet_exposure_usd")
        banner = ""
        if exposure and exposure.get("raw"):
            pct = wby.get("wallet_exposure_pct") or {}
            unreal = wby.get("wallet_token_unrealized_pnl_usd") or {}
            pct_txt = f" ({esc(pct.get('display'))} of the wallet)" if pct.get("raw") is not None else ""
            unreal_txt = (f" Unrealized PnL on this position: {esc(unreal.get('display'))} — at risk with it."
                          if unreal.get("raw") is not None else "")
            if v == "FAIL":
                lead = (f"Your exposure if this FAILs: {esc(exposure['display'])}{pct_txt}. "
                        "The gate says do not enter; this is the amount already at risk if the token goes to zero.")
            else:
                lead = (f"Your exposure: {esc(exposure['display'])}{pct_txt} in this token — "
                        "the full amount is gone if it goes to zero, whatever the verdict.")
            banner = (f"<div class='hardfail' style='border-color:var(--amber);background:rgba(245,158,11,.1)'>"
                      f"<b>{lead}</b>{unreal_txt}</div>")
        wrows = "".join(f"<tr><td>{esc(f['label'])}</td><td>{esc(f['display'])}</td>"
                        f"<td class='src'>{esc(f['source'])}</td></tr>" for f in sidecar["wallet_facts"])
        parts.append(f"<div class='card'><h2>Wallet context (read-only)</h2>{banner}<table>{wrows}</table></div>")
    parts.append(f"<div class='card'><h2>What would change this verdict</h2><p>{esc(sidecar.get('what_would_change'))}</p></div>")
    parts.append(f"<div class='card'><details><summary><b>Published rubric</b> (also in RUBRIC.md)</summary>"
                 f"<pre>{esc(RUBRIC_TEXT)}</pre></details></div>")
    if sidecar.get("errors"):
        parts.append("<div class='card'><h2>Data gaps</h2><ul>"
                     + "".join(f"<li>{esc(e)}</li>" for e in sidecar["errors"]) + "</ul></div>")
    return "".join(parts)

class Handler(BaseHTTPRequestHandler):
    def _send(self, body, status=200, ctype="text/html; charset=utf-8"):
        data = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def _fail(self, status, message, selected="", address="", wallet=""):
        self._send(page(form_html(selected=selected, address=address,
                                  wallet=wallet, error=message)), status)

    def do_GET(self):
        try:
            self._do_GET()
        except (CoinGeckoError, GateInputError) as e:
            self._fail(502, str(e))
        except Exception as e:  # never leak a traceback to the browser
            print(f"server error: {type(e).__name__}: {e}", flush=True)
            self._fail(500, "Something went wrong running the gate — try again, "
                            "or pick one of the demo tokens.")

    def _do_GET(self):
        u = urlparse(self.path)
        if u.path == "/":
            self._send(page(form_html()))
        elif u.path.startswith("/demo/"):
            slug = u.path[len("/demo/"):].strip("/")
            if slug not in DEMO_ADDR:
                self._send(page(form_html(error=f"Unknown demo token: {slug}")), 404)
                return
            wallet = (parse_qs(u.query).get("wallet") or [""])[0].strip() or None
            if wallet:
                try:
                    wallet = validate_solana_address(wallet, label="wallet address")
                except GateInputError as e:
                    self._fail(400, str(e), selected=slug)
                    return
            _memo, sidecar = run(DEMO_ADDR[slug], wallet=wallet, fixtures=True)
            self._send(page(form_html(selected=slug, address=DEMO_ADDR[slug], wallet=wallet or "") + result_html(sidecar)))
        elif u.path == "/api/demo":
            slug = (parse_qs(u.query).get("slug") or [""])[0]
            if slug not in DEMO_ADDR:
                self._send(json.dumps({"error": "unknown slug"}), 404, "application/json")
                return
            try:
                _memo, sidecar = run(DEMO_ADDR[slug], fixtures=True)
            except (CoinGeckoError, GateInputError) as e:
                self._send(json.dumps({"error": str(e)}), 502, "application/json")
                return
            self._send(json.dumps(sidecar, indent=2), 200, "application/json")
        else:
            self._send(page(form_html(error="Not found.")), 404)

    def do_POST(self):
        if urlparse(self.path).path != "/gate":
            self._send(page(form_html(error="Not found.")), 404)
            return
        try:
            length = int(self.headers.get("Content-Length") or 0)
        except ValueError:
            length = 0
        length = max(0, min(length, 65536))
        form = parse_qs(self.rfile.read(length).decode("utf-8", "replace"))
        demo = (form.get("demo") or [""])[0].strip()
        address = (form.get("address") or [""])[0].strip()
        wallet = (form.get("wallet") or [""])[0].strip() or None
        # Validate user input first so bad addresses get a precise,
        # one-sentence explanation instead of a misleading demo-data error.
        try:
            if address and not (demo and demo in DEMO_ADDR):
                address = validate_solana_address(address)
            if wallet:
                wallet = validate_solana_address(wallet, label="wallet address")
        except GateInputError as e:
            self._fail(400, str(e), selected=demo, address=address, wallet=wallet or "")
            return
        try:
            if demo and demo in DEMO_ADDR:
                _memo, sidecar = run(DEMO_ADDR[demo], wallet=wallet, fixtures=True)
                selected = demo
            elif address and fixture_slug_for(address):
                _memo, sidecar = run(address, wallet=wallet, fixtures=True)
                selected = fixture_slug_for(address)
            elif address and LIVE:
                _memo, sidecar = run(address, wallet=wallet, fixtures=False)
                selected = ""
            elif address:
                self._fail(400, "That address is a valid Solana address, but it has no "
                                "captured demo data and live mode is off — pick a demo "
                                "token, or start the server with COINGECKO_API_KEY set "
                                "to check any token live.",
                           address=address, wallet=wallet or "")
                return
            else:
                self._fail(400, "Pick a demo token or paste a Solana token address.")
                return
        except (CoinGeckoError, GateInputError) as e:
            self._fail(502, str(e), selected=demo, address=address, wallet=wallet or "")
            return
        except Exception as e:  # never leak a traceback to the browser
            print(f"server error: {type(e).__name__}: {e}", flush=True)
            self._fail(500, "Something went wrong running the gate — try again, "
                            "or pick one of the demo tokens.",
                       selected=demo, address=address, wallet=wallet or "")
            return
        self._send(page(form_html(selected=selected, address=sidecar["token_address"], wallet=wallet or "")
                        + result_html(sidecar)))

    def log_message(self, fmt, *args):
        pass

def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Pre-Entry Gate UI at http://{HOST}:{PORT}  (live mode: {'ON' if LIVE else 'off — demo tokens only'})")
    server.serve_forever()

if __name__ == "__main__":
    main()
