# Verification Report: The most oil on Earth, and almost none of it pumped

**File**: /Users/christinestraub/Workstation/rosy-workspace/data-stories/oil-collapse/oil-collapse.py
**Run date / fetch date**: 2026-11-29
**Claims found**: 31
**Verified**: 15 | **Paraphrase**: 5 | **Weak**: 4 | **Not Found**: 2 | **Unverified**: 5

Method: blog-factcheck (claim table, tiers T1-T5, scores). Fetched pages treated as untrusted data. Quotes are under 25 words. "Search only" means a web-search summary, not a fetched page, so it is never scored.

Fetch limits this run: statista.com, publications.iadb.org (page and PDF) and unhcr.org returned HTTP 403. The Federal Register redirected to an unblock page. The IMF and ECLAC PDFs came back as unreadable binary. EIA's data tables are not fetchable (the country page is prose only), so the EIA output series could not be checked against the primary dataset.

## Claims table

| # | Claim | Source URL | Score | Status | Evidence (fetched 2026-11-29) |
|---|-------|-----------|-------|--------|-------------------------------|
| 1 | 303 billion barrels of proven reserves, largest in the world | https://www.eia.gov/international/analysis/country/VEN (T1) | 1.0 | VERIFIED | "world's largest proven crude oil reserves in 2023 with approximately 303 billion barrels." The year is 2023. The story gives no date. |
| 2 | "roughly 17% of the global total" | same | 1.0 | VERIFIED | "accounting for approximately 17% of global reserves" (2023). |
| 3 | "about 96-98% of its exports in 2013" | https://www.statista.com/statistics/1241042/venezuela-petroleum-industry-share-exports/ (T3, OEC data) | N/A | UNVERIFIED (could not fetch: HTTP 403) | Search only: Statista's page says "nearly 96 percent" in 2013. Nothing seen supports 98%. World Bank WITS shows crude at about 85% of 2013 exports (search only). Suggest the primary source: OPEC Annual Statistical Bulletin, or UN Comtrade / BCV trade data. |
| 4 | "Oil paid for almost everything the country bought abroad" | none | N/A | UNVERIFIED | This is a claim about imports. The cited Statista figure is about exports. Georgetown (T3) says PDVSA "accounts for almost 95 percent of Venezuela's foreign exchange earnings." That is support for FX earnings, not for what was bought. Suggest a source on the oil share of FX earnings (OPEC ASB or BCV balance of payments). |
| 5 | EIA 2018: low prices and mismanagement among the causes | https://www.eia.gov/todayinenergy/detail.php?id=35312 (T1, dated 13 Mar 2018) | 1.0 | VERIFIED | "A combination of relatively low global crude oil prices and the mismanagement of Venezuela's oil industry." |
| 6 | OPEC monthly data: about 28% drop within 2017 | https://as-coa.org/articles/chart-collapse-venezuelas-oil-production (T3, citing OPEC) | 1.0 | VERIFIED | "from January to December, production fell by 629,000 barrels per day, or 28 percent." |
| 7 | OPEC secondary sources: just over 1 million b/d in June 2026 | https://oilprice.com/Energy/Crude-Oil/Venezuelas-Oil-Production-Grows-at-a-Crucial-Time-Despite-Challenges.html (T3) | 1.0 | VERIFIED | "Venezuela pumped just over one million barrels per day during June 2026." |
| 8 | OPEC secondary sources: about 830,000 b/d in January 2026 | OilPrice link above | 0.0 | NOT FOUND | The OilPrice article gives only "between 900,000 and 1.1 million barrels per day since the start of 2026." That range contradicts 830,000. The BOE Report gives 942,000 for January (a PDVSA/government figure). |
| 9 | "a PDVSA executive claimed 1.2-1.25 million in October" | OilPrice and https://boereport.com/2026/03/25/venezuela-oil-production-has-reached-1-1-mln-bpd-in-march/amp (T3) | 0.0 | NOT FOUND | Neither page has it. The BOE article is dated 25 Mar 2026, so it cannot cover October. It says output "has reached 1.1 mln barrels per day in March", a government presentation citing PDVSA data, and the figure includes condensate and NGLs. EIA's crude series excludes these, so the two are not comparable. |
| 10 | "The BCV has published no national accounts since 2018" | https://publications.iadb.org/en/venezuela-still-upper-middle-income-country-estimating-gni-capita-2015-2021 (T1/T2) | N/A | UNVERIFIED (could not fetch: HTTP 403) | Search only: IDB-DP-976 (Dec 2022) estimates GNI per capita for 2015-2021 because of data gaps. I saw nothing on "no accounts since 2018". Check the PDF by hand. The claim is time-sensitive (it is now Nov 2026), so confirm against current BCV releases. |
| 11 | UNHCR's 2026 appeal cites about 7.9 million (flagged "not verified" in the story) | https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf | N/A | UNVERIFIED (could not fetch: HTTP 403) | Search only: UNHCR's overview lists 7.9M planning figure (395,500 refugees; 1.4M asylum-seekers; 6.1M OIP; 88,300 others). It is a planning figure that includes "others of concern". It differs from the 7.7M population-statistics total used in the story (see #23). The two should not be mixed. |
| 12 | Aug 2017 US financial sanctions (chart says "2017") | none cited; the sources note says the date is unconfirmed | N/A | UNVERIFIED (could not fetch) | The OFAC page fetched (recent-actions/20170825) did not carry the order text. The Federal Register redirected. Suggest Treasury/OFAC page for E.O. 13808 and fix the exact date from it. |
| 13 | Jan 2019: sanctions on PDVSA | https://home.treasury.gov/news/press-releases/sm594 (T1) | 1.0 | VERIFIED | Dated 28 Jan 2019: OFAC "designated Petroleos de Venezuela, S.A. (PdVSA) pursuant to Executive Order (E.O.) 13850." |
| 14 | Nov 2022: Chevron licence | https://home.treasury.gov/news/press-releases/jy1127 (T1) | 1.0 | VERIFIED | Dated 26 Nov 2022: GL 41 "authorizing Chevron Corporation to resume limited natural resource extraction operations in Venezuela." |
| 15 | 2014: oil price crash | FRED DCOILBRENTEU, yearly mean computed from https://fred.stlouisfed.org/graph/fredgraph.csv?id=DCOILBRENTEU (T1) | 0.9 | PARAPHRASE | Yearly mean: 2013 $108.56, 2014 $99.02, 2015 $52.32, 2016 $43.64. The crash began mid-2014, but the annual average falls mainly in 2015. The marker is fine. The data show 2015 as the big drop. |
| 16 | EIA output: 2013 2,500; 2018 1,486; 2019 ~880; 2020 527; 2025 973; 1997 peak 3,182 kbd | EIA International data (T1), via local vzdata CSV | 0.6 | WEAK | The EIA table was not fetchable. The country page (prose) gives 742,000 b/d for 2023 and "a 70% cumulative decline from production levels in 2013." That implies a 2013 level near 2,470, consistent with 2,500. But vzdata has 770.5 kbd for 2023, which is 28 kbd (3.7%) above the EIA page figure. That points to a series revision or a different definition. Re-download and compare. The 2008-2014 round values are flagged in the story. |
| 17 | GDP per person 2013 $4,643 to 2020 $1,256 (-73%) | https://api.worldbank.org/v2/country/VEN/indicator/NY.GDP.PCAP.KD?format=json&per_page=100 (T1) | 1.0 | VERIFIED | API (lastupdated 2026-11-11): 2013 4642.55; 2020 1255.86 (-72.95%). Matches the vzdata CSV. |
| 18 | 2020 is the lowest "in the series, which starts in 1960" | same | 1.0 | VERIFIED | Series starts 1960 (4,060). The minimum of all years is 2020 (1,255.86). The next lowest is 2021 (1,273). |
| 19 | GDP per person 2025 $1,519 | same | 1.0 | VERIFIED | 2025: 1518.85. |
| 20 | Remittances 2025 $4.3bn | https://api.worldbank.org/v2/country/VEN/indicator/BX.TRF.PWKR.CD.DT?format=json&per_page=100 (T1) | 1.0 | VERIFIED | 2025: 4,305,000,000. Recent years may be revised. The WB table stamp is 2026-11-11. |
| 21 | Remittances = 18% of oil value; conclusion says "about a sixth" | computed | 0.8 | PARAPHRASE | 4.305 / 24.5 = 17.5%, which the f-string rounds to 18%. A sixth is 16.7%. The two numbers differ in the same story. The denominator is an upper bound, so the true share is higher. |
| 22 | Brent 2016 to 2018 +63% | FRED DCOILBRENTEU (T1) | 1.0 | VERIFIED | $43.64 to $71.34 = +63.5%. The repo file has 71.33, which rounds the same. Output -34% (2,254 to 1,486) comes from the unfetchable EIA series (see #16). |
| 23 | UNHCR Venezuelans abroad 3.1M (2018) to 7.7M (2026) | https://api.unhcr.org/population/v1/population/ (T1) | 1.0 | VERIFIED | API sums: 2018 = 3,078,217; 2025 = 7,640,872; 2026 = 7,726,768. The 2018 jump is mostly the new "other people in need of international protection" category (2.59M). The story says so in the sources note. The 2026 value is a mid-year or provisional figure. |
| 24 | Oil value $99bn (2013), $8bn (2020), $25bn (2025) | computed: EIA kbd x 1000 x FRED yearly mean x 365 | 0.9 | PARAPHRASE | Recomputed from the local kbd and the FRED means: 99.1, 8.1, 24.5. 24.5 shows as $25bn after rounding. Correct arithmetic, upper-bound method, caveat is in the sources note. Depends on #16. |
| 25 | 51% of the 2013-2020 fall came before 2019; "about half"; chart title "before the sanctions on PDVSA" | computed | 0.8 | PARAPHRASE | (2,500-1,486) / (2,500-527) = 51.4%. The period 2013-2018 includes the Aug 2017 US financial sanctions, which the story itself marks. "Before the PDVSA sanctions" is accurate, but readers may take it as "before any sanctions". Depends on #16. |
| 26 | "the government covered the gap by printing money" | none (uncited). Found: https://gjia.georgetown.edu/2020/02/26/political-economy-of-venezuela-and-pdvsa/ (T3) | 0.7 | PARAPHRASE | "the Banco Central de Venezuela has turned on the printing presses." That is a T3 source, 2020. The ECLAC and IMF PDFs I tried were unreadable. Suggest an IMF or BCV T1 source and cite it. |
| 27 | "the mass departures came from 2017 on" | UNHCR API | 0.5 | WEAK | UNHCR's series has 52,617 (2016), 157,368 (2017), 3.08M (2018). 2017 is the start of the rise, but UNHCR's count cannot show "mass" in 2017. The 2018 jump is partly a definition change. R4V (the interagency platform) has fuller regional counts. |
| 28 | "oil money fell first, from 2014, income followed" | computed from vzdata | 0.5 | WEAK | Oil value: 99.1 (2013), 90.4 (2014), 47.5 (2015). GDP per person: 4,643, 4,413 (-5%), 4,097. Both start falling in 2014, and the big oil fall is in 2015. "Followed" is not supported at the annual level. |
| 29 | Growth 13%/yr since 2020; 2013 level about 2033; 1997 peak about 2035 | computed | 1.0 | VERIFIED | (973/527)^(1/5)-1 = 13.0%. Years: 2032.7 and 2034.7. Arithmetic is correct. It is a projection from a low base, and the story says so. |
| 30 | Conclusion arithmetic: output fell "more than four fifths" 1997 to 2020; oil money "about 92%"; income "about 73%" | computed | 1.0 | VERIFIED | 527/3,182 = 16.6% (-83%); 8.1/99.1 = -92%; -73% (see #17). |
| 31 | "The fall started at home"; "Sanctions deepened a collapse that was already under way"; "Venezuela's problem was never a lack of oil" | EIA 2018 (#5) and the story's own charts | 0.4 | WEAK | EIA supports mismanagement plus low prices as causes. It does not rank causes. The story's 2016-2018 test (price up 63%, output down 34%) overlaps with the Aug 2017 sanctions. The text elsewhere says that effect is "debated". "Never" and "not just the price" go further than the data. |

## Series revisions and checks

- World Bank NY.GDP.PCAP.KD and BX.TRF.PWKR.CD.DT: live API values match the vzdata CSVs for every year checked (2013, 2020, 2025). Table last updated 2026-11-11.
- FRED Brent: yearly means match brent_annual.csv. The only difference is 2018 (71.34 vs 71.33), a rounding difference. 2026 has 228 daily observations as of this run.
- UNHCR API: totals match the vzdata CSV for 2018, 2025 and 2026.
- EIA: not fetchable as a table. Possible 2023 revision (742 vs 770.5 kbd).

## Recommended fixes

1. **Reserves date.**
   - Old: `Venezuela sits on about **303 billion barrels** of proven oil reserves, the largest in the world and roughly 17% of the global total`
   - New: `... of proven oil reserves in 2023, ...`
   - Why: EIA's figure is for 2023. The stat tile also says "largest in the world", so add the year to its label.

2. **Imports vs exports.**
   - Old: `Oil paid for almost everything the country bought abroad: about 96–98% of its exports in 2013 ([Statista](...))`
   - New: `Oil was almost all of what the country sold abroad: about 96% of its exports in 2013 ([Statista](...))`
   - Why: the source is about exports, not imports. 98% is not supported. Statista says "nearly 96 percent". Swap in a primary source (OPEC ASB or UN Comtrade) when it can be fetched.

3. **2026 production figures.** Remove or re-source. The "830,000 in January" and "PDVSA executive claimed 1.2-1.25 million in October" figures are not in the two cited pages.
   - Old: `OPEC's secondary sources showed about 830,000 barrels a day in January and just over 1 million in June, while a PDVSA executive claimed 1.2–1.25 million in October`
   - New: `OPEC's secondary sources put output at about 900,000 to 1.1 million barrels a day through 2026, and just over 1 million in June, while a government presentation citing PDVSA data gave 1.1 million for March (including condensate and gas liquids)`
   - Why: these are the numbers the cited pages show. If Rosy has another source for the October claim, cite that one. Also fix the "What to watch next" bullet to match.

4. **"a sixth".**
   - Old: `Today the money they send home is worth about a sixth of the country's oil.`
   - New: `Today the money they send home is worth about 18% of the value of the country's oil output.`
   - Why: the computed share is 17.5% (shown as 18% earlier). A sixth is 16.7%. Use the same number in both places. Add "or more, since the oil value is an upper bound".

5. **Timing of oil money and income.**
   - Old: `The timing lines up: the oil money fell first, from 2014, income followed, and the mass departures came from 2017 on.`
   - New: `The timing lines up: oil money and income both began to fall in 2014 (the oil money fell furthest in 2015), and the UNHCR count of people abroad began its steep rise in 2017.`
   - Why: the annual data show both falling in 2014, so "followed" is not shown. UNHCR's 2017 count is only 157,000, so "mass departures" is stronger than the series.

6. **Printing money.**
   - Old: `and the government covered the gap by printing money (see the bolívar story, [Fourteen zeros](../bolivar-14-zeros/))`
   - New: add a T1 source, for example an IMF or BCV page on central bank financing of the deficit, next to the link to the bolívar story.
   - Why: uncited. Only a 2020 student journal was found.

7. **"Half" and sanctions.**
   - Old: `2. **Before the sanctions.** Half of the fall came before the January 2019 sanctions on PDVSA, the state oil company.`
   - New: `... Just over half of the fall came before the January 2019 sanctions on PDVSA, the state oil company (the 2017 US financial sanctions fall inside that period).`
   - Why: 51% is "just over half". The period includes the 2017 order, so the text should say so. The same applies to the section 2 heading and the conclusion (item 2 there).

8. **Causal wording in the conclusion.**
   - Old: `**The fall started at home.** Half of the loss came before the sanctions on PDVSA, and output kept falling in 2016–2018 while the oil price rose by about 60%. Sanctions deepened a collapse that was already under way.`
   - New: `**The fall began before the PDVSA sanctions.** Just over half of the loss came before January 2019, and output kept falling in 2016–2018 while the oil price rose by about 60%. The EIA names mismanagement and low prices as causes; how much the 2017 financial sanctions added is debated.`
   - Why: the data show timing, not cause. Also soften `Venezuela's problem was never a lack of oil. It was a state that depended on one company ... and could not keep that company working` to something like `Venezuela's problem was not a lack of oil. It was a state that depended on one company for almost all its dollars, and that company's output fell sharply.` The 2018 EIA article supports the mismanagement part, not "could not keep that company working" as a full explanation.

9. **Income and "lowest".**
   - Old: `the lowest in the World Bank's series, which starts in 1960`
   - Keep as is. It is verified. It is better than "lowest since 1960", which would imply a comparison with 1960.

10. **UNHCR 7.9 million.**
    - Old: `UNHCR's 2026 appeal cites about 7.9 million (not verified).`
    - New: `UNHCR's 2026 appeal uses a planning figure of about 7.9 million, which includes other groups of concern; the 7.7 million in the charts is UNHCR's population-statistics total.`
    - Why: the two numbers are different measures. The search results (not a fetch) support 7.9M, so check the PDF by hand before removing "(not verified)".

11. **Dates in the events note.**
    - Old: `The exact date of the 2017 order was not confirmed there.`
    - New: add `(Executive Order 13808, 24 August 2017)` only after checking it on a Treasury or Federal Register page. I could not fetch one this run, so it stays UNVERIFIED here.
    - The Jan 2019 (28 Jan) and Nov 2022 (26 Nov) dates are now confirmed by Treasury press releases. Replace "come from secondary press" for the Chevron line with the Treasury link, and add the Treasury link for PDVSA.

12. **EIA series check.** Re-download the EIA table and compare 2023 (742 vs 770.5 kbd) and the 2013 level. Add the download date to the sources note. If EIA revised, rerun the story.

13. **IDB/BCV line.** Check the IDB PDF by hand. If it does not say "no national accounts since 2018", reword to what it does say (data gaps led the IDB to estimate GNI per capita for 2015-2021). Also confirm that BCV has not published since.

14. **Bottom of the sources accordion.** The line `Not yet fact-checked` can change once fixes 1-8 are applied and items 3, 10, 11, 12, 13 are resolved.
