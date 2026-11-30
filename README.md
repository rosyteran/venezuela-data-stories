# Venezuela data stories

Nine data stories, in English and Spanish, on how economic mismanagement changed daily life in Venezuela. Each one is an interactive notebook that runs in your browser, draws its charts from public data (much of it downloaded by [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data), a Python pipeline that fetches the official series) and cites every number to a source.

Several series here exist nowhere else as free data: the street dollar rate, the minimum wage against the food basket, and the four 2018 inflation figures were typed in by hand from decrees and press reports, one source per row. Each story links its sources and fact checks below.

Nothing to install: the stories run in the browser. Code is [MIT](LICENSE); text, charts and data are [CC BY 4.0](LICENSE-CC-BY-4.0).

**[Read them in your browser →](https://rosyteran.github.io/venezuela-data-stories/)** · **[Léalas en español →](https://rosyteran.github.io/venezuela-data-stories/es/)**

| Story | Question | Read it | Other versions | Status |
|---|---|---|---|---|
| [Fourteen zeros](#fourteen-zeros) | Venezuela removed 14 zeros from the bolívar in 2008, 2018 and 2021. Why did the zeros keep coming back? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/bolivar-14-zeros/) | [Español](https://rosyteran.github.io/venezuela-data-stories/bolivar-14-zeros/es/) · [static notebook](bolivar-14-zeros/bolivar-14-zeros.ipynb) · [run locally](#run-the-stories) | Done, [fact-checked](reports/Bol%C3%ADvar%20story%20fact%20check.md) (a few open items) |
| [The most oil on Earth](#the-most-oil-on-earth-and-almost-none-of-it-pumped) | Venezuela has the world's largest oil reserves. Why did its oil money vanish, and what did that do to its people? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/oil-collapse/) | [Español](https://rosyteran.github.io/venezuela-data-stories/oil-collapse/es/) · [static notebook](oil-collapse/oil-collapse.ipynb) · [Colab](https://colab.research.google.com/github/rosyteran/venezuela-data-stories/blob/main/oil-collapse/oil-collapse.ipynb) | Done, [fact-checked](research_notes/Story%20fact%20check%20November%202026/oil_story.md) (a few open items) |
| [A month of work, nine minutes of food](#a-month-of-work-nine-minutes-of-food) | In 2013, about two minimum wages fed a family for a month. By 2026 it took five thousand. How did a wage lose a race with a bag of groceries? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/wage-vs-basket/) | [Español](https://rosyteran.github.io/venezuela-data-stories/wage-vs-basket/es/) | Done, [fact-checked](research_notes/Story%20fact%20check%20November%202026/wage_story.md) (a few open items) |
| [Four inflation numbers for one year](#four-inflation-numbers-for-one-year) | In 2018 the central bank said 130,060%, the IMF 929,790%, the National Assembly 833,997% and Steve Hanke 80,000%. Who do you believe? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/four-inflation-numbers/) | [Español](https://rosyteran.github.io/venezuela-data-stories/four-inflation-numbers/es/) | Draft, [sources and checks](research_notes/Four%20inflation%20numbers%20November%202026/sources_and_checks.md) (two figures low-confidence) |
| [The dollar with two prices](#the-dollar-with-two-prices) | Venezuela fixed the price of a dollar in 2003, and the street set its own. How far apart did the two prices drift? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/street-dollar/) | [Español](https://rosyteran.github.io/venezuela-data-stories/street-dollar/es/) | Done, [fact-checked](research_notes/Story%20fact%20check%20November%202026/street_dollar_snapshots.md) (a few open items) |
| [Worse than a war](#worse-than-a-war) | Venezuela's economy shrank more than in the Great Depression or in a civil war. Where did it go? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/worse-than-war/) | [Español](https://rosyteran.github.io/venezuela-data-stories/worse-than-war/es/) | Done, [fact-checked](research_notes/Worse%20than%20a%20war%20November%202026/sources_and_checks.md) (two open items) |
| [The customer that came back](#the-customer-that-came-back) | For decades the US was Venezuela's main oil customer. Sanctions stopped the trade. Why was the US buying more again in 2026 than in 2017? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/oil-customer/) | [Español](https://rosyteran.github.io/venezuela-data-stories/oil-customer/es/) | Done, [fact-checked](research_notes/The%20customer%20that%20came%20back%20November%202026/sources_and_checks.md#fact-check-30-november-2026) |
| [Gold leaving the vault](#gold-leaving-the-vault) | In 2013 Venezuela's central bank held 368 tonnes of gold. Where did more than half of it go, and who paid for the gold that came out of the mines? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/gold-vault/) | [Español](https://rosyteran.github.io/venezuela-data-stories/gold-vault/es/) | Done, [fact-checked](research_notes/Gold%20leaving%20the%20vault%20November%202026/sources_and_checks.md#fact-check-30-november-2026) |
| [The country that left](#the-country-that-left) | At least one Venezuelan in five lives abroad. Why did they leave, what do they send home, and are they coming back? | [Interactive story](https://rosyteran.github.io/venezuela-data-stories/emigration/) | [Español](https://rosyteran.github.io/venezuela-data-stories/emigration/es/) | Done, [fact-checked](research_notes/The%20country%20that%20left%20November%202026/sources_and_checks.md#fact-check-30-november-2026) |

## Fourteen zeros

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/bolivar-14-zeros/)** · [static notebook](bolivar-14-zeros/bolivar-14-zeros.ipynb)

A cut, or redenomination, removes zeros from the currency. Venezuela cut 3 zeros in 2008, 5 in 2018 and 6 in 2021. One bolívar today equals 10<sup>14</sup> (100 trillion) bolívares from before 2008. Each cut changed the labels on the money. None of them stopped the government from printing it.

![A dollar cost 43 trillion times more bolívares of 2007 by 2026](bolivar-14-zeros/charts/02-dollar-in-old-bolivares.png)

**Key findings**

- Counted in pre-2008 bolívares, a US dollar cost about 43 trillion times more in November 2026 than at the end of 2007.
- The 2018 cut removed 5 zeros. The official devaluation that launched the new currency added back 1.4 of them in two weeks. Measured from the rate on the day of the cut, all 5 were back in 709 days, by 29 July 2020.
- The 2021 cut removed 6 zeros. 2.3 of them were back by November 2026.
- 1,000,000 bolívares saved at the end of 2007 were worth $466. In November 2026 they were worth about one billionth of a cent.
- By 2021, cash was only about 2-3% of the money supply, according to Al Jazeera (citing the central bank) and Ecoanalítica. People paid in dollars instead: Ecoanalítica found the share of commercial transactions in foreign currency grew from 5% in 2012 to about 66% in 2021.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="bolivar-14-zeros/charts/01-cumulative-zeros.png" width="260" alt="Zeros removed: 3 in 2008, 5 in 2018, 6 in 2021">](bolivar-14-zeros/charts/01-cumulative-zeros.png)<br>1. Each cut was bigger, and came sooner | [<img src="bolivar-14-zeros/charts/02-dollar-in-old-bolivares.png" width="260" alt="A dollar cost 43 trillion times more bolívares of 2007 by 2026">](bolivar-14-zeros/charts/02-dollar-in-old-bolivares.png)<br>2. What one US dollar cost in bolívares | [<img src="bolivar-14-zeros/charts/03-zeros-comeback.png" width="260" alt="The 2018 cut was undone in 709 days">](bolivar-14-zeros/charts/03-zeros-comeback.png)<br>3. The zeros came back |
| [<img src="bolivar-14-zeros/charts/04-inflation-and-cuts.png" width="260" alt="Every cut came during high inflation">](bolivar-14-zeros/charts/04-inflation-and-cuts.png)<br>4. Every cut came during high inflation | [<img src="bolivar-14-zeros/charts/05-savings-1m-bolivares.png" width="260" alt="$1,000 saved in bolívares in 2007 is worth 1/427 million of a cent today">](bolivar-14-zeros/charts/05-savings-1m-bolivares.png)<br>5. What 1,000,000 bolívares saved in 2007 is worth | [<img src="bolivar-14-zeros/charts/06-zeros-by-country.png" width="260" alt="Venezuela's 14 zeros: among the most on record">](bolivar-14-zeros/charts/06-zeros-by-country.png)<br>6. Venezuela's 14 zeros among selected currency cuts |

**Behind the story:** [research report](reports/Bol%C3%ADvar%20redenominations%2014%20zeros.md) with a source for every number, its [research notes](research_notes/Bol%C3%ADvar%20redenominations%2014%20zeros/), and a [fact check](reports/Bol%C3%ADvar%20story%20fact%20check.md) that re-checked every claim and lists the few figures that could not be verified.

**About the data:** The exchange rate is the official rate (FRED series `DEXVZUS`). The street rate was often much higher, so these numbers understate the loss. The comparison with other countries is entered by hand from the research notes.

## The most oil on Earth, and almost none of it pumped

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/oil-collapse/)** · [static notebook](oil-collapse/oil-collapse.ipynb) · [Open in Colab](https://colab.research.google.com/github/rosyteran/venezuela-data-stories/blob/main/oil-collapse/oil-collapse.ipynb)

Venezuela has the largest proven oil reserves in the world. In 2013 the oil it pumped was worth about $99 billion a year at world prices. By 2020 it was worth about $8 billion. The story follows the chain from oil to money to people.

![Oil and GDP fell from 2014; 3.1 million lived abroad by 2018](oil-collapse/charts/03-oil-money-income-people.png)

**Key findings**

- Just over half (51%) of the 2013-2020 fall in output came before the January 2019 US sanctions on PDVSA, the state oil company.
- From 2016 to 2018 the Brent oil price rose 63%, but Venezuela's output fell 34%. Output fell much further than price rose.
- Between 2013 and 2020 the value of Venezuela's oil fell about 92%, and GDP per person fell about 73%, to its lowest level since the World Bank series began in 1960.
- By 2026 UNHCR counted about 7.7 million Venezuelans abroad. In 2025 they sent home $4.3 billion, about 18% of the value of the country's oil output that year.
- Output has grown about 13% a year since 2020. At that pace it would return to its 2013 level only around 2033. If it kept adding the same barrels each year instead (89,000 barrels a day), it would take until about 2042.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="oil-collapse/charts/01-fifty-years-of-oil.png" width="260" alt="Venezuela's oil output has fallen twice since 1973">](oil-collapse/charts/01-fifty-years-of-oil.png)<br>1. Fifty years of Venezuelan oil | [<img src="oil-collapse/charts/02-price-vs-output.png" width="260" alt="When prices recovered, Venezuela's oil did not">](oil-collapse/charts/02-price-vs-output.png)<br>2. When prices recovered, Venezuela's oil did not | [<img src="oil-collapse/charts/03-oil-money-income-people.png" width="260" alt="Oil and GDP fell from 2014; 3.1 million lived abroad by 2018">](oil-collapse/charts/03-oil-money-income-people.png)<br>3. Oil value and GDP fell, and people left |

**Behind the story:** the [research notes](research_notes/Venezuela%20data%20story%20ideas/oil_gdp_corruption.md) on oil, GDP and corruption.

**About the data:** Every claim was checked against its source on 29 November 2026 ([notes](research_notes/Story%20fact%20check%20November%202026/oil_story.md)). A few items stay open, such as a possible revision in EIA's output series. The oil value is output times the Brent price, an upper bound rather than revenue. UNHCR's migration count is charted from 2018 because a new category starts that year.

## A month of work, nine minutes of food

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/wage-vs-basket/)**

Every month CENDAS-FVM, the research centre of Venezuela's teachers' federation, prices the food a family of five needs. In January 2013 that basket cost 2.3 monthly minimum wages; the chart below starts one month earlier, in December 2012, at 2.2. In October 2026 it cost 5,040. The story follows the base wage and the bonuses separately, because since 2022 the government has frozen the wage at Bs 130 and paid bonuses instead.

![Feeding a family took 2.2 minimum wages. Now it takes 5,040](wage-vs-basket/charts/01-wages-needed.png)

**Key findings**

- In October 2026 a month's base minimum wage (Bs 130, about 14 US cents) bought a family about 9 minutes of food.
- Since the official rate stopped being fixed in February 2018, 9 of 14 wage raises lost half their dollar value before the next raise. Those that did took a median of 66 days.
- The last raise, on 15 March 2022, set the wage at Bs 130, worth about $30 that day.
- With every bonus (US$240 a month since May 2026), a public-sector worker earned about a third of the cost of the basket (US$745 in October 2026). Bonuses do not count toward severance or holiday pay.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="wage-vs-basket/charts/01-wages-needed.png" width="260" alt="Feeding a family took 2.2 minimum wages. Now it takes 5,040">](wage-vs-basket/charts/01-wages-needed.png)<br>1. Two paychecks, then five thousand | [<img src="wage-vs-basket/charts/02-every-raise-melted.png" width="260" alt="9 of 14 raises lost half their dollar value before the next one; those took a median of 66 days">](wage-vs-basket/charts/02-every-raise-melted.png)<br>2. Raises with a half-life | [<img src="wage-vs-basket/charts/03-paid-in-bonuses.png" width="260" alt="Even with every bonus, a month's pay buys 32% of a family's food (Oct 2026)">](wage-vs-basket/charts/03-paid-in-bonuses.png)<br>3. A wage in name only |

**Behind the story:** a [fact check](research_notes/Story%20fact%20check%20November%202026/wage_story.md) that re-opened the source of every row and claim, with the [per-fact evidence](research_notes/Story%20fact%20check%20November%202026/wage_story_evidence/).

**About the data:** No ready-made wage or basket series exists. Both tables ([minimum_wage.csv](wage-vs-basket/public/minimum_wage.csv), [food_basket_cendas.csv](wage-vs-basket/public/food_basket_cendas.csv)) were typed in from decrees and press reports. Every row has a source URL, a confidence flag and a `fact_check` result. Food bonus amounts before November 2015 could not be sourced and were removed. No CENDAS report was found for May to December 2025.

## Four inflation numbers for one year

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/four-inflation-numbers/)**

In 2018 Venezuela's central bank published no inflation figures, and four others filled the gap: 80,000% (Steve Hanke), 130,060% (the central bank, published in May 2019), 833,997% (the National Assembly) and 929,790% (the IMF). They are not four guesses at one number. Each answers a different question: December to December, the annual average, the 12 months to October, or an estimate with no stated basis. The story sorts them by question, then compares the ones that answer the same one.

![Four figures for 2018, 11.6 times apart](four-inflation-numbers/charts/01-four-numbers.png)

**Key findings**

- The central bank's 130,060.2% is a December-to-December figure: the IMF's end-of-period series gives the same number, to the decimal, for 2016, 2017 and 2018. The IMF's annual average for 2018, from the same prices, is 65,374.1%.
- The same prices give two answers when inflation speeds up. With the central bank's monthly figures, 2025 was 475% from December to December and 252% as an annual average; the IMF's figure is the average.
- The IMF's figure for 2018 moved from about 13,000% (January 2018 forecast) to 1.37 million percent (October 2018) and 929,790% (reported May 2019). Its figures now match the central bank's: 65,374% as the annual average and 130,060.2% from December to December.
- Three producers answered the same question, December 2017 to December 2018, and disagreed more than twentyfold: Hanke 80,000%, the central bank 130,060.2% and the National Assembly 1,698,844.2%.
- The gap continues: over the 17 months both cover (January 2024 to May 2025), the independent Observatorio Venezolano de Finanzas counted 279% inflation and the central bank 175%.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="four-inflation-numbers/charts/01-four-numbers.png" width="260" alt="Four figures for 2018, 11.6 times apart">](four-inflation-numbers/charts/01-four-numbers.png)<br>1. Four numbers, one year | [<img src="four-inflation-numbers/charts/02-same-prices-two-answers.png" width="260" alt="Same prices, two answers for 2025: 475% or 252%">](four-inflation-numbers/charts/02-same-prices-two-answers.png)<br>2. Same prices, two answers | [<img src="four-inflation-numbers/charts/03-imf-figure-moved.png" width="260" alt="The IMF's figure for 2018 went from 13,000% to 1,370,000%, then down to 65,374.1%">](four-inflation-numbers/charts/03-imf-figure-moved.png)<br>3. A forecast is not a result |
| [<img src="four-inflation-numbers/charts/04-same-question-three-answers.png" width="260" alt="Same question, three answers: 80,000% to 1,698,844.2%">](four-inflation-numbers/charts/04-same-question-three-answers.png)<br>4. Same question, three answers | [<img src="four-inflation-numbers/charts/05-bcv-vs-ovf.png" width="260" alt="Same 17 months, two counts: 279% or 175%">](four-inflation-numbers/charts/05-bcv-vs-ovf.png)<br>5. The gap today | |

**Behind the story:** the [sources and checks](research_notes/Four%20inflation%20numbers%20November%202026/sources_and_checks.md), with every figure's evidence and the claims that were refuted.

**About the data:** The 2018 figures were typed in by hand into [inflation_2018_figures.csv](four-inflation-numbers/public/inflation_2018_figures.csv), one row per figure with a source URL and a confidence flag. Two are low-confidence: the IMF's 929,790% (one source, Wikipedia citing The Wall Street Journal) and Hanke's 80,000% (the article could not be opened). The central bank's basis is inferred from the IMF's matching figures. vzdata's monthly series starts in 2023, so 2018 cannot be rebuilt month by month.

## The dollar with two prices

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/street-dollar/)**

Venezuela's government fixed the price of a dollar in February 2003, and for fifteen years sold dollars only to some buyers. Everyone else paid the street price. The story lines up 50 dated street prices from press reports with the official rate on the same day.

![In January 2018 a dollar cost about 26,730 times more on the street](street-dollar/charts/01-street-vs-official.png)

**Key findings**

- Six weeks after the rate was fixed, in March 2003, a dollar already cost 1.75 times the official price on the street.
- In October 2015 DolarToday quoted Bs.F 821 per dollar against an official Bs.F 6.30, about 131 times more. In January 2018 the street price was about 26,730 times the protected official rate of Bs.F 10.
- After the 2018 repeal of the exchange-crimes law and the 2019 bank currency desks, the two prices met: in February 2023 the street paid about 4% more.
- The gap returned from 2024. In early January 2026 Binance P2P quoted up to 189% above the official rate; by September 2026 the premium was 16%.
- The government blocked DolarToday (2013), sued it in a US court (2015) and in 2025 jailed the administrators of Monitor Dólar.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="street-dollar/charts/01-street-vs-official.png" width="260" alt="In January 2018 a dollar cost about 26,730 times more on the street">](street-dollar/charts/01-street-vs-official.png)<br>1. Twenty-three years in one ratio | [<img src="street-dollar/charts/02-menu-of-dollars.png" width="260" alt="The government had several official prices for a dollar. The street paid more than any of them">](street-dollar/charts/02-menu-of-dollars.png)<br>2. A menu of dollars | [<img src="street-dollar/charts/03-street-premium.png" width="260" alt="The street premium fell to a few percent in 2023, then came back">](street-dollar/charts/03-street-premium.png)<br>3. The gap closes, then comes back |

**Behind the story:** a [research report](reports/Venezuela%20street%20dollar%20rate.md) on every source of the street rate, and fact checks of the [street prices](research_notes/Story%20fact%20check%20November%202026/street_dollar_snapshots.md) and the [exchange-control timeline](research_notes/Story%20fact%20check%20November%202026/street_dollar_timeline.md).

**About the data:** No free daily history of the street rate exists. Every street price ([street_snapshots.csv](street-dollar/public/street_snapshots.csv)) and official rate change ([fx_timeline.csv](street-dollar/public/fx_timeline.csv)) was typed in from a press report, with its URL, the quoted passage and a check status. Trackers measured the street price in different ways, so the story shows each report as its own dot. There is no street price for 2005.

## Worse than a war

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/worse-than-war/)**

