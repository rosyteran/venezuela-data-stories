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

    *After 2013 the value of the oil Venezuela pumped fell by more than 90%, GDP per person fell by almost three quarters, and millions of Venezuelans left. Data, 1973-2026.*

    [Leer en español](es/)
    """)


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import math
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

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
    last_year = int(kbd.index[-1])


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
            .configure_header(labelColor=T.text, labelFontSize=13, labelFontWeight=600, labelAnchor="start", labelAlign="left", title=None)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover or tap for exact values.</span>'
        return mo.vstack([chart, mo.md(note)], gap=0.25)


    def tiles(stats):
        """Number tiles from (value, label) pairs: the number first, its label below.

        Built by hand rather than with mo.stat: mo.stat draws its card inside a shadow root, so
        tiles in one row cannot be made the same height, and it always puts the label first.
        Colors follow the page's text color, so the tiles work in light and dark mode.
        """
        import html

        cells = "".join(
            '<div style="display:flex;flex-direction:column;gap:0.35rem;padding:1rem 1.1rem;'
            'border:1px solid color-mix(in srgb, currentColor 18%, transparent);border-radius:0.75rem">'
            f'<div style="font-size:1.45rem;font-weight:700;line-height:1.2">{html.escape(str(value))}</div>'
            f'<div style="font-size:0.85rem;line-height:1.35;opacity:0.75">{html.escape(str(label))}</div>'
            "</div>"
            for value, label in stats
        )
        # Grid rows stretch every tile to the tallest one; tiles wrap onto new rows on a phone.
        return mo.Html(f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(10rem,1fr));gap:0.75rem">{cells}</div>')


    def hover_rule(data, x, field, tooltip):
        """A vertical rule that follows the pointer and carries the tooltip (Altair's standard multi-line tooltip)."""
        pick = alt.selection_point(fields=[field], nearest=True, on="pointerover", empty=False, clear="pointerout")
        rule = alt.Chart(data).mark_rule(color=T.axis, strokeWidth=1).encode(
            x=x, opacity=alt.condition(pick, alt.value(1), alt.value(0)), tooltip=tooltip
        ).add_params(pick)
        return rule, pick

    return (
        T,
        alt,
        brent,
        frame,
        gdp_pc,
        hover_rule,
        kbd,
        last_year,
        math,
        oil_value,
        pd,
        people,
        remittances,
        show,
        tiles,
    )


@app.cell
def _(gdp_pc, mo, oil_value, people, tiles):
    low_gdp = int(gdp_pc.loc[2013:].idxmin())
    oil_drop = 1 - oil_value[2020] / oil_value[2013]
    gdp_drop = 1 - gdp_pc[low_gdp] / gdp_pc[2013]
    tiles(
        [
            ("303 billion barrels", "proven reserves in 2023, the largest in the world"),
            (f"${oil_value[2013]:.0f}bn → ${oil_value[2020]:.0f}bn", "oil value, 2013 → 2020"),
            (f"−{gdp_drop:.0%}", f"GDP per person, 2013 → {low_gdp}"),
            (f"{people.iloc[-1] / 1e6:.1f} million", f"Venezuelans abroad, {int(people.index[-1])}"),
        ]
    )
    return gdp_drop, low_gdp, oil_drop


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Venezuela sits on about **303 billion barrels** of proven oil reserves (2023), the largest in the world and roughly 17% of the global total ([US Energy Information Administration, EIA](https://www.eia.gov/international/analysis/country/VEN)). Oil was almost all of what the country sold abroad: nearly 96% of its exports in 2013 ([Statista](https://www.statista.com/statistics/1241042/venezuela-petroleum-industry-share-exports/)).

    "GDP per person" is the World Bank's gross domestic product divided by the population, in 2015 dollars: the usual stand-in for average income.

    "Oil value", in the second tile above, is the oil Venezuela pumped, priced at the Brent price, the world benchmark price for crude oil. Section 4 explains why it is an upper bound on revenue.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Fifty years of oil, and two collapses

    The first fall, from the 1970s to the mid-1980s, was followed by a recovery in the 1990s. The second fall, after 2013, is deeper, and it has not recovered. The chart marks four events, including the January 2019 US sanctions on PDVSA, the state oil company.
    """)


@app.cell
def _(T, alt, frame, hover_rule, kbd, last_year, pd, show):
    _df = kbd.reset_index().rename(columns={"crude_oil_kbd": "kbd"})
    _df["text"] = _df["kbd"].map(lambda v: f"{v:,.0f} thousand barrels a day")
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=alt.Scale(domain=[1972, last_year + 1]))
    _y = alt.Y("kbd:Q", title="Thousand barrels a day", scale=alt.Scale(domain=[0, 3900]), axis=alt.Axis(format=",.0f"))
    _area = alt.Chart(_df).mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}).encode(x=_x, y=_y)
    _events = pd.DataFrame(
        [  # see the sources section
            {"year": 2014, "label": "2014: oil price crash", "y": 8},
            {"year": 2017, "label": "2017: US financial sanctions", "y": 26},
            {"year": 2019, "label": "Jan 2019: sanctions on PDVSA", "y": 44},
            {"year": 2022, "label": "Nov 2022: US licence for Chevron", "y": 62},
        ]
    )
    _event_rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="year:Q")
    _event_text = alt.Chart(_events).mark_text(align="right", dx=-4, fontSize=11, color=T.text_secondary).encode(
        x="year:Q", y=alt.Y("y:Q", scale=None), text="label:N"
    )
    _peak = int(kbd.loc[1990:].idxmax())
    _marks = pd.DataFrame(
        [{"year": _peak, "kbd": kbd[_peak], "label": f"{_peak} peak: {kbd[_peak]:,.0f}"},
         {"year": 2020, "kbd": kbd[2020], "label": f"2020: {kbd[2020]:,.0f}"},
         {"year": last_year, "kbd": kbd.iloc[-1], "label": f"{last_year}: {kbd.iloc[-1]:,.0f}"}]
    )
    _mark_dots = alt.Chart(_marks).mark_point(filled=True, size=90, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _mark_text = alt.Chart(_marks.iloc[[0]]).mark_text(align="right", dx=-8, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text="label:N"
    ) + alt.Chart(_marks.iloc[[1, 2]]).mark_text(align="center", dy=18, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    _rule, _pick = hover_rule(_df, _x, "year", [alt.Tooltip("year:Q", title="Year"), alt.Tooltip("text:N", title="Crude oil output")])
    _dot = alt.Chart(_df).mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_long = frame(
        _area + _event_rules + _event_text + _mark_dots + _mark_text + _rule + _dot,
        "Venezuela's oil output has fallen twice since 1973",
        "Crude oil production, thousand barrels a day",
        height=330,
    )
    show(fig_long, "US Energy Information Administration (EIA) via vzdata")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. The fall began before the PDVSA sanctions
    """)


@app.cell
def _(T, alt, frame, kbd, show):
    before = kbd[2013] - kbd[2018]
    after = kbd[2018] - kbd[2020]
    share_before = before / (before + after)

    _df = kbd.loc[2010:].reset_index().rename(columns={"crude_oil_kbd": "kbd"})
    _df["period"] = ["Before the Jan 2019 PDVSA sanctions" if y <= 2018 else "After the sanctions" for y in _df["year"]]
    _df["change"] = (kbd / kbd.shift() - 1).loc[2010:].map(lambda v: f"{v:+.0%} on the year before").values
    _df["text"] = _df["kbd"].map(lambda v: f"{v:,.0f} thousand barrels a day")
    _x = alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, labelExpr="datum.value % 2 == 0 ? datum.value : ''"))
    _y = alt.Y("kbd:Q", title="Thousand barrels a day", scale=alt.Scale(domain=[0, 3000]), axis=alt.Axis(format=",.0f"))
    _bars = alt.Chart(_df).mark_bar(cornerRadiusEnd=4).encode(
        x=_x, y=_y,
        color=alt.Color("period:N", title=None, scale=alt.Scale(domain=["Before the Jan 2019 PDVSA sanctions", "After the sanctions"], range=[T.series[0], T.series[1]])),
        tooltip=[alt.Tooltip("year:O", title="Year"), alt.Tooltip("text:N", title="Output"), alt.Tooltip("change:N", title="Change")],
    )
    _labels = alt.Chart(_df[_df["year"].isin([2013, 2018, 2020])]).mark_text(dy=-8, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("kbd:Q", format=",.0f")
    )
    fig_sanctions = frame(
        _bars + _labels,
        [f"{share_before:.0%} of the 2013-2020 fall came", "before the sanctions on PDVSA"],
        "Crude oil production per year, thousand barrels a day",
        height=300,
    )
    show(fig_sanctions, "EIA via vzdata")
    return before, share_before


