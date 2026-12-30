#!/usr/bin/env python3
"""What did the share do when the news came? The middle case per outcome, beside biotech shares as a whole.

    python3 share_moves.py                         the free sample: 12 companies, most of them large
    NEWSCIENCE_API_KEY=... python3 share_moves.py  every company

share_change_pct runs from the last close before the news to one or two trading days after it. It is what came after, so
test with it, never select on it.
"""
from collections import defaultdict
from statistics import median

from fetch_upcoming_catalysts import fetch_events

groups = defaultdict(list)
for r in fetch_events():
    if r["share_change_pct"]:
        groups[r["kind"], r["outcome"]].append((float(r["share_change_pct"]), float(r["biotech_shares_change_pct"])))

print(f"{'event':16} {'outcome':24} {'rows':>4} {'share':>7} {'less biotech':>13}")
for (kind, outcome), moves in sorted(groups.items(), key=lambda g: -len(g[1])):
    print(f"{kind:16} {outcome:24} {len(moves):4} {median(m for m, _ in moves):+6.1f}% {median(m - all_ for m, all_ in moves):+12.1f}%")