Venezuela's economy lost about three quarters of its size between 2013 and 2020, with no war. The story compares that fall with the Great Depression and four wars, then follows two threads: corruption cases counted in billions of dollars, and a power grid left to fail until the March 2019 blackouts took the internet and part of the oil industry down with it.

![Venezuela's economy fell further than in the Great Depression or in four wars](worse-than-war/charts/01-worse-than-a-war.png)

**Key findings**

- By 2020 Venezuela's real GDP was about 75% below 2013 on the IMF's growth rates, and 74% on the World Bank's series. The US fell about 26% from 1929 to 1933; Syria's deepest point in its civil war was about 55% below 2010.
- The largest corruption amount has no verdict: prosecutors put the PDVSA-Cripto damage at $21 billion, and the state attorney's office later raised it to $23 billion. Cases closed by a guilty plea are smaller, such as the national treasurer's more than $1 billion in bribes.
- Installed generating capacity grew from 31.6 GW (2013) to 34.4 GW (2019) while the average power produced fell from 15.4 to 9.7 GW.
- On 7 March 2019 the blackout left only 2% of the country connected to the internet (NetBlocks). Oil output fell from 1,271 to 905 thousand barrels a day between January and March 2019 (EIA), after US sanctions on PDVSA and then the blackouts.
- At the IMF's projected growth, the economy would be back to its 2013 size only around 2041.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="worse-than-war/charts/01-worse-than-a-war.png" width="260" alt="Venezuela's economy fell further than in the Great Depression or in four wars">](worse-than-war/charts/01-worse-than-a-war.png)<br>1. A collapse the size of a war | [<img src="worse-than-war/charts/02-the-ledger.png" width="260" alt="The biggest amounts have no verdict">](worse-than-war/charts/02-the-ledger.png)<br>2. Where some of the money went | [<img src="worse-than-war/charts/03-more-plants-less-power.png" width="260" alt="More power plants, less power">](worse-than-war/charts/03-more-plants-less-power.png)<br>3. More plants, less power |
| [<img src="worse-than-war/charts/04-dark-and-offline.png" width="260" alt="Venezuela went dark, and offline">](worse-than-war/charts/04-dark-and-offline.png)<br>4. Dark and offline | [<img src="worse-than-war/charts/05-oil-in-2019.png" width="260" alt="Oil output fell by more than a quarter in two months">](worse-than-war/charts/05-oil-in-2019.png)<br>5. The oil in 2019 | |

**Behind the story:** the [sources and checks](research_notes/Worse%20than%20a%20war%20November%202026/sources_and_checks.md), with every figure's evidence and the claims that were refuted.

**About the data:** The "88%" fall often attributed to the IMF could not be traced to any IMF series, so the story uses the IMF's and the World Bank's own data. The corruption amounts measure different things (bribes, laundered funds, alleged damage) and are not added up; each row of [corruption_ledger.csv](worse-than-war/public/corruption_ledger.csv) has its source and legal status. Some NetBlocks times are approximate.

## The customer that came back

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/oil-customer/)**

