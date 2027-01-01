# NewScience Python SDK & Biotech Event Data

## New in `newscience 0.3.1`: corrected figures

Version 0.3.1 changes no code. It corrects the text that came with 0.3.0. That text gave three figures for how well our score sorts sound papers from disputed ones (AUROC `0.8599`, `0.9054` and `0.8056`, the last one described as working on the day a paper appears). Please do not use them. What holds after our test of 1 January 2027:

- **One paper's claim:** AUROC 0.86 on 261 papers, none of them among the 219 the score was calibrated on. It reads what other scientists have since published about a claim. **It does not predict:** on 420 biomedical papers retracted in November and December 2026, next to 420 random papers and scored only on what was public on 31 October 2026, it reached 0.54. Publication counts reached 0.64 and one plain question to an AI model about the abstract reached 0.80.
- **A set of papers:** AUROC 0.74 on 206 sets, no better at predicting than simple counts.
- **The retraction check:** the text of 0.3.0 also said it raised no false alarms on 423 breakthrough papers (0 of 423) and caught 12 of 12 real cases. Please do not use those two figures either: they were counted on the same papers the filter was built on. Ordinary papers do get flags: 24 of 1,000 random biomedical papers cited work that was already retracted or under an expression of concern, and none of those 1,000 had been retracted.

Use the scores as a reason to look closer at a paper, never as a forecast. Current figures: https://newscience.ac/validation

## Check a paper or a list of papers

Read any single paper or a whole list (DOIs, arXiv IDs, or BibTeX files) live with NewScience's engine:
- **Retraction check one step back:** looks up each paper's references in the public Crossref Retraction Watch list (`doi:10.13003/c23rw1d9`) and leaves out links Crossref matched wrongly.
- **360+ API-verified 5-layer discoveries** across 8 disciplines (Biology & Medicine, Materials & Chemistry, Physics & Fusion, Earth & Climate, Mathematics & Algorithms, Neuroscience, Astronomy & Astrophysics, Computer Systems).

```python
import newscience

# 1. Audit a multi-paper portfolio or BibTeX bibliography (JSON, Markdown, or CSV IC export)
audit = newscience.evaluate_portfolio(
    identifiers=["10.1038/s41586-021-03819-2", "10.1038/nature25792"],
    portfolio_name="Q1 Diligence Screen",
)
print(audit["summary"]["integrity_grade"], audit["summary"]["critical_risk_count"])

# Export an Investment Committee Markdown dossier directly
md_dossier = newscience.evaluate_portfolio(
    text=open("references.bib").read(),
    portfolio_name="Biotech Target Bibliography",
    format="markdown",
)

# 2. Evaluate any single DOI or arXiv paper live (no API key required)
ev = newscience.evaluate_paper("10.1038/s41586-021-03819-2")
print(ev["algorithm_version"], ev["ndi"]["horizon_mode"], ev["ndi"]["total_score"])

# 3. Search 360+ 8-discipline discoveries with 5-layer primary-source provenance
mat = newscience.discoveries(discipline="materials-chemistry", limit=5)
```

Or from the command line:

```bash
pip install --upgrade newscience
newscience portfolio 10.1038/s41586-021-03819-2 10.1038/nature25792 --format markdown
newscience portfolio --bibtex references.bib --name "Series A Diligence" --format csv
newscience evaluate 10.1038/s41586-021-03819-2
newscience discoveries --discipline materials-chemistry --limit 5
```

- Live web evaluator, Portfolio Audit tab & 360-discovery registry: https://newscience.ac/discoveries
- Pre-registered CC BY 4.0 blinded validation kit: https://newscience.ac/validation (Zenodo, newest version `doi:10.5281/zenodo.25804150`, OSF `doi:10.17605/OSF.IO/9ER4V`)
- Streamable HTTP MCP servers: `https://newscience.ac/api/mcp` and `https://newscience.ac/api/mcp/scientific-discovery`
---


