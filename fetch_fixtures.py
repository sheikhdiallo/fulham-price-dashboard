"""Fetch Fulham's upcoming fixtures from football-data.org.

Reads the API token from the FOOTBALL_DATA_KEY environment variable and writes:
  data/fixtures.json  - the trimmed fixture list
  data/fixtures.js    - the same data as `window.FIXTURES`, so index.html works
                        when opened straight from disk (no local server needed)

Usage:  python fetch_fixtures.py
"""
import json
import os
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

TEAM_ID = 63  # Fulham FC on football-data.org
URL = f"https://api.football-data.org/v4/teams/{TEAM_ID}/matches?status=SCHEDULED,TIMED"
OUT_DIR = Path(__file__).parent / "data"


def fetch(token, attempts=3):
    req = urllib.request.Request(URL, headers={"X-Auth-Token": token})
    for _ in range(attempts):
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                left = resp.headers.get("X-Requests-Available-Minute")
                if left is not None:
                    print(f"Requests left this minute: {left}")
                return json.load(resp)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                # Rate limited: wait for the counter to reset, as the API asks
                wait = int(e.headers.get("X-RequestCounter-Reset", "60"))
                print(f"Rate limited, waiting {wait}s...")
                time.sleep(wait + 1)
                continue
            if e.code in (400, 403):
                sys.exit(f"API refused the request ({e.code}). Check FOOTBALL_DATA_KEY.")
            raise
    sys.exit("Still rate limited after retries. Try again in a minute.")


def main():
    token = os.environ.get("FOOTBALL_DATA_KEY")
    if not token:
        sys.exit("Set FOOTBALL_DATA_KEY first, e.g.  setx FOOTBALL_DATA_KEY \"your-token\"  then open a new terminal.")

    data = fetch(token)
    matches = []
    for m in data.get("matches", []):
        home = m["homeTeam"]["id"] == TEAM_ID
        opp = m["awayTeam"] if home else m["homeTeam"]
        matches.append({
            "utcDate": m["utcDate"],
            "competition": m["competition"]["name"],
            "stage": m.get("stage"),
            "home": home,
            "opponent": opp.get("shortName") or opp.get("name"),
        })

    out = {"fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"), "matches": matches}
    OUT_DIR.mkdir(exist_ok=True)
    (OUT_DIR / "fixtures.json").write_text(json.dumps(out, indent=2), encoding="utf-8")
    (OUT_DIR / "fixtures.js").write_text("window.FIXTURES = " + json.dumps(out, indent=2) + ";\n", encoding="utf-8")
    print(f"Saved {len(matches)} fixtures ({sum(m['home'] for m in matches)} at home) to {OUT_DIR}")


if __name__ == "__main__":
    main()