For half a century the United States was the main customer for Venezuela's oil. Sanctions on PDVSA stopped that trade in 2019. After US forces captured Nicolás Maduro in January 2026, Washington licensed the purchases again, and by July US refineries were buying more Venezuelan crude than in any month since May 2017. The story follows the barrels against every US decision.

![Sanctions cut the flow; licences brought it back](oil-customer/charts/03-sanctions-ladder.png)

**Key findings**

- US refineries bought 1,394 thousand barrels a day of Venezuelan crude in 1997. From 1993 to 2008 the US took more than 40% of Venezuela's crude output every year.
- After the Treasury sanctioned PDVSA on 28 January 2019, imports fell from 561 thousand barrels a day in January to none: the EIA records no Venezuelan crude from June 2019 to December 2022.
- Licences to Chevron brought part of the flow back from 2023. When Chevron's licence was wound down in 2025, imports fell to 7 thousand barrels a day in July 2025.
- After Maduro's capture, imports rose from 200 thousand barrels a day in January 2026 to 701 thousand in July, the most since May 2017 (EIA). In 2026 Venezuela shipped no crude to China, according to the EIA.
- Under a January 2026 executive order, the money is paid into US Treasury accounts. How much of it reaches Venezuela's budget is not reported.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="oil-customer/charts/01-fifty-years.png" width="260" alt="US crude imports from Venezuela, 1973 to 2026">](oil-customer/charts/01-fifty-years.png)<br>1. Fifty years of Venezuelan oil in US refineries | [<img src="oil-customer/charts/02-share-of-output.png" width="260" alt="From 1993 to 2008 the US took over 40% of Venezuela's oil">](oil-customer/charts/02-share-of-output.png)<br>2. The US share of Venezuela's oil | [<img src="oil-customer/charts/03-sanctions-ladder.png" width="260" alt="Sanctions cut the flow; licences brought it back">](oil-customer/charts/03-sanctions-ladder.png)<br>3. The sanctions ladder |

