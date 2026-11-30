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
    # Worse than a war

    *Venezuela's economy lost about three quarters of its size between 2013 and 2020, with no war. Where did it go? Follow the money, then the power lines.*
    """)


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/worse-than-war/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    # Saved from the IMF, World Bank and FRED APIs on 30 Nov 2026; every row has its series code and URL.
    gdp = pd.read_csv(f"{HERE}/real_gdp.csv")
    # Typed in by hand from court documents and press reports; every row has its source URL, the quoted passage and a check note.
    ledger = pd.read_csv(f"{HERE}/corruption_ledger.csv")
    # Transparency International's Corruption Perceptions Index (0 = highly corrupt, 100 = very clean), comparable from 2012.
    cpi = pd.read_csv(f"{HERE}/cpi.csv")
    # EIA's international bulk file, read 30 Nov 2026: yearly generation (billion kWh) and installed capacity (GW).
    power = pd.read_csv(f"{HERE}/electricity_eia.csv")
    # Monthly crude output: EIA (one vintage) and OPEC's secondary sources (from its monthly reports).
    oil = pd.read_csv(f"{HERE}/oil_monthly_2019.csv", parse_dates=["month"])
    # NetBlocks readings during the March 2019 blackouts, typed in from its two reports with the quoted passage.
    net = pd.read_csv(f"{HERE}/connectivity_march_2019.csv", parse_dates=["time_utc"])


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
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover or tap a line or bar for exact values.</span>'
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

    return HERE, T, alt, cpi, frame, gdp, ledger, mo, net, oil, pd, power, show, tiles


@app.cell
def _(gdp, pd):
    # Real GDP indexed to 100 in the last year before each collapse ("year 0").
    # IMF series are yearly growth rates, chained here; World Bank and FRED series are levels in constant dollars.
    CASES = [
        # (label, country, measure, year 0, group)
        ("Venezuela (IMF)", "VEN", "growth_pct", 2013, "Venezuela"),
        ("Venezuela (World Bank)", "VEN", "level_usd_2015", 2013, "Venezuela"),
        ("United States, Great Depression", "USA", "level_bn_chained_2017_usd", 1929, "Other"),
        ("Syria, civil war", "SYR", "level_usd_2015", 2010, "Other"),
        ("Libya, civil war", "LBY", "growth_pct", 2010, "Other"),
        ("Yemen, civil war", "YEM", "growth_pct", 2014, "Other"),
        ("Ukraine, Russian invasion", "UKR", "growth_pct", 2021, "Other"),
    ]
    LAST = 2025  # later IMF years are projections


    def index(country, measure, base):
        s = gdp[(gdp["country"] == country) & (gdp["measure"] == measure)].set_index("year")["value"].sort_index()
        if measure == "growth_pct":
            s = (1 + s[s.index > base] / 100).cumprod() * 100
            s.loc[base] = 100.0
            return s.sort_index()
        return s / s.loc[base] * 100


    _parts = []
    for _label, _c, _m, _base, _group in CASES:
        _s = index(_c, _m, _base)
        # The US line stops in 1939, before spending for the Second World War lifted output.
        _s = _s[(_s.index >= _base) & (_s.index <= min(1939 if _c == "USA" else LAST, _base + 12))]
        _parts.append(pd.DataFrame({"case": _label, "group": _group, "year": _s.index, "since": _s.index - _base, "index": _s.round(1).values}))
    idx = pd.concat(_parts, ignore_index=True)
    idx["loss"] = (100 - idx["index"]).round(0)
    idx["text"] = [f"{y}: {i:.0f} ({100 - i:.0f}% below year 0)" if i < 100 else f"{y}: {i:.0f}" for y, i in zip(idx["year"], idx["index"])]


    def at(case, year):
        return idx[(idx["case"] == case) & (idx["year"] == year)]["index"].iloc[0]


    def low(case):
        _r = idx[idx["case"] == case]
        return _r.loc[_r["index"].idxmin()]


    # Check the method before telling the story: the chained IMF growth rates and the World Bank's level series must agree
    # on the size of Venezuela's fall to 2020 within 3 points, and Syria must be the deepest of the war cases.
    assert abs(at("Venezuela (IMF)", 2020) - at("Venezuela (World Bank)", 2020)) < 3
    assert low("Venezuela (IMF)")["index"] < min(low(c)["index"] for c, *_ in CASES[2:])
    return CASES, LAST, at, idx, low


@app.cell
def _(at, low, tiles):
    _ven = at("Venezuela (IMF)", 2020)
    tiles(
        [
            (f"{100 - _ven:.0f}%", "how much smaller Venezuela's economy was in 2020 than in 2013 (IMF)"),
            (f"{100 - at('United States, Great Depression', 1933):.0f}%", "the US economy's fall from 1929 to 1933, the Great Depression"),
            (f"{100 - low('Syria, civil war')['index']:.0f}%", f"Syria's deepest fall in its civil war, by {low('Syria, civil war')['year']} (World Bank)"),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. A collapse the size of a war

    The chart sets each economy to 100 in the last year before its collapse ("year 0") and follows its real output, adjusted for inflation, for up to twelve years. Venezuela's year 0 is 2013. The other lines are the United States in the Great Depression and four economies hit by war.
    """)


