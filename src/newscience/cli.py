"""Command-line interface for NewScience cross-disciplinary scientific discovery and biotech intelligence."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .client import NewScience, NewScienceError


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="newscience",
        description="Evaluate any DOI/arXiv paper or multi-paper BibTeX/DOI portfolio live (NDI v2.5.3 + Depth-1 Retraction Watch lineage), search 360+ 8-discipline AI scientific discoveries, and query primary-source biotech catalyst data from newscience.ac.",
    )
    parser.add_argument("--api-key", default=None, help="Optional NewScience API key (or set NEWSCIENCE_API_KEY)")
    sub = parser.add_subparsers(dest="command", required=True)

    evp = sub.add_parser("evaluate", help="Evaluate any scientific paper live by DOI or arXiv ID (NDI v2.5.3)")
    evp.add_argument("identifier", help="DOI (e.g. 10.1038/s41586-021-03819-2) or arXiv ID (e.g. 2612.46947)")

    pf = sub.add_parser("portfolio", help="Audit a multi-paper portfolio of DOIs, arXiv IDs, or BibTeX for Depth-1 retracted/disputed foundations")
    pf.add_argument("identifiers", nargs="*", help="One or more DOIs or arXiv IDs")
    pf.add_argument("--bibtex", default=None, help="Path to a .bib or text file containing DOIs/arXiv IDs (use '-' for stdin)")
    pf.add_argument("--name", default=None, help="Optional portfolio label for IC dossier export")
    pf.add_argument("--format", default="json", choices=["json", "markdown", "md", "csv"], help="Output format (default: json)")

    disc = sub.add_parser("discoveries", help="Search 8-discipline AI scientific discoveries with 5-layer provenance")
    disc.add_argument("--discipline", default=None, help="Discipline slug (e.g. materials-chemistry, biology-medicine, physics-fusion)")
    disc.add_argument("--query", default=None, help="Keyword or DOI search filter")
    disc.add_argument("--limit", type=int, default=10, help="Maximum discoveries to return")

    dd = sub.add_parser("discovery", help="Fetch full 5-layer claims and prior-art lineage for a discovery slug")
    dd.add_argument("slug", help="Canonical discovery slug")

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
        if args.command == "evaluate":
            out = client.evaluate_paper(args.identifier)
        elif args.command == "portfolio":
            raw_text = None
            if args.bibtex:
                raw_text = sys.stdin.read() if args.bibtex == "-" else Path(args.bibtex).read_text(encoding="utf-8")
            out = client.evaluate_portfolio(
                identifiers=args.identifiers or None,
                text=raw_text,
                portfolio_name=args.name,
                format=args.format,
            )
            if isinstance(out, str):
                sys.stdout.write(out)
                if not out.endswith("\n"):
                    sys.stdout.write("\n")
                return 0
        elif args.command == "discoveries":
            out = client.discoveries(discipline=args.discipline, query=args.query, limit=args.limit)
        elif args.command == "discovery":
            out = client.discovery(args.slug)
        elif args.command == "coverage":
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
    except (NewScienceError, ValueError, OSError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    json.dump(out, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