[![PyPI version](https://img.shields.io/pypi/v/newscience)](https://pypi.org/project/newscience/)

## Python SDK & CLI (`newscience`)

Zero-dependency Python 3.9+ SDK and CLI for querying NewScience's live primary-source FDA PDUFA dates, expected 2027 clinical readouts, SEC Form 13F holdings of 82 specialist biotech hedge funds, J.P. Morgan Healthcare Conference 2027 schedules, and the 44-tool Streamable HTTP MCP server (`https://newscience.ac/api/mcp`).

```bash
pip install newscience
# or directly from GitHub:
pip install newscience
```

```python
import newscience

print(newscience.coverage())          # 655 US-listed biotechs, 4,602 events, 633 priced moves
print(newscience.fda_decisions())     # 117 pending FDA PDUFA dates with verbatim quotes
print(newscience.expected_readouts()) # 297 expected 2027 Phase 2/3 clinical readouts
print(newscience.jpm_schedule())      # Confirmed JPM Healthcare Conference 2027 talks
print(newscience.mcp_tools())         # 44 live Streamable HTTP MCP tools
```

Pass `api_key` (or set `NEWSCIENCE_API_KEY`) from [Researcher Pro](https://newscience.ac/pricing#pro) or [Biotech Event Data Institutional](https://newscience.ac/biotech-event-data) to unlock full 3,645-row 13F fund holdings and 4,602-event ticker exports.

FDA decisions, clinical trial results, stopped trials, takeovers, licensing deals and cash runway in one table. Of 4,602 events, 2,829 have a primary stock ticker across 655 US-listed companies. The other 1,773 have no primary ticker. Every row links to its source.

**633 events have stock prices, covering 620 distinct stock returns.** Each priced row gives the dates used for the stock and the comparison fund. These dates can differ. The history includes companies that were later acquired or delisted.

The free sample includes 218 events involving 12 companies (AXSM, BEAM, BIIB, FDMT, GILD, INSM, KYMR, RARE, REGN, RXRX, SRPT, VRTX). A company may be the other party in a deal or drug partnership. The price always belongs to `share_ticker`. [Download the sample or get the full CSV](https://newscience.ac/biotech-event-data).

## Load it

```python
import pandas as pd
events = pd.read_csv("https://newscience.ac/api/v1/events?sample=1&format=csv")
events[events.share_change_pct.notna()][["ticker", "drug", "outcome", "share_change_pct", "biotech_shares_change_pct"]]
```

In Google Sheets:

```text
=IMPORTDATA("https://newscience.ac/api/v1/events?sample=1&format=csv")
```

## What the share did

The 8 largest moves in the free sample:

| Ticker | Drug | What happened | Stock dates | Share | Biotech fund |
|---|---|---|---|---|---|
| AXSM | Auvelity (dextromethorphan and bupropion) | Approved on August 18, 2022, 361 days late | Aug 17, 2022 to Aug 22, 2022 | +49.5% | XBI -4.1% |
| BIIB | Aduhelm (aducanumab) | Approved on June 7, 2021, on the day | Jun 3, 2021 to Jun 9, 2021 | +49.3% | XBI +5.3% |
| SAGE | Zurzuvae (zuranolone) | Approved on August 4, 2023, 1 day early | Aug 1, 2023 to Aug 8, 2023 | -47.4% | XBI -4.8% |
| RARE | apazunersen (GTX-102) | Main goal missed. Phase 3 Aspire, apazunersen (GTX-102) | Aug 27, 2026 to Sep 10, 2026 | -45.2% | XBI -6.9% |
| SRPT | Elevidys (delandistrogene moxeparvovec) | Approved on June 20, 2024, 1 day early | Jun 14, 2024 to Jun 21, 2024 | +30.8% | XBI +0.7% |
| RXRX | REC-994 | Trial update. SYCAMORE (Phase 2): development stopped | May 2, 2025 to May 6, 2025 | -27% | XBI -7.6% |
| RARE | Fayuvi (rebisufligene etisparvovec) | Refused on July 7, 2025, 42 days early | Jul 3, 2025 to Jul 11, 2025 | -26.1% | XBI +2.1% |
| AXSM | AXS-07 | Refused on April 30, 2022, on the day | Apr 29, 2022 to May 4, 2022 | +21.3% | XBI 0% |

The 59 priced rows in the free sample cover 57 distinct stock returns. If multiple events share the same ticker and price dates, the example counts the return once under overlap. News on the same days can affect the move.

Run `python3 examples/share_moves.py --file data/biotech-event-data-sample.csv` to reproduce this table. It shows the median percentage change by outcome. The last column is the median of each stock’s percentage change minus the biotech fund’s change, in percentage points.

```text
event            outcome                  moves   median  vs fund (pp)
fda_due_date     approved                    36    +1.0%          +0.4
fda_due_date     refused                      7    -3.9%          -0.4
trial_result     Early data                   4    -2.8%          -1.1
trial_result     Main goal missed             4    -9.6%          -7.2
fda_due_date     decision after due date      2   +23.9%         +23.6
overlap          multiple events              2    -0.5%          -3.7
trial_result     Trial update                 1   -27.0%         -19.4
trial_result     Later follow-up              1    -0.8%          +2.9
```

For smaller companies, decision by decision since 2019: [what an FDA decision does to the share price](https://newscience.ac/fda-decision-stock-price).

## What the columns mean

- `known_on` gives the day the source made the event public. Exclude rows with missing or later dates when testing a strategy for a past day. Outcomes, later prices and share sales can become known after the event.
- `outcome`: what that row's own day settled. What came later stands in `detail`.
- `share_from` and `share_to`: dates of the actual closing prices used. The return is 100 times the price change divided by the earlier price. Treat returns and later share sales as outcomes when testing a rule against history.
- `biotech_fund`, `biotech_from` and `biotech_to` identify the comparison fund and its actual closing dates. When a fund price is missing, the calculation uses nearby trading days. Filter for matching dates if your analysis requires the same period.
- All 35 columns are explained on [the data page](https://newscience.ac/biotech-event-data#columns).

The collection began on December 25, 2026. Older rows were read back from their sources. New drug approvals go back to 1985, FDA refusal letters to 2009, the days the FDA was due to decide to 2019, most other events to 2026. Share prices come from the SEC's public files of undelivered shares, which miss some days: a row without a price there is left empty.

## Files

- [`data/biotech-event-data-sample.csv`](data/biotech-event-data-sample.csv): the free sample, 218 rows on Dec 30, 2026
- [`data/coverage.json`](data/coverage.json): the 655 listed companies with 2,829 events keyed to their tickers, including 1,013 still to come. Rows without a primary ticker are outside this count
- [`examples/fetch_upcoming_catalysts.py`](examples/fetch_upcoming_catalysts.py): what is coming, for one ticker or all
- [`examples/share_moves.py`](examples/share_moves.py): what the share did, per outcome

## In the J.P. Morgan week (January 11 to 14, 2027)

- [The schedule](https://github.com/founden-bot/jpm-healthcare-conference-2027): who speaks when, with what each company has coming
- [What biotech shares did in each of these weeks since 2007](https://newscience.ac/biotech-stocks-jpm-week)

## Open copies to cite (CC BY 4.0)

- FDA decisions since 2019 and the share price: [doi.org/10.5281/zenodo.25779247](https://doi.org/10.5281/zenodo.25779247)
- FDA approvals of new drugs since 1985: [doi.org/10.5281/zenodo.25724750](https://doi.org/10.5281/zenodo.25724750)

## All companies, and use in your firm

- For one person, [try Researcher Pro](https://newscience.ac/biotech-event-data#price) free for 21 days. It ends automatically unless you add a card to continue at $49 a month.
- Up to 10 people of one organization, use in your own models included: $299 a month or $2,990 a year, [by card or invoice](https://newscience.ac/pricing) or [on your AWS bill](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
- [What a compliance team asks](https://newscience.ac/biotech-event-data/due-diligence): sources, inside information, licence

The sample and the list of companies are free to use and test. This is not investment or medical advice. A mistake? Open an issue with the row's `id`, and we correct it the same day.

## J.P. Morgan Healthcare Conference 2027 (Jan 11 to 14)

NewScience cross-referenced 144 confirmed JPM 2027 talks against this event table and SEC Form 13F filings of 82 specialist biotech funds:
- **34 catalyst-heavy JPM 2027 presenters + 10-slide PDF deck (CC BY 4.0, DataCite DOI):** https://doi.org/10.5281/zenodo.25789397
- **Most widely held JPM 2027 catalyst presenters across 82 specialist biotech funds:** [founden-bot/biotech-fund-holdings](https://github.com/founden-bot/biotech-fund-holdings/blob/main/jpm-2027-most-held-catalysts.md)
- **JPM 2027 Team Briefing Book ($149 once for the whole team, PDF + Excel updated daily through Jan 14, free Vertex sample PDF & Excel overlap sheet):** https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=github&utm_medium=repo&utm_campaign=jpm27_event_data#team

## The December 2026 proof packs are withdrawn

The proof packs of 31 December 2026 (`doi:10.5281/zenodo.25819333`, `doi:10.5281/zenodo.25823058`, `doi:10.5281/zenodo.25826651`) gave figures that did not hold up. They are replaced by [the corrected results of 1 January 2027](https://doi.org/10.5281/zenodo.25819332).
