"""Command-line interface for NewScience primary-source biotech intelligence."""

from __future__ import annotations

import argparse
import json
import sys
from typing import List, Optional

from .client import NewScience, NewScienceError


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="newscience",
        description="Query primary-source FDA PDUFA dates, 2027 biotech catalysts, SEC Form 13F biotech fund holdings, and JPM 2027 schedules from newscience.ac.",
    )
    parser.add_argument("--api-key", default=None, help="Optional NewScience API key (or set NEWSCIENCE_API_KEY)")
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("coverage", help="Show live ticker, event, and share-move coverage")
    sub.add_parser("jpm", help="Fetch J.P. Morgan Healthcare Conference 2027 confirmed schedule")
    sub.add_parser("pdufa", help="Fetch pending FDA PDUFA target dates")
    sub.add_parser("readouts", help="Fetch expected 2027 Phase 2/3 clinical trial readouts")
    sub.add_parser("catalysts", help="Fetch unified 2027 biotech catalyst calendar")
    sub.add_parser("funds", help="Fetch SEC Form 13F holdings of 82 specialist biotech funds")
    sub.add_parser("partners", help="Fetch biotechs publicly seeking licensing partners")
    sub.add_parser("mcp-tools", help="List tools on the live NewScience MCP server")

    ev = sub.add_parser("events", help="Fetch dated clinical and regulatory events")
    ev.add_argument("--ticker", default=None, help="Filter by US stock ticker (e.g. VRTX, UTHR)")
    ev.add_argument("--limit", type=int, default=None, help="Maximum records to return")

    args = parser.parse_args(argv)
    client = NewScience(api_key=args.api_key)
    try:
        if args.command == "coverage":
            out = client.coverage()
        elif args.command == "jpm":
            out = client.jpm_schedule()
        elif args.command == "pdufa":
            out = client.fda_decisions()
        elif args.command == "readouts":
            out = client.expected_readouts()
        elif args.command == "catalysts":
            out = client.catalysts()
        elif args.command == "funds":
            out = client.fund_holdings()
        elif args.command == "partners":
            out = client.partner_seekers()
        elif args.command == "mcp-tools":
            out = client.mcp_tools()
        elif args.command == "events":
            out = client.events(ticker=args.ticker, limit=args.limit)
        else:
            parser.error(f"Unknown command: {args.command}")
            return 2
        try:
            print(json.dumps(out, indent=2))
        except BrokenPipeError:
            pass
        return 0
    except NewScienceError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