@app.cell
def _(LAST, T, alt, frame, idx, pd, show):
    _x = alt.X("since:Q", title="Years after year 0", scale=alt.Scale(domain=[0, 12]), axis=alt.Axis(values=list(range(0, 13, 2))))
    _y = alt.Y("index:Q", title="Real GDP, year 0 = 100", scale=alt.Scale(domain=[0, 140]), axis=alt.Axis(values=[0, 25, 50, 75, 100, 125]))
    _tip = [alt.Tooltip("case:N", title="Economy"), alt.Tooltip("text:N", title="Real GDP")]
    _cols = ["case", "group", "year", "since", "index", "text"]
    _hundred = alt.Chart(pd.DataFrame({"index": [100]})).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="index:Q")
    _others = alt.Chart(idx[idx["group"] == "Other"][_cols]).mark_line(color=T.text_secondary, strokeWidth=1.5, opacity=0.7, point=alt.OverlayMarkDef(size=18, color=T.text_secondary)).encode(
        x=_x, y=_y, detail="case:N", tooltip=_tip
    )
    _imf = idx[idx["case"] == "Venezuela (IMF)"][_cols]
    _wb = idx[idx["case"] == "Venezuela (World Bank)"][_cols]
    _ven = alt.Chart(_imf).mark_line(color=T.series[0], strokeWidth=3.5, point=alt.OverlayMarkDef(size=40, color=T.series[0])).encode(x=_x, y=_y, tooltip=_tip)
    _ven_wb = alt.Chart(_wb).mark_line(color=T.series[0], strokeWidth=1.5, strokeDash=[4, 3]).encode(x=_x, y=_y, tooltip=_tip)
    # Direct labels at the end of each line, in text ink.
    _ends = idx.loc[idx.groupby("case")["since"].idxmax()]
    _ends = _ends[_ends["case"] != "Venezuela (World Bank)"]
    _ends = _ends.assign(label=_ends["case"].str.replace(" (IMF)", f" ({LAST})", regex=False))[["since", "index", "label", "group"]]
    _labels = alt.layer(
        *[
            alt.Chart(_ends[_ends["group"] == g]).mark_text(align="left", dx=6, fontSize=11, fontWeight=w, color=T.text).encode(x=_x, y=_y, text="label:N")
            for g, w in [("Venezuela", 700), ("Other", 400)]
        ]
    )
    fig_index = frame(
        _hundred + _others + _ven_wb + _ven + _labels,
        "Venezuela's economy fell further than in the Great Depression or in four wars",
        "Real GDP, 100 = the last year before each collapse. Thick line: Venezuela, IMF (dashed: World Bank).",
        height=360,
    )
    show(fig_index, "IMF World Economic Outlook (NGDP_RPCH), World Bank (NY.GDP.MKTP.KD), BEA via FRED (GDPCA), read 30 Nov 2026")
    return (fig_index,)