**Behind the story:** the [sources and checks](research_notes/The%20customer%20that%20came%20back%20November%202026/sources_and_checks.md), with the timeline of US decisions and the claims left out.

**About the data:** US imports are the EIA's own series ([us_crude_imports_monthly.csv](oil-customer/public/us_crude_imports_monthly.csv)). The EIA has no figure for June 2019 to December 2022; the story counts those months as zero. Every executive order and licence in [events.csv](oil-customer/public/events.csv) has its source and the quoted passage; the 2025 Chevron licence and Maduro's capture are cited to the press.

## Gold leaving the vault

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/gold-vault/)**

In 2013 Venezuela's central bank held 368 tonnes of gold. By June 2018 it held 161, and then it stopped reporting the figure. The story follows the gold out of the vault, out of the mines of the Orinoco Mining Arc, and into a court case over the gold held at the Bank of England.

![The central bank lost 56% of its gold between 2013 and 2018](gold-vault/charts/01-the-vault.png)

**Key findings**

- The central bank's gold fell from 367.6 tonnes at the end of 2013 to 161.2 tonnes in June 2018, the last month it reported the figure to the IMF. Its own accounts record $6.9 billion of gold transactions out of the reserves from 2014 to 2016.
- By 2018 gold was 64% of the central bank's reserves ($5.7 billion of $8.8 billion), because everything else had gone faster. In 2008 it had been 22%.
- In 2018 the customs of the United Arab Emirates and Turkey recorded 68.3 tonnes of gold from Venezuela, worth about $2.7 billion. After US sanctions on the gold sector, the central bank and Minerven, those records fall to almost nothing.
- A UN fact-finding mission recorded 832 possible violent deaths in the mining areas of Bolívar state from 2014 to September 2022, 237 of them alleged killings by state agents. It reported child labour in the mines and malaria at epidemic levels in the region.
- The gold at the Bank of England, about $1.95 billion according to the UK Supreme Court in 2021, has not been released. In November 2026 the UK Foreign Office described the court case over who should control it as still open.

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="gold-vault/charts/01-the-vault.png" width="260" alt="The central bank lost 56% of its gold between 2013 and 2018">](gold-vault/charts/01-the-vault.png)<br>1. The vault empties | [<img src="gold-vault/charts/02-gold-share.png" width="260" alt="By 2018 gold was 64% of the reserves left">](gold-vault/charts/02-gold-share.png)<br>2. Gold became most of what was left | [<img src="gold-vault/charts/03-gold-exports.png" width="260" alt="The UAE and Turkey logged 68 tonnes of Venezuelan gold in 2018">](gold-vault/charts/03-gold-exports.png)<br>3. Where the gold went |

