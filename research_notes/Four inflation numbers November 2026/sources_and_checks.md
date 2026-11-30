# Four inflation numbers for 2018: sources and checks

Research for the story [Four inflation numbers for one year](../../four-inflation-numbers/four-inflation-numbers.py), 30 November 2026.

## How the research was done

1. A multi-source web search from five angles (BCV data and method, IMF WEO figures, Hanke's method, the National Assembly's index, critiques comparing them). It read 9 news sources and extracted 41 claims. Three independent reviewers checked each of 24 claims; a claim was dropped when two of them refuted it.
2. Follow-up checks by hand: the IMF DataMapper API, the vzdata series, and searches for the two figures the first pass could not place (929,790% and 80,000%).

Every source read was secondary (news reports, Wikipedia). No primary BCV release, IMF WEO table or National Assembly report was opened.

## Findings, by figure

| Figure | Producer | What it measures | Confidence | Evidence |
|---|---|---|---|---|
| 130,060.2% | BCV | December to December (inferred) | High for the figure, inferred for the basis | Published 28-29 May 2019 with 274.4% (2016) and 862.6% (2017): [Central Banking](https://www.centralbanking.com/node/4230871), [Eco Sapo](https://eco.sapo.pt/2019/05/29/130-0602-esta-foi-a-taxa-de-inflacao-na-venezuela-em-2018/), [El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/), [ORF](https://orf.at/stories/3124955/). Voted 3-0. No source names the basis. The IMF's end-of-period series (PCPIEPCH), read from `https://www.imf.org/external/datamapper/api/v1/PCPIEPCH/VEN` on 30 Nov 2026, gives 274.4, 862.6 and 130,060.2 for 2016-2018: the BCV's figures to the decimal. |
| 65,374.1% | IMF | Annual average (PCPIPCH) | High | vzdata `inflation_annual_imf.csv` and the DataMapper API agree. Computing the annual average from the BCV's monthly rates in vzdata gives 49.4% (2024) and 252.1% (2025); the IMF gives 49.4% and 252.0%. So the IMF's current averages are built on BCV prices. |
| 929,790% | IMF | Not found | Low | Not in any source from the first pass. [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela): "The IMF reported that the inflation rate for 2018 reached 929,790%", citing The Wall Street Journal (Ryan Dube, 28 May 2019). CNN reported 929,797% (seen in a reviewer's search). Probably the April 2019 WEO; the IMF database download returned HTTP 403, so the edition and series are unconfirmed. |
| 833,997% | National Assembly | 12 months to October 2018 | High | Reuters via [NBC News](https://www.nbcnews.com/news/world/venezuela-s-consumer-prices-rose-833-997-percent-past-12-n933836), [Euronews](https://www.euronews.com/2018/11/08/venezuela-s-consumer-prices-rose-833-997-percent-past-12-n933836), [Investing.com](https://investing.com/news/economic-indicators/venezuelas-annual-inflation-hit-833997-percent-in-october-congress-1678355); AFP via [Revista E&N](https://www.revistaeyn.com/centroamericaymundo/venezuela-segun-la-asamblea-la-inflacion-anualizada-alcanza-el-833997-LBEN1231820). Voted 3-0. The claim that it was an annualized August index was refuted 0-3. |
| 1,698,844.2% | National Assembly | Calendar year 2018 | Medium | [El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/), one source. Some outlets print 1,698,488.2%. |
| 80,000% | Steve Hanke | Annual rate on 31 Dec 2018, from black-market exchange rates (PPP) | Low | Search results only: [Cato Institute](https://www.cato.org/commentary/venezuelas-hyperinflation-hits-80000-year-2018), 1 January 2019. Cato, Forbes and clips.cato.org all refused automated reads (empty page, HTTP 403, TLS hostname mismatch). |
| 13,000% | IMF | Forecast, January 2018 | Low | [Bloomberg headline](https://www.bloomberg.com/news/articles/2018-01-25/imf-sees-venezuela-inflation-soaring-to-13-000-percent-in-2018); page not opened. |
| 1,000,000% | IMF | Forecast, July 2018 | High | [The Irish Times](https://www.irishtimes.com/business/economy/venezuela-s-inflation-skyrockets-to-1-million-per-cent-1.3574871), Alejandro Werner. Voted 3-0. |
| 1,370,000% | IMF | Forecast, October 2018 WEO | Medium | [Bloomberg headline](https://www.bloomberg.com/news/articles/2018-10-09/venezuela-s-2018-inflation-to-hit-1-37-million-percent-imf-says), AFP. |

## Claims refuted, do not repeat

- "The BCV stopped publishing in February 2016" and "the first data since 2015": refuted (0-3, 1-2). Use "about three years before May 2019".
- "The Assembly was the only source of indicators": refuted 1-2.
- "833,997% is an annualized August figure": refuted 0-3.
- "As of November 2018 the IMF expected about 1 million percent for 2018": refuted 0-3.

## Not used, not verified

- Assembly 12-month rates for August (200,005%) and September (488,865%) 2018: reviewer side notes only.
- Bloomberg Café con Leche index: about 60,000% over 12 months and almost 300,000% annualized over 3 months (The Irish Times, July 2018); 144,637% for 2018 (side note).
- Ecoanalítica (525%) and Torino Capital (453%) disputing the BCV's 274.4% for 2016: side notes.

## Data limits

- vzdata's BCV-vs-OVF monthly file starts in January 2023, so 2018 cannot be rebuilt from monthly data. The story shows the average versus December-to-December effect with 2024-2025 instead.
- The OVF series in vzdata ends in May 2025.
