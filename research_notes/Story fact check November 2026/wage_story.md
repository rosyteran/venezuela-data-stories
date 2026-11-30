# Verification Report: A month of work, nine minutes of food

**Story**: `wage-vs-basket/wage-vs-basket.py` and its two data tables, `wage-vs-basket/public/minimum_wage.csv` and `wage-vs-basket/public/food_basket_cendas.csv`
**Run date / fetch date**: 2026-11-29
**Method**: blog-factcheck (claim table, source tiers T1-T5, scores), applied to the story text and to every row of both tables. Fetched pages were treated as untrusted data. "Search only" means a web-search summary, not a fetched page, so it is never scored.

## Summary

- **Story text:** 15 claims checked (see Part 1). All fixes below 0.7 were applied to the notebook on 2026-11-29.
- **Minimum wage table:** 154 facts checked across the rows (base wage, effective date, food bonus, public-sector bonus, decree). Statuses: VERIFIED 78, PARAPHRASE 51, UNVERIFIED 17, WEAK 7, NOT FOUND 1.
- **Food basket table:** 138 facts checked across the rows (month, bolívar and dollar values, stated wage counts, CAF vs other baskets). Statuses: VERIFIED 113, PARAPHRASE 15, WEAK 5, UNVERIFIED 3, REJECTED SOURCE 1, OK 1.
- Per-fact evidence (quote, URL, score) is in [wage_story_evidence/](wage_story_evidence/). Each table row now has a `fact_check` column with its result.
- The headline numbers did not change after the corrections: 2.2 minimum wages (Dec 2012) to 5,040 (Oct 2026), 9 minutes of food, 9 of 14 raises halved in a median 66 days, pay plus bonuses at 32% of the basket.

## Corrections applied

**Story text**
- Dropped "pensions": no fetched source says bonuses are excluded from pensions. Severance and holiday pay now cite La Patilla and Bloomberg Línea instead of the paywalled Bloomberg Law article.
- The war bonus also reaches retirees and pensioners (smaller amounts). The private-sector sentence now rests on the 2023 decree (Gaceta Oficial 6.746), which sets the food bonus for public and private workers.
- Bonus steps are described as the package of food bonus plus war bonus; the US$240 step is "announced on 30 April 2026".
- "No CENDAS reports May-December 2025" became "no report found" (absence of evidence).
- The fixed-official-rate claim is now shown from the FRED series itself (4.29, 6.28, about 10 Bs/US$ before February 2018).
- The October 2020 raise is described as retroactive to October; some reports date it 1 November.

**Minimum wage table**
- Removed the food bonus amounts before November 2015 (990, 1,177, 1,397, 2,475, 2,095.50) and the three rows that only carried them: no fetched source states them, and Acceso a la Justicia's 30-day rule undermines the 22-day derivation. "Wage plus bonuses" now starts in November 2015.
- 2016-01-01 food bonus set to 6,750; new row 2016-02-11 at 7,965 (InfoMazars 06-2016).
- 2018-01-01 wage 248,510.41 (decree text), not .42.
- 2026-03 step dated 2026-03-13 (first payment), not a placeholder.
- Decree numbers: 2023 resolved (Decreto 4.805, Gaceta Ext 6.746); unconfirmed numbers removed or flagged (2018-09, 2020-05, 2022-03).
- Better sources for 2021-03, 2021-05 (CNN Chile) and 2024-05 (El Diario, 13 May 2024).

**Food basket table**
- 2018-02 replaced: the old figure came from CENDA, a different organisation. CENDAS-FVM: Bs 37,517,912.13 (La Patilla, 21 March 2018).
- 2014-09 dropped: no source labels it as the food basket (CAF).
- 2024-12: US$498.47, not 498.57. 2024-01: dead link replaced.
- CAF-labelled sources for 2015-11 and 2015-12; NTN24 for 2019-12 (107.1 wages).
- Filled values stated in sources: 2020-03 (Bs 30,222,392.45), 2020-09 (285.07 wages) and 2022-2024 bolívar values and wage counts.
- 2025-01 wage count removed (not stated by the source).

## Still open

