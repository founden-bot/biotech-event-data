"""Zero-dependency HTTP & Streamable HTTP MCP client for NewScience (newscience.ac)."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from typing import Any, Dict, List, Optional

DEFAULT_BASE_URL = "https://newscience.ac"
USER_AGENT = "newscience-python/0.3.0 (+https://newscience.ac)"


class NewScienceError(RuntimeError):
    """Raised when the NewScience API returns an error or invalid response."""

    def __init__(self, message: str, status: Optional[int] = None, body: str = "") -> None:
        super().__init__(message)
        self.status = status
        self.body = body


class NewScience:
    """Client for NewScience public and authenticated biotech event endpoints.

    Public clinical, FDA PDUFA, expected readout, catalyst, and JPM 2027 endpoints work
    with no API key. Pass ``api_key`` (or set ``NEWSCIENCE_API_KEY``) to unlock full
    Researcher Pro or Institutional rows (all 3,645 specialist 13F fund holdings, all
    4,602 ticker-keyed events, cash runway, and stock screener exports).
    """

    def __init__(
        self,
        api_key: Optional[str] = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = 45.0,
    ) -> None:
        self.api_key = api_key if api_key is not None else os.environ.get("NEWSCIENCE_API_KEY")
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

    def _headers(self, extra: Optional[Dict[str, str]] = None) -> Dict[str, str]:
        headers = {
            "Accept": "application/json",
            "User-Agent": USER_AGENT,
        }
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        if extra:
            headers.update(extra)
        return headers

    def get(self, path: str, params: Optional[Dict[str, Any]] = None) -> Any:
        """Issue a GET request to a NewScience JSON API path."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        if params:
            clean = {k: v for k, v in params.items() if v is not None}
            if clean:
                url = f"{url}?{urllib.parse.urlencode(clean)}"
        req = urllib.request.Request(url, headers=self._headers(), method="GET")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                return json.loads(raw)
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "ignore")
            raise NewScienceError(f"HTTP {exc.code} for {url}: {body[:240]}", status=exc.code, body=body) from exc
        except urllib.error.URLError as exc:
            raise NewScienceError(f"Connection error for {url}: {exc}") from exc


    def post(self, path: str, body: Dict[str, Any], expect_text: bool = False) -> Any:
        """Issue a POST JSON request to a NewScience API path."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        payload = json.dumps(body).encode("utf-8")
        extra = {"Content-Type": "application/json"}
        if expect_text:
            extra["Accept"] = "text/markdown, text/csv, text/plain, */*"
        headers = self._headers(extra)
        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8")
                return raw if expect_text else json.loads(raw)
        except urllib.error.HTTPError as exc:
            err_body = exc.read().decode("utf-8", "ignore")
            raise NewScienceError(f"HTTP {exc.code} for {url}: {err_body[:240]}", status=exc.code, body=err_body) from exc
        except urllib.error.URLError as exc:
            raise NewScienceError(f"Connection error for {url}: {exc}") from exc

    # --- Cross-disciplinary AI scientific discovery & live paper evaluation ---

    def evaluate_paper(self, identifier: str) -> Dict[str, Any]:
        """Evaluate any scientific paper live by DOI or arXiv ID (NDI v2.5.3 Day-0, Mature & Depth-1 Retraction Watch modes)."""
        if not identifier or not identifier.strip():
            raise ValueError("Provide a non-empty DOI or arXiv identifier.")
        return self.post("/api/v1/evaluate-paper", {"identifier": identifier.strip()})

    def evaluate_portfolio(
        self,
        identifiers: Optional[List[str]] = None,
        text: Optional[str] = None,
        portfolio_name: Optional[str] = None,
        format: str = "json",
    ) -> Any:
        """Audit a multi-paper portfolio of DOIs, arXiv IDs, or BibTeX entries for Depth-1 retracted/disputed foundations.

        Returns a structured JSON dict when ``format="json"`` (default), or an IC-ready Markdown/CSV string
        when ``format`` is ``"markdown"``, ``"md"``, or ``"csv"``. Free tier evaluates up to 5 papers per batch;
        Pro and Institutional API keys unlock up to 25 papers per batch.
        """
        fmt = (format or "json").strip().lower()
        if fmt not in ("json", "markdown", "md", "csv"):
            raise ValueError("format must be one of: json, markdown, md, csv")
        payload: Dict[str, Any] = {"format": fmt}
        if identifiers is not None:
            if isinstance(identifiers, str):
                payload["identifiers"] = [identifiers]
            else:
                cleaned = [str(x).strip() for x in identifiers if str(x).strip()]
                if cleaned:
                    payload["identifiers"] = cleaned
        if text and text.strip():
            payload["text"] = text
        if "identifiers" not in payload and "text" not in payload:
            raise ValueError("Provide at least one DOI/arXiv identifier in identifiers or raw BibTeX/text in text.")
        if portfolio_name and portfolio_name.strip():
            payload["portfolio_name"] = portfolio_name.strip()
        return self.post("/api/v1/evaluate-portfolio", payload, expect_text=(fmt in ("markdown", "md", "csv")))

    def discoveries(
        self,
        discipline: Optional[str] = None,
        query: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Search NewScience's 8-discipline AI scientific discovery registry with 5-layer provenance."""
        return self.get(
            "/api/v1/discoveries",
            {"discipline": discipline, "q": query, "limit": limit},
        )

    def discovery(self, slug: str) -> Dict[str, Any]:
        """Fetch full 5-layer provenance claims, prior-art lineage edges, and score breakdown for a discovery slug."""
        if not slug or not slug.strip():
            raise ValueError("Provide a non-empty discovery slug.")
        return self.get(f"/api/v1/discoveries/{urllib.parse.quote(slug.strip())}")

    def references(self) -> Dict[str, Any]:
        """Return canonical Layer-0 definitions and Layer-1 primary scholarly authorities."""
        return self.get("/api/v1/references")

    # --- High-level biotech & JPM 2027 endpoints ---

    def coverage(self) -> Dict[str, Any]:
        """Return live ticker, event, and historical share-move coverage metrics."""
        return self.get("/api/v1/events", {"view": "coverage"})

    def jpm_schedule(self, conference_id: str = "jpm-healthcare-2027") -> Dict[str, Any]:
        """Return confirmed presentations and schedule metadata for JPM 2027."""
        return self.get(f"/api/v1/conferences/{urllib.parse.quote(conference_id)}")

    def jpm_week_events(self) -> Dict[str, Any]:
        """Return receptions, Biotech Showcase overlaps, and side events around JPM 2027."""
        return self.get("/api/v1/jpm-week-events")

    def fda_decisions(self) -> Dict[str, Any]:
        """Return pending FDA PDUFA decision dates with verbatim company quotes and sources."""
        return self.get("/api/v1/fda-decisions", {"format": "json"})

    def expected_readouts(self) -> Dict[str, Any]:
        """Return company-stated 2027 Phase 2/3 clinical trial readout windows."""
        return self.get("/api/v1/expected-readouts", {"format": "json"})

    def catalysts(self) -> Dict[str, Any]:
        """Return unified 2027 biotech catalyst calendar across FDA dates, readouts, and JPM talks."""
        return self.get("/api/v1/catalysts", {"format": "json"})

    def events(
        self,
        ticker: Optional[str] = None,
        limit: Optional[int] = None,
    ) -> Dict[str, Any]:
        """Return dated biotech clinical and regulatory events (filterable by US ticker)."""
        return self.get("/api/v1/events", {"ticker": ticker, "limit": limit})

    def fund_holdings(self) -> Dict[str, Any]:
        """Return SEC Form 13F biotech equity holdings across 82 specialist healthcare funds."""
        return self.get("/api/v1/fund-holdings", {"format": "json"})

    def cash_runway(self) -> Dict[str, Any]:
        """Return company-stated cash runway disclosures across listed biotechs."""
        return self.get("/api/v1/cash-runway", {"format": "json"})

    def partner_seekers(self) -> Dict[str, Any]:
        """Return biotech companies publicly seeking licensing partners or strategic alternatives."""
        return self.get("/api/v1/partner-seekers", {"format": "json"})

    def stock_screener(self) -> Dict[str, Any]:
        """Return biotech stock screener rows (next catalyst, cash runway, notices, fund count)."""
        return self.get("/api/v1/stock-screener", {"format": "json"})

    def acquisitions(self) -> Dict[str, Any]:
        """Return biotech acquisitions and disclosed deal terms."""
        return self.get("/api/v1/acquisitions", {"format": "json"})

    def licensing_deals(self) -> Dict[str, Any]:
        """Return disclosed pharma licensing and collaboration deals."""
        return self.get("/api/v1/licensing-deals", {"format": "json"})

    def patent_expirations(self) -> Dict[str, Any]:
        """Return key drug patent expiration and loss-of-exclusivity records."""
        return self.get("/api/v1/patent-expirations", {"format": "json"})

    def ir_firms(self) -> Dict[str, Any]:
        """Return biotech investor-relations firms mapped to client companies from press releases."""
        return self.get("/api/v1/ir-firms", {"format": "json"})

    def database_prices(self) -> Dict[str, Any]:
        """Return public-contract pricing for commercial pharma intelligence databases."""
        return self.get("/api/v1/database-prices", {"format": "json"})

    def trial_delays(self) -> Dict[str, Any]:
        """Return ClinicalTrials.gov primary completion date shift records."""
        return self.get("/api/v1/trial-delays", {"format": "json"})

    # --- Streamable HTTP MCP helper ---

    def _mcp_request(self, method: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.base_url}/api/mcp"
        payload = json.dumps({
            "jsonrpc": "2.0",
            "id": 1,
            "method": method,
            "params": params or {},
        }).encode("utf-8")
        headers = self._headers({
            "Content-Type": "application/json",
            "Accept": "application/json, text/event-stream",
        })
        req = urllib.request.Request(url, data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                raw = resp.read().decode("utf-8", "ignore")
                if "data:" in raw:
                    for line in raw.splitlines():
                        if line.startswith("data:"):
                            raw = line[5:].strip()
                            break
                data = json.loads(raw)
                if "error" in data:
                    raise NewScienceError(f"MCP error: {data['error']}")
                return data.get("result", data)
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", "ignore")
            raise NewScienceError(f"MCP HTTP {exc.code}: {body[:240]}", status=exc.code, body=body) from exc

    def mcp_tools(self) -> List[Dict[str, Any]]:
        """List live tools exposed by the NewScience Streamable HTTP MCP server."""
        result = self._mcp_request("tools/list", {})
        return result.get("tools", [])

    def mcp_call(self, name: str, arguments: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Invoke a tool on the NewScience Streamable HTTP MCP server."""
        return self._mcp_request("tools/call", {"name": name, "arguments": arguments or {}})


def _default() -> NewScience:
    return NewScience()


def coverage() -> Dict[str, Any]:
    return _default().coverage()


def jpm_schedule(conference_id: str = "jpm-healthcare-2027") -> Dict[str, Any]:
    return _default().jpm_schedule(conference_id=conference_id)


def jpm_week_events() -> Dict[str, Any]:
    return _default().jpm_week_events()


def fda_decisions() -> Dict[str, Any]:
    return _default().fda_decisions()


def expected_readouts() -> Dict[str, Any]:
    return _default().expected_readouts()


def catalysts() -> Dict[str, Any]:
    return _default().catalysts()


def events(ticker: Optional[str] = None, limit: Optional[int] = None) -> Dict[str, Any]:
    return _default().events(ticker=ticker, limit=limit)


def fund_holdings() -> Dict[str, Any]:
    return _default().fund_holdings()


def cash_runway() -> Dict[str, Any]:
    return _default().cash_runway()


def partner_seekers() -> Dict[str, Any]:
    return _default().partner_seekers()


def stock_screener() -> Dict[str, Any]:
    return _default().stock_screener()


def acquisitions() -> Dict[str, Any]:
    return _default().acquisitions()


def licensing_deals() -> Dict[str, Any]:
    return _default().licensing_deals()


def patent_expirations() -> Dict[str, Any]:
    return _default().patent_expirations()


def ir_firms() -> Dict[str, Any]:
    return _default().ir_firms()


def database_prices() -> Dict[str, Any]:
    return _default().database_prices()


def trial_delays() -> Dict[str, Any]:
    return _default().trial_delays()


def mcp_tools() -> List[Dict[str, Any]]:
    return _default().mcp_tools()


def mcp_call(name: str, arguments: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
    return _default().mcp_call(name=name, arguments=arguments)


def evaluate_paper(identifier: str) -> Dict[str, Any]:
    return _default().evaluate_paper(identifier=identifier)


def discoveries(
    discipline: Optional[str] = None,
    query: Optional[str] = None,
    limit: Optional[int] = None,
) -> Dict[str, Any]:
    return _default().discoveries(discipline=discipline, query=query, limit=limit)


def discovery(slug: str) -> Dict[str, Any]:
    return _default().discovery(slug=slug)


def references() -> Dict[str, Any]:
    return _default().references()


def evaluate_portfolio(
    identifiers: Optional[List[str]] = None,
    text: Optional[str] = None,
    portfolio_name: Optional[str] = None,
    format: str = "json",
) -> Any:
    return _default().evaluate_portfolio(
        identifiers=identifiers,
        text=text,
        portfolio_name=portfolio_name,
        format=format,
    )
