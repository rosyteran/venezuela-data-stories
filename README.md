# Venezuela data stories

Data stories about how economic mismanagement changed daily life in Venezuela: money, prices, wages, savings and migration. Each story is a Jupyter notebook. It draws its charts from public data collected by [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data) and cites every number to a source.

| Story | Question | Status |
|---|---|---|
| [Fourteen zeros](bolivar-14-zeros/bolivar-14-zeros.ipynb) | Venezuela removed 14 zeros from the bolívar in 2008, 2018 and 2021. Why did the zeros keep coming back? | Done |
| [More ideas](reports/Venezuela%20data%20story%20ideas.md) | Oil, GDP, poverty, migration, crime and crypto | Researched, not yet written |

## Fourteen zeros

Venezuela cut 3 zeros in 2008, 5 in 2018 and 6 in 2021. One bolívar today equals 10<sup>14</sup> (100 trillion) bolívares from before 2008. Each cut changed the labels on the money. None of them stopped the government from printing it.

![What one US dollar cost in pre-2008 bolívares, 2000 to 2026](bolivar-14-zeros/charts/02-dollar-in-old-bolivares.png)

**Key findings**

- Counted in pre-2008 bolívares, a US dollar cost about 43 trillion times more in November 2026 than at the end of 2007.
- The 2018 cut removed 5 zeros. The official devaluation that launched the new currency added back 1.4 of them in two weeks. Measured from the rate on the day of the cut, all 5 were back in 709 days, by 29 July 2020.
- The 2021 cut removed 6 zeros. 2.3 of them were back by November 2026.
- 1,000,000 bolívares saved at the end of 2007 were worth $466. In November 2026 they were worth about one billionth of a cent.
- By 2021, cash was only about 2–5% of the money supply, according to press reports and Ecoanalítica. People paid in dollars instead: Ecoanalítica found the share of commercial transactions in foreign currency grew from 5% in 2012 to about 66% in 2021.

![Zeros the dollar price added back after the 2018 and 2021 cuts](bolivar-14-zeros/charts/03-zeros-comeback.png)

All six charts are in [`bolivar-14-zeros/charts/`](bolivar-14-zeros/charts/). The full research report, with a source for every number, is in [`reports/`](reports/Bol%C3%ADvar%20redenominations%2014%20zeros.md). Every claim was re-checked in a [fact check](reports/Bol%C3%ADvar%20story%20fact%20check.md), which also lists the few figures that could not be verified.

> [!NOTE]
> The exchange rate is the official rate (FRED series `DEXVZUS`). The street rate was often much higher, so these numbers understate the loss. The comparison with other countries is entered by hand from the research notes.

## What is in this repo

```
bolivar-14-zeros/
  bolivar-14-zeros.ipynb   the data story, with charts and outputs
  charts/                  the six charts as PNG files
reports/                   research reports, one per topic
research_notes/            cited notes behind each report
```

## Run the notebooks

You need [uv](https://docs.astral.sh/uv/). The notebook reads its data from `venezuela-in-data`, so clone both repos into this layout:

```bash
mkdir venezuela && cd venezuela
git clone https://github.com/rosyteran/venezuela-in-data ai-finance-projects/venezuela-in-data
git clone https://github.com/rosyteran/venezuela-data-stories data-stories
cd data-stories/bolivar-14-zeros
uv run --project ../../ai-finance-projects/venezuela-in-data --with jupyter jupyter lab bolivar-14-zeros.ipynb
```

> [!TIP]
> To refresh the data first, run `uv run vzdata all` inside `ai-finance-projects/venezuela-in-data`.

## Sources

- Exchange rate: [FRED `DEXVZUS`](https://fred.stlouisfed.org/series/DEXVZUS), Federal Reserve Bank of St. Louis
- Inflation: [IMF World Economic Outlook](https://www.imf.org/en/Publications/WEO)
- Decrees, dates and effects on people: listed with links in each report and its research notes
