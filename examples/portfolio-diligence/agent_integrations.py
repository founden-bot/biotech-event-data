"""Zero-dependency agent & MCP integration templates for NewScience Portfolio Due-Diligence.

Works out of the box with:
- Direct Streamable HTTP MCP (https://newscience.ac/api/mcp/scientific-discovery)
- Anthropic Claude tool_use & native Remote MCP connectors
- OpenAI Agents SDK / Chat Completions function calling
- LangChain / CrewAI tool wrappers

Free tier audits up to 5 papers per REST batch (10 per MCP call) with no API key.
Set NEWSCIENCE_API_KEY (Researcher Pro or Institutional) to unlock 25 papers per batch.
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.error
import urllib.request
from typing import Any, Dict, List, Optional

BASE_URL = "https://newscience.ac"
MCP_SCIENTIFIC_URL = f"{BASE_URL}/api/mcp/scientific-discovery"
USER_AGENT = "newscience-portfolio-cookbook/0.3.0 (+https://newscience.ac)"


def _headers(api_key: Optional[str] = None, extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
    key = api_key if api_key is not None else os.environ.get("NEWSCIENCE_API_KEY")
    hdrs = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "User-Agent": USER_AGENT,
    }
    if key:
        hdrs["Authorization"] = f"Bearer {key}"
    if extra:
        hdrs.update(extra)
    return hdrs


# ---------------------------------------------------------------------------
# 1. Direct Streamable HTTP MCP JSON-RPC 2.0 Client (zero third-party deps)
# ---------------------------------------------------------------------------

def mcp_rpc(
    method: str,
    params: Optional[Dict[str, Any]] = None,
    mcp_url: str = MCP_SCIENTIFIC_URL,
    api_key: Optional[str] = None,
    timeout: float = 60.0,
) -> Dict[str, Any]:
    """Call any JSON-RPC 2.0 method on NewScience's Streamable HTTP MCP server."""
    payload = json.dumps({
        "jsonrpc": "2.0",
        "id": 1,
        "method": method,
        "params": params or {},
    }).encode("utf-8")
    req = urllib.request.Request(mcp_url, data=payload, headers=_headers(api_key), method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", "ignore")
    if "data:" in raw:
        for line in raw.splitlines():
            if line.startswith("data:"):
                raw = line[5:].strip()
                break
    parsed = json.loads(raw)
    if "error" in parsed:
        raise RuntimeError(f"MCP error: {parsed['error']}")
    return parsed.get("result", parsed)


def mcp_list_tools(mcp_url: str = MCP_SCIENTIFIC_URL) -> List[Dict[str, Any]]:
    """Return live tool metadata from NewScience's scientific-discovery MCP endpoint."""
    return mcp_rpc("tools/list", {}, mcp_url=mcp_url).get("tools", [])


def mcp_evaluate_portfolio(
    identifiers: Optional[List[str]] = None,
    text: Optional[str] = None,
    portfolio_name: str = "Agent Portfolio Due-Diligence",
    mcp_url: str = MCP_SCIENTIFIC_URL,
) -> Dict[str, Any]:
    """Invoke the live MCP evaluate_portfolio tool (up to 10 papers per call, no key required)."""
    args: Dict[str, Any] = {"portfolio_name": portfolio_name}
    if identifiers:
        args["identifiers"] = identifiers
    if text:
        args["text"] = text
    result = mcp_rpc("tools/call", {"name": "evaluate_portfolio", "arguments": args}, mcp_url=mcp_url)
    for block in result.get("content", []):
        if block.get("type") == "text":
            try:
                return json.loads(block["text"])
            except json.JSONDecodeError:
                return {"raw_text": block["text"]}
    return result


# ---------------------------------------------------------------------------
# 2. Direct REST Portfolio Evaluator (JSON, Markdown IC Dossier, or CSV)
# ---------------------------------------------------------------------------

def audit_scientific_portfolio(
    identifiers: Optional[List[str]] = None,
    bibtex_or_text: Optional[str] = None,
    portfolio_name: str = "Commercial Scientific Portfolio Due-Diligence",
    output_format: str = "json",
    api_key: Optional[str] = None,
    timeout: float = 60.0,
) -> Any:
    """Audit a multi-paper scientific portfolio for retractions, direct refutations,
    and Depth-1 Crossref Retraction Watch foundation contagion.

    Compatible as a LangChain StructuredTool, CrewAI tool, or plain Python function.
    Free tier evaluates up to 5 papers/batch; Researcher Pro & Institutional unlock 25/batch.
    """
    fmt = output_format.strip().lower()
    if fmt not in ("json", "markdown", "md", "csv"):
        raise ValueError("output_format must be one of: json, markdown, md, csv")
    body: Dict[str, Any] = {"portfolio_name": portfolio_name, "format": fmt}
    if identifiers:
        body["identifiers"] = identifiers
    if bibtex_or_text:
        body["text"] = bibtex_or_text
    if "identifiers" not in body and "text" not in body:
        raise ValueError("Provide identifiers or bibtex_or_text.")

    expect_text = fmt in ("markdown", "md", "csv")
    extra = {"Accept": "text/markdown, text/csv, text/plain"} if expect_text else {"Accept": "application/json"}
    req = urllib.request.Request(
        f"{BASE_URL}/api/v1/evaluate-portfolio",
        data=json.dumps(body).encode("utf-8"),
        headers=_headers(api_key, extra),
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8")
    return raw if expect_text else json.loads(raw)


# ---------------------------------------------------------------------------
# 3. Framework Tool Definitions (Anthropic Claude, OpenAI Agents, LangChain)
# ---------------------------------------------------------------------------

ANTHROPIC_NATIVE_MCP_CONFIG = {
    "type": "url",
    "url": MCP_SCIENTIFIC_URL,
    "name": "newscience-scientific-discovery",
}

ANTHROPIC_TOOLS = [
    {
        "name": "audit_scientific_portfolio",
        "description": (
            "Audit a multi-paper scientific portfolio (list of DOIs/arXiv IDs or raw BibTeX) "
            "via NewScience's live NDI v2.5.3 and Anti-Phantom Depth-1 Retraction Watch engine. "
            "Returns a Portfolio Integrity Grade (A-F), per-paper risk tier, peer-reviewed direct "
            "refutations, tainted Depth-1 retracted/EoC foundations, and IC-ready Markdown/CSV exports."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "identifiers": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "List of DOIs or arXiv IDs (up to 5 free, 25 Pro/Institutional).",
                },
                "bibtex_or_text": {
                    "type": "string",
                    "description": "Optional raw BibTeX or pasted bibliography text.",
                },
                "portfolio_name": {
                    "type": "string",
                    "description": "Label for the generated Investment Committee dossier.",
                },
                "output_format": {
                    "type": "string",
                    "enum": ["json", "markdown", "csv"],
                    "default": "json",
                },
            },
        },
    }
]

