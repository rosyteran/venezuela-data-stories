import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Fourteen zeros: how Venezuela erased its currency three times, and why the zeros kept coming back

    *A data story about the bolívar, 2007–2026.*

    In 2007, a Venezuelan who saved **1,000,000 bolívares** held about **US\$466**. By November 2026, the same savings are worth about **US\$0.00000000001**. That is about one billionth of a cent.

    Nobody stole the money. The government removed zeros from the currency three times, in 2008, 2018 and 2021. That made **14 zeros** in all. Each cut was meant to make prices readable again. Each time, inflation brought the zeros back.

    This notebook tells that story in five charts:

    1. **The cuts.** Three cuts in 13 years, each bigger than the last.
    2. **The dollar.** What one US dollar cost, in the bolívares of 2007.
    3. **The comeback.** How fast the removed zeros came back after each cut.
    4. **The people.** What happened to savings, wages, pensions and cash.
    5. **The world.** How Venezuela compares with Germany, Hungary and Zimbabwe, and what the collapse did to its neighbours.

    The exchange-rate and inflation data come from the `vzdata` pipeline in `ai-finance-projects/venezuela-in-data`. This notebook only reads its tables. The other facts are cited where they appear, and the full list of sources is at the end.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Setup

    This cell loads the processed tables from `vzdata` and its chart style, so these charts match the project README.

    Run the notebook from this folder:

    ```bash
    uv run --project ../../ai-finance-projects/venezuela-in-data --with jupyter jupyter lab
    ```
    """)


@app.cell
async def _(mo):
    import math
    import sys

    import matplotlib.dates as mdates
    import matplotlib.pyplot as plt
    import pandas as pd
    from matplotlib.ticker import FixedLocator, FuncFormatter, NullFormatter

    # In the browser app (WASM), vzdata is not installed: load the wheel published next to this notebook.
    # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
    if "pyodide" in sys.modules:
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)

    from vzdata import charts as vzcharts
    from vzdata.style import LIGHT as T, end_dot, end_label, new_figure, themed
    from vzdata.transform import FRED_2008_REBASE, REDENOMINATIONS, detect_redenominations

    # The data comes from the public vzdata repo on GitHub, so the notebook runs the same locally and in a browser.
    # Locally refreshed data shows up here only after it is pushed to GitHub.
    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data"
    fx = pd.read_csv(f"{VZ}/processed/bolivar_per_dollar_daily.csv", parse_dates=["date"])
    imf = pd.read_csv(f"{VZ}/processed/inflation_annual_imf.csv")
    retrieved = pd.read_csv(f"{VZ}/raw/RETRIEVED.txt", header=None).iloc[0, 0]

    print(f"Exchange rate: {fx['date'].min():%d %b %Y} to {fx['date'].max():%d %b %Y}, {len(fx):,} days")
    print(f"IMF inflation: {imf['year'].min()}-{imf['year'].max()}; data retrieved {retrieved}")
    return (
        FRED_2008_REBASE,
        FixedLocator,
        FuncFormatter,
        NullFormatter,
        REDENOMINATIONS,
        T,
        detect_redenominations,
        end_dot,
        end_label,
        fx,
        imf,
        math,
        mdates,
        new_figure,
        pd,
        themed,
        vzcharts,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Check: do the cuts really add up to 14 zeros?

    The Federal Reserve series (FRED `DEXVZUS`) already quotes pre-2008 rates in the 2008 currency, so `vzdata` multiplies them by 1,000. That is the 2008 cut, 3 zeros. The 2018 and 2021 cuts show up in the data as one-day drops of the rate by a factor of 100,000 and 1,000,000. `detect_redenominations` finds them.

    If the story's headline number is right, the three factors multiply to 10<sup>14</sup>.
    """)