@app.cell
def _(at, low, mo):
    _ven, _wb = at("Venezuela (IMF)", 2020), at("Venezuela (World Bank)", 2020)
    _syr = low("Syria, civil war")
    mo.md(
        rf"""
    By 2020 Venezuela's economy was about **{100 - _ven:.0f}%** smaller than in 2013, on the IMF's growth rates. The World Bank's series gives **{100 - _wb:.0f}%**, and ECLAC, the UN's economic commission for Latin America, gave 74% ([ECLAC](https://repositorio.cepal.org/bitstream/handle/11362/46504/79/PO2020_Venezuela_en.pdf)). The US economy shrank about 26% from 1929 to 1933. Syria, in a civil war, lost about {100 - _syr['index']:.0f}% by {_syr['year']}.

    Venezuela was not at war. Its fall was slower than Libya's or Yemen's in their first year of fighting, but it did not stop: seven years in a row of shrinking output.

    Every Venezuelan figure after 2018 is an estimate. The central bank stopped publishing national accounts that year, so the IMF and the World Bank work from partial data. Figures of 80% or 88% circulate in the press. This story could not trace either to a published IMF series, so it does not use them.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Where some of the money went

    Part of the oil money was stolen. The chart lists the largest cases with a dollar amount in a court document or a prosecutor's statement. The color says how far each case has gone: a guilty plea, a charge with no verdict yet, or a claim made only by Venezuela's government. The amounts measure different things (bribes, laundered funds, alleged damage), so they should not be added up.
    """)


@app.cell
def _(T, alt, frame, ledger, show):
    _status = alt.Scale(domain=["Guilty plea", "Charged, no verdict", "Government claim"], range=[T.series[0], T.series[1], T.text_secondary])
    _cols = ["case", "amount_usd_bn", "measures", "status", "status_detail", "source_name"]
    _data = ledger[_cols].assign(amount_text=[f"${v * 1000:,.0f} million" if v < 1 else f"${v:,.2f}".rstrip("0").rstrip(".") + " billion" for v in ledger["amount_usd_bn"]])
    # An explicit order: a sort by field is dropped when bars and labels are layered.
    _y = alt.Y("case:N", title=None, sort=list(ledger.sort_values("amount_usd_bn", ascending=False)["case"]), axis=alt.Axis(labelLimit=220))
    _x = alt.X("amount_usd_bn:Q", title="US$ billion", scale=alt.Scale(domain=[0, 25]), axis=alt.Axis(values=[0, 5, 10, 15, 20, 25]))
    _tip = [alt.Tooltip("case:N", title="Case"), alt.Tooltip("amount_text:N", title="Amount"), alt.Tooltip("measures:N", title="What it measures"),
            alt.Tooltip("status_detail:N", title="Status"), alt.Tooltip("source_name:N", title="Source")]
    _bars = alt.Chart(_data).mark_bar(height=18).encode(x=_x, y=_y, color=alt.Color("status:N", title=None, scale=_status), tooltip=_tip)
    _text = alt.Chart(_data).mark_text(align="left", dx=4, fontSize=11, color=T.text).encode(x=_x, y=_y, text="amount_text:N")
    fig_ledger = frame(
        _bars + _text,
        "The biggest amounts have no verdict",
        "Largest Venezuelan corruption cases with a dollar figure in a court document or official statement, by legal status in November 2026",
        height=260,
    )
    show(fig_ledger, "US Department of Justice, FinCEN, OCCRP, US ICE, CriptoNoticias, Venezuelanalysis; one source per row in corruption_ledger.csv")
    return (fig_ledger,)


