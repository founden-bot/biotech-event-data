#!/usr/bin/env python3
"""What did the share do when the news came? The middle case per outcome, beside biotech shares as a whole.

    python3 share_moves.py                         the free sample: 12 companies, most of them large
    NEWSCIENCE_API_KEY=... python3 share_moves.py  every company

Each share_change_pct compares the actual closes on share_from and share_to. Those dates vary with price availability.
This column measures an outcome and cannot be used to select an event in advance.
With --file, read the downloaded sample or a complete export instead of calling the API.
"""
import argparse
import csv
from collections import defaultdict
from statistics import median

from fetch_upcoming_catalysts import fetch_events

def summarize(events):
    windows = defaultdict(list)
    for r in events:
        if r["share_change_pct"]:
            windows[r["share_ticker"], r["share_from"], r["share_to"]].append(r)

    groups = defaultdict(list)
    for rows in windows.values():
        r = rows[0]
        if len(rows) > 1:
            key = ("overlap", "multiple events")
        elif r["kind"] == "fda_due_date" and r["outcome"] == "no answer by that day":
            key = ("fda_due_date", "decision after due date")
        else:
            key = (r["kind"], r["outcome"])
        groups[key].append((float(r["share_change_pct"]), float(r["biotech_shares_change_pct"])))

    print(f"{'event':16} {'outcome':24} {'moves':>5} {'median':>8} {'vs fund (pp)':>13}")
    for (kind, outcome), moves in sorted(groups.items(), key=lambda g: -len(g[1])):
        print(f"{kind:16} {outcome:24} {len(moves):5} {median(m for m, _ in moves):+7.1f}% {median(m - fund for m, fund in moves):+13.1f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--file", help="Path to an event CSV")
    args = parser.parse_args()
    if args.file:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            summarize(csv.DictReader(stream))
    else:
        summarize(fetch_events())