**Behind the story:** the [sources and checks](research_notes/Gold%20leaving%20the%20vault%20November%202026/sources_and_checks.md), with every figure's evidence and the claims left out.

**About the data:** Tonnes come from the IMF's International Liquidity data ([gold_tonnes_imf.csv](gold-vault/public/gold_tonnes_imf.csv)), which end in June 2018 because Venezuela stopped reporting. Dollar values come from the central bank's own files. Exports are the importers' customs figures from UN Comtrade, because Venezuela publishes none. Each event in [events.csv](gold-vault/public/events.csv) has its source and the quoted passage.

## The country that left

**[Read the interactive story →](https://rosyteran.github.io/venezuela-data-stories/emigration/)**

In 2014 the UN refugee agency counted 12,831 Venezuelans as refugees or asylum seekers abroad. In 2026 it counts 7.7 million Venezuelans displaced abroad. The story follows the people who left: why they say they went, where they went, the money they send home, what they built abroad, and the year more of them started coming back.

![From 12,831 to 7.7 million in 12 years](emigration/charts/01-exodus.png)

**Key findings**

- UNHCR counts 7.7 million Venezuelans displaced abroad in 2026, up from 12,831 in 2014. In 2025 they were about 21% of all Venezuelans. Part of the jump in 2018 is a change in counting: from that year UNHCR's data include a third group, "other people in need of international protection".
- Income per person fell 73% from 2013 to 2020, and the V-Dem democracy and Transparency International corruption scores fell over the same years. Asked for one main reason, families in the ENCOVI survey say 69% to 86% of recent emigrants left to find work. In 2021, political reasons were 1% and crime 1%.
- Colombia alone hosts 2.84 million Venezuelans, and Latin America and the Caribbean 6.98 million (R4V, August 2026).
- Money sent home grew from $130 million in 2014 to $4.3 billion in 2025 (World Bank). In 2020 it was worth about half the value of Venezuela's oil exports, in OPEC's 2025 bulletin. OPEC revises these figures.
- In the US, 1.2 million people of Venezuelan origin lived there in 2024, 119% more than in 2019, and 49% had a bachelor's degree or more, against 37% of all Americans (Pew). IOM estimates that Venezuelan households spend over $10.6 billion a year in eight countries and territories of Latin America and the Caribbean.
- In 2025, 57% of the people crossing Venezuela's land borders were coming back, after the US ended the 2023 Temporary Protected Status designation for Venezuelans in April 2025 (IOM).

**All charts** (click to open full size)

| | | |
|---|---|---|
| [<img src="emigration/charts/01-exodus.png" width="260" alt="From 12,831 to 7.7 million in 12 years">](emigration/charts/01-exodus.png)<br>1. A trickle, then a flood | [<img src="emigration/charts/02-decline.png" width="260" alt="Income, democracy and clean government all fell after 2013">](emigration/charts/02-decline.png)<br>2. What they left behind | [<img src="emigration/charts/03-reasons.png" width="260" alt="Most left to find work">](emigration/charts/03-reasons.png)<br>3. Why they say they left |
| [<img src="emigration/charts/04-hosts.png" width="260" alt="Colombia alone hosts 2.8 million Venezuelans">](emigration/charts/04-hosts.png)<br>4. Where they went | [<img src="emigration/charts/05-money.png" width="260" alt="Money sent home grew from $130 million to $4.3 billion">](emigration/charts/05-money.png)<br>5. The money that comes home | [<img src="emigration/charts/06-degrees.png" width="260" alt="Roughly half of Venezuelans in the US have a college degree">](emigration/charts/06-degrees.png)<br>6. What they built abroad |
| [<img src="emigration/charts/07-turn.png" width="260" alt="In 2025 more crossed back in than out">](emigration/charts/07-turn.png)<br>7. The turn | | |

**Behind the story:** the [sources and checks](research_notes/The%20country%20that%20left%20November%202026/sources_and_checks.md), with every figure's evidence and the claims left out.

**About the data:** Displacement counts come from the UNHCR Refugee Data Finder ([displaced_abroad.csv](emigration/public/displaced_abroad.csv), [host_countries.csv](emigration/public/host_countries.csv)). Remittances, population, income, democracy, corruption and oil exports are in [indicators.csv](emigration/public/indicators.csv), one source per row. Survey answers ([reasons.csv](emigration/public/reasons.csv)) and the Pew, IOM and R4V figures ([facts.csv](emigration/public/facts.csv)) were typed in by hand with the quoted passage.

## Repository layout

```
bolivar-14-zeros/
  bolivar-14-zeros.py      the interactive story (marimo), published to the website (edit this one)
  bolivar-14-zeros.ipynb   an earlier static version, with charts and outputs (what GitHub shows)
  charts/                  the six charts as PNG files
oil-collapse/
  oil-collapse.py          the interactive story (marimo), published to the website (edit this one)
  oil-collapse.ipynb       an earlier static version, ready for Google Colab
  public/                  Brent prices saved from FRED, for the browser app
  charts/                  the three charts as PNG files
wage-vs-basket/
  wage-vs-basket.py        the interactive story (marimo), published to the website
  public/                  minimum wage decrees and CENDAS food basket, typed in by hand with sources
  charts/                  the three main charts as PNG files
four-inflation-numbers/
  four-inflation-numbers.py  the interactive story (marimo), published to the website
  public/                  the 2018 inflation figures, typed in by hand with sources
  charts/                  the five charts as PNG files
street-dollar/
  street-dollar.py         the interactive story (marimo), published to the website
  public/                  street prices and the exchange-control timeline, typed in by hand with sources
  charts/                  the three charts as PNG files
worse-than-war/
  worse-than-war.py        the interactive story (marimo), published to the website
  public/                  GDP, electricity and oil data saved from the IMF, World Bank, FRED and EIA; corruption cases and NetBlocks readings typed in by hand with sources
  charts/                  the five charts as PNG files
oil-customer/
  oil-customer.py          the interactive story (marimo), published to the website
  public/                  US crude imports saved from the EIA; US decisions typed in by hand with sources
  charts/                  the three charts as PNG files
gold-vault/
  gold-vault.py            the interactive story (marimo), published to the website
  public/                  gold tonnes (IMF), reserves (central bank), gold imports from Venezuela (UN Comtrade), events typed in with sources
  charts/                  the three charts as PNG files
emigration/
  emigration.py            the interactive story (marimo), published to the website
  public/                  displacement counts (UNHCR); remittances, population and income (World Bank), V-Dem, Transparency International and OPEC figures; survey answers and Pew, IOM and R4V figures typed in with sources
  charts/                  the seven charts as PNG files
<story>/<story>-es.py       the Spanish version of each story, published at <story>/es/ (same data files)
pages/index.html           home page of the browser apps
pages/es/index.html        Spanish home page
.github/workflows/pages.yml  builds the browser apps on every push to main
.github/workflows/checks.yml runs every story, English and Spanish, on each pull request and push to main
LICENSE, LICENSE-CC-BY-4.0  the two licences (see Licence)
reports/                   research reports and fact checks, one per topic
research_notes/            cited notes behind each report
```

## Run the stories

**In your browser:** open [the stories site](https://rosyteran.github.io/venezuela-data-stories/). Each story runs as an interactive marimo app, with Python running in your browser (WebAssembly). Hover over any chart for exact values; the bolívar story has a savings calculator and the oil story a recovery slider. It needs no install or login. The first load takes about a minute.

**Oil story in Colab:** [open it in Colab](https://colab.research.google.com/github/rosyteran/venezuela-data-stories/blob/main/oil-collapse/oil-collapse.ipynb) and choose *Runtime → Run all*. It loads its data from GitHub, so it needs no setup.

**Any story on your computer:** you need [uv](https://docs.astral.sh/uv/). The stories load their data with `vzdata` from [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data), so clone both repos into this layout:

```bash
mkdir venezuela && cd venezuela
git clone https://github.com/rosyteran/venezuela-in-data ai-finance-projects/venezuela-in-data
git clone https://github.com/rosyteran/venezuela-data-stories data-stories
cd data-stories/bolivar-14-zeros

# live marimo notebook; works the same in any story folder, and <story>-es.py is the Spanish version
uv run --project ../../ai-finance-projects/venezuela-in-data --with 'marimo>=0.26' --with altair marimo edit bolivar-14-zeros.py
# or the static Bolívar notebook in JupyterLab
uv run --project ../../ai-finance-projects/venezuela-in-data --with jupyter jupyter lab bolivar-14-zeros.ipynb
```

To refresh the data first, run `uv run vzdata all` inside `ai-finance-projects/venezuela-in-data`.

## Sources

- Exchange rate: [FRED `DEXVZUS`](https://fred.stlouisfed.org/series/DEXVZUS), Federal Reserve Bank of St. Louis
- Inflation: [IMF World Economic Outlook](https://www.imf.org/en/Publications/WEO), annual average (`PCPIPCH`) and end of period (`PCPIEPCH`)
- Monthly inflation, central bank and independent: [Observatorio Venezolano de Finanzas](https://www.observatoriodefinanzas.org/datos/inflacion-venezuela.csv), via venezuela-in-data
- 2018 inflation figures (central bank, IMF, National Assembly, Steve Hanke): press reports and Wikipedia, one source per row in [inflation_2018_figures.csv](four-inflation-numbers/public/inflation_2018_figures.csv)
- Oil production: [EIA International](https://www.eia.gov/international/data/country/VEN)
- Oil price: [FRED `DCOILBRENTEU`](https://fred.stlouisfed.org/series/DCOILBRENTEU), Brent spot price
- Income and remittances: World Bank, [`NY.GDP.PCAP.KD`](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=VE) and [`BX.TRF.PWKR.CD.DT`](https://data.worldbank.org/indicator/BX.TRF.PWKR.CD.DT?locations=VE)
- People abroad: [UNHCR Refugee Data Finder](https://www.unhcr.org/refugee-statistics/)
- Minimum wage: Gaceta Oficial decrees as reported by the press and law firms, one source per row in [minimum_wage.csv](wage-vs-basket/public/minimum_wage.csv)
- Food basket: CENDAS-FVM Canasta Alimentaria Familiar, from press reports, one source per row in [food_basket_cendas.csv](wage-vs-basket/public/food_basket_cendas.csv)
- Street dollar rate: press and research reports, one source per row in [street_snapshots.csv](street-dollar/public/street_snapshots.csv); exchange-control dates in [fx_timeline.csv](street-dollar/public/fx_timeline.csv)
- Real GDP: [IMF World Economic Outlook](https://www.imf.org/external/datamapper/NGDP_RPCH@WEO) (`NGDP_RPCH`), World Bank [`NY.GDP.MKTP.KD`](https://data.worldbank.org/indicator/NY.GDP.MKTP.KD), and US real GDP from the BEA via [FRED `GDPCA`](https://fred.stlouisfed.org/series/GDPCA)
- Electricity and monthly oil output: [EIA international bulk data](https://www.eia.gov/opendata/bulk/INTL.zip); OPEC Monthly Oil Market Reports, April-July 2019
- Internet connectivity in March 2019: [NetBlocks](https://netblocks.org/reports/slow-recovery-as-venezuela-power-outage-approaches-4th-day-GXADaLBg) reports, typed into [connectivity_march_2019.csv](worse-than-war/public/connectivity_march_2019.csv)
- Corruption cases: court documents and press reports, one source per row in [corruption_ledger.csv](worse-than-war/public/corruption_ledger.csv); [Transparency International CPI](https://www.transparency.org/en/countries/venezuela)
- US crude oil imports from Venezuela: [EIA](https://www.eia.gov/dnav/pet/hist/LeafHandler.ashx?n=PET&s=MCRIMUSVE1&f=M) (`MCRIMUSVE1`, `MCRIMUSVE2`, `MCRIMUS1`, `MCRIMUS2`); US sanctions and licences from the [US Treasury (OFAC)](https://ofac.treasury.gov/sanctions-programs-and-country-information/venezuela-related-sanctions) and the Federal Register, one source per row in [events.csv](oil-customer/public/events.csv)
- Venezuela's gold: [IMF International Liquidity data](https://api.imf.org/external/sdmx/2.1/data/IMF.STA,IL/VEN..?startPeriod=2000) (`GOLD35P_REVS`); [Banco Central de Venezuela](https://www.bcv.org.ve/estadisticas/reservas-internacionales) reserve files; gold imports from Venezuela from [UN Comtrade](https://comtradeplus.un.org/) (HS 7108); UK court judgments and the UN fact-finding mission's report A/HRC/51/CRP.2, one source per row in [events.csv](gold-vault/public/events.csv)
- Venezuelans abroad: [UNHCR Refugee Data Finder](https://www.unhcr.org/refugee-statistics/) (api.unhcr.org) and [R4V](https://www.r4v.info/); remittances, population and income per person from the [World Bank](https://data.worldbank.org/country/venezuela-rb) (`BX.TRF.PWKR.CD.DT`, `SP.POP.TOTL`, `NY.GDP.PCAP.KD`); [V-Dem](https://www.v-dem.net/) liberal democracy index via [Our World in Data](https://ourworldindata.org/grapher/liberal-democracy-index); oil export values from the [OPEC Annual Statistical Bulletin](https://www.opec.org/); reasons for leaving from [ENCOVI (UCAB)](https://www.proyectoencovi.com/) and IOM; Venezuelans in the US from [Pew Research Center](https://www.pewresearch.org/short-reads/2026/01/09/facts-about-venezuelans-in-the-us/)
- Decrees, dates and effects on people: listed with links in each report and its research notes

## Licence

The code (notebook cells, `scripts/`, `pages/` and `.github/`) is under the [MIT licence](LICENSE). The story text, charts and hand-typed data files are under [CC BY 4.0](LICENSE-CC-BY-4.0): reuse them with credit to Rosany Straub and a link to this repository. Data downloaded from the IMF, the World Bank, FRED, the EIA and the other sources above stays under each source's own terms.