@app.cell
def _(cpi, ledger, mo):
    _r = ledger.set_index("case")
    _cr = _r.loc["PDVSA-Cripto"]
    _first, _last = cpi.iloc[0], cpi.iloc[-1]
    mo.md(
        rf"""
    The cases a court has settled are among the smallest. Alejandro Andrade, the national treasurer, admitted taking more than **$1 billion** in bribes and was sentenced to 10 years in a US prison ([OCCRP]({_r.loc['Alejandro Andrade, national treasurer', 'source_url']})). Odebrecht, the Brazilian builder, admitted paying about **$98 million** in bribes in Venezuela ([plea agreement]({_r.loc['Odebrecht bribes in Venezuela', 'source_url']})).

    The largest figure has no verdict. In the PDVSA-Cripto case, officials at the state oil company and the crypto regulator are accused of handing out oil cargoes that were never paid for. Prosecutors put the damage at **${_cr['amount_usd_bn']:.0f} billion** ([CriptoNoticias]({_cr['source_url']})); an independent estimate by Transparencia Venezuela and Ecoanalítica is $16.96 billion. The trial began in April 2026.

    Transparency International scores countries from 0 (highly corrupt) to 100 (very clean). Venezuela scored **{_first['score']}** in {_first['year']} and **{_last['score']}** in {_last['year']}, 180th of 182 countries ([Transparency International]({_last['source_url']})).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The power plants were built, then left to fail

    Venezuela kept adding power plants on paper while producing less electricity. The chart compares installed capacity, everything that could generate if it all worked, with the average power the grid actually produced each year.
    """)


@app.cell
def _(T, alt, frame, pd, power, show):
    _hours = pd.Series([8784 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 8760 for y in power["year"]])
    # billion kWh / hours = TW; x1000 for GW.
    pw = power.assign(average_gw=(power["net_generation_bn_kwh"] / _hours * 1000).round(2))
    pw["used_pct"] = (pw["average_gw"] / pw["installed_capacity_gw"] * 100).round(0)
    _long = pd.concat(
        [
            pw[["year", "installed_capacity_gw"]].rename(columns={"installed_capacity_gw": "gw"}).assign(what="Installed capacity"),
            pw[["year", "average_gw"]].rename(columns={"average_gw": "gw"}).assign(what="Average power produced"),
        ]
    )
    _long["gw"] = _long["gw"].round(1)
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", values=list(range(2005, 2026, 5))), scale=alt.Scale(domain=[2005, 2025]))
    _y = alt.Y("gw:Q", title="Gigawatts (thousand megawatts)", scale=alt.Scale(domain=[0, 40]))
    _color = alt.Scale(domain=["Installed capacity", "Average power produced"], range=[T.text_secondary, T.series[0]])
    _lines = alt.Chart(_long).mark_line(strokeWidth=3, point=alt.OverlayMarkDef(size=30)).encode(
        x=_x, y=_y, color=alt.Color("what:N", title=None, scale=_color),
        tooltip=[alt.Tooltip("what:N", title="Series"), alt.Tooltip("year:Q", title="Year"), alt.Tooltip("gw:Q", title="Gigawatts", format=".1f")],
    )
    # March 2019: 5,500-6,000 MW generated, said the head of the electrical engineers' association (AFP).
    _claim = alt.Chart(pd.DataFrame({"year": [2019], "lo": [5.5], "hi": [6.0]})).mark_rule(color=T.series[1], strokeWidth=8).encode(x=_x, y="lo:Q", y2="hi:Q")
    _claim_text = alt.Chart(pd.DataFrame({"year": [2019], "gw": [5.75], "t": ["March 2019: 5.5-6 GW\n(engineers' estimate)"]})).mark_text(
        align="left", dx=8, fontSize=11, lineBreak="\n", color=T.text
    ).encode(x=_x, y=_y, text="t:N")
    fig_power = frame(
        _lines + _claim + _claim_text,
        "More power plants, less power",
        "Installed generating capacity and average power produced, Venezuela, 2005-2025, gigawatts",
        height=320,
    )
    show(fig_power, "EIA international data (bulk file INTL.zip), read 30 Nov 2026; March 2019 estimate: Winton Cabas (AVIEM) to AFP via La Patilla")
    return fig_power, pw


