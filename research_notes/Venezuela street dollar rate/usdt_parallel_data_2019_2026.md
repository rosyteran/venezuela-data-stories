# Venezuela street dollar / USDT-VES data sources, 2019-2026 (as of 2026-11-30)

Method note: pages were read through WebFetch/WebSearch, which return model-written summaries, not raw page text. Items marked UNVERIFIED were not confirmed on a primary page. Nothing was downloaded or run. Several sites (bcv.org.ve, pyDolarVenezuela GitHub) failed to load (TLS error, 404, 503), so their details are gaps.

## Which sources give a historical (not only current) USDT/VES or parallel rate?

### Takeaway
No free, keyless, long-run daily USDT/VES or parallel history turned up in this pass. Binance P2P has no confirmed public history. The live Yadio API works without a key but has no history endpoint I could find. The best candidates are Wayback/archived pages of the monitors, GitHub repos that logged rates, and news-article snapshots, none of which I verified as downloadable series.

### Cited Findings
- Yadio live API: `GET https://api.yadio.io/exrates/USD` returned JSON with keys `BTC`, `USD` (about 170 currencies incl. `VES`), `base`, `timestamp` (ms). On 2026-11-30 it gave VES 1068.343836. No API key was needed. — [api.yadio.io](https://api.yadio.io/exrates/USD)
- `https://api.yadio.io/exrates/USD/history` returned 404, so that guessed path does not exist. — [api.yadio.io history](https://api.yadio.io/exrates/USD/history)
- The Yadio docs page (`yadio.io/api.html`) loaded but my fetch only returned a topic list ("endpoints for VES, rate history, auth, terms, computation"), with no paths. That list may be a summary artifact. Not confirmed. — [yadio.io/api.html](https://yadio.io/api.html)
- A third-party wrapper page says Yadio rates come from local BTC/USDT trading and lists `GET /v1/rates`. Third-party, so rate method is UNVERIFIED. — [oanor.com Yadio wrapper](https://oanor.com/api/yadio-api/llms.txt)
- Binance P2P: searches found no official history endpoint or download. Binance Square posts by one publisher (PitbullChain) are point-in-time snapshots (buy, sell, BCV, premium, spread), with no stated averaging method. — [Binance Square USDTVES](https://www.binance.com/square/hashtag/USDTVES)
- Binance's public data repo covers spot/futures klines, not P2P (search-result description, not read directly). — [binance-public-data via search](https://docsearch.algolia.com/mcp/docs/repo/binance/binance-public-data)
- pyDolarVenezuela (PyPI): `price()` returns current rates for monitors BCV, EnParaleloVzla, DolarToday, MonitorDolarWeb. No documented user-facing history found. GitHub page returned 404 and 503 on two tries. — [PyPI 1.0.2](https://pypi.org/project/pyDolarVenezuela/1.0.2)
- `grupoclip/bcv-api` is said to expose BCV-only history at `api/history/<YYYY-MM-DD>.json` (from a search summary, not opened). — [github.com/grupoclip/bcv-api](https://github.com/grupoclip/bcv-api)
- DolarAPI (`enzonotario/dolarapi.com`): MIT license, 9,540 commits. README says it works by consulting dolarhoy.com. A Venezuela instance `ve.dolarapi.com` is referenced. The README documents no history endpoint, but has a `datos` folder (contents not checked). — [github.com/enzonotario/dolarapi.com](https://github.com/enzonotario/dolarapi.com)
- Coinpay P2P Data is listed as a public dataset of USDT P2P price/premium history in CSV/JSON at 30-minute samples. Whether VES is included is UNVERIFIED. — [freepublicapis.com](https://www.freepublicapis.com/coinpay-p2p-data)
- Spanish press cites P2P.Army, dolitoday.com and Binance P2P as USDT/VES sources in 2026. Methods not stated. — [CriptoNoticias search hits](https://www.criptonoticias.com/mercados/usdt-venezuela-barrera-800-bolivares/)
- Not researched or not found: CriptoDolar, Ecoanalitica reports (only one mention, below), exchangemonitor.net (search returned no pages from the site), CoinGecko VES pairs, DolarToday post-2019 archive.
- Ecoanalitica is cited reporting a US$300M oil-sales flow via a Qatari trust, January 2026. — [Decrypt ES](https://decrypt.co/es/355023/usdt-venezuela-desploma-40-porciento-captura-maduro-enero-2026)

### Inferences
- A daily 2019-2026 street series will probably have to be stitched from archived monitor pages (Wayback) and any GitHub scrapers that logged rates. Check each for license and method before use.
- Because Yadio only serves "now", a script run daily from today only builds history going forward.

### Gaps
- Yadio docs content (paths, terms, method), history availability.
- Whether any GitHub repo holds a multi-year USDT/VES or monitor-rate CSV.
- Monitor Dólar / EnParaleloVzla / DolarToday / exchangemonitor / CriptoDolar methods and terms.
- CoinGecko or other aggregators' VES pairs (not searched).

## What happened to Monitor Dólar, EnParaleloVzla and other publishers in 2024-2026?

### Takeaway
In May-June 2025 the government ran a crackdown: arrests, at least 50 platforms stopped publishing non-BCV rates, and some sites were blocked. After that, Binance P2P USDT/VES became the common street reference. Counts of detainees vary by source (20 to 58).

### Cited Findings
- No 2024 block of Monitor Dólar or EnParaleloVzla was found. Through 2024 Peruvian outlet La República still cited Monitor Dólar and DolarToday daily (for example about Bs 68.22 on 2024-12-27 vs official about 51.76). — [La República 2024-12-26](https://larepublica.pe/mundo/venezuela/2024/12/26/precio-del-dolar-paralelo-hoy-27-de-diciembre-en-venezuela-segun-monitor-dolar-y-dolartoday-577408)
- 2025-05-29: the Public Ministry announced the arrest of the alleged administrator of the Instagram profile "Monitor dólar", with presumed charges of terrorism, money laundering, improper solicitation, deceptive offers and criminal association. — [El Espectador](https://www.elespectador.com/mundo/venezuela/venezuela-detiene-a-creador-de-contenido-por-publicar-el-precio-paralelo-del-dolar/)
- 2025-06-03: Interior Minister Diosdado Cabello said "van 20 detenidos". El País (via La Patilla) says Monitor Dólar's administrators were jailed. It says DolarToday is not part of this crackdown. — [La Patilla/El País](https://lapatilla.com/2025/06/03/el-pais-el-chavismo-intensifica-la-persecucion-por-el-uso-del-dolar-fuera-del-mercado-oficial/)
- Since 2025-05-20, at least 50 platforms stopped publishing non-BCV rates: 2 sites blocked by several ISPs, 3 withdrawn by their admins, 16 Instagram accounts, 3 Telegram channels, 5 apps, and a crypto app restricting access. The article names none of them and credits "VE sin Filtro". — [La Patilla 2025-06-05](https://lapatilla.com/2025/06/05/mas-de-50-plataformas-que-publicaban-el-dolar-paralelo-pusieron-fin-a-operaciones/)
- Detainee counts differ: 20, 25, about 50, and 58 (the fiscal, per Swissinfo). — [NTN24 (25)](https://www.ntn24.com/noticias-actualidad/aumenta-a-25-el-numero-de-detenidos-por-promover-el-dolar-paralelo-en-venezuela-559687); [Swissinfo (58)](https://www.swissinfo.ch/spa/investigaciones-sobre-el-d%C3%B3lar-%27paralelo%27-en-venezuela-dejan-58-detenidos%2C-dice-el-fiscal/89501548) (both from search listings, not opened)
- La Patilla later says over 50 detainees were linked to Monitor Dólar and En Paralelo Venezuela (search summary). — [La Patilla 2025-07-01](https://lapatilla.com/2025/07/01/dolar-bcv-sigue-en-alza-en-medio-de-persecucion-del-chavismo-al-mercado-paralelo/)
- A Spanish press search summary says that after these pages were dismantled, USDT became the common parallel reference. Decrypt (2026-01-19) says Binance P2P is now the informal-economy reference, displacing DolarToday and other monitors. — [Decrypt ES](https://decrypt.co/es/355023/usdt-venezuela-desploma-40-porciento-captura-maduro-enero-2026)
- Digital censorship report: more than 200 domains still blocked as of March 2026 (not opened, so not confirmed to include rate sites). — [La Patilla 2026-03-22](https://lapatilla.com/2026/03/22/informe-revela-la-magnitud-de-la-censura-digital-en-venezuela-mas-de-200-dominios-siguen-bloqueados-foto/)
- Precedent: 50+ rate sites closed in 2013. — [BioBioChile](https://www.biobiochile.cl/noticias/2013/11/12/venezuela-gobierno-clausura-mas-de-50-sitios-web-que-informan-de-dolar-paralelo.shtml)
- Conflict: one search summary says NTN24 in Nov 2025 still described MonitorDolar as heavily consulted. I did not open it. UNVERIFIED. — [NTN24 topic page](https://www.ntn24.com/temas/dolarizacion-en-venezuela)
- Binance added temporary P2P price limits in January 2026 as a risk control and says it does not set rates. — [Decrypt ES](https://decrypt.co/es/355023/usdt-venezuela-desploma-40-porciento-captura-maduro-enero-2026)
- 2026 data points on Binance P2P USDT/VES: about 560 Bs before 2026-01-03 (Maduro's capture, per Decrypt), above 780 within days, over 900 on 2026-01-07 (some direct trades), about 600 on 01-09, below 500 by 01-16, about 450 by 01-19, versus BCV 344. This is a historical-gap warning: street prices were volatile enough that daily averages hide intraday moves. — [Decrypt ES](https://decrypt.co/es/355023/usdt-venezuela-desploma-40-porciento-captura-maduro-enero-2026)

### Inferences
- Any parallel-rate series published by Venezuela-based monitors after late May 2025 is suspect: publishers were under legal threat and may have stopped, changed method, or been censored. Prefer Binance P2P-derived series for mid-2025 onward.
- Rates inside Venezuela-hosted pages may be self-censored or lagged.

### Gaps
- Exact current status (Nov 2026) of Monitor Dólar, EnParaleloVzla and DolarToday.
- Whether the arrested were released or tried; no source found.
- Which two sites were ISP-blocked.

## How does BCV publish its rate? Does FRED DEXVZUS still update?

### Takeaway
FRED DEXVZUS is still updating in November 2026 (last obs 916.4693 on 2026-11-20, page updated 2026-11-23). BCV's own statistics page could not be loaded, so the XLS history is unconfirmed. Frankfurter republishes BCV daily rates from 2021-10-04 with CSV.

### Cited Findings
- FRED DEXVZUS: daily, bolivares per USD, source Federal Reserve H.10, "noon buying rates in New York". Last observation 916.4693 on 2026-11-20. Next release 2026-11-30. Page notes redenomination handling (÷1,000,000 from 2021-10-04; Aug 2018 conversion ×100,000). Series start date not shown on the fetched text. — [FRED DEXVZUS](https://fred.stlouisfed.org/series/DEXVZUS)
- Frankfurter BCV provider: daily USD/VES reference rates from 2021-10-04, 23 currencies, full history CSV, terms point to BCV terms. License text not stated. — [frankfurter.dev/providers/bcv](https://frankfurter.dev/providers/bcv/)
- Banco de España stopped its monthly VES/USD and EUR series on 2024-10-31 because the IMF no longer publishes the data. Useful as a "don't rely on IMF/BdE" warning. — [BdE notice](https://www.bde.es/wbe/es/estadisticas/anuncios/se-interrumpe-la-publicacion-del-tipo-de-cambio-mensual-del-bolivar-venezolano-respecto-al-dolar-estadounidense-y-al-euro.html)
- BCV rate levels in 2026 (Spanish press): about 304 early Jan, 344 around Jan 19, 363.66 late Jan, 483.86 on Apr 24, 652.97 on Jul 3. Bolivar fell 82.7% in 2025. — [La Nación AR](https://www.lanacion.com.ar/agencias/venezuela-bolivar-se-deprecia-827-durante-2025-nid02012026); [CriptoNoticias](https://www.criptonoticias.com/mercados/brecha-cambiaria-venezuela-13-por-ciento/) (search summaries)
- Gap context: parallel vs official gap fell from near 40% to below 20% by 2026-07-18 as BCV intervened more and let the official rate slide faster. — [La Patilla 2026-07-18](https://lapatilla.com/2026/07/18/la-brecha-del-dolar-en-venezuela-se-reduce-que-pasara-cuando-converjan-las-dos-tasas/)

### Inferences
- FRED and Frankfurter should agree closely with BCV, but FRED is a NY noon buying rate, so expect small differences. Cross-check a few dates before mixing them.
- Level jumps in FRED around 2018 and 2021 are redenominations, not devaluations. FRED's own note says so.

### Gaps
- bcv.org.ve statistics page: two fetches failed (404 on one path, TLS certificate error on others). Daily XLS file names, URLs and history depth are UNVERIFIED. A browser or `curl -k` check by Rosy is needed.
- FRED series start date and any gaps/holidays.
- BCV terms of use.

## Which combination gives the most complete series 2019-2026?

### Takeaway
Not resolved by this pass. A plausible stack is: FRED DEXVZUS or BCV XLS for official; archived monitor data (Monitor Dólar/DolarToday, via Wayback) for 2019 to mid-2025; self-logged or third-party Binance P2P data for mid-2025 onward.

### Cited Findings
- Official: FRED daily through Nov 2026 — [FRED](https://fred.stlouisfed.org/series/DEXVZUS); Frankfurter BCV from 2021-10-04 — [Frankfurter](https://frankfurter.dev/providers/bcv/).
- Street: monitors were the common reference until May 2025, then Binance P2P — see section 2.
- Binance P2P exposes no confirmed official history; one publisher's search summary suggests logging prices yourself at intervals. — [Binance Square](https://www.binance.com/square/hashtag/USDTVES)

### Inferences
- Splice risk: monitor averages and Binance P2P averages are different methods. Mark the break around 2025-05 in the chart.
- Intraday volatility in Jan 2026 means a daily value should state its time of day and method.

### Gaps
- No verified source for 2019-2024 monthly or daily street data. Chainalysis data is volume/adoption only (Venezuela about US$44.6B June 2022-June 2025 per a Spanish summary; "more than doubled to US$39.1B in 12 months to June 2026" per a news piece, different measures, not directly comparable), not a price. — [CriptoNoticias](https://www.criptonoticias.com/comunidad/adopcion/venezuela-criptomonedas-chainalysis-stablecoins-inflacion/); [Mitrade](https://www.mitrade.com/insights/news/live-news/article-3-2111001-20260924) (search summaries, UNVERIFIED)
- Next steps: open the Yadio docs and GitHub repos in a browser; search GitHub for "dolartoday" and "monitor dolar" scrapers with CSVs; test Wayback captures of monitordolarvenezuela.com and dolartoday.com; check bcv.org.ve XLS files.
