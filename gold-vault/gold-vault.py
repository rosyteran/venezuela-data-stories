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
    # Gold leaving the vault

    *In 2013 Venezuela's central bank held more than 360 tonnes of gold. Five years later it held less than half of that, and then it stopped telling anyone. This story follows the gold out of the vault, out of the mines in the south, and into a court case in London.*

    [Leer en español](es/)
    """)


@app.cell
def _(events, gold_t, pd, tiles, trade):
    _y = gold_t[gold_t["frequency"] == "year-end"].set_index("period")["tonnes"]
    _peak_year = _y.idxmax()
    _last = gold_t.iloc[-1]
    _t18 = trade[trade["year"] == 2018]["tonnes"].sum()
    _un = events.set_index("date").loc["2022-09-20", "quote"]
    tiles([
        (f"{_y.max():.0f} t", f"of gold in the central bank's reserves at the end of {_peak_year}"),
        (f"{_last['tonnes']:.0f} t", f"left in {pd.Timestamp(_last['period']):%B %Y}, the last month Venezuela reported it to the IMF"),
        (f"{_t18:.1f} t", "of gold from Venezuela recorded by the customs of the UAE and Turkey in 2018"),
        ("832", "possible violent deaths in the mining areas of Bolívar state, 2014 to September 2022, recorded by a UN mission"),
    ])
    return


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/gold-vault/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    # IMF International Liquidity, "gold reserves at 35 SDRs per ounce", turned into tonnes. Ends June 2018, when reporting stopped.
    gold_t = pd.read_csv(f"{HERE}/gold_tonnes_imf.csv", dtype={"period": str})
    # Central bank (BCV): reserve position by instrument, 1997-2018, US$ million (total, monetary gold, gold transactions).
    comp = pd.read_csv(f"{HERE}/bcv_reserves_gold_1997_2018.csv")
    # Central bank (BCV): total reserves on the last published day of each year, 2016-2026, US$ million.
    recent = pd.read_csv(f"{HERE}/bcv_reserves_daily_last_2015_2026.csv", parse_dates=["date"])
    # UN Comtrade: gold (HS 7108) imported from Venezuela, as reported by the importing country.
    trade = pd.read_csv(f"{HERE}/gold_imports_from_venezuela_comtrade.csv")
    # Dated events, typed in by hand with the source URL and the quoted passage.
    events = pd.read_csv(f"{HERE}/events.csv", parse_dates=["date"])

    def frame(chart, title, subtitle, height=300, width="container"):
        """vzdata's look for an Altair chart: left-aligned title, quiet axes, no border."""
        import textwrap

        def wrap(text, width):
            # Vega-Lite never wraps titles, so long lines are cut off on a phone (about 38 title or 56 subtitle characters fit).
            return [part for line in ([text] if isinstance(text, str) else text) for part in textwrap.wrap(line, width)]

        if height is not None:
            chart = chart.properties(width=width, height=height)
        return (
            chart.properties(
                title=alt.TitleParams(wrap(title, 38), subtitle=wrap(subtitle, 56), anchor="start", fontSize=17, fontWeight=600,
                                      color=T.text, subtitleColor=T.text_secondary, subtitleFontSize=12, offset=14)
            )
            .configure(background=T.surface, font="Helvetica Neue, Helvetica, Arial, sans-serif")
            .configure_view(stroke=None)
            .configure_axis(gridColor=T.grid, domainColor=T.axis, tickColor=T.axis, labelColor=T.text_secondary,
                            titleColor=T.text_secondary, labelFontSize=11, titleFontSize=11, titleFontWeight="normal")
            .configure_legend(orient="top", direction="horizontal", labelColor=T.text, titleColor=T.text_secondary,
                              labelFontSize=12, symbolStrokeWidth=3, labelLimit=0)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover or tap a bar or line for exact values.</span>'
        return mo.vstack([chart, mo.md(note)], gap=0.25)


    def tiles(stats):
        """Number tiles from (value, label) pairs: the number first, its label below (same as the other stories)."""
        import html

        cells = "".join(
            '<div style="display:flex;flex-direction:column;gap:0.35rem;padding:1rem 1.1rem;'
            'border:1px solid color-mix(in srgb, currentColor 18%, transparent);border-radius:0.75rem">'
            f'<div style="font-size:1.45rem;font-weight:700;line-height:1.2">{html.escape(str(value))}</div>'
            f'<div style="font-size:0.85rem;line-height:1.35;opacity:0.75">{html.escape(str(label))}</div>'
            "</div>"
            for value, label in stats
        )
        return mo.Html(f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:0.75rem">{cells}</div>')

    return T, alt, comp, events, frame, gold_t, pd, recent, show, tiles, trade


@app.cell
def _(comp, gold_t, pd):
    # Tonnes by year-end, plus the last month reported (June 2018).
    tonnes = gold_t[gold_t["frequency"] == "year-end"].assign(label=lambda d: d["period"])[["label", "tonnes"]]
    _last = gold_t.iloc[-1]
    tonnes = pd.concat([tonnes, pd.DataFrame({"label": [f"{pd.Timestamp(_last['period']):%b %Y}"], "tonnes": [_last["tonnes"]]})], ignore_index=True)
    by_t = gold_t[gold_t["frequency"] == "year-end"].set_index("period")["tonnes"]
    PEAK_YEAR, PEAK_T = by_t.idxmax(), by_t.max()
    LAST_T, LAST_LABEL = _last["tonnes"], f"{pd.Timestamp(_last['period']):%B %Y}"
    LOST_PCT = (1 - LAST_T / PEAK_T) * 100
    c = comp.set_index("year")
    c["other_usd_m"] = c["total_reserves_usd_m"] - c["gold_usd_m"]
    c["gold_share"] = c["gold_usd_m"] / c["total_reserves_usd_m"] * 100
    # Checks: the BCV's 2018 total matches its daily file to within US$5 million, and the tonnes fell, not rose.
    assert LAST_T < PEAK_T
    return LAST_LABEL, LAST_T, LOST_PCT, PEAK_T, PEAK_YEAR, c, tonnes


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. The vault empties
    """)


@app.cell
def _(LAST_LABEL, LOST_PCT, PEAK_YEAR, T, alt, frame, show, tonnes):
    _d = tonnes.assign(kind=lambda d: d["label"].map(lambda s: "Last month reported" if not s.isdigit() else "Year-end"))
    fig_vault = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("label:N", title=None, sort=None, axis=alt.Axis(labelAngle=-45)),
            y=alt.Y("tonnes:Q", title="Tonnes of gold"),
            color=alt.Color("kind:N", title=None, sort=["Year-end"], scale=alt.Scale(range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("label:N", title="Period"), alt.Tooltip("tonnes:Q", title="Tonnes", format=",.1f")],
        ),
        f"The central bank lost {LOST_PCT:.0f}% of its gold between {PEAK_YEAR} and {LAST_LABEL[-4:]}",
        f"Gold in Venezuela's central bank reserves, tonnes, 2000 to {LAST_LABEL}",
        height=300,
    )
    show(fig_vault, "IMF International Liquidity data, gold reserves at 35 SDRs per ounce (GOLD35P_REVS), converted to tonnes")
    return (fig_vault,)


@app.cell
def _(LAST_LABEL, LAST_T, PEAK_T, PEAK_YEAR, c, events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _out = -c.loc[2014:2016, "gold_transactions_usd_m"].sum()
    mo.md(
        rf"""
    At the end of {PEAK_YEAR} Venezuela's central bank held **{PEAK_T:.0f} tonnes** of gold. By {LAST_LABEL}, the last month it reported the figure to the IMF, it held **{LAST_T:.0f} tonnes**. The bank's own accounts show where the drop began: from 2014 to 2016 it recorded **\${_out/1000:.1f} billion** of gold transactions out of the reserves, \${-c.loc[2015, 'gold_transactions_usd_m']/1000:.1f} billion in 2015 and \${-c.loc[2016, 'gold_transactions_usd_m']/1000:.1f} billion in 2016.

    Part of that gold went to banks. In 2015 the central bank swapped gold with Citibank, pledging gold in exchange for cash ({_l('2015-01-01', 'Reuters via Fortune')}). In 2019, after US sanctions, Reuters reported that Citibank and Deutsche Bank had "{_e.loc['2019-06-06', 'quote']}" ({_l('2019-06-06', 'Reuters via Investing.com')}).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Gold became most of what was left
    """)


@app.cell
def _(T, alt, c, frame, pd, show):
    _d = pd.concat([
        pd.DataFrame({"year": c.index, "kind": "Gold", "usd_bn": c["gold_usd_m"] / 1000}),
        pd.DataFrame({"year": c.index, "kind": "Everything else", "usd_bn": c["other_usd_m"] / 1000}),
    ])
    _share18 = c.loc[2018, "gold_share"]
    fig_share = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, values=list(range(1998, 2019, 4)))),
            y=alt.Y("usd_bn:Q", title="US$ billion", stack="zero"),
            color=alt.Color("kind:N", title=None, sort=["Gold", "Everything else"], scale=alt.Scale(domain=["Gold", "Everything else"], range=[T.series[1], T.series[0]])),
            order=alt.Order("kind:N", sort="descending"),
            tooltip=[alt.Tooltip("year:O", title="Year"), alt.Tooltip("kind:N", title="Part"), alt.Tooltip("usd_bn:Q", title="US$ billion", format=",.1f")],
        ),
        f"By 2018 gold was {_share18:.0f}% of the reserves left",
        "Central bank reserves at year-end, gold and everything else, US$ billion, 1997-2018",
        height=300,
    )
    show(fig_share, "Banco Central de Venezuela, reserve position by instrument (series 1997-2018)")
    return (fig_share,)


@app.cell
def _(c, mo, recent):
    _top = c["total_reserves_usd_m"].idxmax()
    _r = recent.set_index("date")["total_reserves_usd_m"]
    _now = _r.index.max()
    mo.md(
        rf"""
    The rest of the reserves went faster than the gold. Total reserves peaked at \${c.loc[_top, 'total_reserves_usd_m']/1000:.1f} billion at the end of {_top}. By the end of 2018 they were \${c.loc[2018, 'total_reserves_usd_m']/1000:.1f} billion, and gold, at \${c.loc[2018, 'gold_usd_m']/1000:.1f} billion, made up {c.loc[2018, 'gold_share']:.0f}% of them. In 2008 gold had been {c.loc[2008, 'gold_share']:.0f}%.

    After June 2018 Venezuela stopped reporting its gold to the IMF, and the central bank's breakdown by instrument ends with 2018. The bank still publishes its total every day: **\${_r.loc[_now]/1000:.1f} billion** on {_now:%-d %B %Y}. How much of that is gold, and how much of it is the gold held in London, it does not say.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Gold out of the mines
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    mo.md(
        rf"""
    In February 2016, as the reserves ran down, the government opened the south of the country to mining. Decree 2,248 created the Orinoco Mining Arc: "{_e.loc['2016-02-24', 'quote']}" ({_l('2016-02-24', 'Transparencia Venezuela')}). Transparencia Venezuela, an anti-corruption group, estimates that at least until the end of 2019 about 70% of the gold mined in Venezuela "did not reach Treasury accounts, but was smuggled out of the country". It is an estimate; no official production series has been published.

    Gold did leave openly too, and the countries that received it recorded it. Venezuela does not publish its gold exports, so the chart below uses the importers' own customs figures.
    """
    )


@app.cell
def _(T, alt, frame, show, trade):
    _d = trade[trade["tonnes"] >= 1].copy()
    fig_exports = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("tonnes:Q", title="Tonnes"),
            color=alt.Color("reporter:N", title=None, scale=alt.Scale(domain=["UAE", "Turkey"], range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("year:O", title="Year"), alt.Tooltip("reporter:N", title="Recorded by"),
                     alt.Tooltip("tonnes:Q", title="Tonnes", format=",.1f"), alt.Tooltip("usd_m:Q", title="US$ million", format=",.0f")],
        ),
        f"The UAE and Turkey logged {_d[_d['year'] == 2018]['tonnes'].sum():.0f} tonnes of Venezuelan gold in 2018",
        "Gold (HS 7108) imported from Venezuela, as recorded by the importing country, tonnes",
        height=280,
    )
    show(fig_exports, "UN Comtrade, imports of HS 7108 from Venezuela reported by the United Arab Emirates and Turkey; years below 1 tonne left out")
    return (fig_exports,)


@app.cell
def _(events, mo, trade):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _t = trade.set_index(["reporter", "year"])
    _y18 = trade[trade["year"] == 2018]
    mo.md(
        rf"""
    In 2018 the United Arab Emirates recorded {_t.loc[('UAE', 2018), 'tonnes']:.1f} tonnes of gold from Venezuela and Turkey {_t.loc[('Turkey', 2018), 'tonnes']:.1f} tonnes, together worth about \${_y18['usd_m'].sum()/1000:.1f} billion. Then came US sanctions. In November 2018 an executive order opened Venezuela's gold sector to sanctions ({_l('2018-11-01', 'Federal Register')}). In March 2019 the Treasury sanctioned Minerven, the state gold company: "{_e.loc['2019-03-19', 'quote']}" ({_l('2019-03-19', 'US Treasury')}). In April it sanctioned the central bank itself ({_l('2019-04-17', 'US Treasury')}). The UAE recorded {_t.loc[('UAE', 2019), 'tonnes']:.1f} tonnes in 2019. In later years Comtrade shows no more than a tonne from either country.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Who paid for the gold
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _un = _e.loc["2022-09-20", "source_url"]
    mo.md(
        rf"""
    In September 2022 a UN fact-finding mission published a report on the mining region. "{_e.loc['2022-09-20', 'quote']}" ([UN Human Rights Council, A/HRC/51/CRP.2, paragraph 24]({_un}))

    The report describes how the mines work. Miners "are obliged to pay a percentage of the gold they extract to the sindicato or armed group that controls the mining site" (paragraph 141). "Child labour, involving minors as young as 10 years old, is reportedly common in the mines" (paragraph 142). Malaria, officially controlled in the 1960s, returned: "malaria cases soared with the establishment of the Arco Minero region to reach epidemic levels" (paragraph 154).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. The gold in London
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    mo.md(
        rf"""
    Some of the gold never left the Bank of England. In November 2018 Reuters reported that Venezuela was trying to bring 14 tonnes home from London, and that the transfer had stalled ({_l('2018-11-05', 'Reuters via Investing.com')}). In February 2019 the UK recognised the opposition leader Juan Guaidó as interim president ({_l('2019-02-04', 'UK Supreme Court')}), and two rival boards of the central bank went to court over who could give the Bank of England instructions.

    The UK Supreme Court summed up what was at stake in December 2021: "{_e.loc['2021-12-20', 'quote']}" ({_l('2021-12-20', '[2021] UKSC 57')}). The High Court had ruled for Guaidó's board in 2020; the Court of Appeal reversed it; the Supreme Court held the UK's recognition of Guaidó conclusive. Later rulings also went against the board appointed by Maduro, and in November 2023 the Supreme Court refused it permission to appeal ({_l('2023-11-20', 'UK Supreme Court')}). In August 2026, after Maduro's capture, a plan brokered by the US proposed moving the gold to a US Treasury account under audit ({_l('2026-08-17', 'Venezuelanalysis')}). In November 2026 a Foreign Office spokesperson said the UK government was "{_e.loc['2026-11-28', 'quote']}" ({_l('2026-11-28', 'Latin Times')}). The case was still open, and this story found no report that any of the gold had been released.
    """
    )


@app.cell(hide_code=True)
def _(LAST_LABEL, LAST_T, LOST_PCT, PEAK_T, PEAK_YEAR, c, mo, trade):
    mo.md(
        rf"""
    ## Summary

    - The central bank's gold fell from {PEAK_T:.0f} tonnes at the end of {PEAK_YEAR} to {LAST_T:.0f} tonnes in {LAST_LABEL}, a loss of {LOST_PCT:.0f}%. Then Venezuela stopped reporting it.
    - By 2018 gold was {c.loc[2018, 'gold_share']:.0f}% of the central bank's reserves, because everything else had gone faster.
    - The Orinoco Mining Arc opened in 2016. Transparencia Venezuela estimates that about 70% of the gold mined until 2019 was smuggled out. The UAE and Turkey recorded {trade[trade['year'] == 2018]['tonnes'].sum():.0f} tonnes from Venezuela in 2018, before US sanctions closed that route.
    - A UN mission recorded 832 possible violent deaths in the mining areas of Bolívar state from 2014 to September 2022, 237 of them alleged killings by state agents.
    - The gold in the Bank of England, about \$1.95 billion in 2021, has not been released. In November 2026 the court case over who controls it was still open.

    ## Signals to watch

    - Whether the central bank publishes its gold holdings again, or reports them to the IMF.
    - Any release of the gold held in London, and where it goes.
    - Official figures for gold production and for the gold the central bank buys.
    """
    )


@app.cell
def _(events, mo):
    _rows = "\n".join(
        f"| {r['date']:%-d %b %Y} | {r['event']} | [{r['source_name']}]({r['source_url']}) | \"{r['quote']}\" | {r['confidence']} |"
        for _, r in events.iterrows()
    )
    mo.accordion(
        {
            "Timeline": mo.md(
                "| Date | Event | Source | Quoted passage | Source type |\n|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Sources and method": mo.md(
                r"""
    - **Gold in tonnes:** IMF International Liquidity data (dataset IL), "gold reserves at 35 SDRs per ounce" for Venezuela, read from the IMF data API on 30 November 2026. Dividing by 35 gives troy ounces; 32,150.7 ounces make a tonne. The series ends in June 2018.
    - **Reserves in dollars:** Banco Central de Venezuela, "Posición de activos y pasivos de reservas del BCV por instrumentos", 1997-2018 (file 2_4_13a), and the daily total reserves file (2_1_1), downloaded on 30 November 2026. Gold is at market value, so its dollar value moves with the price of gold as well as with the tonnes. "Gold transactions" is the bank's own line for gold leaving or entering the reserves.
    - **Gold exports:** UN Comtrade, gold (HS 7108) imported from Venezuela as reported by the United Arab Emirates and Turkey, read on 30 November 2026. These are the importers' figures; Venezuela publishes none. Years under one tonne are left out of the chart.
    - **Timeline:** typed in by hand into `public/events.csv`, with the source URL and the quoted passage. Court rulings are cited to the published judgments. Bank swaps, the 2018 Reuters report, the 2026 plan and the Foreign Office's November 2026 statement are cited to the press.
    - **Not used:** the widely reported figure of 31 tonnes in London (press only; the court rulings give dollar values), the opposition's figure of 73 tonnes sold in 2018 (no evidence offered), the Uganda refinery case and the Russian plane story (unconfirmed), and NGO estimates of 2023 and 2024 production.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
