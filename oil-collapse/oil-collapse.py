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
    # The most oil on Earth, and almost none of it pumped

    *A data story about Venezuela's oil, and what its collapse did to Venezuelans, 1973–2026.*

    Venezuela sits on about **303 billion barrels** of proven oil reserves, the largest in the world and roughly 17% of the global total ([EIA](https://www.eia.gov/international/analysis/country/VEN)). In 2013 the oil it pumped was worth about **\$99 billion** a year at world prices. By 2020 it was worth about **\$8 billion**.

    Oil paid for almost everything Venezuela bought abroad: about 96–98% of its exports in 2013 ([Statista](https://www.statista.com/statistics/1241042/venezuela-petroleum-industry-share-exports/)). When the oil money went, income went with it, and then people left. Today about **7.7 million** Venezuelans live abroad.

    This notebook follows that chain in five steps:

    1. **The long view.** Fifty years of production.
    2. **Before the sanctions.** Half of the fall came before the January 2019 sanctions on PDVSA, the state oil company.
    3. **Not just the price.** Output kept falling while the oil price rose.
    4. **From oil to people.** Oil money, then income, then emigration.
    5. **The way back.** How long a recovery would take at today's pace.

    [Open in Colab](https://colab.research.google.com/github/rosyteran/venezuela-data-stories/blob/main/oil-collapse/oil-collapse.ipynb) to run or change it. The data comes from the public [`venezuela-in-data`](https://github.com/rosyteran/venezuela-in-data) project and from FRED.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Setup
    """)


@app.cell
async def _(mo):
    import math
    import sys

    import matplotlib.pyplot as plt
    import pandas as pd

    # In the browser app (WASM), vzdata is not installed: load the wheel published next to this notebook.
    # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
    if "pyodide" in sys.modules:
        import micropip

        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)

    from vzdata.style import LIGHT as T, end_dot, end_label, new_figure, themed

    RAW = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    oil = pd.read_csv(f"{RAW}/oil_production.csv")                     # EIA, crude, thousand barrels a day
    gdp = pd.read_csv(f"{RAW}/gdp_per_capita.csv")                     # World Bank NY.GDP.PCAP.KD, 2015 US$
    abroad = pd.read_csv(f"{RAW}/displaced_abroad_unhcr.csv")          # UNHCR, Venezuelans abroad
    remit = pd.read_csv(f"{RAW}/remittances.csv")                      # World Bank BX.TRF.PWKR.CD.DT, US$
    # Yearly average of FRED DCOILBRENTEU, saved in this repo: FRED blocks browser downloads (no CORS).
    # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
    brent = pd.read_csv(
        "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/oil-collapse/public/brent_annual.csv",
        index_col="year",
    )["brent_usd"]

    kbd = oil.set_index("year")["crude_oil_kbd"]
    gdp_pc = gdp.set_index("year")["gdp_per_capita_2015usd"]
    people = abroad.set_index("year")["total"]
    remittances = remit.set_index("year")["remittances_usd"]
    # Value of a year's output at the Brent price, in US$ billions. An upper bound: see the caveats.
    oil_value = (kbd * 1_000 * brent * 365 / 1e9).dropna()

    print(f"Oil {kbd.index.min()}–{kbd.index.max()}, Brent {brent.index.min()}–{brent.index.max()}, "
          f"GDP {gdp_pc.index.min()}–{gdp_pc.index.max()}, UNHCR {people.index.min()}–{people.index.max()}")
    print(f"Oil value: ${oil_value[2013]:.0f}bn (2013) -> ${oil_value[2020]:.0f}bn (2020) -> ${oil_value[2025]:.0f}bn (2025)")
    return (
        T,
        brent,
        end_dot,
        end_label,
        gdp_pc,
        kbd,
        math,
        new_figure,
        oil_value,
        people,
        plt,
        remittances,
        themed,
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. The long view

    Production fell twice. The first fall, from the 1970s to the mid-1980s, was followed by a recovery in the 1990s, to a peak of about 3.2 million barrels a day in 1997. The second fall, after 2013, is deeper, and it has not recovered.
    """)


@app.cell
def _(T, end_dot, end_label, kbd, new_figure, plt, themed):
    EVENTS = [  # (year, label): see the sources section
        (2014, "Oil price crash"),
        (2017, "US financial\nsanctions"),
        (2019, "Sanctions on\nPDVSA (Jan)"),
        (2022, "Chevron licence\n(Nov)"),
    ]

    def chart_long_run(t=T):
        fig, ax = new_figure(
            "Fifty years of Venezuelan oil",
            "Crude oil production, thousand barrels a day",
            "US Energy Information Administration (EIA), via vzdata",
            t,
        )
        ax.plot(kbd.index, kbd.values, color=t.series[0])
        for i, (year, label) in enumerate(EVENTS):
            ax.axvline(year, color=t.grid, linewidth=1, zorder=0)
            ax.text(year + 0.3, 3500 - i * 330, label, ha="left", va="top", fontsize=8, color=t.text,
                    bbox=dict(facecolor=t.surface, edgecolor="none", pad=1))
        peak = kbd.loc[1990:].idxmax()
        end_dot(ax, peak, kbd[peak], t.series[0], t)
        ax.annotate(f"{peak}: {kbd[peak]:,.0f}", xy=(peak, kbd[peak]), xytext=(-8, 8),
                    textcoords="offset points", ha="right", fontsize=9, color=t.text)
        end_dot(ax, kbd.index[-1], kbd.iloc[-1], t.series[0], t)
        end_label(ax, kbd.index[-1], kbd.iloc[-1], f"{kbd.iloc[-1]:,.0f}\n({kbd.index[-1]})", t)
        ax.set_ylim(0, 3600)
        ax.set_xlim(1971, 2030)
        return fig

    with themed(T):
        fig = chart_long_run()
    plt.close(fig)  # display it once, below
    fig


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **A data caveat.** EIA's values for 2008–2014 are round numbers (2,500, 2,510, 2,410). They look like estimates, not measurements, so read that flat stretch as "about 2.5 million", not as a real plateau.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Half the fall came before the sanctions on PDVSA
    """)


@app.cell
def _(kbd):
    before = kbd[2013] - kbd[2018]
    after = kbd[2018] - kbd[2020]
    print(f"2013 to 2018 (before the January 2019 PDVSA sanctions): {kbd[2013]:,.0f} -> {kbd[2018]:,.0f}, "
          f"down {before:,.0f} ({before / kbd[2013]:.0%})")
    print(f"2018 to 2020 (after them):                              {kbd[2018]:,.0f} -> {kbd[2020]:,.0f}, "
          f"down {after:,.0f} ({after / kbd[2018]:.0%})")
    print(f"Share of the 2013-2020 loss that came before the sanctions: {before / (before + after):.0%}")
    for y in range(2015, 2021):
        print(f"  {y}: {kbd[y]:>6,.0f}  ({kbd[y] / kbd[y - 1] - 1:+.0%} on the year before)")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Production had already fallen by about 40% between 2013 and 2018, before the sanctions on PDVSA in January 2019. That was about half of everything lost between 2013 and 2020. The sanctions then deepened the fall: output dropped by about 40% in 2019 and again in 2020. The EIA lists low prices and mismanagement among the causes of the earlier decline ([EIA, 2018](https://www.eia.gov/todayinenergy/detail.php?id=35312)). OPEC's monthly data show an even sharper drop *within* 2017, of about 28% ([Americas Society/COA](https://as-coa.org/articles/chart-collapse-venezuelas-oil-production)). Annual averages smooth that out.

    How much the 2017 US financial sanctions affected output is debated, so this notebook marks the year without measuring it.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Not just the price: output fell while the price rose
    """)


@app.cell
def _(T, brent, kbd, new_figure, plt, themed):
    def chart_price_vs_output(t=T):
        years = range(2000, kbd.index.max() + 1)
        out, price = (kbd.loc[years], brent.loc[years])
        fig, ax = new_figure("When prices recovered, Venezuela's oil did not", 'Crude production, thousand barrels a day (left), and Brent price, US$ a barrel (right)', 'EIA via vzdata; Brent from FRED (DCOILBRENTEU), yearly average', t)
        ax.plot(out.index, out.values, color=t.series[0])
        ax.set_ylim(0, 3200)
        ax2 = ax.twinx()
        ax2.plot(price.index, price.values, color=t.series[1])
        ax2.set_ylim(0, 128)
        ax2.spines[['top', 'left', 'bottom']].set_visible(False)
        ax.tick_params(axis='y', colors=t.series[0])
        ax2.tick_params(axis='y', colors=t.series[1])
        ax2.grid(False)
        ax.axvspan(2016, 2018, color=t.grid, alpha=0.5, zorder=0)
        ax.text(2015.6, 2700, "Venezuela's output", color=t.series[0], fontsize=10)
        ax2.text(2022, 106, 'Brent price', color=t.series[1], fontsize=10, ha='center')
        return fig
    with themed(T):
        fig_1 = chart_price_vs_output()
    plt.close(fig_1)
    fig_1  # display it once, below


@app.cell
def _(brent, kbd):
    print(f"Brent: ${brent[2016]:.0f} (2016) -> ${brent[2018]:.0f} (2018), up {brent[2018] / brent[2016] - 1:.0%}")
    print(f"Venezuela's output over the same years: {kbd[2016]:,.0f} -> {kbd[2018]:,.0f}, "
          f"down {1 - kbd[2018] / kbd[2016]:.0%}")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The 2014 price crash hit every oil exporter. But in the shaded years, 2016 to 2018, the oil price rose by about 60% and Venezuela's output still fell by about a third. So the fall was not just about price. The EIA points to mismanagement at PDVSA as well as low prices ([EIA, 2018](https://www.eia.gov/todayinenergy/detail.php?id=35312)).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. From oil to people

    This is the core of the story. Three numbers, side by side: the value of the oil Venezuela pumped, the income of the average Venezuelan, and the number of Venezuelans living abroad.
    """)


@app.cell
def _(T, end_dot, gdp_pc, new_figure, oil_value, people, plt, themed):
    def chart_oil_to_people(t=T):
        fig, ax = new_figure('First the oil money went, then income, then people', 'Venezuela, 2005–2026', 'EIA and FRED (oil value at Brent price); World Bank NY.GDP.PCAP.KD; UNHCR. Via vzdata', t)
        ax.remove()
        axs = fig.subplots(1, 3)
        fig.subplots_adjust(left=0.06, right=0.97, wspace=0.32)
        panels = [(oil_value.loc[2005:], 'Oil money\nvalue of output, US$ bn', '{:,.0f}', (2013, 2025), (2020,)), (gdp_pc.loc[2005:], 'Income per person\nGDP per person, 2015 US$', '{:,.0f}', (2013, 2025), (2020,)), (people.loc[2018:] / 1000000.0, 'People abroad\nmillions (UNHCR, from 2018)', '{:.1f}', (2026,), (2018,))]
        for a, (s, title, fmt, above, below) in zip(axs, panels):
            a.plot(s.index, s.values, color=t.series[0])
            a.set_title(title, loc='left', fontsize=10, color=t.text)
            a.set_ylim(0, s.max() * 1.15)
            a.set_xlim(2004, 2027)
            for years, dy, va, sep in ((above, 8, 'bottom', '\n'), (below, -6, 'top', ' ')):
                for y in years:
                    end_dot(a, y, s[y], t.series[0], t)
                    label = fmt.format(s[y]) + (f'\n{y}' if sep == '\n' else f' ({y})')
                    a.annotate(label, xy=(y, s[y]), xytext=(0, dy), textcoords='offset points', ha='center', va=va, fontsize=8, color=t.text)
        return fig
    with themed(T):
        fig_2 = chart_oil_to_people()
    plt.close(fig_2)
    fig_2  # display it once, below


@app.cell
def _(gdp_pc, oil_value, people, remittances):
    low_gdp = gdp_pc.loc[2013:].idxmin()
    print(f"Oil money: ${oil_value[2013]:.0f}bn (2013) -> ${oil_value[2020]:.0f}bn (2020), "
          f"down {1 - oil_value[2020] / oil_value[2013]:.0%}")
    print(f"GDP per person: ${gdp_pc[2013]:,.0f} (2013) -> ${gdp_pc[low_gdp]:,.0f} ({low_gdp}), "
          f"down {1 - gdp_pc[low_gdp] / gdp_pc[2013]:.0%}; {gdp_pc.index[-1]}: ${gdp_pc.iloc[-1]:,.0f}")
    print(f"Lowest GDP per person since {gdp_pc.index.min()}: {gdp_pc.idxmin()}")
    print(f"People abroad (UNHCR): {people[2018] / 1e6:.1f}M (2018) -> {people.iloc[-1] / 1e6:.1f}M ({people.index[-1]})")
    print(f"Remittances {remittances.index[-1]}: ${remittances.iloc[-1] / 1e9:.1f}bn, "
          f"{remittances.iloc[-1] / 1e9 / oil_value[remittances.index[-1]]:.0%} of that year's oil value")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **The chain.** Between 2013 and 2020 the value of Venezuela's oil fell by about 92%. Over the same years, the income of the average Venezuelan fell by about 73%, to about \$1,250 a year in 2015 dollars, the lowest in the World Bank's series, which starts in 1960. And people left: by 2026 UNHCR counted about **7.7 million** Venezuelans abroad.

    The timing lines up: the oil money fell first, from 2014, income followed, and the mass departures came from 2017 on. A chart cannot prove that one caused the next. But a country that earned almost all its dollars from oil lost almost all of those dollars, and the government covered the gap by printing money (see the bolívar story, [Fourteen zeros](../bolivar-14-zeros/bolivar-14-zeros.ipynb)).

    One number shows how far the roles have reversed. In 2025, Venezuelans abroad sent home about **\$4.3 billion** in remittances (World Bank). That is about a sixth of the value of all the oil the country pumped that year, and a major source of dollars for the families who receive it.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. The way back: how long would a recovery take?
    """)


@app.cell
def _(kbd, math):
    growth = (kbd.iloc[-1] / kbd[2020]) ** (1 / (kbd.index[-1] - 2020)) - 1
    def year_reached(target):
        return kbd.index[-1] + math.log(target / kbd.iloc[-1]) / math.log(1 + growth)

    print(f"Output grew {growth:.1%} a year from 2020 ({kbd[2020]:,.0f}) to {kbd.index[-1]} ({kbd.iloc[-1]:,.0f}).")
    print(f"At that pace it would reach its 2013 level ({kbd[2013]:,.0f}) around {year_reached(kbd[2013]):.0f}, "
          f"and its 1997 peak ({kbd[1997]:,.0f}) around {year_reached(kbd[1997]):.0f}.")
    return (growth,)


@app.cell
def _(growth, mo):
    pace = mo.ui.slider(1, 30, value=round(growth * 100), label="Try another growth rate (% a year):", show_value=True)
    pace
    return (pace,)


@app.cell
def _(kbd, math, mo, pace):
    def year_at(target, rate=pace.value / 100):
        return kbd.index[-1] + math.log(target / kbd.iloc[-1]) / math.log(1 + rate)

    mo.md(
        f"At **{pace.value}%** a year, output would get back to its 2013 level around **{year_at(kbd[2013]):.0f}** "
        f"and to its 1997 peak around **{year_at(kbd[1997]):.0f}**."
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Output has grown by about 13% a year since its 2020 low. If that pace held, production would get back to its 2013 level around **2033**, and to its 1997 peak around **2035**. That is a big *if*: growth from a very low base is the easy part, and keeping it up for a decade would likely need large investment in fields and refineries. Treat these years as a yardstick, not a forecast.

    For 2026, sources already disagree. OPEC's secondary sources showed about 830,000 barrels a day in January and just over 1 million in June, while a PDVSA executive claimed 1.2–1.25 million in October ([OilPrice](https://oilprice.com/Energy/Crude-Oil/Venezuelas-Oil-Production-Grows-at-a-Crucial-Time-Despite-Challenges.html); [BOE Report](https://boereport.com/2026/03/25/venezuela-oil-production-has-reached-1-1-mln-bpd-in-march/amp)).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusion: what Venezuela's oil teaches

    1. **Reserves are not income.** Venezuela still has the largest proven reserves on Earth. What paid for food and medicine was oil *pumped and sold*, and that fell by more than four fifths from its 1997 peak to its 2020 low.
    2. **The fall started at home.** Half of the loss came before the sanctions on PDVSA, and output kept falling in 2016–2018 while the oil price rose by about 60%. Sanctions deepened a collapse that was already under way.
    3. **The bill went to people.** When the oil money fell by about 92%, the average Venezuelan's income fell by about 73%, and about 7.7 million people left. Today the money they send home is worth about a sixth of the country's oil.

    Venezuela's problem was never a lack of oil. It was a state that depended on one company for almost all its dollars and could not keep that company working. Barrels can come back faster than people: even at today's growth rate, output would need until about 2033 to return to its 2013 level, and the 7.7 million who left are a separate, slower story.

    ### What to watch next

    - **Output in 2026.** Whether EIA's annual figure lands nearer OPEC's estimate or PDVSA's claim. Re-run this notebook when `vzdata` updates.
    - **Where the oil money goes.** Higher output only helps people if the dollars reach the economy.
    - **Returns.** Whether the UNHCR count of Venezuelans abroad starts to fall. That would be the clearest sign that a recovery is real.

    ## Sources and caveats

    - **Production:** EIA International, crude oil production, thousand barrels a day, downloaded and cleaned by `vzdata`. Values for 2008–2014 look like estimates (see section 1).
    - **Oil value:** production × 365 × the yearly average Brent price (FRED `DCOILBRENTEU`). This is an **upper bound**, not revenue: Venezuela's heavy crude sells below Brent, part of the output is used at home, and joint-venture partners take a share. Use it for the size of the change, not the level.
    - **Income:** World Bank GDP per person, constant 2015 US$ (`NY.GDP.PCAP.KD`). The BCV has published no national accounts since 2018, so recent years are estimates ([IDB](https://publications.iadb.org/en/venezuela-still-upper-middle-income-country-estimating-gni-capita-2015-2021)).
    - **People abroad:** UNHCR refugees, asylum seekers and "other people in need of international protection". That last category starts in 2018 and holds most of the total, so the series is charted from 2018 only. UNHCR's 2026 appeal cites about 7.9 million (not verified).
    - **Remittances:** World Bank personal remittances received (`BX.TRF.PWKR.CD.DT`).
    - **Events:** the 2017 US financial sanctions and the January 2019 PDVSA sanctions are dated from the research notes in `../research_notes/Venezuela data story ideas/oil_gdp_corruption.md`. The exact date of the 2017 order was not confirmed there. The November 2022 Chevron licence and the 2026 figures come from secondary press.
    - **Not yet fact-checked.** Run a fact check, as was done for the bolívar story, before sharing this notebook.
    """)


if __name__ == "__main__":
    app.run()
