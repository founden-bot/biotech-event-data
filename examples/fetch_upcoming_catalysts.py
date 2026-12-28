#!/usr/bin/env python3
"""Fetch dated biotech events from NewScience (free 12-company sample, or full 559-ticker feed with an API key)."""

import csv
import io
import os
import sys
import urllib.request

BASE = "https://newscience.ac/api/v1/events"


def fetch_events(ticker: str | None = None, state: str = "coming") -> list[dict[str, str]]:
    api_key = os.environ.get("NEWSCIENCE_API_KEY", "").strip()
    url = f"{BASE}?format=csv" if api_key else f"{BASE}?sample=1&format=csv"
    if ticker:
        url += f"&ticker={ticker.upper()}"
    req = urllib.request.Request(url, headers={"User-Agent": "biotech-event-data-example/1.0"})
    if api_key:
        req.add_header("Authorization", f"Bearer {api_key}")
    with urllib.request.urlopen(req, timeout=20) as resp:
        text = resp.read().decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    if state:
        rows = [r for r in rows if r.get("state") == state]
    return sorted(rows, key=lambda r: r.get("date_from") or "9999-99-99")


if __name__ == "__main__":
    ticker = sys.argv[1] if len(sys.argv) > 1 else None
    events = fetch_events(ticker=ticker, state="coming")
    print(f"Upcoming events returned: {len(events)}")
    for r in events[:15]:
        print(f"  {r['date_from'] or r['date_words']:12s} | {r['ticker']:5s} | {r['kind']:18s} | {r['drug']} | {r['detail'][:80]}")
