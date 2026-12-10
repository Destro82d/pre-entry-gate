"""CoinGecko Pro API client with a fixture (offline) mode.

Live mode reads the API key from the COINGECKO_API_KEY environment variable and
sends it in the x-cg-pro-api-key header, per CoinGecko's Analyst/Pro auth.
Fixture mode serves previously captured real API responses from fixtures/, so
the memo pipeline runs end-to-end with no key and no network.

Stdlib only (urllib). No third-party dependencies.
"""
import json
import os
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://pro-api.coingecko.com/api/v3"
NETWORK = "solana"
APP_DIR = Path(__file__).resolve().parent
FIXTURES_DIR = APP_DIR / "fixtures"


class CoinGeckoError(Exception):
    def __init__(self, status, body):
        super().__init__(f"CoinGecko API error {status}: {body[:300]}")
        self.status = status
        self.body = body


class LiveClient:
    """Calls the real CoinGecko Pro API."""

    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("COINGECKO_API_KEY", "")
        if not self.api_key:
            raise CoinGeckoError(0, "COINGECKO_API_KEY is not set; use --fixtures for offline mode")

    def get(self, path, params=None):
        url = f"{BASE_URL}/{path.lstrip('/')}"
        if params:
            url += "?" + urllib.parse.urlencode(params)
        req = urllib.request.Request(url)
        req.add_header("x-cg-pro-api-key", self.api_key)
        req.add_header("Accept", "application/json")
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise CoinGeckoError(e.code, e.read().decode("utf-8", "replace"))


class FixtureClient:
    """Serves captured real API responses from fixtures/<slug>/.

    Endpoint lookup goes through the token's manifest.json, which records the
    exact endpoint and parameters each file was captured from.
    """

    def __init__(self, slug):
        self.dir = FIXTURES_DIR / slug
        manifest_path = self.dir / "manifest.json"
        if not manifest_path.exists():
            raise CoinGeckoError(0, f"no fixtures for slug {slug!r} at {self.dir}")
        self.manifest = json.loads(manifest_path.read_text())
        self._by_endpoint = {}
        for entry in self.manifest["files"]:
            if entry.get("endpoint") and entry.get("status") == 200:
                self._by_endpoint[entry["endpoint"]] = entry["file"]
        self.captured_at = max(
            (e["captured_at_utc"] for e in self.manifest["files"] if e.get("captured_at_utc")),
            default=None,
        )
        self._shared = None

    def _shared_client(self):
        if self._shared is None:
            shared = FixtureClient.__new__(FixtureClient)
            shared.dir = FIXTURES_DIR / "_shared"
            shared.manifest = json.loads((shared.dir / "manifest.json").read_text())
            shared._by_endpoint = {
                e["endpoint"]: e["file"]
                for e in shared.manifest["files"]
                if e.get("endpoint") and e.get("status") == 200
            }
            shared.captured_at = self.captured_at
            shared._shared = shared
            self._shared = shared
        return self._shared

    def get(self, path, params=None):
        path = path.lstrip("/")
        if path in self._by_endpoint:
            return json.loads((self.dir / self._by_endpoint[path]).read_text())
        shared = self._shared_client()
        if path in shared._by_endpoint:
            return json.loads((shared.dir / shared._by_endpoint[path]).read_text())
        raise CoinGeckoError(0, f"no fixture captured for endpoint {path!r}")


def fixture_slug_for(address):
    """Return the fixture slug whose manifest matches this token address."""
    if not FIXTURES_DIR.exists():
        return None
    for child in sorted(FIXTURES_DIR.iterdir()):
        manifest = child / "manifest.json"
        if child.name.startswith("_") or not manifest.exists():
            continue
        data = json.loads(manifest.read_text())
        if data.get("token_address") == address:
            return child.name
    return None