@app.cell
def _(FRED_2008_REBASE, REDENOMINATIONS, detect_redenominations, fx, math):
    detected = detect_redenominations(fx.set_index('date')['rate_reported'])
    for date, _zeros in detected:
        print(f'{date:%d %b %Y}: {_zeros} zeros removed (found in the data)')
    total_zeros = round(math.log10(FRED_2008_REBASE)) + sum((z for _, z in detected))
    factor_today = fx['rate_old_bolivares'].iloc[-1] / fx['rate_reported'].iloc[-1]
    assert [z for _, z in detected] == [5, 6], detected
    assert total_zeros == 14 == sum((z for _, z in REDENOMINATIONS))
    assert math.isclose(factor_today, 100000000000000.0, rel_tol=1e-09), factor_today
    print(f'Total: {total_zeros} zeros. One bolívar today = {factor_today:.0e} bolívares of 2007.')
    return detected, total_zeros


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The data confirms the headline: **3 + 5 + 6 = 14 zeros.** One bolívar today equals 100,000,000,000,000 (100 trillion) bolívares of 2007.

    The data finds the 2021 cut on **4 October 2021**, the first trading day after the cut took effect on Friday 1 October.

    | Cut | Date it took effect | Old → new | New currency |
    |---|---|---|---|
    | 1 | 1 January 2008 | 1,000 → 1 | *bolívar fuerte* ("strong bolívar") |
    | 2 | 20 August 2018 | 100,000 → 1 | *bolívar soberano* ("sovereign bolívar") |
    | 3 | 1 October 2021 | 1,000,000 → 1 | *bolívar digital* (informal name; the decree calls it a "new monetary expression" and keeps the Bs. symbol) |

    **How each cut worked.** In each case the government announced the cut weeks or months in advance by decree in the *Gaceta Oficial*. Shops had to show prices in both currencies for a while, and old and new notes circulated together. Notes from the research (sources in `research_notes/`):

    - **2008.** First announced by President Chávez on 15 February 2007. Decree 5.229 was published on 6 March 2007 (Gaceta Oficial 38.638). New notes ran from Bs.F 2 to Bs.F 100. At the official rate of 2.15 Bs.F per dollar, the Bs.F 100 note was worth about \$46.50 at launch (my calculation).
    - **2018.** In March 2018 the government decreed a cut of only three zeros (Decree 3.332, Gaceta Oficial 41.366), postponed it twice, and on 25 July replaced it with a five-zero cut. The five-zero cut is Decree 3.548 (Gaceta Oficial 41.446). That is why some outlets say "three zeros" for 2018, and others count "eight zeros" by 2021 (3 + 5). On the same weekend, the bolívar was devalued by about 95–96%, to about 60 per dollar, and pegged to the government's cryptocurrency, the Petro (1 Petro = 3,600 Bs.S).
    - **2021.** Announced 5 August 2021 (Decree 4.553, Gaceta Oficial 42.185). Dual pricing began on 1 September 2021.

    **Notes worth less than their paper.** The largest note before the 2018 cut, Bs.F 100,000, was worth about \$2.42 at the street rate when it was announced in November 2017 ([Bloomberg](https://www.bloomberg.com/news/articles/2017-11-02/new-100-000-bolivar-note-worth-2-42-now-coming-to-venezuela)). In March 2021 the new Bs.S 1,000,000 note was worth about \$0.52. By 2016 notes of Bs. 20 and below cost more to print than they were worth, and Venezuela imported banknotes by the planeload, mostly printed abroad. These printing figures come from secondary press. See the research notes before you reuse them.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. The cuts: three in 13 years, each bigger than the last

    The first cut waited ten years for the second. The third came only three years after that, and it was the biggest.
    """)


@app.cell
def _(REDENOMINATIONS, T, end_dot, fx, mdates, new_figure, pd, themed):
    def chart_cumulative_zeros(t=T):
        fig, ax = new_figure(
            "Each cut was bigger, and came sooner",
            "Zeros removed from the bolívar, cumulative",
            "Venezuelan redenomination laws (dates as used by vzdata)",
            t,
        )
        dates = [pd.Timestamp("2006-01-01")] + [d for d, _ in REDENOMINATIONS] + [fx["date"].max()]
        totals = [0]
        for _, z in REDENOMINATIONS:
            totals.append(totals[-1] + z)
        totals.append(totals[-1])
        ax.step(dates, totals, where="post", color=t.series[0])
        for (d, z), total in zip(REDENOMINATIONS, totals[1:]):
            end_dot(ax, d, total, t.series[0], t)
            ax.annotate(f"{d:%b %Y}: −{z} zeros\n(total {total})", xy=(d, total), xytext=(-10, 6),
                        textcoords="offset points", ha="right", va="bottom", fontsize=10, color=t.text)
        ax.set_ylim(0, 16)
        ax.set_yticks([0, 3, 8, 14])
        ax.xaxis.set_major_locator(mdates.YearLocator(4))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
        return fig


    with themed(T):
        _fig = chart_cumulative_zeros()
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. The dollar: 43 trillion times more expensive

    This chart comes from `vzdata`, and it is the README's chart 04. It shows the official price of one US dollar, restated in the bolívares of 2007, so the three cuts do not hide the rise. Each gridline is 1,000 times the one below.
    """)


@app.cell
def _(T, fx, themed, vzcharts):
    first, last = fx.iloc[0], fx.iloc[-1]
    y2007 = fx[fx["date"].dt.year == 2007]["rate_old_bolivares"].iloc[-1]
    rise = last["rate_old_bolivares"] / y2007
    print(f"End of 2007: {y2007:,.0f} bolívares per dollar")
    print(f"{last['date']:%d %b %Y}: {last['rate_old_bolivares']:.3g} bolívares of 2007 per dollar "
          f"(= {last['rate_reported']:,.2f} bolívares digitales)")
    print(f"The dollar became {rise:.3g} times more expensive ({vzcharts.big_number(rise)} times)")

    with themed(T):
        _fig = vzcharts.bolivar_per_dollar(fx, T)
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    At the end of 2007 a dollar cost about 2,150 bolívares, at a rate the government fixed. By November 2026 it cost about 92 quadrillion bolívares of 2007. That is about 916 of today's bolívares digitales.

    One caveat: until February 2018 the official rate was set by the government, and it hid most of the fall. The street (parallel) rate was much higher, so the real collapse started years before this line shows it.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The comeback: how fast the zeros returned

    Removing zeros changes the units, not the economy. If the central bank keeps printing money, prices and the dollar keep rising, and the "new" currency fills up with zeros again.

    This chart measures that directly. On the day of each cut, it starts at zero. Then it counts how many zeros the dollar price has added back since that day. When the line reaches the number of zeros that were removed, the cut has been undone.

    The 2008 cut is left out. The official rate was frozen by the government from 2008 to 2018, so it says nothing about market prices.
    """)


@app.cell
def _(detected, fx, math, pd):
    rate = fx.set_index('date')['rate_reported']
    comeback = {}
    cut_dates = [d for d, _ in detected] + [None]
    for (cut_date, _zeros), next_cut in zip(detected, cut_dates[1:]):
        after = rate.loc[cut_date:next_cut - pd.Timedelta(days=1)] if next_cut else rate.loc[cut_date:]  # Stop each line the day before the next cut, which would reset it.
        s = pd.Series((after / after.iloc[0]).apply(math.log10).values, index=(after.index - cut_date).days, name=f'{cut_date:%Y}')
        comeback[cut_date] = (s, _zeros)
        full = s[s >= _zeros]
        if len(full):
            print(f'{cut_date:%Y} cut: all {_zeros} zeros back after {full.index[0]:,} days ({cut_date + pd.Timedelta(days=int(full.index[0])):%d %b %Y})')
        else:
            print(f'{cut_date:%Y} cut: {s.iloc[-1]:.1f} of {_zeros} zeros back after {s.index[-1]:,} days')
    cut2018 = detected[0][0]
    s18 = comeback[cut2018][0]
    print(f'2018 cut: {s18[s18.index <= 14].iloc[-1]:.1f} zeros back within two weeks (the devaluation that came with the cut)')
    return (comeback,)


@app.cell
def _(T, comeback, end_dot, end_label, new_figure, themed):
    def chart_comeback(t=T):
        fig, ax = new_figure(
            "The zeros came back",
            "Zeros the dollar price added back after each cut (log₁₀ of the rate ÷ the rate on the day of the cut)",
            "FRED series DEXVZUS via vzdata; cut dates detected in the data",
            t,
        )
        for i, (cut_date, (s, zeros)) in enumerate(comeback.items()):
            color = t.series[i]
            ax.plot(s.index, s.values, color=color)
            ax.axhline(zeros, color=t.axis, linewidth=1, linestyle=(0, (2, 2)), zorder=0)
            ax.text(0, zeros + 0.08, f"{cut_date:%Y} cut removed {zeros} zeros", fontsize=9,
                    color=t.text_secondary, va="bottom")
            full = s[s >= zeros]
            if len(full):
                x = full.index[0]
                end_dot(ax, x, zeros, color, t)
                end_label(ax, x, zeros - 0.35, f"{cut_date:%Y} cut undone\nafter {x} days", t)
                end_label(ax, s.index[-1], s.iloc[-1], f"{cut_date:%Y} cut,\nuntil the next cut", t)
            else:
                end_dot(ax, s.index[-1], s.iloc[-1], color, t)
                end_label(ax, s.index[-1], s.iloc[-1], f"{cut_date:%Y} cut:\n{s.iloc[-1]:.1f} of {zeros}\nzeros back", t)
        ax.set_xlabel("Days since the cut")
        ax.set_ylabel("Zeros added back")
        ax.set_ylim(0, 7)
        return fig


    with themed(T):
        _fig = chart_comeback()
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The 2018 cut was swallowed twice. On the day of the cut, the old rate of 248,210 bolívares per dollar became **2.48** sovereign bolívares. The next day the government devalued the new currency by about 95%, to **59.85** per dollar. That devaluation alone brought back more than a zero within two weeks ([Bloomberg, 18 Aug 2018](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)). Inflation did the rest. Measured from the rate on the day of the cut (2.48), all five zeros were back in **709 days**: on 29 July 2020 a dollar cost 248,210 again, the same number as the day before the cut. Measured from the devalued rate of 59.85, about 3.7 zeros were back after two years and about 4.8 by September 2021, just before the next cut. The chart uses the rate on the day of the cut.

    The 2021 cut is slower. Five years later, a bit more than two of its six zeros are back. Inflation fell from hyperinflation to "only" a few hundred percent a year, so the zeros return more slowly, but they are still returning.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Why the zeros came back: inflation

    The IMF's annual inflation series shows what each cut was up against. The 2008 cut came with inflation at about 30% a year. The 2018 cut came in the middle of hyperinflation. The 2021 cut came as hyperinflation was ending, but prices still rose by more than 1,500% that year.
    """)


