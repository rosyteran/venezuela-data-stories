# Fact check: "5. The world" through "Sources and caveats" (bolivar-14-zeros.ipynb)

Notebook cells 21-27 read with python/json, not run. Verdict key: Correct / Minor issue / Wrong / Unverifiable.

## Zeros removed per country (bar chart, cell 22)

### Takeaway
Seven of nine bars match Wikipedia's "Redenomination" ratios (Zimbabwe 25, Venezuela 14, Germany 12, Argentina 11, Peru 9, Turkey 6, Ghana 4; Hungary 29.6 is log10 of 4e29). One year label looks wrong (Bolivia is 1987, not 1985), and the chart omits large cutters (Brazil, Yugoslavia), so Venezuela is not "third".

### Cited Findings
Source for ratios: [Wikipedia, Redenomination](https://en.wikipedia.org/wiki/Redenomination) (secondary).

| Claim | Verdict | Evidence |
|---|---|---|
| Hungary 1946, 29.6 zeros, "1 cut, theoretical ratio" | Correct (Minor on wording) | Wikipedia: "Hungarian forint 1:4×10^29 Hungarian pengő, 1946". log10(4e29)=29.6. Note: the forint was introduced Aug 1946 after an interim adópengő (1:200,000,000 = 8 zeros). "1 cut" is a simplification, and 4e29 is the product of the pengő's stepwise redefinitions. |
| Zimbabwe 25 zeros, 3 cuts, 2006-09 | Correct | Wikipedia: 2006 1:1,000 (3), Aug 2008 1:10,000,000,000 (10), Feb 2009 1:1×10^12 (12) = 25. |
| Venezuela 14 zeros, 3 cuts, 2008-21 | Correct | 2008 1:1,000 (3), 2018 1:100,000 (5), 2021 1:1,000,000 (6) = 14. Same page. |
| Germany 1923, 12 zeros, 1 cut | Correct | Wikipedia: "Rentenmark 1:1×10^12 Papiermark, 1923". |
| Argentina 1983-92, 11 zeros, 3 cuts | Correct (Minor) | 1983 1:10,000 (4), 1985 1:1,000 (3), 1992 1:10,000 (4) = 11. Excludes the 1970 peso ley cut (2 zeros), so "since 1970" would be 13. Label is fine because it says 1983-92. |
| Peru 1985-91, 9 zeros, 2 cuts | Correct | Inti 1985 1:1,000 (3), nuevo sol 1991 1:1,000,000 (6) = 9. |
| Turkey 2005, 6 zeros | Correct | Wikipedia: "Turkish new lira 1:1,000,000 Turkish lira, 2005". |
| Bolivia (1985), 6 zeros | Minor issue (year) | Zeros correct (1:1,000,000). But the boliviano replaced the peso boliviano on 1 Jan 1987 (Law 901 of 28 Nov 1986). Search summary: "The peso boliviano was the currency of Bolivia from January 1, 1963, until December 31, 1986 ... boliviano replaced it at 1,000,000 pesos to 1 boliviano." The Wikipedia Redenomination page, as returned by my fetch, listed 1985, so the notebook copied a Wikipedia date that conflicts with the Bolivian law. Sources: [Bolivian boliviano, Wikipedia](https://en.wikipedia.org/wiki/Bolivian_boliviano), [Bolivia Law 901](https://www.bcb.gob.bo/webdocs/normativa/leyes/1986/LEY901.pdf). The hyperinflation peak was Feb 1985, which is probably the source of the mix-up. |
| Ghana 2007, 4 zeros | Correct | Wikipedia: "New Ghanaian cedi 1:10,000 Cedi, 2007". |
| "Venezuela removed more zeros than Germany in 1923" | Correct | 14 > 12. |
| Chart ranks Venezuela 3rd among "the world's currency cuts" | Minor issue (omissions) | Brazil removed 3+3+3+3.4 = about 12.4 zeros in 1986-94 (cruzado 1:1,000 1986; cruzado novo 1:1,000 1989; cruzeiro real 1:1,000 1993; real 1:2,750 1994) per [BCB](https://bcb.gov.br/ingles/museu-espacos/refmone-i.asp?frame=1); since 1942 about 21 zeros (a BCRA presentation cites 2.75e21). Yugoslavia (1990s) and others are also missing. Hungary and Zimbabwe are fine as the top two, but the title should say "selected". Unverified: I did not fetch Yugoslavia totals. |
| "Hungary ... about 4 x 10^29 old pengő per forint" | Correct | Same Wikipedia entry. |

### Inferences
- Rerun Wikipedia's Bolivia row: the page may itself say 1987 elsewhere (the Bolivian boliviano article does).
- Notebook caveat "Germany's total counts the single 1923 cut" is correct and honest.

### Gaps
- Did not independently check Yugoslavia, Nicaragua, Zaire totals.

## Hanke-Krus table rows (cell 23)

### Takeaway
Every row matches the published table. Only a rounding difference (Yugoslavia 1.41 days shown as 1.4, Zimbabwe "Mid-Nov. 2008" shown as "Nov 2008").

### Cited Findings
Source: the PDF the notebook cites ([bcci.bg copy of the Hanke-Krus table](https://www.bcci.bg/resources/files/hanke-krus-hyperinflation-table.pdf)), text extracted with pdftotext. Footer: "Steve H. Hanke and Nicholas Krus (2012) 'World Hyperinflations', Cato Working Paper no. 8, August 15."

| Row | Notebook | Table | Verdict |
|---|---|---|---|
| Hungary | Jul 1946, 4.19e16 %, 15 hours | Jul. 1946, 4.19 x 10^16 %, 15.0 hours | Correct |
| Zimbabwe | Nov 2008, 7.96e10 %, 24.7 h | Mid-Nov. 2008, 7.96 x 10^10 %, 24.7 hours | Correct |
| Yugoslavia | Jan 1994, 313,000,000 %, 1.4 days | Jan. 1994, 313,000,000%, 1.41 days | Correct (rounding) |
| Germany | Oct 1923, 29,500 %, 3.7 days | Oct. 1923, 29,500%, 3.70 days | Correct |
| Peru | Aug 1990, 397 %, 13.1 days | Aug. 1990, 397%, 13.1 days | Correct (the table has a second Peru episode, Sep 1988, 114%; the notebook uses the worse one) |
| Argentina | Jul 1989, 197 %, 19.4 days | Jul. 1989, 197%, 19.4 days | Correct |
| Bolivia | Feb 1985, 183 %, 20.3 days | Feb. 1985, 183%, 20.3 days | Correct |
| "2012 edition" label | | Cato Working Paper dated 15 Aug 2012 | Correct. Venezuela is not in this version, as the notebook says. |
| Venezuela doubling about 17 days at 233% | | 30*ln2/ln(3.33) = 17.3 days | Correct (arithmetic). Note the table's own convention gives the same method (30-day month). |

### Gaps
- Table lists 57 or so rows incl. partial duplicates; the "58 episodes" count is Hanke's own, not checked against row count.

## Venezuela peak and Hanke ranking (cell 23)

### Takeaway
233% in Sep 2018 is correct for the National Assembly index. "23rd of 58" is correct as Hanke wrote it, but it was based on a July 2018 reading, and "more than three years" is the notebook's own inference, not Hanke's wording (he said 27 or 29 months in 2019).

### Cited Findings
- National Assembly peak monthly 233% in Sep 2018 — [Wikipedia, Hyperinflation in Venezuela](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela) ("233% in September 2018, the highest monthly figure in the Assembly's series"). Verdict: Correct (secondary source only; I did not reach the Assembly's own series).
- Hanke: "Venezuela is now experiencing the 23rd most severe episode of hyperinflation in history", measured at 33,151% annual on 31 Jul 2018 — same Wikipedia page. Cato 2019 piece: "Of the world's 58 episodes of hyperinflation that Nick Krus and I documented in the Routledge Handbook of Major Events in Economic History (2013), Venezuela ranks as the 23rd most severe" — via search summary of [Cato](https://www.cato.org/articles/venezuelas-hyperinflation-29-months-counting) and [Conversable Economist](https://conversableeconomist.com/2019/02/02/58-episodes-of-hyperinflation-venezuela-is-23/) (Cato page returned 403 to my fetch).
- Duration: Hanke's Feb 2019 post: 27 months and "only four episodes ... more long-lived"; Cato title says "29 months and counting", start Nov 2016. So "among the longest" is Correct; "more than three years" is Minor issue: 29 months is 2.4 years in Hanke's own text. Wikipedia dates the episode Nov 2016 to early 2022, which would make it over five years, but that is a different source and dating.
- Notebook admits "snippet only, page not fetched" for the Cato claim. Verdict: rank Correct, "over three years" Minor issue (attributed to Hanke but not his wording).

### Gaps
- Could not open the Cato article (403); quotes come from search summaries.

## Annual inflation figures (caveats, cell 27, and data)

### Takeaway
All three quoted figures are correct as quoted. Note the IMF figure depends on the WEO vintage.

### Cited Findings
- IMF WEO 2018 = 65,374% — Correct: the project's own `data/raw/imf_PCPIPCH_VEN.json` has `"2018": 65374.1`. Independent: Wikipedia's table lists 65,370% and also quotes the IMF at 929,790% (an older estimate), so IMF vintages differ widely (Oct 2018 WEO projected 1.37 million %, [Bloomberg](https://www.bloomberg.com/news/articles/2018-10-09/venezuela-s-2018-inflation-to-hit-1-37-million-percent-imf-says)). Verdict: Correct, but name the WEO release (retrieved 2026-11-28) because the number changed from 1,370,000 to 65,374 over time.
- BCV 130,060% — Correct: [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela) "130,060%, released in May 2019"; JETRO table cited in search: 130,060.2%; [Inquirer/AFP](https://newsinfo.inquirer.net/1124723/venezuela-claims-130000-inflation-below-international-estimates).
- National Assembly about 1.7 million % — Correct: Wikipedia "1,698,488%, the December 2018 yearly figure".
- "Differ by more than an order of magnitude" — Correct (65,374 vs 130,060 vs 1,698,488 is a factor of 26).
- IMF projects about 470% for 2026 — Correct: local data `2026: 467.9`.
- Different measures: IMF 65,374 is likely annual average; BCV and NA figures are December-over-December. Inference only; I did not find the IMF definition page, so the notebook should say "average" vs "end-period".

### Gaps
- Did not retrieve IMF WEO database directly.

## Turkey 2005 and Brazil 1994 as successes

### Takeaway
Both are correctly described in substance. Details of the NPR quote could not be fetched, and "above 100% in the 1990s" is loose.

### Cited Findings
- Turkey: six zeros removed 1 Jan 2005, ratio 1:1,000,000 — Correct ([Wikipedia](https://en.wikipedia.org/wiki/Redenomination)). IMF-backed program signed 2002, inflation about 9% by end 2004 — NPR fetch timed out twice; Unverifiable here from the cited page. From general knowledge (not fetched): Turkish CPI peaked about 106% in 1994 and hovered 60-90% most of the 1990s, so "above 100%" holds for only one year. Verdict: Minor issue / Unverifiable. "The new lira kept its value for years" is a judgment, not checked.
- Brazil: URV Mar-Jun 1994, real launched 1 Jul 1994 at 1 real = 1 URV = 2,750 cruzeiros reais — Correct ([Wikipedia, Plano Real](https://en.wikipedia.org/wiki/Plano_Real), via search). Monthly IPCA 47.43% in June 1994, 6.84% in July, 1.71% in December 1994 — [Folha PE](https://www.folhape.com.br/economia/plano-real/345762/). Notebook says "47% in June 1994 to under 2% by December" — Correct. Caveat: Brazil's cut was not preceded by a lasting stabilisation; the URV phase was the stabilisation. Also see omission in the zeros chart above. "Fiscal clean-up" refers to the Plano de Ação Imediata/FSE, not independently checked.

### Gaps
- NPR page not retrievable; FGV IBRE page not opened.

## Neighbours: migration, border, default (cell 25)

### Takeaway
World Bank, S&P and IMF date items check out. UNHCR totals, the Colombia numbers and the gasoline numbers could not be confirmed from the cited pages. The Al Jazeera quote is misattributed to its source.

### Cited Findings
- World Bank US$1.6 billion to Colombia — Correct: "The World Bank has allocated US$1.6 billion to support Colombia's response to the Venezuelan migration crisis." [World Bank](https://www.worldbank.org/en/results/2021/10/31/supporting-colombian-host-communities-and-venezuelan-migrants-during-the-covid-19-pandemic). Minor: "put into" vs "allocated".
- About 7.9 million abroad, over 6.9 million in 17 countries (UNHCR Global Appeal 2026) — Unverifiable: PDF returned 403. The project's own `displaced_abroad_unhcr.csv` last row (2026) sums to 7,726,768, so 7.9 million is not what the project data shows. Search results gave only "more than seven million" ([UNHCR/R4V context](https://www.unhcr.org/news/unhcr-and-iom-welcome-colombias-decision-regularize-venezuelan-refugees-and-migrants)). Verdict: Unverifiable; check the 7.9 vs 7.73 million difference.
- Colombia hosted about 2.9 million in 2023, 1.9 million with ten-year protection (Temporary Protection Statute) — Unverifiable: UNHCR GR2024 PDF not fetched. Other numbers seen: IRC Oct 2023 says 2.5 million hosted; UNHCR March 2023 says 2,037,418 biometric registrations and 1,611,317 permits delivered by late 2022, statute covers "over 2.3 million" ([IRC](https://rescue.org/sites/default/files/2023-10/A%20Step%20Forward%20Report%20IRC%20October%202023_0.pdf), [UNHCR](https://data.unhcr.org/en/documents/download/90084)). Local data shows 1,175,503 (probably refugees and asylum seekers, column unclear). Verdict: Unverifiable; plausible.
- "Largest displacement crisis in the Americas" — Unverifiable by direct source here; widely stated by UNHCR ("one of the largest displacement crises in the world"), the "in the Americas" part is plausible.
- Cúcuta notes as craft material, 800-1,000 notes — Correct: [Inquirer/AP](https://newsinfo.inquirer.net/971338/venezuelans-recycle-worthless-bolivar-bills-into-crafts) (purse of 800 bills); CSM/Al Jazeera say about 1,000 bills for a purse; items sold on Cúcuta sidewalks. Note the notebook's "800-1,000 bolívar notes" means the number of notes in one item, not the denomination; a reader may take it as denomination. Minor issue (ambiguous wording). "Most people cross the border" in Cúcuta: Unverifiable (plausible; Cúcuta is the main crossing).
- Smuggling: gasoline 5 US cents a gallon in Venezuela vs $4.36 in Colombia in 2014 — Unverifiable: CSM page returned 403/redirect, no text read. Check the numbers (the "5 cents" figure is commonly quoted as a few cents per gallon at official rates).
- S&P default Nov 2017 — Correct: S&P cut Venezuela's 2025 and 2026 bonds to "D" from "CC" after missed interest payments on 21 Nov 2017 ([Fortune/Reuters](https://fortune.com/2017/11/21/venezuela-debt-restructure-maduro-default/)). Minor issue: S&P rated it a "selective default" on those bonds; the announcement of the restructuring was by Maduro on 2 Nov 2017, the missed payments came afterwards. The notebook's order is acceptable.
- IMF froze relations 2019, restored April 2026 — Correct: IMF page dated 21 Apr 2026 says "The IMF announces resumption of dealings with Venezuela after the resolution of country-recognition issues"; press-release link dated 16 Apr 2026 ([IMF FAQ](https://www.imf.org/en/countries/ven/faq-imf-reengagement-with-venezuela)). The 2019 freeze headline (Bloomberg, Apr 2019) was not re-fetched.
- Quote "zeros being removed today will soon return" attributed to Al Jazeera, Oct 2021 — Minor issue (misattributed): Al Jazeera article does not contain it. It is Reuters: economist Jose Manuel Puente said "The economic imbalances in the country are very acute and the zeros that are being removed today will soon return" ([Reuters via Yahoo](https://www.yahoo.com/news/venezuela-subtract-six-zeros-currency-110646118.html)). The notebook also says "Commentators said", which is fine. Fix the link.

### Gaps
- UNHCR PDFs (403), CSM article (403), NPR (timeout) were not read.

## "What the 14 zeros teach" and derived claims (cell 26)

### Takeaway
One derived claim is wrong: the 2018 zeros did not all come back within two years. The 2021 claim is correct.

### Cited Findings
- "Within two years of the 2018 cut, all five zeros were back" — Wrong. Project data (`data/processed/bolivar_per_dollar_daily.csv`, FRED DEXVZUS/official rate): 21 Aug 2018 = 59.85; 21 Aug 2020 = 302,779 (x5,059, about 3.7 zeros); 26 Feb 2021 = 1,866,683 (4.5 zeros); 30 Sep 2021 = 4,171,327 (x69,700, 4.84 zeros). Five zeros (x100,000 = about 6.0 million) were never fully reached before the Oct 2021 cut; about 3.1 years to reach about 4.8. Correct wording: "Within three years, almost all five zeros were back" or "about 4.8 of five". Source for the cut: ratio 1:100,000 per [Wikipedia](https://en.wikipedia.org/wiki/Redenomination). The rate uses the official rate (notebook caveat), so a parallel-rate comparison would be faster, not slower.
- "The 2021 bolívar has lost a bit more than two of its six zeros" — Correct: 4.1713 (4 Oct 2021) to 916.47 (20 Nov 2026) = x219.7 = 2.34 zeros.
- "Where things stand (November 2026)" — data latest 2026-11-20, retrieved 2026-11-28. Correct.
- "Venezuela's cuts came with no fiscal reform and no independent central bank" — Unverifiable as a single fact; plausible, no source cited.
- "Turkey and Brazil show that a new currency holds its value only when it follows a real stabilisation" — opinion; consistent with the cited events. Counter-example worth noting: Zimbabwe, Germany 1923 (Rentenmark) also paired a cut with a stabilisation, so the point is well supported.
- "Fourth cut is a question of when, not if" — opinion.

### Gaps
- No source for "no independent central bank" claim.

## Summary of fixes for the writer
1. Wrong: "all five zeros were back within two years" -> about 4.8 of 5 in about 3.1 years.
2. Minor: Bolivia redenomination year 1987, not 1985.
3. Minor: Al Jazeera quote is from Reuters (Puente); change link.
4. Minor: "more than three years" is not Hanke's wording (27 or 29 months in 2019).
5. Minor: chart omits Brazil (about 12.4 zeros 1986-94) and Yugoslavia; label as "selected".
6. Minor: clarify the 800-1,000 notes (count, not denomination).
7. Unverifiable (blocked pages): UNHCR 7.9 million and Colombia 2.9/1.9 million, CSM gasoline prices, NPR Turkey figures. Project data shows 7.73 million for 2026.
