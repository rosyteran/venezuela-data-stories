# Gold leaving the vault: sources and checks

Story: [gold-vault/gold-vault.py](../../gold-vault/gold-vault.py), started 30 November 2026.

## How the research was done

- **Data, downloaded and converted by script** (`gold-vault/public/`):
  - IMF International Liquidity data for Venezuela, from the IMF data API.
  - The central bank's reserve files `2_4_13a.xlsx` and `2_1_1.xlsx`, from bcv.org.ve.
  - UN Comtrade importer records for gold (HS 7108) from Venezuela.
- **Events:** a research agent fetched the court judgments, Treasury releases, press reports and the UN mission's paper. Before anything went into the story, I re-read these key quotes myself:
  - UK Supreme Court [2021] UKSC 57, paragraph 2
  - Treasury release sm631 (Minerven)
  - the UN paper A/HRC/51/CRP.2, paragraphs 24, 141, 142 and 154, in English and Spanish
  - Transparencia Venezuela's 2025 report: the 70% estimate, the 111,843 km² area, and its note that the central bank "has not reported on the amount of gold that entered its accounts"

## Findings

| Figure | Value | Source | Confidence |
|---|---|---|---|
| Gold in the central bank's reserves | 367.6 t (end 2013) to 161.2 t (June 2018) | IMF IL, `GOLD35P_REVS` (gold at 35 SDRs per ounce, divided by 35, 32,150.7 oz per tonne) | high |
| Last month reported | June 2018 | The IMF series ends there; the central bank's file by instrument ends with 2018 | high |
| Gold transactions out of the reserves | $6.9 billion, 2014-2016 ($271m, $3,452m, $3,144m) | Central bank file 2_4_13a, "Transacciones" line under "Oro Monetario" | high. The line nets sales, swaps and purchases |
| Gold share of reserves | 22% (2008), 64% (2018) | Central bank file 2_4_13a | high. Gold is at market value |
| Total reserves, latest | $12.5 billion (26 Nov 2026) | Central bank daily file 2_1_1 | high. There is no gold breakdown |
| Gold imports from Venezuela | UAE 25.3 t (2017), 44.7 t (2018), 3.0 t (2019); Turkey 23.6 t (2018) | UN Comtrade, importer-reported | high. These are the importers' figures |
| Arco Minero | Decree 2,248, 24 Feb 2016; 111,843 km², about 12% of the territory | Transparencia Venezuela (2025); UN CRP.2 paragraph 43 | high |
| Gold smuggled until end 2019 | about 70% | Transparencia Venezuela | NGO estimate |
| Violent deaths in the mining region | 832 possible, 237 alleged arbitrary deprivations of life by state agents, "from 2014 to the present" | UN A/HRC/51/CRP.2, paragraph 24 (dated 20 Sep 2022) | high |
| Gold at the Bank of England | about $1.95 billion | UK Supreme Court [2021] UKSC 57, paragraph 2 | high |

## Corrected before publishing

- **"Mid-2022":** the earlier research note gave the UN figure as "2014 to mid-2022". The paper says "from 2014 to the present" and is dated 20 September 2022, so the story says 2014 to 2022.
- **Court rulings:** a draft said every ruling went against the Maduro board. That was wrong: the Court of Appeal ruled the other way in 2020. The story now gives the sequence.
- **Chart 1 title:** a draft said the gold was lost "in five years"; it was four and a half. The title now gives the years.
- **Three sentences removed:** each went further than its source.
  - "It could not" buy the gold back, about the swaps.
  - "The US closed the route", about the sanctions.
  - "The central bank was meant to buy the gold", about the mining zone.

## Left out (not verified well enough)

- **31 tonnes at the Bank of England:** reported by City AM, Euronews, Venezuelanalysis and Latin Times. The judgments give only dollar values ($1 billion in 2020, $1.95 billion in 2021).
- **73 tonnes sold in 2018:** an opposition legislator's figure, given with no evidence. The importers' own records (68.3 t) are used instead.
- **Size of the Deutsche Bank and Citibank swaps:** sources conflict ($750m, $1bn, $1.7bn).
- **Other stories:** the Russian plane in January 2019 (denied, unconfirmed); the Uganda refinery probe of March 2019 (outcome unknown); Noor Capital's 3 tonnes on 21 January 2019 (Noor's own statement via Reuters).
- **Production:** official gold production and central bank purchases (none published), and Transparencia's 2023 and 2024 production estimates.
- **2026 London gold plan:** described only by Venezuelanalysis and Euronews. The story cites it as a proposal and says no release was found.

## Open items

- Whether the central bank still holds gold outside London, and how much. No source has been published since June 2018.
- Comtrade records for 2020-2022 and 2024-2025 show nothing over one tonne from the UAE or Turkey. Other destinations were not checked: Switzerland returned no rows, and India, Uganda and Russia were not queried.

## Fact check, 30 November 2026

After the story was merged, each claim in the README's key findings was checked again. Every source was downloaded fresh that day and searched for the figure or the passage. This checks that each source says what the story says. It does not prove the source right.

**Result:** 13 claims. 10 matched their source exactly. 3 matched with different wording and were corrected. None was missing from its source.

| Claim | Source checked | Result |
|---|---|---|
| 367.6 t (end 2013) and 161.2 t (June 2018, the last month reported); a 56% loss | IMF IL, `GOLD35P_REVS` | exact |
| $6.9 billion of gold transactions out, 2014-2016 | Central bank file 2_4_13a | exact (−271, −3,452, −3,144) |
| Gold 64% of reserves in 2018 ($5.7bn of $8.8bn), 22% in 2008 | Central bank file 2_4_13a | exact (64.2%, 21.8%) |
| UAE and Turkey: 68.3 t, about $2.7 billion, in 2018 | UN Comtrade | exact (44.66 t + 23.63 t; $2.70bn) |
| Records "fall to almost nothing" after the sanctions | UN Comtrade, 2019-2024 | exact (UAE 2.98 t in 2019, then 0.0 or no rows; Turkey 0.01 t or no rows) |
| Sanctions on the gold sector, Minerven and the central bank | E.O. 13850; Treasury sm631 and sm661 | exact |
| 832 possible violent deaths, 237 by state agents | UN A/HRC/51/CRP.2, paragraph 24 | **corrected.** It said "the mining region, 2014 to 2022". The paper says "From 2014 to the present", is dated September 2022, and covers the Arco Minero and other areas of Bolívar state. It now says "the mining areas of Bolívar state, 2014 to September 2022". |
| Child labour in the mines | UN paper, paragraph 142 | exact |
| Malaria | UN paper, paragraph 154 | **corrected.** It said "a malaria epidemic in the mines". The paper says malaria reached "epidemic levels" in the Arco Minero region. It now says "in the region". |
| About $1.95 billion at the Bank of England | UK Supreme Court [2021] UKSC 57, paragraph 2 | exact |
| The gold is "still frozen" | Latin Times, 28 November 2026 | **corrected.** "Frozen" is not in any source checked. The article quotes the Foreign Office: the government is "not a party in the legal case to determine who should have control of Venezuelan gold held in the Bank of England". The story now says the gold has not been released and that the case was still open in November 2026. It cites that quote, added to `events.csv`. |

**Still open:** the only source for the 2026 status is the press (Latin Times, Venezuelanalysis); no court listing was found. The Latin Times headline values the gold at "$4 billion", presumably at 2026 gold prices. The story keeps the court's 2021 figure.