@app.cell
def _(before, brent, kbd, mo, share_before):
    mo.md(
        rf"""
    From 2013 to 2018, before the sanctions on PDVSA in January 2019, production fell from {kbd[2013]:,.0f} to {kbd[2018]:,.0f} thousand barrels a day, down **{before / kbd[2013]:.0%}** (the 2013 figure is an EIA estimate; see Sources and caveats). That fall was **{share_before:.0%}**, just over half, of everything lost between 2013 and 2020. The 2013-2018 years include the 2017 US financial sanctions. After the PDVSA sanctions output fell faster: by {1 - kbd[2019] / kbd[2018]:.0%} in 2019 and {1 - kbd[2020] / kbd[2019]:.0%} in 2020. Those years had other shocks too. In 2020 the COVID-19 pandemic cut world demand for oil and Brent averaged \${brent[2020]:.0f} a barrel, against \${brent[2018]:.0f} in 2018. This data cannot separate the effect of the sanctions from those shocks.

    The chart in section 1 marks the 2017 US financial sanctions and does not measure their effect on output.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Output fell while the oil price rose

    The Brent price and Venezuela's output are in different units, so this chart shows each line as a share of its 2013 level, the last year before the price crash. A value of 50 means half the 2013 level.
    """)


@app.cell
def _(T, alt, brent, frame, hover_rule, kbd, last_year, pd, show):
    price_rise = brent[2018] / brent[2016] - 1
    output_fall = 1 - kbd[2018] / kbd[2016]
    _years = range(2000, last_year + 1)
    _df = pd.DataFrame(
        {"year": list(_years), "Brent price": [brent[y] / brent[2013] * 100 for y in _years],
         "Venezuela's output": [kbd[y] / kbd[2013] * 100 for y in _years]}
    ).melt("year", var_name="series", value_name="index")
    _wide = pd.DataFrame({"year": list(_years)})
    _wide["price_text"] = [f"${brent[y]:,.0f} a barrel ({brent[y] / brent[2013] * 100:.0f} where 2013 = 100)" for y in _years]
    _wide["output_text"] = [f"{kbd[y]:,.0f} thousand barrels a day ({kbd[y] / kbd[2013] * 100:.0f} where 2013 = 100)" for y in _years]

    _color = alt.Color("series:N", title=None, scale=alt.Scale(domain=["Venezuela's output", "Brent price"], range=[T.series[0], T.series[1]]))
    _scale = alt.Scale(domain=[2000, last_year + 3], zero=False)
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=_scale)
    _y = alt.Y("index:Q", title="2013 = 100", scale=alt.Scale(domain=[0, 140]))
    _band = alt.Chart(pd.DataFrame({"start": [2016], "end": [2018]})).mark_rect(color=T.grid, opacity=0.8).encode(
        x=alt.X("start:Q", scale=_scale, title=None), x2="end:Q"
    )
    _band_text = alt.Chart(pd.DataFrame({"x": [2017], "label": ["2016-2018"]})).mark_text(y=8, fontSize=11, color=T.text_secondary).encode(
        x=alt.X("x:Q", scale=_scale, title=None), text="label:N"
    )
    _base = alt.Chart(pd.DataFrame({"y": [100]})).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="y:Q")
    _lines = alt.Chart(_df).mark_line(strokeWidth=2.5).encode(x=_x, y=_y, color=_color)
    _ends = _df[_df["year"] == last_year]
    _end_text = alt.Chart(_ends).mark_text(align="left", dx=8, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("index:Q", format=".0f")
    )
    _rule, _pick = hover_rule(_wide, _x, "year", [alt.Tooltip("year:Q", title="Year"), alt.Tooltip("output_text:N", title="Venezuela's output"), alt.Tooltip("price_text:N", title="Brent price")])
    _dots = alt.Chart(_df).mark_point(filled=True, size=60, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, color=_color, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_price = frame(
        _band + _band_text + _base + _lines + _end_text + _rule + _dots,
        "When prices recovered, Venezuela's oil did not",
        ["Each line as a share of its 2013 level (2013 = 100).", f"From 2016 to 2018 the price rose {price_rise:.0%}; output fell {output_fall:.0%}"],
        height=320,
    )
    show(fig_price, "EIA via vzdata; Brent from FRED, the St. Louis Fed's data service (DCOILBRENTEU), yearly average")
    return output_fall, price_rise


@app.cell(hide_code=True)
def _(mo, output_fall, price_rise):
    mo.md(rf"""
    In the shaded years, 2016 to 2018, the Brent price rose by about {price_rise:.0%} while Venezuela's output fell by about {output_fall:.0%}, so the price does not explain the whole fall. The EIA points to mismanagement at PDVSA as well as low prices ([EIA, 2018](https://www.eia.gov/todayinenergy/detail.php?id=35312)).

    ## 4. Oil value and GDP fell, and people left

    The three panels show the oil value, GDP per person, and the number of Venezuelans living abroad, as counted by UNHCR, the UN refugee agency. Hover or tap one panel to see the same year in all three.
    """)


@app.cell
def _(T, alt, frame, gdp_pc, last_year, low_gdp, oil_value, pd, people, show):
    _panels = [
        ("Oil value (US$ billions)", oil_value.loc[2005:], lambda v: f"${v:,.0f} billion", (2013, 2020, last_year)),
        ("GDP per person (2015 US$)", gdp_pc.loc[2005:], lambda v: f"${v:,.0f} a year", (2013, low_gdp, int(gdp_pc.index[-1]))),
        ("People abroad (millions)", people.loc[2018:] / 1e6, lambda v: f"{v:.1f} million", (2018, int(people.index[-1]))),
    ]
    _rows = []
    for _title, _s, _fmt, _keys in _panels:
        for _year, _v in _s.items():
            _rows.append({"panel": _title, "year": int(_year), "value": _v, "text": _fmt(_v),
                          "label": (_fmt(_v).replace(" billion", "bn").replace(" a year", "").replace(" million", "M") + f" ({int(_year)})") if _year in _keys else "",
                          "align": "right" if _year == _keys[-1] else "center"})
    chain = pd.DataFrame(_rows)

    _pick = alt.selection_point(fields=["year"], nearest=True, on="pointerover", empty=False, clear="pointerout")
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=4), scale=alt.Scale(domain=[2004, 2027]))
    _y = alt.Y("value:Q", title=None, scale=alt.Scale(zero=True), axis=alt.Axis(format=",.0f", tickCount=5))
    _base = alt.Chart().encode(x=_x, y=_y)
    _layers = alt.layer(
        _base.mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}),
        _base.mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).transform_filter("datum.label != ''"),
        _base.mark_text(dy=-12, fontSize=11, fontWeight=600, color=T.text, align=alt.expr("datum.align")).encode(text="label:N").transform_filter("datum.label != ''"),
        alt.Chart().mark_rule(color=T.axis).encode(
            x=_x, opacity=alt.condition(_pick, alt.value(1), alt.value(0)),
            tooltip=[alt.Tooltip("year:Q", title="Year"), alt.Tooltip("text:N", title="Value")],
        ).add_params(_pick),
        _base.mark_point(filled=True, size=70, color=T.series[1], stroke=T.surface, strokeWidth=2).encode(
            opacity=alt.condition(_pick, alt.value(1), alt.value(0))
        ),
        data=chain,
    ).properties(width=155, height=220)
    fig_chain = frame(
        _layers.facet(column=alt.Column("panel:N", sort=[p[0] for p in _panels], title=None)).resolve_scale(y="independent"),
        ["Oil and GDP fell from 2014;", f"{people[2018] / 1e6:.1f} million lived abroad by 2018"],
        ["Venezuela, 2005-2026. Oil value: output × Brent price.", "People abroad: UNHCR, from 2018"],
        height=None,
    )
    show(fig_chain, "EIA and FRED (oil value at the Brent price); World Bank GDP per person; UNHCR. Via vzdata")


