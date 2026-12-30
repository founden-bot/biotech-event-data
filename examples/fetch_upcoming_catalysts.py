#!/usr/bin/env python3
"""What is coming: FDA decisions, trial results and talks. Free for 12 companies, all of them with a key.

    python3 fetch_upcoming_catalysts.py            the 12 companies of the free sample
    NEWSCIENCE_API_KEY=... python3 fetch_upcoming_catalysts.py AZN
"""
import csv
import io
import os
import sys
import urllib.parse
import urllib.request

API = "https://newscience.ac/api/v1/events"


def fetch_events(ticker=None):
    key = os.environ.get("NEWSCIENCE_API_KEY", "").strip()
    ticker = ticker.strip().upper() if ticker else None
    params = {"format": "csv"}
    if not key:
        params["sample"] = "1"
    if ticker:
        params["ticker"] = ticker
    url = API + "?" + urllib.parse.urlencode(params)
    head = {"User-Agent": "biotech-event-data-example/1.1", **({"Authorization": f"Bearer {key}"} if key else {})}
    with urllib.request.urlopen(urllib.request.Request(url, headers=head), timeout=30) as answer:
        rows = list(csv.DictReader(io.StringIO(answer.read().decode())))
    return [r for r in rows if not ticker or ticker in (r["ticker"], r["counterparty_ticker"])]


if __name__ == "__main__":
    coming = [r for r in fetch_events(*sys.argv[1:2]) if r["state"] == "coming"]
    print(len(coming), "events to come")
    for r in coming[:20]:
        print(f"{r['date_words'][:24]:24}  {r['ticker']:5}  {r['kind']:17}  {(r['drug'] or r['detail'])[:60]}")