@app.cell
def _(mo, pw):
    _p = pw.set_index("year")
    _y13, _y19, _yl = _p.loc[2013], _p.loc[2019], _p.iloc[-1]
    mo.md(
        rf"""
    In 2013 Venezuela's plants produced on average **{_y13['average_gw']:.1f} GW**, about {_y13['used_pct']:.0f}% of what was installed. By 2019 it was **{_y19['average_gw']:.1f} GW**, {_y19['used_pct']:.0f}%, while installed capacity had grown to {_y19['installed_capacity_gw']:.1f} GW. In {_p.index[-1]} it was {_yl['average_gw']:.1f} GW of {_yl['installed_capacity_gw']:.1f} ([EIA](https://www.eia.gov/opendata/bulk/INTL.zip)). Part of the drop is lower demand from a shrinking economy, but the plants also stopped working: Guillermo Ovalles, a former head of the state power company Corpoelec, said in March 2019 that the thermal plants, more than 10,000 MW, were not producing even 25% of their capacity ([EFE via eju.tv](https://eju.tv/?p=1317795)).

    That left the country on one dam. Hydropower made about {_y19['hydro_generation_bn_kwh'] / _y19['net_generation_bn_kwh'] * 100:.0f}% of Venezuela's electricity in 2019 (EIA), most of it from Guri on the Caroní river, sent to the cities along a few high-voltage lines. In March 2019 the head of the electrical engineers' association put the whole system's output at 5,500 to 6,000 MW against 34,000 MW installed ([AFP via La Patilla](https://lapatilla.com/2019/04/01/apagones-indefinidos-el-desolador-escenario-que-se-vislumbra-para-venezuela/)). The point on the chart is that estimate, for the month of the blackouts, not a yearly average.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. March 2019: the lights, the internet and the oil

    On 7 March 2019 at 4:56 pm the power went out across all 23 states, and stayed out in much of the country for days ([EIA](https://www.eia.gov/international/content/analysis/countries_long/venezuela)). Engineers blamed a fire under the 765 kV lines from Guri and years without maintenance; the government blamed US sabotage, without evidence (reports summarized by [Wikipedia](https://en.wikipedia.org/wiki/2019_Venezuelan_blackouts)). More blackouts followed on 25, 29, 30 and 31 March. NetBlocks, which measures internet connectivity, published readings through the month.
    """)


@app.cell
def _(T, alt, frame, net, show):
    _x = alt.X("time_utc:T", title=None, axis=alt.Axis(format="%-d %b", tickCount=8), scale=alt.Scale(domain=["2019-03-07", "2019-04-01"]))
    _y = alt.Y("connectivity_pct:Q", title="Internet connectivity, % of normal", scale=alt.Scale(domain=[0, 100]))
    _data = net[["time_utc", "connectivity_pct", "timing", "quote"]].assign(when=net["time_utc"].dt.strftime("%-d %b, %H:%M UTC"))
    _tip = [alt.Tooltip("when:N", title="Time"), alt.Tooltip("connectivity_pct:Q", title="Connectivity, %"), alt.Tooltip("timing:N", title="Time is"),
            alt.Tooltip("quote:N", title="NetBlocks")]
    _first = _data[_data["time_utc"] < "2019-03-20"]
    _second = _data[_data["time_utc"] >= "2019-03-20"]
    _l1 = alt.Chart(_first).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _l2 = alt.Chart(_second).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _pts = alt.Chart(_data).mark_point(filled=True, size=60, color=T.series[0]).encode(x=_x, y=_y, tooltip=_tip)
    _note = alt.Chart(_data[_data["connectivity_pct"] == 2]).mark_text(align="left", dx=8, dy=4, fontSize=11, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.value("2% connected")
    )
    _gap = alt.Chart(_data[_data["connectivity_pct"] == 63]).mark_text(align="left", dx=8, fontSize=11, color=T.text_secondary).encode(
        x=_x, y=_y, text=alt.value("no readings published until 29 March")
    )
    fig_net = frame(
        _l1 + _l2 + _pts + _note + _gap,
        "Venezuela went dark, and offline",
        "Internet connectivity as a share of normal during the March 2019 blackouts, from NetBlocks' published readings",
        height=300,
    )
    show(fig_net, "NetBlocks reports of 10-12 and 29-31 March 2019 (connectivity_march_2019.csv); some times are approximate")
    return (fig_net,)