@app.cell
def _(gdp_drop, gdp_pc, low_gdp, mo, oil_drop, oil_value, people, remittances):
    remit_year = int(remittances.index[-1])
    remit_share = remittances.iloc[-1] / 1e9 / oil_value[remit_year]
    _drops = oil_value.loc[2013:].diff()
    _drop_year = int(_drops.idxmin())
    mo.md(
        rf"""
    Between 2013 and 2020 the oil value fell by about **{oil_drop:.0%}**. This value prices every barrel pumped at the Brent price, so it is an upper bound on revenue: Venezuela's heavy crude sells below Brent, part of the output is used at home, and joint-venture partners take a share. Use it for the size of the change, not the level.

    Over the same years, GDP per person fell by about **{gdp_drop:.0%}**, to about \${gdp_pc[low_gdp]:,.0f} a year, the lowest in the World Bank's series, which starts in 1960. The figures are in 2015 dollars, which adjusts for inflation. And people left: by {int(people.index[-1])} UNHCR counted about **{people.iloc[-1] / 1e6:.1f} million** Venezuelans abroad.

    The timing lines up: oil value and GDP per person both began to fall in 2014, and the oil value had its largest one-year drop in dollars in {_drop_year} (−\${-_drops[_drop_year]:.0f} billion). UNHCR's count in its current form starts in 2018, when it already held about {people[2018] / 1e6:.1f} million Venezuelans abroad, so it cannot show the year the departures began. A chart cannot prove that one caused the next. Oil made up nearly 96% of Venezuela's exports in 2013, and by 2020 almost all of that value was gone. The bolívar, the national currency, collapsed as inflation took off (see the bolívar story, [Fourteen zeros](../bolivar-14-zeros/)).

    In {remit_year}, Venezuelans abroad sent home about **\${remittances.iloc[-1] / 1e9:.1f} billion** in remittances (World Bank). That is about {remit_share:.0%} of the value of all the oil the country pumped that year. That value is an upper bound on revenue, so the share of what the oil earned would be higher.
    """
    )
    return remit_share, remit_year


