# Venezuela parallel ("dólar paralelo") rate: downloadable datasets, 2003-2018

Scope: Venezuela only, 2003-2018, bolívares per USD. Research done 2026-11-30. About 20 tool calls. Not done: no CSV or XLS was downloaded or opened. Only pages, a PDF text layer, and API metadata were read.

## Is DolarToday's historical series still downloadable, and from what date?

### Takeaway
No official DolarToday historical download was found. The old S3 JSON endpoint returns 404 today, and the Wayback Machine holds DolarToday front-page snapshots only from 2013-02-15 onward, even though the site launched in May 2010. The best current route to a DolarToday-based daily history is the third-party archive at xjp.cl, which starts in June 2010 and chains several sources.

### Cited Findings
- DolarToday launched 18 May 2010 and is headquartered in Miami — [Wikipedia: DolarToday](https://en.wikipedia.org/wiki/DolarToday)
- Wikipedia says DolarToday computes its rates from fees on trades in Cúcuta, Colombia (cites BBC Mundo). The Wikipedia text does not mention the Colombian peso. I did not open the BBC Mundo article, so the peso detail is unverified — [Wikipedia: DolarToday](https://en.wikipedia.org/wiki/DolarToday)
- A snapshot of dolartoday.com from 14 Feb 2013 shows a calculator labelled "El cambio utilizado por la calculadora corresponde al valor del Dolar paralelo". Its source line reads "Fuente: @DolarToday / Cúcuta / Brent / Reservas". Its code reads `dolartoday.USD.transferencia` and `dolartoday.USD.efectivo`, so the JSON had separate bank-transfer and cash rates — [Wayback 2013-02-15](http://web.archive.org/web/20130215045709/http://dolartoday.com:80/)
- Wayback availability API (queried 2026-11-30) returned the 2013-02-15 snapshot as the closest to 2010-06-01, 2011-12-01 and 2012-06-01. That suggests no earlier front-page snapshots in that index. It returned later snapshots of 2014-01-02, 2016-01-01 and 2018-01-01. I could not run the full CDX listing (it returned an HTML block page) — [availability API](https://archive.org/wayback/available?url=dolartoday.com&timestamp=20110101)
- The S3 endpoint `https://s3.amazonaws.com/dolartoday/data.json` is cited in third-party gists as a JSON source. A direct request on 2026-11-30 returned HTTP 404 (AmazonS3). A gist comment says the bucket no longer exists — [gist](https://gist.github.com/Dalboz/60187bdcde7bf93574613e96a60ad028)
- The Wayback availability API timed out for the S3 data.json URL, so I do not know whether any snapshot of it exists. Those snapshots would hold only point-in-time values, not a history.
- Search found no DolarToday history CSV or JSON on GitHub, Kaggle, Zenodo or Dataverse. The GitHub, Kaggle and Zenodo searches returned only the repos listed below. Dataverse was not searched directly.
- The xjp.cl research archive (CC BY 4.0, attributed to MIGP Capital Corporation, contact research@usdves.com) lists these CSVs: `Parallel_Daily_Full.csv` (daily parallel OHLC "from 2010 onward"), `BCV_float.csv`, `Brecha_Daily.csv`, `Brecha_Metastock.csv`, `brecha30M.csv`, `brecha1H.csv`. It also offers a bundle `VZLAQ-MASTER.rar` (1.4 MB, updated 2026-09-19, SHA-256 shown). Dates are MM/DD/YYYY. Values are in non-redenominated bolívares (divide by 1,000,000 for current bolívares). The parallel source "switches" from DolarToday/EnParaleloVzla to Binance P2P to Yadio — [xjp.cl](https://xjp.cl)
- The Rio Times article on the xjp.cl archive says the parallel series starts June 2010 with 4,088 days and the official BCV series starts May 2019. It says the data are CC BY 4.0. It does not say how the series are spliced. The article states it was produced by the outlet's automated AI newsroom — [Rio Times](https://www.riotimesonline.com/venezuela-parallel-dollar-archive-public-2026/)

### Inferences
- If `Parallel_Daily_Full.csv` is DolarToday-derived for 2010-2018, it is the only single-file daily series reaching back to 2010. Splice dates and data origin must be checked inside the file or by emailing the maintainer.
- Because the series is one person's compilation with an unknown cleaning method, treat it as "DolarToday as republished" and not as DolarToday's own record.
- The 2010-2013 gap in Wayback means DolarToday's own early values can only be rebuilt from press quotes or from third-party archives.

### Gaps
- I did not open `Parallel_Daily_Full.csv`, so I cannot confirm its row count, gaps (weekends, holidays), or 2010-2018 values. The exact direct-download URL is not shown in the page text I got, so it needs a manual look.
- I could not verify whether xjp.cl's pre-2019 rates are DolarToday's own numbers or a re-derivation.
- I could not run the Wayback CDX listing, so I do not know how many DolarToday snapshots exist per year or whether any capture a historical table.
- I could not confirm the Cúcuta methodology from BBC Mundo. I found no DolarToday-published methodology page.
- I could not confirm whether DolarToday's own server still exposes a history API. I did not test its own endpoints, other than the S3 URL above.

## Academic and replication datasets, and other named sources

### Takeaway
No academic replication file with a ready-made 2003-2018 parallel series was found. Several papers use the series, but their data are described as "on request" or point to dead links. Hanke's Troubled Currencies Project publishes charts and inflation estimates built on black-market rates, not a downloadable rate file I could find.

### Cited Findings
- Malone and ter Horst, "The Black Market for Dollars in Venezuela": monthly data from February 2003 to August 2008, using the ask rate at which banks sell dollars on the last day of each month. The authors say daily bid/ask quotes were available online after the 2003 controls. Their data come from `venezuelafx.blogspot.com` (which "begins in January 2005") plus data from economists Gustavo García and José Manuel Puente. They say some results are "available upon request". No data appendix was seen — [SSRN 1318227 PDF](https://www.banrep.gov.co/sites/default/files/eventos/archivos/SSRN-id1318227.pdf)
- Same paper, how the rate was derived in the early years: a broker buys CANTV shares in bolívares in Caracas and sells the CANTV ADR in New York. The implied rate is the bolívar price of a share divided by the dollar price of an ADR. After CANTV was nationalized in January 2007, the market switched to buying local government debt in bolívares and selling Venezuelan debt in dollars abroad — same PDF.
- `venezuelafx.blogspot.com` now redirects to a Blogger login page (fetched 2026-11-30), so the blog is private or removed and should be treated as not downloadable — [blog URL](http://venezuelafx.blogspot.com/)
- Castillo Paredes and Ramoni-Perazzi, "La volatilidad del tipo de cambio paralelo en Venezuela 2005-2015", Revista Apuntes del CENES, 36(63), 2017: 2,869 observations, figures labelled "dólar Cúcuta"; min 2.51, median 7.92, max 920.60 (Bs/USD, pre-2018 redenomination). The text says the data come from "la serie correspondiente al dólar paralelo". No download link or appendix found in the text — [Redalyc PDF](https://www.redalyc.org/pdf/4795/479553173005.pdf)
- Carmen Reinhart's site hosts an Excel file "Exchange_Rates_(Official And Parallel).xls". The page lists no country list, coverage or terms. The link target is "#" (no direct URL), and the page shows "© 2026, Carmen Reinhart. All Rights Reserved." Venezuela's presence is unverified — [carmenreinhart.com](https://carmenreinhart.com/exchange-rates-official-and-parallel/)
- The 2004 Reinhart-Rogoff paper describes monthly parallel rates for 153 countries from 1946 and points to a University of Maryland URL. A search snippet puts their data end at 1998 for the original set, which I did not verify. The 2017 Ilzetzki-Reinhart-Rogoff update covers 194 countries to 2016 — [MPRA 14070](https://mpra.ub.uni-muenchen.de/14070/1/MPRA_paper_14070.pdf), [NBER w23134](https://nber.org/papers/w23134.pdf)
- Hanke / Johns Hopkins-Cato Troubled Currencies Project converts black-market VEF/USD changes into implied inflation using purchasing power parity. Hanke's 2017 piece cites black-market quotes such as 20,192.95 on 9 Aug 2017. The project says it began measuring Venezuela in 2013. I found no file download — [Hanke-Bushnell via search summary](https://sites.krieger.jhu.edu/iae/files/2018/02/Hanke-Bushnell_Venezuela.pdf) (direct fetch returned 403, so content is from search snippets only), [Cato 2016 post](https://www.cato.org/blog/venezuela-simple-arithmetic-inflation.md)
- Bloomberg's Café Con Leche Index (launched 2017) tracks one coffee's price at a bakery in eastern Caracas. It is an inflation indicator in bolívares, not an exchange rate, and Bloomberg's podcast calls it "not exactly scientific" — [Bloomberg 2017-01-13](https://www.bloomberg.com/news/articles/2017-01-13/cafe-con-leche-can-track-hyperinflation-in-venezuela)
- FRED/Penn World Table "Exchange Rate (market+estimated)" (XRNCUSVEA618NRUG) is annual. The label is not defined on the page, and a search snippet says it covers 1950-2019 — [FRED](https://fred.stlouisfed.org/series/XRNCUSVEA618NRUG). Treat it as a blend, not a clean street rate.
- Official-rate comparators (not parallel): Fed G.5 monthly `EXVZUS` (from 1995; the search snippet gives about 1.6 in 2003 and about 4.29 in 2012) — [FRED EXVZUS](https://fred.stlouisfed.org/data/EXVZUS). Kaggle's copy of the Fed series ends 2019-11-01 — [Kaggle](https://www.kaggle.com/datasets/federalreserve/venezuela--u.s.-foreign-exchange-rate)
- GitHub `phenriquez-pepve/fx_rate_tracker` stores `data/fx_parallel_ves_usd_history.csv`, fed from DolarAPI, updated daily at 08:45 UTC. It has no license and no stated start date, and carries values forward when DolarAPI is stale. It is a recent-period tool, not a 2003-2018 source — [GitHub](https://github.com/phenriquez-pepve/fx_rate_tracker)
- `DelvyG/dolarprice` uses Binance P2P for the parallel rate and is not relevant to 2003-2018 — [GitHub](https://github.com/DelvyG/dolarprice)
- AllRates-Today publishes BCV official rates (history from 2016; paid plan for some CSV downloads). Not parallel — [GitHub](https://github.com/AllRates-Today/central-bank-of-venezuela-exchange-rate)

### Inferences
- No Lechuga Verde, Ecoanalítica or Torino Capital downloadable series was found. I could not confirm that any of them offers public data.
- For 2003-2009 the realistic route is the Malone/ter Horst monthly data, reconstructed through the authors or from the venezuelafx blog's archived pages. The blog is now behind a login, so Wayback copies are the only chance.
- Bloomberg's index is a price index and should not be charted against the exchange rate except as a cross-check.

### Gaps
- The Reinhart .xls could not be opened. Whether it includes Venezuela, which years, and the 2003-2018 coverage are all unknown.
- I did not find the Torino Capital, Ecoanalítica or Lechuga Verde series online. I did not search for IMF, BIS or Harvard Dataverse data appendices beyond the searches reported here.
- Zenodo and Harvard Dataverse were covered only by the general web searches above. I did not query their native search.
- The Castillo and Malone papers do not give their series as a download.

## Longest continuous history with the fewest gaps, and pre-2010 plus hyperinflation coverage

### Takeaway
The xjp.cl `Parallel_Daily_Full.csv` is the only single downloadable daily series found that spans 2010 through 2018 and beyond (to the present). No single source found covers both 2003-2009 and 2013-2018. The pre-2010 period requires a separate source such as Malone and ter Horst's monthly series.

### Cited Findings
- xjp.cl: parallel daily OHLC from 2010; official BCV from May 2019 (so 2010-2018 has no official series in this archive, and the official series needs a separate source such as the Fed G.5 on FRED) — [xjp.cl](https://xjp.cl), [Rio Times](https://www.riotimesonline.com/venezuela-parallel-dollar-archive-public-2026/)
- Malone/ter Horst: monthly Feb 2003 to Aug 2008 (end-of-month ask) — [SSRN 1318227](https://www.banrep.gov.co/sites/default/files/eventos/archivos/SSRN-id1318227.pdf)
- Castillo/Ramoni-Perazzi: 2005-2015, 2,869 observations (about 11 years, which implies business-day data) — [Redalyc](https://www.redalyc.org/pdf/4795/479553173005.pdf)

### Inferences
- A workable stitched chart is: Malone/ter Horst monthly for Feb 2003 to mid-2008, then a gap (mid-2008 to May 2010), then xjp.cl daily from May/June 2010. The mid-2008 to mid-2010 stretch has no named source in my findings.
- The 2,869 count is my arithmetic: about 11 years of business days is roughly 2,860, so the series is likely business-day. The paper does not state this.

### Gaps
- No source found covers mid-2008 to May 2010. Reinhart-Rogoff may, but this is unverified.
- Whether the xjp.cl file has gaps in 2013-2018 is unknown because I did not open it.

## Where do series disagree, and by how much? Reliability and manipulation accusations

### Takeaway
Official and street rates differed by orders of magnitude (for example 6.3 official versus 820.59 street in October 2015). Among street sources, DolarToday diverged from bitcoin and other indicators in March 2018. Government accusations and the BCV lawsuit concern manipulation, and a few independent observers also doubted DolarToday in 2016-2018.

### Cited Findings
- Official versus street in Oct 2015: DolarToday reported 820.59 bolívares per dollar against an official 6.3 — [Central Banking, 2015-10-27](https://www.centralbanking.com/central-banking/news/2432065/venezuelan-central-bank-sues-us-data-website)
- March 2018: DolarToday sat near Bs. 200,000/USD while the LocalBitcoins rate passed Bs. 350,000, about 75% higher by the author's calculation. In Jan-Feb 2018 the bitcoin rate averaged about 1% above DolarToday. DolarToday peaked at 266,631 on 26 Jan 2018. AirTM and Asdrúbal Oliveros' mesas de dinero also contradicted DolarToday. The author wrote: "At best, their data is faulty; at worst, they've been bought by market manipulators." This is one analyst's blog opinion, not an audit — [Caracas Chronicles, 2018-04-11](https://www.caracaschronicles.com/2018/04/11/localbitcoins-com-replaces-dolartoday-as-standard-reference/)
- Bloomberg reported in April 2018 that newer trackers showed the bolívar about 30% weaker than the long-standing benchmark (from search snippet; the Bloomberg page returned 403 and I could not read it) — [Bloomberg 2018-04-04](https://www.bloomberg.com/news/articles/2018-04-04/venezuela-s-currency-is-doing-even-worse-than-previously-thought)
- Government accusations: Maduro accused DolarToday of fueling an "economic war" (2013), said in March 2015 he would ask Obama for the owners' capture, and the government vowed legal action on 15 April 2015. DolarToday says censorship began November 2013 and it moved to mirror sites — [Wikipedia: DolarToday](https://en.wikipedia.org/wiki/DolarToday) (secondary; I did not open its cited sources)
- BCV lawsuit: filed 23 Oct 2015 (US federal court in Delaware per search results). A judge dismissed it on 26 Feb 2016 for lack of authority or standing. The BCV filed an amended complaint on 4 Mar 2016 — [Wikipedia: DolarToday](https://en.wikipedia.org/wiki/DolarToday), [Central Banking](https://www.centralbanking.com/central-banking/news/2432065/venezuelan-central-bank-sues-us-data-website)
- The BCV complaint itself (DocumentCloud) returned 403, so its exact allegations were not read — [DocumentCloud](https://assets.documentcloud.org/documents/2650331/Venezuela.pdf)
- The Economist called DolarToday's rates "erratic" but "more realistic than the three official rates" (via Wikipedia). Cato's Selgin defended the site — [Wikipedia: DolarToday](https://en.wikipedia.org/wiki/DolarToday)
- Hanke treats DolarToday-type black-market data as reliable and uses it for hyperinflation estimates — [Cato 2016](https://www.cato.org/blog/venezuela-simple-arithmetic-inflation.md)
- The xjp.cl archive stores values un-redenominated, so a mid-2018 rate of 900 appears as 900,000,000. This affects every join with other sources — [xjp.cl](https://xjp.cl)

### Inferences
- The 2018 disagreement means a DolarToday-based series likely understates depreciation from about March 2018. If charting through 2018, consider LocalBitcoins-based data (Caracas Chronicles' "Dólar Bitcoin"), but I found no downloadable version.
- Bias in 2013-2015 cannot be judged: government claims of manipulation were never proven in court (the case was dismissed on jurisdiction, not on the merits), and I found no independent audit.
- Stitching Malone/ter Horst (bank ask, end of month) to DolarToday (an average of Cúcuta transfer and cash quotes) mixes different definitions, so level shifts at the splice are likely.

### Gaps
- No quantitative cross-source comparison for 2003-2017 was found.
- No peer-reviewed test of DolarToday's accuracy was found.
- The Bloomberg and BCV complaint primary documents were not readable (403).
- I did not check Lechuga Verde's methodology. Wikipedia (via search summary) says Lechuga Verde was the top reference before 2013, but I did not verify it.