@app.cell
def _(T, alt, frame, oil, pd, show):
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=8))
    _y = alt.Y("kb_per_day:Q", title="Crude oil output, thousand barrels a day", scale=alt.Scale(domain=[0, 1500]))
    _data = oil[["month", "source", "kb_per_day", "note"]].assign(label=oil["month"].dt.strftime("%b %Y"))
    _tip = [alt.Tooltip("label:N", title="Month"), alt.Tooltip("source:N", title="Source"), alt.Tooltip("kb_per_day:Q", title="Thousand b/d", format=","),
            alt.Tooltip("note:N", title="Note")]
    _color = alt.Scale(domain=["EIA", "OPEC secondary sources"], range=[T.series[0], T.series[1]])
    _eia = alt.Chart(_data[_data["source"] == "EIA"]).mark_line(strokeWidth=3, point=alt.OverlayMarkDef(size=35)).encode(
        x=_x, y=_y, color=alt.Color("source:N", title=None, scale=_color), tooltip=_tip
    )
    _opec = alt.Chart(_data[_data["source"] != "EIA"]).mark_point(filled=True, size=70, shape="diamond").encode(
        x=_x, y=_y, color=alt.Color("source:N", title=None, scale=_color), tooltip=_tip
    )
    _events = pd.DataFrame({"month": pd.to_datetime(["2019-01-28", "2019-03-07"]), "t": ["US sanctions\non PDVSA", "Blackouts"]})
    _rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="month:T")
    # The two rules are five weeks apart: the sanctions label goes left of its rule, the blackout label right.
    _rule_text = alt.layer(
        *[
            alt.Chart(_events.iloc[[i]]).mark_text(align=a, baseline="top", dx=d, y=6, lineBreak="\n", fontSize=11, color=T.text_secondary).encode(
                x="month:T", text="t:N"
            )
            for i, a, d in [(0, "right", -4), (1, "left", 4)]
        ]
    )
    fig_oil = frame(
        _rules + _rule_text + _eia + _opec,
        "Oil output fell by more than a quarter in two months",
        "Venezuela's crude oil output, October 2018 to December 2019, thousand barrels a day",
        height=300,
    )
    show(fig_oil, "EIA international data (series INTL.57-1-VEN-TBPD.M); OPEC Monthly Oil Market Reports, April-July 2019, table 5-9")
    return (fig_oil,)


@app.cell
def _(mo, oil):
    _e = oil[oil["source"] == "EIA"].set_index("month")["kb_per_day"]
    _o = oil[oil["source"] != "EIA"].set_index("month")["kb_per_day"]
    _jan, _feb, _mar = (_e.loc[f"2019-0{m}-01"] for m in (1, 2, 3))
    mo.md(
        rf"""
    Two blows landed six weeks apart. On 28 January 2019 the US put sanctions on PDVSA, the state oil company, and output fell from **{_jan:,}** to **{_feb:,}** thousand barrels a day in February (EIA). Then the blackouts: March fell to **{_mar:,}**, about {(1 - _mar / _feb) * 100:.0f}% below February. OPEC's count, from tanker tracking and analysts, shows a steeper drop, from {_o.loc['2019-02-01']:,} to {_o.loc['2019-03-01']:,}, about {(1 - _o.loc['2019-03-01'] / _o.loc['2019-02-01']) * 100:.0f}%.

    During the blackout days themselves output fell further. Bloomberg, citing people it did not name, reported that it averaged less than 600,000 barrels a day while the power was out, about half of normal, and 890,000 for the whole month ([MercoPress, republishing Bloomberg](https://en.mercopress.com/2019/04/06/blackouts-hit-venezuela-oil-output-and-clog-orinoco-basin-tar-oil-pipelines)). Output never returned to its January level that year.

    This is the loop at the center of the story. Oil paid for the power plants. Without maintained plants, the power failed. Without power, the pumps, the upgraders that thin Venezuela's heavy crude and the ports stopped, and less oil meant less money for the plants.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. How long back to 2013?
    """)