@app.cell(hide_code=True)
def _(growth, mo, now_2013):
    mo.md(f"""
    ## 5. At {growth:.0%} a year, output would regain its 2013 level around {now_2013:.0f}
    """)


@app.cell
def _(kbd, last_year, math, mo):
    growth = (kbd.iloc[-1] / kbd[2020]) ** (1 / (last_year - 2020)) - 1
    now_2013 = last_year + math.log(kbd[2013] / kbd.iloc[-1]) / math.log(1 + growth)
    now_peak = last_year + math.log(kbd[1997] / kbd.iloc[-1]) / math.log(1 + growth)
    # A second, slower scenario: the same barrels added every year instead of the same percentage.
    gain = (kbd.iloc[-1] - kbd[2020]) / (last_year - 2020)
    linear_2013 = last_year + (kbd[2013] - kbd.iloc[-1]) / gain
    pace = mo.ui.slider(1, 30, value=round(growth * 100), label="Yearly growth from now on (%)", show_value=True, full_width=True)
    mo.vstack(
        [
            mo.md(
                f"Output has grown by about **{growth:.0%} a year** since its 2020 low, from {kbd[2020]:,.0f} to {kbd.iloc[-1]:,.0f} thousand barrels a day in {last_year}. "
                "Move the slider to try a different pace."
            ),
            pace,
        ]
    )
    return gain, growth, linear_2013, now_2013, now_peak, pace