OPENAI_TOOLS = [
    {
        "type": "function",
        "function": {
            "name": ANTHROPIC_TOOLS[0]["name"],
            "description": ANTHROPIC_TOOLS[0]["description"],
            "parameters": ANTHROPIC_TOOLS[0]["input_schema"],
        },
    }
]


def handle_tool_call(name: str, arguments: Dict[str, Any], api_key: Optional[str] = None) -> Any:
    """Universal tool dispatcher for Anthropic Claude and OpenAI function-calling loops."""
    if name == "audit_scientific_portfolio":
        return audit_scientific_portfolio(
            identifiers=arguments.get("identifiers"),
            bibtex_or_text=arguments.get("bibtex_or_text"),
            portfolio_name=arguments.get("portfolio_name", "Agent Portfolio Due-Diligence"),
            output_format=arguments.get("output_format", "json"),
            api_key=api_key,
        )
    raise ValueError(f"Unknown tool: {name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Verify NewScience Portfolio Due-Diligence agent templates.")
    parser.add_argument("--live", action="store_true", help="Call live newscience.ac MCP and REST endpoints")
    args = parser.parse_args()

    if not args.live:
        print(json.dumps({
            "mcp_url": MCP_SCIENTIFIC_URL,
            "anthropic_native_mcp": ANTHROPIC_NATIVE_MCP_CONFIG,
            "anthropic_tool_names": [t["name"] for t in ANTHROPIC_TOOLS],
            "openai_tool_names": [t["function"]["name"] for t in OPENAI_TOOLS],
        }, indent=2))
        return 0

    tools = mcp_list_tools()
    print(f"Live MCP tools ({len(tools)}): {[t.get('name') for t in tools]}")
    audit = audit_scientific_portfolio(
        identifiers=["10.1038/s41586-021-03819-2", "10.1038/nature25792"],
        portfolio_name="Live Cookbook Smoke Check",
    )
    summary = audit.get("summary", {})
    print(
        "Live REST audit:",
        "grade=", summary.get("integrity_grade"),
        "evaluated=", summary.get("evaluated_count"),
        "critical=", summary.get("critical_risk_count"),
        "tainted_foundations=", summary.get("tainted_foundation_papers_count"),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