@app.cell
def _(LAST, at, gdp, mo):
    import math

    _now = at("Venezuela (IMF)", LAST)
    _g = gdp[(gdp["country"] == "VEN") & (gdp["measure"] == "growth_pct") & (gdp["year"] > LAST)].set_index("year")["value"]
    _proj = _now
    for _v in _g:
        _proj *= 1 + _v / 100
    _last_year, _last_rate = int(_g.index.max()), _g.iloc[-1]
    _years = math.log(100 / _proj) / math.log(1 + _last_rate / 100)
    _back = _last_year + math.ceil(_years)
    mo.md(
        rf"""
    The economy has grown since 2021. By {LAST} it was back to about **{_now:.0f}%** of its 2013 size on the IMF's figures. The IMF projects growth of {', '.join(f'{v:g}% in {y}' for y, v in _g.items())}. If growth then held at {_last_rate:g}% a year, the economy would be back to its 2013 size only around **{_back}**.

    The lights have not come back either. The Comité de Afectados por los Apagones, a citizens' group, counted 192,310 power failures from January to November 2022 ([El Diario](https://eldiario.com/2022/12/14/casi-200-000-fallas-electricas-se-han-registrado-en-venezuela-durante-el-ano-2022/)). In the 2025 ENCOVI household survey by the Universidad Católica Andrés Bello, 39% of households said blackouts happened every day and lasted hours (as reported by Infobae).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusions: a collapse without a war

    Venezuela's economy shrank by about three quarters in seven years, more than the US in the Great Depression and more than Syria in its civil war. No army caused it.

    Some of the money was stolen, in cases now counted in billions of dollars, though the largest amounts have no verdict yet. The power plants the oil paid for were left without maintenance. In March 2019 the grid failed, and it took the internet and part of the oil industry down with it.

    The economy is growing again, from a very low base. At the IMF's projected pace it will take until the 2040s to get back to 2013.

    ## Signals to watch

    - The IMF's and the central bank's growth figures, and whether the central bank publishes national accounts again.
    - The PDVSA-Cripto verdict, and Alex Saab's sentencing in Miami.
    - Power failures counted by the Comité de Afectados por los Apagones, and investment in the thermal plants.
    """)


@app.cell
def _(ledger, mo):
    _rows = "\n".join(
        f"| {r['case']} | {r['amount_usd_bn']:g} | {r['measures']} | {r['status']}: {r['status_detail']} | [{r['source_name']}]({r['source_url']}) | {r['check']} |"
        for _, r in ledger.iterrows()
    )
    mo.accordion(
        {
            "All corruption cases in this story": mo.md(
                "| Case | US\\$ billion | What it measures | Status | Source | Check |\n|---|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Sources and method": mo.md(
                r"""
    - **GDP:** IMF World Economic Outlook, real GDP growth (NGDP_RPCH), read from the IMF DataMapper API on 30 November 2026 and chained into an index. IMF figures after 2025 are projections. World Bank real GDP in constant 2015 dollars (NY.GDP.MKTP.KD) for Venezuela and Syria. US real GDP from the Bureau of Economic Analysis via FRED (GDPCA). Each economy is set to 100 in the last year before its collapse: Venezuela 2013, United States 1929, Syria and Libya 2010, Yemen 2014, Ukraine 2021. The notebook stops with an error if the IMF and World Bank disagree by more than 3 points on Venezuela in 2020.
    - **Not used:** claims of an 80% or 88% fall attributed to the IMF (no IMF series found that gives them), and a per-capita comparison in current dollars (it mixes inflation and exchange rates into the fall).
    - **Corruption cases:** typed in by hand into `public/corruption_ledger.csv`, one row per case with the source URL, the quoted passage and a check note. Amounts measure different things and are not added up. Statuses are as of November 2026. Cases with no dollar amount in a primary source (Derwick Associates, the currency-control fraud) are left out.
    - **Corruption score:** Transparency International's Corruption Perceptions Index, 2012-2024 from Our World in Data's copy and 2025 from Transparency International's Venezuela page.
    - **Electricity:** EIA international bulk data: net generation, hydro generation and installed capacity. Average power is yearly generation divided by the hours in the year. It is an average; the peak load is higher.
    - **Internet:** NetBlocks readings typed in from two reports. Where a report gives only a day or an hour count after the 7 March start, the time is approximate, as marked in `public/connectivity_march_2019.csv`.
    - **Oil:** EIA monthly crude including lease condensate (one release, updated 9 November 2026), and OPEC's secondary-source figures from its April-July 2019 monthly reports, read from the Internet Archive. OPEC revises later months (March 2019 went from 732 to 745), so each value says which report it comes from.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