@app.cell
def _(
    FuncFormatter,
    NullFormatter,
    REDENOMINATIONS,
    T,
    end_dot,
    imf,
    new_figure,
    themed,
    vzcharts,
):
    def chart_inflation_cuts(t=T):
        fig, ax = new_figure(
            "Every cut came during high inflation",
            "Average consumer price inflation per year, % (log scale). Dashed: IMF projection",
            "IMF World Economic Outlook (DataMapper, series PCPIPCH) via vzdata",
            t,
        )
        actual = imf[~imf["is_projection"]]
        proj = imf[imf["year"] >= actual["year"].max()]
        ax.plot(actual["year"], actual["inflation_pct"], color=t.series[0])
        ax.plot(proj["year"], proj["inflation_pct"], color=t.series[0], linestyle=(0, (2, 2)))
        ax.set_yscale("log")
        ax.yaxis.set_minor_formatter(NullFormatter())
        ax.yaxis.set_major_formatter(FuncFormatter(vzcharts.percent_log))
        for d, z in REDENOMINATIONS:
            y = imf.loc[imf["year"] == d.year, "inflation_pct"].iloc[0]
            end_dot(ax, d.year, y, t.series[1], t)
            ax.annotate(f"{d.year} cut (−{z} zeros)\ninflation {y:,.0f}%", xy=(d.year, y),
                        xytext=(10, 4) if d.year == 2021 else (-8, 14),
                        textcoords="offset points", ha="left" if d.year == 2021 else "right",
                        fontsize=9, color=t.text)
        ax.set_xlim(1999, imf["year"].max() + 1)
        return fig


    with themed(T):
        _fig = chart_inflation_cuts()
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sources disagree on how bad 2018 was.** The IMF's current series gives about 65,000% for 2018. The central bank (BCV) reported 130,060%, the opposition-led National Assembly about 1.7 million%, and an early IMF estimate 929,790% ([Wikipedia, Hyperinflation in Venezuela](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), a secondary source that collects all of them). The BCV published no inflation data from 2016 to 2018, and released it only in May 2019. Whichever source you trust, prices rose by tens of thousands of percent in one year.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. The people: savings, wages, pensions and cash

    Removing zeros changes only the numbers printed on notes. Inflation, which caused the zeros, wiped out everything people held in bolívares.

    ### Savings

    This chart follows 1,000,000 bolívares saved at the end of 2007, kept as cash or in a bank account with no interest, and converted to dollars at the official rate.
    """)


@app.cell
def _(
    FixedLocator,
    FuncFormatter,
    NullFormatter,
    T,
    end_dot,
    end_label,
    fx,
    new_figure,
    themed,
):
    SAVED = 1_000_000  # bolívares of 2007
    savings = fx[fx["date"] >= "2007-12-31"].assign(usd=lambda d: SAVED / d["rate_old_bolivares"])
    start, end = savings.iloc[0], savings.iloc[-1]
    print(f"{start['date']:%d %b %Y}: US${start['usd']:,.0f}")
    for year in (2013, 2016, 2018, 2021):
        row = savings[savings["date"].dt.year == year].iloc[-1]
        print(f"{row['date']:%d %b %Y}: US${row['usd']:.2g}")
    print(f"{end['date']:%d %b %Y}: US${end['usd']:.2g}")

    # To have one dollar today, you would have needed this many bolívares in 2007, worth this many dollars then:
    needed = end["rate_old_bolivares"]
    print(f"To hold US$1 today you needed {needed:.3g} bolívares in 2007 = US${needed / start['rate_old_bolivares']:.3g} at 2007 rates")


    def money_label(x, _pos=None):
        if x >= 1:
            return f"${x:,.0f}"
        cents = x * 100
        if cents >= 1:
            return f"{cents:,.0f}¢"
        return f"1/{1 / cents:,.0f} of 1¢"


    def chart_savings(t=T):
        fig, ax = new_figure(
            "What 1,000,000 bolívares saved in 2007 is worth",
            "US dollars, at the official exchange rate (log scale: each gridline is 1,000× smaller)",
            "FRED series DEXVZUS via vzdata; no interest assumed",
            t,
        )
        fig.subplots_adjust(left=0.2)
        ax.plot(savings["date"], savings["usd"], color=t.series[0])
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(FixedLocator([10.0**k for k in range(3, -13, -3)]))
        ax.yaxis.set_minor_formatter(NullFormatter())
        ax.yaxis.set_major_formatter(FuncFormatter(money_label))
        end_dot(ax, start["date"], start["usd"], t.series[0], t)
        ax.annotate(f"{start['date']:%Y}: ${start['usd']:,.0f}", xy=(start["date"], start["usd"]),
                    xytext=(8, 6), textcoords="offset points", fontsize=10, color=t.text)
        end_dot(ax, end["date"], end["usd"], t.series[0], t)
        end_label(ax, end["date"], end["usd"], f"{end['date']:%Y}: about\n1/{1 / (end['usd'] * 100):,.0f}\nof 1¢", t)
        return fig


    with themed(T):
        _fig = chart_savings()
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    A saver who held **US\$466** in bolívares in 2007 holds about **one billionth of a cent** today. To have **one dollar** in 2026, you would have needed to save about 92 quadrillion bolívares in 2007. At 2007 rates, that was about **43 trillion dollars**.

    The official rate makes these figures, if anything, too kind. For most of the 2010s, people could only buy dollars on the street, at a far higher price.

    ### Wages and pensions

    | When | Pay | In US dollars | Source |
    |---|---|---|---|
    | Sep 2017 | Bs. 150,000 a month, one motorcycle messenger's pay (not the minimum wage) | about \$5.55, at about Bs. 27,000 per dollar | [Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/) |
    | Sep 2018, after the 2018 cut | Bs.S 1,800 a month | about \$28–30 (official rate) | [Bloomberg](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation) |
    | Jan 2019 | Bs.S 18,000 minimum wage | about \$6 (parallel rate) | [UPI](https://www.upi.com/Top_News/World-News/2019/01/15/Maduro-raises-minimum-wage-in-Venezuela-to-6-per-month/9171547575404/) |
    | Jun 2021, before the 2021 cut | Bs.S 10,000,000 "integral" minimum income (7,000,000 wage + 3,000,000 food bonus), from 1 May 2021 | about \$3.30–3.54, depending on the rate | [Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/); [EFE via Chilevisión](https://www.chilevision.cl/noticias/internacional/venezuela-aumenta-el-salario-minimo-integral-en-17778-y-lo-ubica-en-10-millones-de-bolivares-equivalen-a-us-354/) |
    | Mar 2022 to today | Bs. 130 base wage, frozen | about \$30 then, under \$0.50 in Apr 2026 | [Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026) |
    | From 30 Apr 2026 | "integral" minimum income, paid as bonuses (base wage still Bs. 130) | \$240, up from about \$190 | [El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/); [Infobae](https://www.infobae.com/venezuela/2026/05/05/venezuela-aplaza-de-nuevo-la-reforma-salarial-el-aumento-a-240-dolares-ira-en-bonos-no-en-salario/) |

    The base wage still exists, but almost nobody lives on it. Income now comes as bonuses fixed in dollars, and those bonuses **do not count toward pensions, severance or holiday pay** ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    Pensions are tied to the base wage. In April 2026 the state pension was **130 bolívares, about \$0.30 a month**, plus a bonus of about \$58 ([Latin Times](https://www.latintimes.com/inflation-devastates-venezuelas-elderly-monthly-pensions-become-worthless-596519)). A charity for the elderly estimates that a pensioner needs \$450–500 a month for food alone (same source). A family food basket costs more than \$570 a month ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    ### Cash: from too many notes to no notes

    - **Weighing money.** By October 2016 the largest note was worth less than 10 US cents. Shops began weighing stacks of notes instead of counting them ([Bloomberg headline](https://www.bloomberg.com/news/articles/2016-10-31/tired-of-counting-piles-of-cash-venezuelans-start-weighing-them)).
    - **ATM queues.** In September 2017 the ATM withdrawal limit was Bs. 20,000, under one US dollar, and people queued for hours at banks for cash ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - **Notes worth less than paper.** In 2019, artisans in Colombia wove handbags from up to 1,200 old notes and sold them to tourists for about \$12. The notes in them were worth far less than the bag ([Al Jazeera, Dec 2019](https://www.aljazeera.com/economy/2019/12/24/venezuelas-currency-worth-more-as-craft-paper-than-as-money)).
    - **Bread by the stack.** Just before the 2021 cut, one loaf of bread cost seven 1,000,000-bolívar notes ([Al Jazeera, Oct 2021](https://www.aljazeera.com/economy/2021/10/1/venezuela-introduces-new-currency-drops-six-zeros)).
    - **Cash disappears.** By 2021 physical cash was only about **2–5% of the money supply**, according to press reports and the consultancy Ecoanalítica. Al Jazeera reported 2% in March 2021, down from 7% a few years earlier ([Al Jazeera, Mar 2021](https://www.aljazeera.com/economy/2021/3/15/cashless-venezuela-maduro-pushes-for-digital-money-amid-shortage); [El Diario, Feb 2021](https://eldiario.com/2021/02/13/no-hay-bolivar-venezuela-operaciones/)).

    ### People stopped using the bolívar

    When a currency loses value this fast, people stop using it. In 2012, about **5%** of commercial transactions in Venezuela were in foreign currency. By 2021 it was about **66%**, according to the consultancy Ecoanalítica ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/)). Its later surveys found 53% in May 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/06/09/en-venezuela-circulan-us4825-millones-en-efectivo-mientras-aumentan-transacciones-en-divisas/)) and 45% in February 2024 ([La Patilla](https://lapatilla.com/2024/03/20/dolarizacion-en-venezuela-el-45-de-las-transacciones-en-el-pais-son-en-divisas-segun-estudio/)). All four figures are Ecoanalítica's: the share of sampled transactions in about ten cities paid in foreign currency, by count, not by value. The 2012 figure comes from a single secondary source. The samples change between surveys, so they are listed here as points and not drawn as one trend. In May 2023 Ecoanalítica estimated about **\$4.8 billion in US dollar notes** circulating in Venezuela, against the equivalent of \$1.3 billion in bolívar notes (Bloomberg Línea, same article).

    People with dollars from remittances, tips or exports got by. People paid only in bolívares, such as pensioners and public employees, did not.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. The world: how 14 zeros compare

    Venezuela is not the worst case in history. Zimbabwe removed 25 zeros in three cuts, and Hungary in 1946 ended with a ratio of about 4 × 10<sup>29</sup> old pengő per forint. But Venezuela removed more zeros than Germany in 1923.
    """)