- Exact dates of the January 2014 and May 2014 raises; the March 2018 raise date (1 March vs 15 February).
- Decree numbers for 2020-05 and 2022-03 (amounts and dates verified).
- Whether the May 2026 and September 2026 basket values exclude the drinking-water add-on (month-on-month changes suggest they do).
- Bonus effective dates for May 2024 and 30 April 2026 are announcement dates.
- December 2014 and June 2015 basket values are the food part of the wider basket, matched to the CAF through later CENDAS figures.
- The CENDAS website (cendas.org.ve) could not be opened, so every basket value rests on press reports of CENDAS releases.

## Part 1: claims in the story text

**File**: /Users/christinestraub/Workstation/rosy-workspace/data-stories/wage-vs-basket/wage-vs-basket.py
**Fetch date**: 2026-11-29. Scope: prose claims only (computed values skipped).
**Claims found**: 15
**Verified**: 4 | **Paraphrase**: 4 | **Weak**: 3 | **Not Found**: 0 | **Unverified**: 4 (1 contradicted in part, see #2)

Tiers: Bloomberg Law T3 (paywalled), El Diario / La Patilla / Bancaynegocios / Bloomberg Linea / Acceso a la Justicia T3 (press; Acceso is an NGO that cites decrees), FRED T1 (Fed H.10). No T4/T5 used. Echo note: the "bonuses do not touch prestaciones" statement appears in El Diario, La Patilla and Bloomberg Linea, which all report the same 30 April 2026 announcement. Count them as one cluster.

| # | Claim | Source URL | Score | Status | Notes |
|---|-------|-----------|-------|--------|-------|
| 1a | Bonuses do not count toward severance or holiday pay (Bloomberg Law link, cell 3 and accordion) | https://news.bloomberglaw.com/payroll/venezuela-raises-minimum-wage-to-240-amid-rising-social-unrest | N/A | UNVERIFIED (could not fetch: paywalled; excerpt cut off after "Rodriguez faces mounting discontent") | Excerpt confirms only: dated 30 Apr 2026, wage to $240, pensions +40% to $70. Nothing on severance, holiday pay or pensions. Corroboration (T3, one echo cluster): La Patilla 2026-05-01 "no tiene incidencia en prestaciones sociales, vacaciones y otros beneficios laborales"; Bloomberg Linea says prestaciones, vacations are computed on the base wage, "no se calculan con base en el 'ingreso mínimo integral'". |
| 1b | ...nor toward pensions (cell 3, accordion, Conclusions "leave pensions ... tied to Bs 130") | same + El Diario 2026-05-01, Bloomberg Linea, La Patilla | 0.3 | WEAK | Four fetched pages: none says bonuses are excluded from pension calculation. El Diario: "doesn't say whether bonuses count toward pensions". Bloomberg Linea: "does not explicitly say pensions are excluded". Acceso a la Justicia (2023) only says retirees get the bono on top of a 130-bolivar pension. Unsupported as stated. |
| 2 | Largest bonus, "economic war" bonus, "goes to public-sector workers" (cell 3; Sources) | https://eldiario.com/2026/05/01/aumento-ingreso-minimo-integral-claves/ | 0.5 | WEAK (partly contradicted) | Fetched 2026-11-29. El Diario: bono goes to public employees AND retirees/pensioners (Patria, IVSS, Amor Mayor), smaller amounts. Bloomberg Linea Feb 2024: bono "para trabajadores del sector público". Story's "public-sector only" omits pensioners. |
| 3 | "A private-sector worker on the minimum gets the base wage and the food bonus" | https://eldiario.com/2026/05/01/aumento-ingreso-minimo-integral-claves/ | 0.4 | WEAK | El Diario: those outside public employees/pensioners "solo perciben el monto equivalente al salario mínimo legal" (does not mention the food bonus). Bloomberg Linea: does not describe private sector. Search snippets (not fetched, so not scored): a labor minister said private sector is not obliged to pay the bono de guerra but must pay the $40 cestaticket (alnavio.es returned HTTP 403); Apr 2026 reports say private firms "must apply" $240 where lower, with legal uncertainty (no Gaceta norm). Legal status of the private sector is contested. |
| 4 | CENDAS-FVM is the teachers' federation's research centre | https://eldiario.com/2026/09/21/cendas-fvm-canasta-alimentaria-familiar-agosto/ | 1.0 | VERIFIED (T3) | "Centro de Documentación y Análisis Social de la Federación Venezolana de Maestros". CENDAS own site not fetched. |
| 5 | Basket: family of five, about 60 products | same | 1.0 | VERIFIED (T3) | "60 productos básicos", "de cinco personas" (Aug 2026 report). |
| 6 | 57 products in 2013 | https://lapatilla.com/2013/07/16/salario-minimo-solo-cubre-39-de-la-cesta-alimentaria/ | 1.0 | VERIFIED | "el 17,5% de los 57 productos que contiene la canasta". Page gives no family size. |
| 7 | 58 products in 2016 | https://www.bancaynegocios.com/canasta-alimentaria-familiar-cerro-2016-en-544-990-bolivares/ | 1.0 | VERIFIED | "los 58 productos que contiene la canasta", "una familia de cinco miembros". |
| 8 | Base wage Bs 130 since 15 March 2022 | https://lapatilla.com/2026/05/01/salarios-congelados-y-bonos-devaluados-trabajadores-seguiran-calentando-las-calles/ | 0.8 | PARAPHRASE | "congelado en 130 bolívares desde marzo de 2022". Day (15th) not on the page; needs decree/Gaceta. |
| 9a | Bonus step $100 from Feb 2024 | https://www.bloomberglinea.com/latinoamerica/venezuela/aumento-de-cesta-ticket-2024-asi-quedo-con-nuevo-incremento-para-febrero/ | 0.9 | PARAPHRASE | Ingreso minimo integral US$100 = cestaticket $40 + bono de guerra $60 (public sector); "llegará a los US$40 a partir de febrero". |
| 9b | Step $70 from May 2023 | https://accesoalajusticia.org/destruccion-salario-bajo-disfraz-unos-aumentos/ | 0.6 | WEAK | Announced 1-2 May 2023: cestaticket plus bono (bono revised to $30); Bloomberg Linea Feb 2024 page does not mention the $70. Sum of 40+30 inferred, not stated. |
| 9c | Steps $130 (May 2024), $160 (May 2025), $190 (Mar 2026), $240 (from May 2026) | none fetched in full | N/A | UNVERIFIED | Only search snippets: bono $90 in May 2024 (+$40 = $130), bono ~$120 in May 2025 (+$40 = $160), El Diario 2026-05-01: $190 was the combined total before the 30 Apr 2026 announcement; $240 announced 30 Apr 2026, retroactive to that date (Bloomberg Law excerpt dated 30 Apr). Mar 2026 date for $190 is not supported (story admits this). Also: the steps are the total "ingreso minimo integral" (bono + $40 food bonus), not "the bonuses" alone, and the $240 was announced 30 April, not "from May". |
| 10 | CENDAS published no basket reports May-Dec 2025 (resumed 2026) | https://www.bancaynegocios.com/tag/cendas-fvm | 0.6 | WEAK | Tag page lists CAF reports Jan-Apr 2025, then Jan 2026 onward; nothing May-Dec 2025 (June 2025 item is cumulative inflation, not a CAF). Partial listing of one outlet. El Diario 2026-03-23 does not mention a gap. Absence claim; can only be stated as "we found none". |
| 11 | Official rate (FRED DEXVZUS) a fixed government price until Feb 2018 | https://fred.stlouisfed.org/series/DEXVZUS | N/A | UNVERIFIED (not on FRED page) | FRED notes describe only currency changes. Search snippets (KPMG Feb 2018 bulletin, PwC alert, not fetched; PwC returned 403; tresor.economie.gouv.fr returned 500): DIPRO eliminated, single DICOM rate from late Feb 2018. Cite KPMG/PwC/BCV (aviso280218.pdf) after fetching. |
| 12 | 5 zeros cut in August 2018 | https://fred.stlouisfed.org/series/DEXVZUS | 0.9 | PARAPHRASE (T1) | FRED: "from August 20, 2018 ... bolivar soberano rate multiplied by 100,000" (= five zeros). BCV Res. 18-07-02 snippet: adjust from 20 Aug 2018 (not fetched). |
| 13 | Oct 2020 raise to Bs 1,200,000 paid without a published decree | https://eldiario.com/2020/11/12/aumento-salario-minimo-venezuela/ | 0.7 | PARAPHRASE | "sin anuncio oficial o publicación en Gaceta Oficial"; "ningún documento que respalde su implementación". But El Diario says it applied from **1 November** 2020 and covers public administration; story says "October 2020" and "paid ... as the press reported". Date mismatch. |
| 14 | Conclusions: "a little over two months' pay" in 2013 | https://lapatilla.com/2013/02/20/inflacion-escasez-y-devaluacion-lapidan-ingresos-de-las-familias/ | 0.9 | PARAPHRASE | CSV (CENDAS-stated) gives 2.3 minimum wages for Jan 2013. Source page not fetched here (CSV rows checked by others); 2.3 = "a little over two". |
| 15 | Conclusions: "about a third" with every bonus | computed | 0.8 | PARAPHRASE | Local check only: 2026-10 basket $744.55 (CSV); $240 / 744.55 = 32%. Holds if $240 total and a public-sector worker; add "in October 2026" and note it depends on the rate. |

## Recommended actions

1. **#1a/1b (Bloomberg Law, below 0.7).** Link is paywalled; do not cite it for pensions. Replace with: "They do not count when severance (prestaciones sociales) or holiday pay is calculated ([La Patilla](https://lapatilla.com/2026/05/01/salarios-congelados-y-bonos-devaluados-trabajadores-seguiran-calentando-las-calles/), [Bloomberg Linea](https://www.bloomberglinea.com/latinoamerica/venezuela/como-se-pagara-el-salario-minimo-2026-en-venezuela-aumento-funcionara-con-bonos/))." Drop "pensions" in cell 3, the accordion ("Bonuses and pensions" bullet) and Conclusions ("leave pensions and severance pay tied to Bs 130" -> "leave severance and holiday pay tied to Bs 130"). If pensions stay, find a source that says it (e.g. IVSS pension rules); none found. Keep Bloomberg Law only as "(paywalled; excerpt confirms the $240 announcement)" if at all.
2. **#2.** Reword: "the largest one, the 'economic war' bonus, goes to public-sector workers and, in smaller amounts, to retirees and pensioners."
3. **#3.** Reword: "Reports say a private-sector worker on the minimum is owed the base wage and the $40 food bonus; whether private employers must pay the war bonus or the full $240 is disputed, because no norm has been published." Fetch a primary source before restoring the flat claim: the labor minister's statement (alnavio.es 403, find the original in El Pitazo, Efecto Cocuyo or Finanzas Digital), or the Gaceta text.
4. **#9b-9c.** Say "the monthly package (bonus plus $40 food bonus) rose in steps" and add per-step sources: $70 (Acceso a la Justicia 2023), $130/$160 (Finanzas Digital or Bloomberg Linea May 2024 / May 2025 articles; fetch them), $190 (El Diario 2026-05-01 says it was the pre-announcement total; get the date), $240 "announced 30 April 2026, paid from mid-May" (El Diario 2026-05-14). Keep the "date of the $190 step not confirmed" caveat.
5. **#10.** Reword the accordion and the indicator bullet to "I found no CENDAS monthly report for May-December 2025 (reports resume in January 2026 data)". Confirm on CENDAS's own channels before stating as fact.
6. **#11.** Add a source for the fixed-rate claim: KPMG Boletin Juridico Feb 2018 (https://assets.kpmg.com/content/dam/kpmg/ve/pdf/2018/BoletinJuridicoFebrero2018.pdf) or BCV https://www.bcv.org.ve/system/files/documentos_juridicos/aviso280218.pdf; fetch and quote. FRED does not document the regime.
7. **#13.** Fix date: El Diario reports 1 November 2020, not October. Reword: "In October 2020 CENDAS kept the old Bs 400,000 wage because the raise to Bs 1,200,000, reported from 1 November 2020, was paid without a published decree." Check the notebook's "counts the raise from October 2020" against the CSV effective_date.
8. **#8.** Add a decree source for "15 March 2022" (Gaceta Oficial / Decreto of the 15 Mar 2022 raise) or write "since March 2022".
9. **#15.** Make the sentence date-specific: "in October 2026 ... about a third".
10. Housekeeping: the accordion's last bullet says the tables are "Not yet fact-checked"; update after fixes. Several search-snippet leads (Sept/Nov/Dec 2025 CAF values quoted by one search summary) conflict with #10; they appear to be 2024 reports (El Diario 2024-10-21 is Sept 2024 at $531.57), so re-check any 2025 CSV rows.

Untrusted-content note: no fetched page contained instructions.