@app.cell
def _(T, alt, frame, gain, hover_rule, kbd, last_year, math, pace, pd, show):
    def year_at(target, rate):
        return last_year + math.log(target / kbd.iloc[-1]) / math.log(1 + rate)


    _rate = pace.value / 100
    reach_2013, reach_peak = year_at(kbd[2013], _rate), year_at(kbd[1997], _rate)
    _end = min(max(2045, math.ceil(reach_peak) + 2), 2080)  # slow rates would stretch the axis for a century
    _hist = kbd.loc[1990:].reset_index().rename(columns={"crude_oil_kbd": "kbd"}).assign(kind="Actual")
    _proj = pd.DataFrame({"year": range(last_year, _end + 1)})
    _proj["kbd"] = kbd.iloc[-1] * (1 + _rate) ** (_proj["year"] - last_year)
    _proj["kind"] = f"At {pace.value}% a year"
    _all = pd.concat([_hist, _proj])
    _all["text"] = [f"{v:,.0f} thousand barrels a day ({k.lower()})" for v, k in zip(_all["kbd"], _all["kind"])]
    _all = _all.drop_duplicates("year", keep="first")
    _all = _all[_all["kbd"] <= 3700]  # no hover beyond the top of the chart

    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=alt.Scale(domain=[1990, _end]))
    _y = alt.Y("kbd:Q", title="Thousand barrels a day", scale=alt.Scale(domain=[0, 3700]), axis=alt.Axis(format=",.0f"))
    _actual = alt.Chart(_hist).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _future = alt.Chart(_proj).mark_line(color=T.series[1], strokeWidth=2.5, strokeDash=[5, 4], clip=True).encode(x=_x, y=_y)
    _lin = pd.DataFrame({"year": range(last_year, _end + 1)})
    _lin["kbd"] = kbd.iloc[-1] + gain * (_lin["year"] - last_year)
    _linear = alt.Chart(_lin).mark_line(color=T.text_secondary, strokeWidth=2, strokeDash=[1, 3], clip=True).encode(x=_x, y=_y)
    _targets = pd.DataFrame(
        [{"kbd": kbd[2013], "label": f"2013 level: {kbd[2013]:,.0f}", "year": reach_2013, "when": f"about {reach_2013:.0f}"},
         {"kbd": kbd[1997], "label": f"1997 peak: {kbd[1997]:,.0f}", "year": reach_peak, "when": f"about {reach_peak:.0f}"}]
    )
    _target_rules = alt.Chart(_targets).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="kbd:Q")
    _target_text = alt.Chart(_targets.assign(edge=_end)).mark_text(align="right", dx=-4, dy=-8, fontSize=11, color=T.text_secondary).encode(
        x=alt.X("edge:Q", scale=alt.Scale(domain=[1990, _end])), y="kbd:Q", text="label:N"
    )
    _reach = _targets[_targets["year"] <= _end]
    _reach_dots = alt.Chart(_reach).mark_point(filled=True, size=110, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _reach_text = alt.Chart(_reach).mark_text(align="right", dx=-10, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="when:N")
    _rule, _pick = hover_rule(_all, _x, "year", [alt.Tooltip("year:Q", title="Year"), alt.Tooltip("text:N", title="Output")])
    _dot = alt.Chart(_all).mark_point(filled=True, size=60, color=T.text_secondary, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_recovery = frame(
        _target_rules + _target_text + _actual + _linear + _future + _reach_dots + _reach_text + _rule + _dot,
        [f"At {pace.value}% a year, output would regain", f"its 2013 level around {reach_2013:.0f}"]
        if reach_2013 <= _end else [f"At {pace.value}% a year, output would not regain", f"its 2013 level before {_end}"],
        ["Crude oil production, thousand barrels a day.", "Solid: actual. Dashed: if growth held at the rate you picked.",
         f"Dotted: if output kept adding {gain:,.0f} thousand barrels a day each year"],
        height=320,
    )
    show(fig_recovery, "EIA via vzdata; projection is arithmetic, not a forecast")


@app.cell(hide_code=True)
def _(gain, growth, linear_2013, mo, now_2013, now_peak, remit_share, remit_year):
    mo.md(rf"""
    At its current pace of about {growth:.0%} a year, production would get back to its 2013 level around **{now_2013:.0f}**, and to its 1997 peak around **{now_peak:.0f}**. Growth measured from the 2020 low is flattered by that low starting point. If output instead kept adding the same {gain:,.0f} thousand barrels a day each year, its average since 2020, it would reach the 2013 level only around **{linear_2013:.0f}** (dotted line). These years are arithmetic from a constant growth rate, not a forecast. Early figures for 2026 point to about 1 million barrels a day ([OilPrice](https://oilprice.com/Energy/Crude-Oil/Venezuelas-Oil-Production-Grows-at-a-Crucial-Time-Despite-Challenges.html)).

    ## Conclusions

    Venezuela has the largest proven oil reserves on Earth, but the oil it pumped fell by more than four fifths from its 1997 peak to its 2020 low. PDVSA, the state oil company, is the government's largest revenue source ([EIA](https://www.eia.gov/international/analysis/country/VEN)).

    The fall began before the 2019 PDVSA sanctions, and output kept falling while the Brent price rose. The EIA names mismanagement and low prices as causes. This story does not measure how much the 2017 financial sanctions added. Output fell faster after the 2019 sanctions, in years that also brought COVID-19 and a price crash.

    GDP per person fell by almost three quarters, and millions left. In {remit_year}, the money they sent home was worth about {remit_share:.0%} of the oil value, which is an upper bound on revenue. At today's growth rate, output would need until about {now_2013:.0f} to return to its 2013 level, or until about {linear_2013:.0f} if it only kept adding the same barrels each year.

    ### Indicators to watch

    - Output in 2026: whether EIA's annual crude figure confirms the roughly 1 million barrels a day reported so far. The charts update when the [vzdata](https://github.com/rosyteran/venezuela-in-data) package refreshes its data.
    - Where the dollars from oil go: higher output only helps people if the dollars reach the economy.
    - People returning: whether the UNHCR count of Venezuelans abroad starts to fall.
    """)


@app.cell
def _(mo):
    mo.accordion(
        {
            "Sources and caveats": mo.md(
                r"""
    - **Production:** EIA International, crude oil production, thousand barrels a day, downloaded and cleaned by [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). Values for 2008-2014 are round numbers (2,500, 2,510, 2,410) that look like estimates, so read that flat stretch as "about 2.5 million barrels a day".
    - **Oil value:** production × 365 × the yearly average Brent price (FRED `DCOILBRENTEU`, saved in the project repository on 29 November 2026; 2026 is the average to 24 November). This is an **upper bound**, not revenue (see section 4).
    - **GDP per person:** World Bank GDP per person, constant 2015 US\$ (`NY.GDP.PCAP.KD`). Recent years are estimates, because Venezuela's official national accounts have large gaps ([IDB](https://publications.iadb.org/en/venezuela-still-upper-middle-income-country-estimating-gni-capita-2015-2021)).
    - **People abroad:** UNHCR refugees, asylum seekers and "other people in need of international protection". That last category starts in 2018 and holds most of the total, so the series is charted from 2018 only. The jump from about 0.16 million in 2017 to 3.1 million in 2018 is that change of category, not a one-year exodus. UNHCR's 2026 appeal ([Global Appeal 2026](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)) uses a planning figure of about 7.9 million, a different measure from the 7.7 million population total charted here (planning figure not verified).
    - **Remittances:** World Bank personal remittances received (`BX.TRF.PWKR.CD.DT`).
    - **Events:** the 2017 US financial sanctions and the January 2019 PDVSA sanctions are dated from the [research notes](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Venezuela%20data%20story%20ideas/oil_gdp_corruption.md). The exact date of the 2017 order was not confirmed there. The PDVSA sanctions (28 January 2019, [US Treasury](https://home.treasury.gov/news/press-releases/sm594)) and the Chevron licence (26 November 2022, [US Treasury](https://home.treasury.gov/news/press-releases/jy1127)) are confirmed by Treasury press releases. The 2026 production figures come from secondary press.
    - **Indexed chart (section 3):** both lines are divided by their 2013 value, so they share one scale instead of two axes.
    - **Fact check.** Claims were checked against their sources on 29 November 2026 ([notes](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/oil_story.md)), except two pages that were blocked: the Statista export share and the IDB page. One check is open: whether EIA has revised its series. One EIA page gives 742,000 barrels a day for 2023, against 770,500 in the data used here.
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
