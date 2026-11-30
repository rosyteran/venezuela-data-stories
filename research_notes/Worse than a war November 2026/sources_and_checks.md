# Worse than a war: sources and checks

Research for the story [Worse than a war](../../worse-than-war/worse-than-war.py), 30 November 2026.

## How the research was done

1. **Multi-source web search.** It ran from five angles and covered GDP loss estimates, corruption cases and the 2019 blackouts. Three independent reviewers checked each extracted claim. A claim was dropped when two of the three refuted it. Only the GDP and NetBlocks findings came out of this pass with enough support.
2. **Two targeted follow-ups**, aimed at primary sources:
   - Corruption cases: DOJ releases and plea agreements, FinCEN, court reporting, and Transparency International.
   - Electricity and oil: OPEC Monthly Oil Market Reports, the EIA bulk data file, NetBlocks, and the engineers' statements in AFP and EFE reports.
3. **Data pulled directly from APIs** on 30 November 2026:
   - IMF DataMapper (`NGDP_RPCH`)
   - World Bank API (`NY.GDP.MKTP.KD`)
   - FRED (`GDPCA`)
   - EIA bulk file `INTL.zip`, last updated 9 November 2026
   - The two NetBlocks reports, re-read by hand

## Findings, by figure

### GDP

| Figure | Source | Confidence | Evidence |
|---|---|---|---|
| Venezuela real GDP 2020 = 24.9 (2013 = 100), so a fall of about 75% | IMF WEO `NGDP_RPCH`, chained | High | Growth rates 2014-2020: -2.3, -3.9, -17.0, -14.4, -21.4, -29.0, -33.2. The rows are in `real_gdp.csv`. |
| Venezuela 2020 = 25.7, so a fall of about 74% | World Bank `NY.GDP.MKTP.KD` (constant 2015 USD) | High | 138.87bn (2013) and 35.72bn (2020). World Bank last updated 11 Nov 2026. |
| 74% cumulative fall since 2013 | ECLAC | Medium | [CEPAL PO2020](https://repositorio.cepal.org/bitstream/handle/11362/46504/79/PO2020_Venezuela_en.pdf), via the earlier notes. It agrees with both series above. |
| 65% fall since 2013 | IMF projection, July 2019 | Medium | [MercoPress](https://en.mercopress.com/2019/07/31/economic-decline-of-venezuela-since-2013-estimated-at-65-by-the-imf). It ends in 2019, so it is not used. |
| "More than 80%", 2013-2020 | US Congressional Research Service, attributed to the IMF without a dataset | Low | [CRS IF10230](https://www.congress.gov/crs_external_products/IF/PDF/IF10230/IF10230.74.pdf). Not used. |
| US real GDP 1929-1933: -26.3% | BEA via FRED `GDPCA` (chained 2017 dollars) | High | 1,191.1bn (1929) and 877.4bn (1933). |
| Syria deepest point: 44.6 (2010 = 100), in 2017 | World Bank `NY.GDP.MKTP.KD` | Medium | The data comes from a country at war. The series ends in 2022. |
| Libya (2010), Yemen (2014), Ukraine (2021) | IMF WEO `NGDP_RPCH` | Medium | The IMF has no Yemen data before 2015 and no Syria data after 2010. |
| 2026 +5%, 2027 +7% | IMF WEO projections | Medium | Used only for the "back to 2013 around 2041" calculation. |

### Corruption ledger

The figures are in `corruption_ledger.csv`.

| Case | Amount | Status | Confidence | Evidence |
|---|---|---|---|---|
| Odebrecht in Venezuela | $98m in bribes | Company pleaded guilty, Dec 2016 | High | The plea agreement PDF was read (paragraph 68). |
| Alejandro Andrade | over $1bn in bribes | Pleaded guilty, 10 years | High | OCCRP and the Stanford FCPA Clearinghouse were read. The DOJ release was seen only as a search snippet. |
| Alex Saab, CLAP contracts | $195m forfeiture | Pleaded guilty 15 Sep 2026, not sentenced | Medium | The DOJ plea release was read but gives no figure. The $195m comes from OCCRP alone. |
| Operation Money Flight | $1.2bn scheme | Several guilty pleas; Gorrín charged, fugitive | High (amount), low (plea count) | US ICE release, read. |
| Banca Privada d'Andorra | about $2bn | FinCEN finding 2015; 28 charged in Andorra 2018; no verdict found | High (amount), medium (status) | Federal Register text, read. The July 2025 Andorran verdict is a different BPA case and does not involve PDVSA. |
| Rafael Ramírez | $4.85bn | Venezuelan government claim; Italy refused extradition in 2022 | Medium | Venezuelanalysis, read. The outlet is close to the government. |
| PDVSA-Cripto | $21bn alleged damage | Trial since 20 Apr 2026, no verdict | Medium | CriptoNoticias, read. The NGO estimate of $16.96bn comes second-hand from Diario Las Américas. |
| CPI 2025: 10/100, rank 180 of 182 | Transparency International | High | TI country page, read. The 2012-2024 scores come from Our World in Data's copy of TI's data. |

### Electricity, internet and oil

| Figure | Source | Confidence | Evidence |
|---|---|---|---|
| Generation, hydro and installed capacity, 2005-2025 | EIA `INTL.2-12`, `INTL.33-12`, `INTL.2-7` | High | Bulk file. Average GW = billion kWh ÷ hours × 1000. |
| 5,500-6,000 MW generated vs 34,000 installed, March 2019 | Winton Cabas (AVIEM), AFP | High (quote) | [La Patilla](https://lapatilla.com/2019/04/01/apagones-indefinidos-el-desolador-escenario-que-se-vislumbra-para-venezuela/). The same person told EFE the installed figure was 30,000 MW. |
| Thermal plants under 25% of their 10,000+ MW | Guillermo Ovalles, EFE | High (quote) | [eju.tv](https://eju.tv/?p=1317795) |
| Connectivity: 2%, 20%, 12%, 28%, 26%, 40%, 63% (7-12 Mar); 10%, 33%, 15% (29-31 Mar) | NetBlocks | High | Both reports were re-read on 30 Nov 2026. Times marked "approximate" in `connectivity_march_2019.csv` are derived from a day or an hour count. |
| Oil, EIA monthly: 1,271 / 1,141 / 905 (Jan-Mar 2019) | EIA `INTL.57-1-VEN-TBPD.M` | High | Bulk file. EIA's April 2019 Today in Energy said 830 for April, while the bulk file now says 885, so the series has been revised. |
| Oil, OPEC secondary sources: 1,151 / 1,021 / 732 (Jan-Mar) | OPEC MOMR, April 2019, table 5-9 | High | Read from the Internet Archive copy, because opec.org returns 403. March was later revised to 740 and then 745. |
| Below 600,000 b/d during the blackouts, 890,000 for the month | Bloomberg, unnamed sources | Medium | Republished by [MercoPress](https://en.mercopress.com/2019/04/06/blackouts-hit-venezuela-oil-output-and-clog-orinoco-basin-tar-oil-pipelines) and Gulf News. |
| 192,310 power failures, Jan-Nov 2022 | Comité de Afectados por los Apagones | Medium | [El Diario](https://eldiario.com/2022/12/14/casi-200-000-fallas-electricas-se-han-registrado-en-venezuela-durante-el-ano-2022/) |
| 39% of households have daily blackouts | ENCOVI 2025 (UCAB) | Low | A reprint of Infobae (13 May 2026). The UCAB report was not opened. |

## Claims refuted, do not repeat

- **"The IMF says 88%."** It was not traced to any IMF series. One "87%" figure is a fall in nominal dollars, not real GDP.
- **"Libya fell 80% in 2010-2015 and Venezuela ranked third."** Refuted 0-3.
- **"The IMF estimates 2025 growth of 5.3%."** Refuted 0-3. The current WEO gives 9.0%.
- **"World Bank GDP per person fell 73% (2013-2020)."** Refuted 0-3.
- **"Blackouts cut oil output in half in March."** The half applies to the blackout days only. The full-month figure was 890,000 b/d (Bloomberg) and 732,000 (OPEC, first published).
- **"Syria's GDP fell 86%."** This is a nominal-dollar figure. It was refuted 0-3 as a real-GDP comparison.

## Not used, not verified

- CADIVI and currency-control fraud ($15-25bn, Giordani and Betancourt statements): no primary transcript was found.
- Derwick Associates: no amount or legal status was found.
- The DOJ's PDVSA procurement bribery cases (Houston): no total was found.
- The Academia de Ingeniería y Hábitat's "38.2% of capacity working": the source mixes up units and does not make clear who said what.
- Deaths in the March 2019 blackout (21, 26 or 43, depending on the source): left out.

## Open items

Worked on 30 November 2026. DOJ pages were read in full through the Internet Archive (`web.archive.org/web/2026id_/<url>`), because justice.gov blocks automated reads.

- **DOJ releases: closed, confirmed.**
  - [Krull sentencing](https://www.justice.gov/opa/pr/former-swiss-bank-executive-sentenced-prison-role-billion-dollar-international-money), 29 Oct 2018: "By May 2015, the conspiracy had doubled in amount to \$1.2 billion embezzled from PDVSA." Krull got 120 months.
  - [Andrade sentencing](https://www.justice.gov/opa/pr/former-venezuelan-national-treasurer-sentenced-10-years-prison-money-laundering-conspiracy), 27 Nov 2018: "Andrade admitted that he received over \$1 billion in bribes". He was sentenced to 10 years and agreed to a \$1 billion forfeiture money judgment in his plea.
  - [Saab and Pulido, 2019](https://www.justice.gov/usao-sdfl/pr/two-colombian-businessmen-charged-money-laundering-connection-venezuela-bribery-scheme): "seeks forfeiture in excess of \$350 million". The release date was not captured.
- **Money Flight counts: still open, narrowed.** No official total exists.
  - The Miami Herald (12 Jun 2023) wrote: "a dozen foreign and local defendants have been charged ... five have pleaded guilty". An undated Miami New Times snippet says 17 charged and 12 pleaded guilty; the page could not be opened.
  - Confirmed sentences: Matthias Krull 120 months, Gustavo Hernández Frieri 46, Abraham Ortega 28, Carmelo Urdaneta Aqui 52, Álvaro Ledo Nass 36, Luis Fernando Vuteff 30.
  - Marcelo Gutiérrez Acosta y Lara's charges were dismissed in Nov 2023.
  - Francisco Convit Guruceaga, Ralph Steinmann and Raúl Gorrín are fugitives. Gorrín is charged in separate cases (2018 and Oct 2024), not the Aug 2018 indictment.
  - Sources: [Stanford FCPA Clearinghouse](https://fcpa.stanford.edu/enforcement-action.html?id=721), case 18-cr-20685; DOJ and USAO releases. The story's wording ("several defendants pleaded guilty") stands.
  - Docket check, 30 Nov 2026, on CourtListener's RECAP copies of the PACER dockets (S.D. Fla.). It stopped partway, when the site asked for a human check.
    - [Complaint, 1:18-mj-03119](https://www.courtlistener.com/?q=%22Convit+Guruceaga%22&type=r&court=flsd), 23 Jul 2018, names 8 defendants: Convit Guruceaga, Amparan Croquer, Urdaneta Aqui, Ortega, Hernández Frieri, Ramalho Gois, Krull, Gutiérrez Acosta y Lara.
    - [1:18-cr-20685](https://www.courtlistener.com/docket/7704349/parties/united-states-v-guruceaga/), parties pages. Hernández Frieri: 46 months, terminated 4 May 2021. Ortega: 28 months, 17 May 2021. Urdaneta Aqui: 52 months, 21 Jun 2022. Gutiérrez Acosta y Lara: "Dismissed with Prejudice", 16 Nov 2023. Ramalho Gois: open, no disposition. Three more defendant entries are open; their names were not read.
    - Krull, 1:18-cr-20682: terminated 29 Oct 2018, the DOJ sentencing date. His docket's disposition was not read.
    - Ledo Nass, 1:23-cr-20089: 36 months, terminated 14 Jun 2023.
    - Vuteff, 1:22-cr-20306: terminated 17 Dec 2024. The page shows "DISMISSED" for at least one count, but his sentence was not read. The 30 months comes from the USAO release only. One more defendant entry in that case (probably Steinmann) is open.
    - Confirmed from dockets: 4 sentences (46, 28, 52 and 36 months), 1 dismissal and at least 5 open entries. Krull's 120 months and Vuteff's 30 still rest on DOJ releases. The total charged across all Money Flight cases is still unconfirmed: the docket count reached 10 named defendants across three cases, plus Krull.
  - Next step, if needed: Vuteff's judgment and the names on the open 18-cr-20685 entries, read on PACER or with a CourtListener account.
- **Andorra, PDVSA branch: still open.** No trial or verdict was found through November 2026.
  - About 29 people were summoned in Sep 2018 (Diari d'Andorra). Digital Andorra (11 Oct 2026) still describes one of them as "processat" since 2018.
  - The July 2025 BPA verdict concerns a different client.
  - Spain's Audiencia Nacional archived its related "connexió Maracaibo" case in Apr 2026.
- **Transparencia Venezuela report: closed, corrected.**
  - The \$16.96 billion comes from the second edition (["PDVSA-Cripto: un desfalco sin precedentes"](https://transparenciave.org/wp-content/uploads/2023/10/informePDVSCRIPTO_OCT2023.pdf), Oct 2023), written with Ecoanalítica. It is oil revenue the state should have received from 2020 to Q1 2023 but did not: \$30.45 billion expected, \$13.49 billion received.
  - The first edition ([June 2023](https://transparenciave.org/wp-content/uploads/2023/06/informePDVSCRIPTO-final.pdf)) gave \$16.6 billion.
  - The story now describes the figure as unreceived oil revenue and links the report.
- **CPI ranks: closed.** Transparency International's own data files were used: [CPI2024-Results-and-trends.xlsx](https://images.transparencycdn.org/images/CPI2024-Results-and-trends.xlsx) and [CPI2025_Results.zip](https://images.transparencycdn.org/images/CPI2025_Results.zip). The 2012-2024 scores match Our World in Data's copy. Ranks were added to `cpi.csv`: 165th (2012), 160, 161, 158, 166, 169, 168, 173, 176, 177, 177, 177, 178, and 180th of 182 (2025). The story now gives the 2012 and 2025 ranks.
- **ENCOVI 2025: closed.** UCAB's presentation of 7 May 2026 gives "Diariamente varias horas=39%" ([PDF](https://morfema.press/wp-content/uploads/2026/05/ENCOVI-2025_presentacion_UCAB-07-05-2026.pdf)). The story cites it directly.

## Fact check of the published page, 30 November 2026

57 claims on the live page were checked: the numbers against the data files, and the outside facts against their sources, by a reviewer who had not written the story. Results: 48 verified, 6 corrected, 2 unsupported and reworded, 1 unverifiable. The unverifiable one, the 2012-2020 corruption scores, was checked the same day against Transparency International's data file (see Open items), making 49 verified. The page shows the same summary under its title.

Corrected:
- **Guilty pleas.** The text said three cases; the ledger shows four, including Operation Money Flight. One of its defendants, Swiss banker Matthias Krull, was sentenced to 120 months ([DOJ](https://www.justice.gov/opa/pr/former-swiss-bank-executive-sentenced-prison-role-billion-dollar-international-money)).
- **Central bank national accounts.** They did not simply stop in 2018. The May 2019 release was the first since 2015 and ran through Q3 2018. In April 2026 the bank published growth rates only, on a new 2007 base ([Caracas Chronicles](https://www.caracaschronicles.com/2026/04/08/the-hidden-figures-in-venezuelas-latest-gdp-report/)).
- **Blackout reach.** "All 23 states" is now "most of the 23 states". EIA says all 23; Wikipedia and press reports describe partial service in places.
- **NetBlocks timing.** 11 March was the 76th hour, not "the fourth day". The 63% reading came at 19:55 UTC, which is the afternoon in Venezuela.
- **Summary line on guilty pleas.** It now reads "each $1.2 billion or less".

Unsupported, reworded:
- **PDVSA-Cripto damage.** Prosecutors read out $21 billion at the trial's opening, and the Procuraduría then raised it to $23 billion ([CriptoNoticias](https://www.criptonoticias.com/sucesos/caso-pdvsa-cripto-juicio-venezuela/)). Other outlets report lower official figures.
- **PDVSA-Cripto defendants.** The cited page does not name officials of Sunacrip, the crypto regulator, so the text no longer does.

Verified with tighter wording:
- US GDP was back to its 1929 level in 1936, but only 0.3% above it.
- ECLAC's 74% was its 2020 estimate. Its 2021 overview revised the figure to 75%.
- ENCOVI 2025: 39% of households had daily blackouts lasting several hours. This is now cited to the UCAB presentation of 7 May 2026 instead of the Infobae reprint.

Unverifiable:
- Transparency International scores for 2012-2020. They come from Our World in Data's copy and were not checked against TI.