@app.cell
def _(T, new_figure, pd, themed, total_zeros):
    # Hand-entered from the research notes. Source: Wikipedia "Redenomination" (secondary), Zimbabwe
    # confirmed by Wikipedia "Hyperinflation in Zimbabwe". Hungary's 4e29 is a theoretical ratio.
    zeros_by_country = pd.DataFrame(
        [
            ("Hungary (1946)", 29.6, "1 cut, theoretical ratio"),
            ("Zimbabwe (2006–09)", 25, "3 cuts"),
            ("Venezuela (2008–21)", 14, "3 cuts"),
            ("Germany (1923)", 12, "1 cut"),
            ("Argentina (1983–92)", 11, "3 cuts"),
            ("Peru (1985–91)", 9, "2 cuts"),
            ("Turkey (2005)", 6, "1 cut"),
            ("Bolivia (1987)", 6, "1 cut"),
            ("Ghana (2007)", 4, "1 cut"),
        ],
        columns=["country", "zeros", "note"],
    )
    assert zeros_by_country.loc[zeros_by_country["country"].str.startswith("Venezuela"), "zeros"].item() == total_zeros


    def chart_world(t=T):
        fig, ax = new_figure(
            "Venezuela's 14 zeros among selected currency cuts",
            "Zeros removed through redenominations. Not shown: Brazil (about 12, 1986–94), Yugoslavia",
            "Wikipedia, \"Redenomination\" and \"Hyperinflation in Zimbabwe\" (secondary sources)",
            t,
        )
        fig.subplots_adjust(left=0.24)
        df = zeros_by_country.iloc[::-1]
        colors = [t.series[1] if c.startswith("Venezuela") else t.series[0] for c in df["country"]]
        ax.barh(df["country"], df["zeros"], color=colors, height=0.65)
        for y, (z, note) in enumerate(zip(df["zeros"], df["note"])):
            ax.text(z + 0.4, y, f"{z:g}  ({note})", va="center", fontsize=9, color=t.text)
        ax.grid(axis="y", visible=False)
        ax.grid(axis="x", visible=True)
        ax.set_xlim(0, 38)
        ax.tick_params(axis="y", labelcolor=t.text)
        return fig


    with themed(T):
        _fig = chart_world()
    _fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Zeros measure how long inflation lasted, not how intense it was.** By peak monthly inflation, Venezuela was far from the extremes. In the Hanke–Krus table of world hyperinflations ([2012 edition, PDF](https://www.bcci.bg/resources/files/hanke-krus-hyperinflation-table.pdf)), prices at the worst moment doubled in:

    | Episode | Peak month | Peak monthly inflation | Prices double every |
    |---|---|---|---|
    | Hungary | Jul 1946 | 4.19 × 10<sup>16</sup> % | 15 hours |
    | Zimbabwe | Nov 2008 | 7.96 × 10<sup>10</sup> % | 24.7 hours |
    | Yugoslavia | Jan 1994 | 313,000,000 % | 1.4 days |
    | Germany | Oct 1923 | 29,500 % | 3.7 days |
    | Peru | Aug 1990 | 397 % | 13.1 days |
    | Argentina | Jul 1989 | 197 % | 19.4 days |
    | Bolivia | Feb 1985 | 183 % | 20.3 days |
    | **Venezuela** | **Sep 2018** | **233 %** (National Assembly) | **about 17 days** (my calculation) |

    Venezuela's row is not in the 2012 table. Its peak comes from the National Assembly's index, via a secondary source ([Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela)), and the doubling time is calculated in the next cell. The economist Steve Hanke ranked Venezuela's episode 23rd of 58 for severity, based on its peak in mid-2018, but among the longest: 29 months and counting when he wrote in 2019 ([Cato](https://www.cato.org/articles/venezuelas-hyperinflation-29-months-counting); snippet only, page not fetched). Venezuela's was a long, grinding hyperinflation, not a short explosion.
    """)


@app.cell
def _(math):
    # Doubling time for a constant monthly rate r: ln 2 / ln(1 + r), in months (30-day months, as Hanke-Krus use).
    peak_monthly = 2.33
    days = 30 * math.log(2) / math.log(1 + peak_monthly)
    print(f"At {peak_monthly:.0%} a month, prices double every {days:.1f} days")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Why other cuts worked and Venezuela's did not

    Removing zeros has worked elsewhere, but only **after** inflation was brought under control:

    - **Turkey, 2005.** Turkey removed six zeros after an IMF-backed program, signed in 2002, had cut inflation from rates often above 60% in the 1990s to about 9% by late 2004 ([NPR, May 2005](https://www.npr.org/2005/05/05/4632069/turkey-to-drop-currency-zeros-to-battle-inflation)). The new lira kept its value for years.
    - **Brazil, 1994.** The *Plano Real* first introduced a temporary unit tied to the dollar, the URV, alongside a fiscal clean-up, and only then launched the new currency. Monthly inflation fell from 47% in June 1994 to under 2% by December ([Wikipedia, Plano Real](https://en.wikipedia.org/wiki/Plano_Real); [FGV IBRE](https://blogdoibre.fgv.br/posts/25-anos-do-plano-real)).

    In this notebook's reading, none of Venezuela's cuts came with a stabilisation plan like Turkey's or Brazil's, and money printing kept financing government spending. The economist José Manuel Puente told Reuters in 2021 that the zeros "being removed today will soon return" ([Reuters via Yahoo](https://www.yahoo.com/news/venezuela-subtract-six-zeros-currency-110646118.html)). Chart 3 shows they did.

    ### What it did to the neighbours

    - **The largest displacement crisis in the Americas.** About **7.9 million** Venezuelans live abroad, and more than 6.9 million of them are in 17 Latin American and Caribbean countries (the UNHCR series in `vzdata` counts 7.73 million for 2026; [UNHCR Global Appeal 2026, PDF](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)). Colombia alone hosted about 2.9 million in 2023 and gave ten-year protection status to more than 1.9 million ([UNHCR 2024 summary, PDF](https://www.unhcr.org/sites/default/files/2025-06/Venezuela%20GR2024%20Situation%20Summary%20FINAL%20v3.pdf)). The World Bank put US\$1.6 billion into Colombia's response ([World Bank](https://www.worldbank.org/en/results/2021/10/31/supporting-colombian-host-communities-and-venezuelan-migrants-during-the-covid-19-pandemic)).
    - **A border economy built on worthless notes.** In Cúcuta, the Colombian city where most people cross the border, migrants wove purses, wallets and sculptures from 800–1,000 old bolívar notes per item and sold them on the street ([Inquirer/AP](https://newsinfo.inquirer.net/971338/venezuelans-recycle-worthless-bolivar-bills-into-crafts); [Time](https://time.com/5265941/venezuelan-migrants-bolivares-banknotes/)).
    - **Smuggling.** Subsidised gasoline cost about 5 US cents a gallon in Venezuela, against \$4.36 in Colombia in 2014, so fuel and goods were smuggled across the border on a large scale ([Christian Science Monitor](https://m.csmonitor.com/World/Americas/2014/0509/As-cost-of-Venezuelan-goods-go-up-Colombian-smugglers-feel-the-pinch)).
    - **Default.** In November 2017 Venezuela announced it would restructure its debt and then missed bond payments, and S&P declared a default ([Fortune/Reuters](https://fortune.com/2017/11/21/venezuela-debt-restructure-maduro-default/)). The IMF froze relations in 2019 over which government to recognise ([Bloomberg](https://www.bloomberg.com/news/articles/2019-04-10/imf-freezes-venezuela-funds-as-members-debate-who-s-president)). They were reported restored in April 2026 ([IMF FAQ](https://www.imf.org/en/countries/ven/faq-imf-reengagement-with-venezuela); date not verified).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## What the 14 zeros teach

    1. **Zeros are a symptom.** Each cut removed zeros from the notes but not the cause, which was a government paying its bills by printing money. Measured from the rate on the day of the 2018 cut, all five zeros were back in 709 days. Measured from the devalued rate, about 4.8 were back by September 2021.
    2. **The cost fell on people who held bolívares.** Savings, pensions and wages paid in bolívares were wiped out. People with access to dollars got by, so the collapse also widened inequality.
    3. **Fix inflation first, then cut zeros.** Turkey and Brazil show that a new currency holds its value only when it follows a real stabilisation.

    **Where things stand (November 2026).** The 2021 bolívar has lost a bit more than two of its six zeros. The IMF projects inflation of about 470% for 2026 (dashed line in the inflation chart). Unless that changes, this notebook's view is that a fourth cut is likely.

    ### What to watch next

    - The dollar rate in `vzdata`: run `uv run vzdata all` in `venezuela-in-data` and re-run this notebook. Chart 3 updates on its own.
    - Whether the BCV keeps publishing monthly inflation. Gaps in the data have come before every crisis.
    - Whether any new currency plan comes with a fiscal plan. That is what decided the outcome in Turkey and Brazil.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Sources and caveats

    **Data (read from `vzdata`):** FRED series `DEXVZUS` (Federal Reserve Bank of St. Louis), official bolívar per US dollar rate. IMF World Economic Outlook, series `PCPIPCH`, annual inflation. Both are downloaded and cleaned by `ai-finance-projects/venezuela-in-data`. See its README for details.

    **Caveats:**
    - **Official rate.** Every dollar value here uses the official rate. Until 2018 the government fixed it, and the street rate was much higher, so these figures understate how fast bolívares lost value before 2018.
    - **Inflation sources disagree.** BCV (130,060%), IMF and National Assembly (about 1.7 million %) figures for 2018 differ by more than an order of magnitude. The chart uses the IMF WEO series as downloaded by `vzdata` on 2026-11-28 (65,374% for 2018, an annual average). Older IMF vintages differ widely: the October 2018 WEO projected 1.37 million %. The BCV and National Assembly figures are December over December.
    - **Secondary and snippet-only sources.** Several numbers come from news articles or Wikipedia rather than primary documents. Some came from search snippets because the page could not be fetched, for example the Bloomberg 2016 headline, the Cato rankings, the UNHCR and Colombia migration figures, the 2014 gasoline prices and the 2012 foreign-currency share. Check them against the original before republishing.
    - **Hand-entered comparisons.** The zeros-by-country chart uses ratios from Wikipedia's "Redenomination" page. Germany's total counts the single 1923 cut. Argentina and Peru are sums of their cuts.
    - **Research notes.** The full notes with every URL are in `../research_notes/Bolívar redenominations 14 zeros/`.
    - **Fact check.** Every claim was re-checked on 29 November 2026. The results and remaining open items are in `../reports/Bolívar story fact check.md`.
    """)


if __name__ == "__main__":
    app.run()
