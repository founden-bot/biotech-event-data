# Commercial Scientific Portfolio Due-Diligence & Depth-1 Retraction Watch Cookbook

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/biotech-event-data/blob/main/examples/portfolio-diligence/portfolio_due_diligence_colab.ipynb) [![PyPI version](https://img.shields.io/pypi/v/newscience)](https://pypi.org/project/newscience/)

Runnable, zero-dependency examples for screening a startup bibliography, licensing target paper set, or grant portfolio against NewScience's live **NDI v2.5.3** engine and **Anti-Phantom Depth-1 Crossref Retraction Watch** foundation lineage audit (`65,887` notices, `doi:10.13003/c23rw1d9`).

## What Is Included

- [`portfolio_due_diligence_colab.ipynb`](portfolio_due_diligence_colab.ipynb): 1-click Google Colab notebook covering 5-paper portfolio screening, BibTeX IC dossier exports (Markdown & CSV), Anti-Phantom Retraction Watch verification, and live Streamable HTTP MCP invocation.
- [`sample_diligence_portfolio.bib`](sample_diligence_portfolio.bib): 5-paper cross-disciplinary BibTeX fixture ready for CLI or SDK testing.
- [`agent_integrations.py`](agent_integrations.py): Copy-paste Python templates for **Anthropic Claude** (`tool_use` + native Remote MCP), **OpenAI Agents / Function Calling**, **LangChain / CrewAI**, and direct **Streamable HTTP MCP JSON-RPC 2.0**.
- [`mcp-configs/`](mcp-configs/): Ready-to-drop remote MCP configs for **Claude Desktop / Claude Code**, **Cursor**, **VS Code Copilot**, and **Cline**.

## Quickstart (CLI)

```bash
pip install --upgrade newscience

# Audit a BibTeX bibliography and export an Investment Committee Markdown memo
newscience portfolio --bibtex examples/portfolio-diligence/sample_diligence_portfolio.bib \
  --name "Series A Deep-Tech Diligence" \
  --format markdown > ic_dossier.md

# Export structured triage CSV
newscience portfolio --bibtex examples/portfolio-diligence/sample_diligence_portfolio.bib \
  --format csv > portfolio_audit.csv
```

## Quickstart (Python SDK)

```python
import newscience

audit = newscience.evaluate_portfolio(
    identifiers=["10.1038/s41586-021-03819-2", "10.1038/nature25792"],
    portfolio_name="Q1 Diligence Screen",
)
summary = audit["summary"]
print(
    summary["integrity_grade"],
    summary["critical_risk_count"],
    summary["tainted_foundation_papers_count"],
)
```

## Connect via Streamable HTTP MCP (No API Key Required)

Point any MCP client to `https://newscience.ac/api/mcp/scientific-discovery` (up to 10 papers per MCP call):

```json
{
  "mcpServers": {
    "newscience-scientific-discovery": {
      "url": "https://newscience.ac/api/mcp/scientific-discovery"
    }
  }
}
```

## Batch Limits & Commercial Plans

- **Free / Unauthenticated:** Up to 5 papers per REST batch (`POST https://newscience.ac/api/v1/evaluate-portfolio`) and up to 10 papers per MCP call (`evaluate_portfolio`), with JSON, Markdown, and CSV IC exports included.
- **Researcher Pro ($49/mo) & Institutional ($299/mo):** Set `NEWSCIENCE_API_KEY` to unlock 25 papers per REST batch, higher rate limits, and full primary-source biotech catalyst & SEC 13F fund holdings exports. Details at [newscience.ac/pricing](https://newscience.ac/pricing).
