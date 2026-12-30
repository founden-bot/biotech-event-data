# Biotech event data by stock ticker

FDA decisions, clinical trial results, stopped trials, takeovers, licensing deals and cash runway of 655 US-listed companies in one table: one row per event, keyed by ticker and SEC number (CIK), with a link to the source of each row.

**613 past FDA dates and trial results also hold what the company's share did**: the closing price before the news and after it, and what biotech shares as a whole did in the same days. Companies that were bought or went bankrupt since are in it.

Free here: every row of 12 companies (AXSM, BEAM, BIIB, FDMT, GILD, INSM, KYMR, RARE, REGN, RXRX, SRPT, VRTX). All companies: [newscience.ac/biotech-event-data](https://newscience.ac/biotech-event-data).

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

| Ticker | Drug | What happened | Days compared | Share | All biotech |
|---|---|---|---|---|---|
| AXSM | Auvelity (dextromethorphan and bupropion) | Approved on August 18, 2022, 361 days late | Aug 17, 2022 to Aug 22, 2022 | +49.5% | -4.1% |
| BIIB | Aduhelm (aducanumab) | Approved on June 7, 2021, on the day | Jun 3, 2021 to Jun 9, 2021 | +49.3% | +5.3% |
| SAGE | Zurzuvae (zuranolone) | Approved on August 4, 2023, 1 day early | Aug 1, 2023 to Aug 8, 2023 | -47.4% | -4.8% |
| RARE | apazunersen (GTX-102) | Main goal missed. Phase 3 Aspire, apazunersen (GTX-102) | Aug 27, 2026 to Sep 10, 2026 | -45.2% | -6.9% |
| SRPT | Elevidys (delandistrogene moxeparvovec) | Approved on June 20, 2024, 1 day early | Jun 14, 2024 to Jun 21, 2024 | +30.8% | +0.7% |
| RXRX | REC-994 | Trial update. SYCAMORE (Phase 2): development stopped | May 2, 2025 to May 6, 2025 | -27% | -7.6% |
| RARE | Fayuvi (rebisufligene etisparvovec) | Refused on July 7, 2025, 42 days early | Jul 3, 2025 to Jul 11, 2025 | -26.1% | +2.1% |
| AXSM | AXS-07 | Refused on April 30, 2022, on the day | Apr 29, 2022 to May 4, 2022 | +21.3% | 0% |

The middle case per outcome, by [`examples/share_moves.py`](examples/share_moves.py) on the free sample. These are mostly large companies, whose shares move little on one drug:

```text
event            outcome                  rows   share  less biotech
fda_due_date     approved                   34   +1.1%         +0.4%
fda_due_date     refused                     8   -1.4%         -0.6%
trial_result     Early data                  5   -6.0%         -5.2%
fda_due_date     no answer by that day       2  +23.9%        +23.6%
trial_result     Trial update                2  -16.5%        -13.0%
trial_result     Main goal missed            2  -23.3%        -20.7%
trial_result     Later follow-up             1   -0.8%         +2.9%
```

For smaller companies, decision by decision since 2019: [what an FDA decision does to the share price](https://newscience.ac/fda-decision-stock-price).

## What the columns mean

- `known_on`: the day the source made it public. Filter on it to see only what was known on a past day. Empty where the source gives no such day, as for FDA refusal letters.
- `outcome`: what that row's own day settled. What came later stands in `detail`.
- `share_*`: always what came after the news. Test with it, never select on it.
- All 32 columns are explained on [the data page](https://newscience.ac/biotech-event-data#columns).

The collection began on December 25, 2026. Older rows were read back from their sources. New drug approvals go back to 1985, FDA refusal letters to 2009, the days the FDA was due to decide to 2019, most other events to 2026. Share prices come from the SEC's public files of undelivered shares, which miss some days: a row without a price there is left empty.

## Files

- [`data/biotech-event-data-sample.csv`](data/biotech-event-data-sample.csv): the free sample, 219 rows on Dec 30, 2026
- [`data/coverage.json`](data/coverage.json): the 655 listed companies with their number of events, 2,830 in all and 1,013 still to come
- [`examples/fetch_upcoming_catalysts.py`](examples/fetch_upcoming_catalysts.py): what is coming, for one ticker or all
- [`examples/share_moves.py`](examples/share_moves.py): what the share did, per outcome

## In the J.P. Morgan week (January 11 to 14, 2027)

- [The schedule](https://github.com/founden-bot/jpm-healthcare-conference-2027): who speaks when, with what each company has coming
- [What biotech shares did in each of these weeks since 2007](https://newscience.ac/biotech-stocks-jpm-week)

## Open copies to cite (CC BY 4.0)

- FDA decisions since 2019 and the share price: [doi.org/10.5281/zenodo.25776803](https://doi.org/10.5281/zenodo.25776803)
- FDA approvals of new drugs since 1985: [doi.org/10.5281/zenodo.25724750](https://doi.org/10.5281/zenodo.25724750)

## All companies, and use in your firm

- One person: [Researcher Pro](https://newscience.ac/pricing), free for 21 days without a card, then $49 a month
- Up to 10 people of one organization, use in your own models included: $299 a month or $2,990 a year, [by card or invoice](https://newscience.ac/pricing) or [on your AWS bill](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
- [What a compliance team asks](https://newscience.ac/biotech-event-data/due-diligence): sources, inside information, licence

The sample and the list of companies are free to use and test. This is not investment or medical advice. A mistake? Open an issue with the row's `id`, and we correct it the same day.
