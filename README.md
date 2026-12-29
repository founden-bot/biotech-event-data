# Biotech Event Data by Stock Ticker

**Dated biotech and FDA clinical/regulatory events in one flat table, keyed by US stock ticker and SEC number (CIK).**

- **JPM Week 2027 planning session (Sun, Jan 10, 1:00-1:20 pm PT):** [Register free on Luma](https://luma.com/mf0yqqii) or open the [self-guided workshop materials](https://github.com/founden-bot/jpm-healthcare-conference-2027/tree/main/workshop) (worksheet PDF, coverage CSV, 4-prompt ICS timer) to split overlapping talks and verify Q1 readout/FDA timing wording.
- [JPM 2027 coverage for analysts and deal teams](https://github.com/founden-bot/jpm-healthcare-conference-2027/blob/main/coverage-2026-12-28.md). Choose by fund or field, then [check upcoming company dates](https://newscience.ac/biotech-catalyst-calendar?utm_source=github&utm_medium=dataset&utm_campaign=jpm2027_coverage&utm_content=event_data).
- **Full product page and live preview:** [newscience.ac/biotech-event-data](https://newscience.ac/biotech-event-data)
- **Compliance and due-diligence answers (20 questions for fund compliance teams):** [newscience.ac/biotech-event-data/due-diligence](https://newscience.ac/biotech-event-data/due-diligence)
- **Buy on AWS Marketplace (Institutional Feed, up to 10 people of one organization):** [AWS Marketplace listing](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
- **Self-serve plans (21-day free Researcher Pro trial without a card, $49/month; Institutional Feed $299/month or $2,990/year):** [newscience.ac/pricing](https://newscience.ac/pricing)
- **API and MCP docs:** [newscience.ac/biotech-data-api](https://newscience.ac/biotech-data-api)

## What is in this repository

- [`data/biotech-event-data-sample.csv`](data/biotech-event-data-sample.csv): Free sample holding all 145 dated rows for 12 companies, fetched from `https://newscience.ac/api/v1/events?sample=1&format=csv`.
- [`data/coverage.json`](data/coverage.json): Live ticker and CIK coverage across 559 US-listed companies, fetched from `https://newscience.ac/api/v1/events?view=coverage`.
- [`examples/fetch_upcoming_catalysts.py`](examples/fetch_upcoming_catalysts.py): Zero-dependency Python 3 script to pull upcoming FDA decisions and trial results from the live API.

## Coverage and methodology

On 28 December 2026 the full table holds **3,771 dated events** (**1,044 still to come**) across **559 US-listed companies** (2,117 events belong to those 559 listed companies; the remaining rows are mostly historical FDA approvals and refusal letters of companies without a current US stock listing).

- **Event kinds:** FDA decision dates (PDUFA) coming and past, new drug approvals since 1985 with days in review, FDA complete response letters (refusals) since 2009 with reason, trial results due and announced, trials stopped early, takeovers, licensing deals, cash runway statements, Nasdaq listing notices and conference talks.
- **Sources:** FDA, ClinicalTrials.gov, SEC filings, company announcements and published news reports. No material non-public information.
- **Provenance:** Each event links to its primary source, and most quote the sentence they rest on (historical FDA approvals before 2026 come from the FDA's yearly compilation and carry no verbatim press-release quote). The table names no person.
- **Point-in-time honesty:** Collection began on 25 December 2026; older rows were read back from their sources, and `known_on` records the day the source made the event public wherever the source gives one. `outcome` records only what that row's own day settled, never future events.
- **Updates:** ClinicalTrials.gov read every morning; company news and filings updated several times a week. Delivery via JSON/CSV API and change webhooks.

## Sample of covered US-listed companies

| Ticker | SEC CIK | Company | Total events | Upcoming |
|---|---|---|---|---|
| AZN | 901832 | AstraZeneca | 80 | 46 |
| NVS | 1114448 | Novartis | 64 | 1 |
| MRK | 310158 | Merck | 59 | 6 |
| JNJ | 200406 | Johnson & Johnson | 55 | 1 |
| PFE | 78003 | Pfizer | 54 | 0 |
| SNY | 1121404 | Sanofi | 49 | 8 |
| BMY | 14272 | Bristol Myers Squibb | 48 | 4 |
| LLY | 59478 | Eli Lilly | 44 | 0 |
| GSK | 1131399 | GSK | 42 | 7 |
| AMGN | 318154 | Amgen | 28 | 0 |

See [`data/coverage.json`](data/coverage.json) for all 559 US-listed tickers.

## Quick start

### Python

```bash
python3 examples/fetch_upcoming_catalysts.py
# Or with a Pro / Institutional API key for all 559 tickers:
NEWSCIENCE_API_KEY=your_key python3 examples/fetch_upcoming_catalysts.py AZN
```

### Direct CSV in Google Sheets or Excel

```text
=IMPORTDATA("https://newscience.ac/api/v1/events?sample=1&format=csv")
```

### Direct API

```bash
# Free 12-company sample (JSON or CSV)
curl -s "https://newscience.ac/api/v1/events?sample=1"
curl -s "https://newscience.ac/api/v1/events?sample=1&format=csv"

# Full coverage list (559 US-listed tickers, free)
curl -s "https://newscience.ac/api/v1/events?view=coverage"
```

## Licence and terms

The free 12-company sample and coverage file are free to inspect and test. Institutional Feed ($299/month or $2,990/year, available directly at [newscience.ac/pricing](https://newscience.ac/pricing) or on [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)) covers up to 10 people of one organization, including use in internal research and quantitative models. This is not investment or medical advice.

- **Zenodo Open Dataset (CC BY 4.0, 1,458 FDA Approvals + 6 Modalities):** https://zenodo.org/record/25724750 (`10.5281/zenodo.25724750`)

## JPM Healthcare Conference 2027 Peer Comparison & Trial Completion Shifts

Compare 3 to 15 competing biotech companies, stock tickers, or AI-designed clinical drugs side by side on live ClinicalTrials.gov primary completion date shifts, sponsor historical on-time rates, upcoming 2027 FDA PDUFA dates, and JPM 2027 presentation slots:

- **Interactive peer builder (Excel, CSV, PDF & live catalyst alerts):** [https://newscience.ac/diligence-brief](https://newscience.ac/diligence-brief)
- **12 curated JPM 2027 sector peer slates (Big Pharma, FDA Catalysts, AI Drug Discovery, Obesity/GLP-1, Gene Editing, Oncology/ADCs, Immunology, Rare Disease, Neurology/CNS, Radiopharma, Mid-Cap Biotech, RNA/siRNA):** [GitHub Releases](https://github.com/founden-bot/jpm-healthcare-conference-2027/releases)
- **Citable open dataset (CC BY 4.0, 358 NCT shifts & 82 biotech funds):** [Zenodo DOI 10.5281/zenodo.25732663](https://doi.org/10.5281/zenodo.25732663)
- **Institutional Biotech Event Data Feed & AWS Marketplace:** [https://newscience.ac/biotech-event-data](https://newscience.ac/biotech-event-data) | [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
