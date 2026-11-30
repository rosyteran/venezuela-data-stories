# The customer that came back: sources and checks

Story: [oil-customer/oil-customer.py](../../oil-customer/oil-customer.py), started 30 November 2026.

## How the research was done

- **Data:** I downloaded the EIA's import tables directly: MCRIMUSVE1 (monthly) and MCRIMUSVE2 (yearly) for Venezuela, and MCRIMUS1 and MCRIMUS2 for all countries. A script turned them into `oil-customer/public/us_crude_imports_*.csv`. It checks that the 2017 monthly figures add up to the EIA's yearly figure (618 thousand barrels a day).
- **Timeline:** a research agent fetched the executive orders, licences and press reports. Before anything went into `events.csv` or the text, I re-read three key sources myself:
  - the EIA's Today in Energy note of 6 November 2026
  - PBS NewsHour's report of 3 January 2026
  - the Treasury release of 28 January 2019

## Findings

| Figure | Value | Source | Confidence |
|---|---|---|---|
| Peak US imports from Venezuela | 1,394 thousand b/d (1997) | EIA MCRIMUSVE2 | high |
| US share of Venezuela's output above 40% | 1993-2008 | EIA imports ÷ EIA output (venezuela-in-data) | high (two EIA tables) |
| Imports in January 2019 | 561 thousand b/d | EIA MCRIMUSVE1 | high |
| No imports recorded | June 2019 to December 2022 (43 months) | The EIA tables have no figure for these months; the story counts them as zero | high that there is no figure. The zero is our reading |
| Trough after Chevron's wind-down | 7 thousand b/d, July 2025 | EIA MCRIMUSVE1 | high |
| Highest month in 2026 | 701 thousand b/d, July, "the most since May 2017" | EIA MCRIMUSVE1. EIA Today in Energy, 6 Nov 2026, quote re-read | high |
| September 2026 | 683 thousand b/d | EIA table downloaded 30 Nov 2026. The EIA's 6 Nov note stops at August | high. It may be revised |
| No crude to China in 2026 | "In 2026, Venezuela has exported no crude oil to China, and the United States has instead been the largest single destination by volume" | EIA, 6 Nov 2026, re-read | high (EIA, citing Vortexa) |
| China's share of exports, 2023 | 69% | EIA country analysis (8 Feb 2024) | high |
| Maduro captured | 3 January 2026 | PBS NewsHour, dated 3 Jan 2026. The EIA note mentions "the capture of Venezuelan President Nicolas Maduro in January 2026" | high |

Every executive order and licence in `events.csv` has its URL and a quoted passage, from the Treasury (OFAC) or the Federal Register.

## Corrected before publishing

- **Treasury release:** a sentence said US payments for PDVSA oil had to go into blocked accounts. The 28 January 2019 Treasury release does not say that, so the sentence was removed. The story now quotes the release's full sentence instead: "... and preserve these assets for the people of Venezuela."
- **Chart title:** the first draft of chart 2 said "At the peak, the US took 44% of Venezuela's oil". The data peaks at 51% in 2003, the year of the PDVSA strike, when Venezuela's output fell. The title is now computed from the data: the longest run of years above 40%.
- **Monthly data:** the research agent's copy of the EIA page ended in August 2026. The EIA spreadsheet downloaded the same day includes September.

## Left out (not verified well enough)

- The 2025 Chevron licence. It is known only from AP's report; no Treasury document for it was found. It is in the timeline as a press report and is not marked on the chart.
- Whether the 25% tariff allowed by Executive Order 14245 (24 March 2025) was ever imposed on anyone.
- The Rodríguez delisting (April 2026) and the Cartel de los Soles terrorist designation (November 2025). Only search snippets were found.
- Venezuela's export totals for October 2026 and China's share by year, 2020-2022 and 2025. These were secondary sites only.
- Whether PDVSA is still on the SDN list.

## Open items

- How much of the money in the Treasury accounts set up by Executive Order 14373 is paid out to Venezuela, and for what. No source found.
- EIA revisions to the 2026 monthly figures.

## Fact check, 30 November 2026

The published story was checked claim by claim with the `blog-factcheck` skill. Every cited source was downloaded again on 30 November 2026 and searched for the claimed figure or passage. PDFs were read in full. 39 claims: 31 matched their source exactly, 1 with different wording, 3 were weak, 1 was not in its cited source, and 3 had no source. The fixes below are in both the English and the Spanish story.

| # | Claim as published | Finding | Fix |
|---|---|---|---|
| 1 | "For half a century the United States was the biggest buyer of Venezuela's oil" | The data shows the US share of Venezuela's output (above 40% from 1993 to 2008), not a ranking of buyers | Now "the main customer", as in the section heading and summary. Same change in the README and its table row |
| 2 | "Sanctions cut that trade to zero in 2019" | The EIA has no figures for June 2019 to December 2022; it does not report zeros. The chart note already said so | Now "Sanctions on PDVSA stopped that trade in 2019". Same change in the README and both home pages |
| 3 | "more Venezuelan crude than they had before the sanctions began" | True only against late 2018 or January 2019. The story's own timeline starts the sanctions in 2015, and 2014 averaged 733 thousand barrels a day, above July 2026 (701) | Now "In July 2026 ... more than in any month since May 2017", with both months computed from the data |
| 4 | "the Treasury does not publish such licences" | Not in the cited AP report (via WLRN). The timeline row's "unnamed sources" label was not supported either | Sentence and label removed. The row is now labelled "press" |
| 5 | "More licences followed in February, March, June and September" | No source given. OFAC's Venezuela page lists only the current version of each 2026 licence (GL 46E to 59), so the four months could not be confirmed | Replaced with General License 46E, dated 28 September 2026, the fifth reissue of GL 46. It still sends payments to blocked persons into the Treasury accounts: "is made into the Foreign Government Deposit Funds, as specified in Executive Order 14373 of January 9, 2026". New row in `events.csv` |
| 6 | Timeline: "General License 8 lets US oil-service firms keep operating, but not export Venezuelan oil" | The cited Treasury release (sm594) mentions general licences only in general terms: "issuing general licenses that authorize certain transactions and activities related to PdVSA" | Row now says the Treasury "issues general licences for certain transactions with it" |

Not changed:

- "For Venezuela the US was close by and paid in dollars" has no source. It is low-risk background.
- "No source used for this story reports how much of that money reaches Venezuela's budget" is a claim that something is missing, so no single source can confirm it.
- The other 31 claims matched their sources: the EIA import series, the EIA notes of 6 November 2026 and 8 February 2024, executive orders 13692, 13808, 13827, 13835, 13850, 13884, 14245 and 14373, General Licenses 41, 44 and 46, the OFAC notice on GL 44A, the Federal Register notice on GL 41A and 41B, the Treasury releases sm594 and jy1127, PBS NewsHour, and AP via WLRN.

Also fixed: in the Spanish story, the sanctions chart cell used `num` without declaring it as an input.
