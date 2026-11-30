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

    *From 2013 to 2020 Venezuela's economy shrank by about three quarters. That is a deeper fall than the United States had in the Great Depression, or Syria in its civil war. Venezuela was not at war. This story follows three parts of the collapse: the size of it, the money, and the power grid that failed in March 2019.*

    [Leer en español](es/)
    """)


@app.cell(hide_code=True)
def _(mo):
    # Fact check of the published page, 30 Nov 2026: 57 claims checked against the data files and their sources.
    _chips = [("49", "verified", "#1a7f37"), ("6", "corrected", "#bf8700"), ("2", "unsupported, reworded", "#cf222e")]
    _chip_html = "".join(
        f'<span style="display:inline-flex;gap:0.35rem;align-items:baseline;padding:0.2rem 0.6rem;border-radius:999px;'
        f'border:1px solid {c};color:{c};font-size:0.85rem"><b>{n}</b>{label}</span>'
        for n, label, c in _chips
    )
    _changes = [
        "Guilty pleas: the text said three cases; the chart shows four. Operation Money Flight ($1.2 billion) is added.",
        "Central bank data: it did not simply stop in 2018. Data released in 2019 ended in 2018, and in April 2026 it published growth rates only.",
        "PDVSA-Cripto: prosecutors said $21 billion and the state attorney's office then raised it to $23 billion; both are now given. The crypto regulator is no longer named, since the cited source does not name it.",
        "March 2019 blackout: \"all 23 states\" is now \"most of the country's 23 states\", and the 4:56 pm time is cited to its source.",
        "Internet readings: 11 March was 76 hours in, not \"the fourth day\"; the 63% reading on 12 March was in the afternoon in Venezuela, not the evening.",
        "Wording tightened: the US was \"back to\" (not \"above\") its 1929 level by 1936, by 0.3%; ECLAC's 74% is dated 2020; the causes of the blackout and Alex Saab's plea follow the sources' words.",
        "Corruption scores: the 2012-2024 scores, first taken from Our World in Data's copy, were checked against Transparency International's own data file and match. The ranks now come from the same file.",
    ]
    _items = "".join(f"<li>{c}</li>" for c in _changes)
    mo.Html(
        '<div style="display:flex;flex-wrap:wrap;gap:0.5rem;align-items:center;margin:0.25rem 0 0.5rem">'
        f'<span style="font-size:0.85rem;opacity:0.75">Fact check, 30 Nov 2026:</span>{_chip_html}</div>'
        f'<details style="font-size:0.85rem;opacity:0.85"><summary>What changed</summary><ul>{_items}</ul></details>'
    )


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
            (f"{100 - low('Syria, civil war')['index']:.0f}%", f"Syria's fall at the worst point of its civil war, {low('Syria, civil war')['year']} (World Bank)"),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Deeper than a war

    Each line starts at 100 in the last normal year before a collapse ("year 0") and follows real GDP, the economy's output after inflation. Venezuela starts in 2013. The grey lines are the United States from 1929 and four countries at war.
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
def _(at, gdp, low, mo):
    _ven, _wb = at("Venezuela (IMF)", 2020), at("Venezuela (World Bank)", 2020)
    _syr = low("Syria, civil war")
    _g = gdp[(gdp["country"] == "VEN") & (gdp["measure"] == "growth_pct")].set_index("year")["value"]
    _shrinking = ["zero", "one", "two", "three", "four", "five", "six", "seven"][int((_g.loc[2014:2020] < 0).sum())]
    _us_back = int(next(y for y in range(1930, 1940) if at("United States, Great Depression", y) >= 100))
    mo.md(
        rf"""
    Wars break economies fast. Libya lost half its output in 2011, the first year of its civil war. Yemen lost {100 - at('Yemen, civil war', 2015):.0f}% in 2015 and Ukraine {100 - at('Ukraine, Russian invasion', 2022):.0f}% in 2022.

    Venezuela's fall started slower and did not stop. Output shrank {_shrinking} years in a row, by {-_g.loc[2019]:.0f}% in 2019 and {-_g.loc[2020]:.0f}% in 2020 alone. By 2020 the economy was **{100 - _ven:.0f}%** smaller than in 2013 on the IMF's figures and {100 - _wb:.0f}% on the World Bank's. ECLAC, the UN's economic commission for Latin America, also estimated 74% in 2020 ([ECLAC](https://repositorio.cepal.org/bitstream/handle/11362/46504/79/PO2020_Venezuela_en.pdf)).

    The Great Depression is the usual benchmark for an economic disaster. US output fell {100 - at('United States, Great Depression', 1933):.0f}% from 1929 to 1933 and was back to its 1929 level by {_us_back}. Seven years after 2013, Venezuela's economy was a quarter of its old size. Syria, at its lowest point in {_syr['year']}, was at {_syr['index']:.0f}% of its prewar size.

    Venezuela's central bank went years without publishing national accounts. The data it released in 2019 stopped in 2018, and in April 2026 it published only growth rates for the years after ([Caracas Chronicles](https://www.caracaschronicles.com/2026/04/08/the-hidden-figures-in-venezuelas-latest-gdp-report/)), so the figures for those years are estimates. Press reports often cite a fall of 80% or 88% and attribute it to the IMF. No IMF series gives those numbers, so this story does not use them.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. The money

    Nobody knows how much public money was stolen during the collapse. Court cases put numbers on part of it. The chart lists the largest cases with a dollar amount in a court document or an official statement, colored by how far each has gone. The amounts measure different things, from bribes to laundered funds to damage alleged by prosecutors, so they are not added together.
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
    _s = cpi.set_index("year")["score"]
    _rk = cpi.set_index("year")["rank"]
    _src = lambda case, name: f"[{name}]({_r.loc[case, 'source_url']})"
    mo.md(
        rf"""
    Four cases on the chart include guilty pleas, all in US courts, and none is above \$1.2 billion. In Operation Money Flight, a \$1.2 billion scheme to launder money taken from PDVSA, a former PDVSA executive director and a Swiss banker were among those who pleaded guilty; the banker was sentenced to 10 years ([US Department of Justice](https://www.justice.gov/opa/pr/former-swiss-bank-executive-sentenced-prison-role-billion-dollar-international-money)). Alejandro Andrade, a former national treasurer, admitted taking more than **\$1 billion** in bribes and was sentenced to 10 years in prison ({_src('Alejandro Andrade, national treasurer', 'OCCRP')}). Odebrecht, the Brazilian construction company, admitted paying about \$98 million in bribes in Venezuela ({_src('Odebrecht bribes in Venezuela', 'plea agreement')}). Alex Saab, an ally of Nicolás Maduro's government, pleaded guilty in September 2026 to laundering bribes tied to CLAP, the state food-distribution program, and agreed to forfeit \$195 million ({_src('Alex Saab, CLAP food contracts', 'OCCRP')}).

    The largest amount has no verdict. In the PDVSA-Cripto case, officials of the state oil company and others are accused of shipping oil whose payments never reached the treasury. When the trial opened in Caracas in April 2026, prosecutors put the damage at **\${_cr['amount_usd_bn']:.0f} billion**, and the state attorney's office then raised it to \$23 billion ([CriptoNoticias]({_cr['source_url']})). Transparencia Venezuela and Ecoanalítica, counting oil revenue that should have reached the state from 2020 to early 2023 but did not, put the gap at \$16.96 billion ([report](https://transparenciave.org/wp-content/uploads/2023/10/informePDVSCRIPTO_OCT2023.pdf)).

    Transparency International scores countries from 0, highly corrupt, to 100, very clean. Venezuela's score drifted down through the collapse: {_s[2012]} in 2012, {_s[2016]} in 2016, {_s[2020]} in 2020 and {_s[2025]} in 2025. Its rank fell from {_rk[2012]}th in 2012 to {_rk[2025]}th of 182 countries in 2025 ([Transparency International]({cpi['source_url'].iloc[-1]})).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The grid

    Installed capacity is what all of Venezuela's power plants could produce at once if every one of them worked. Average power is what the grid actually delivered over the year.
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
    From 2013 to 2019 installed capacity grew from {_y13['installed_capacity_gw']:.1f} to {_y19['installed_capacity_gw']:.1f} GW. Average power fell from **{_y13['average_gw']:.1f} GW** to **{_y19['average_gw']:.1f} GW**, from {_y13['used_pct']:.0f}% of what was installed to {_y19['used_pct']:.0f}%. In {_p.index[-1]} it was {_yl['average_gw']:.1f} GW of {_yl['installed_capacity_gw']:.1f} ([EIA](https://www.eia.gov/opendata/bulk/INTL.zip)).

    Some of that drop is lower demand from a shrinking economy. Plants also stopped running. In March 2019 Guillermo Ovalles, a former head of the state power company Corpoelec, said the thermal plants, with more than 10,000 MW installed, were producing less than a quarter of that ([EFE via eju.tv](https://eju.tv/?p=1317795)).

    With the thermal plants down, the country depended on its dams. Hydropower supplied {_y19['hydro_generation_bn_kwh'] / _y19['net_generation_bn_kwh'] * 100:.0f}% of Venezuela's electricity in 2019, most of it from the Guri dam in the southeast. In March 2019 Winton Cabas, president of the electrical engineers' association AVIEM, put the whole system's output at 5,500 to 6,000 MW against 34,000 MW installed ([AFP via La Patilla](https://lapatilla.com/2019/04/01/apagones-indefinidos-el-desolador-escenario-que-se-vislumbra-para-venezuela/)). The orange mark on the chart is his estimate for that month, not a yearly average.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. March 2019

    At 4:56 pm on 7 March 2019 the power went out in most of the country's 23 states ([Wikipedia](https://en.wikipedia.org/wiki/2019_Venezuelan_blackouts)). The first blackout lasted until 14 March ([EIA](https://www.eia.gov/international/content/analysis/countries_long/venezuela)). Engineers and sources at Corpoelec, the state power company, blamed a vegetation fire under the 765 kV lines that carry power from Guri, after years of underinvestment and poor maintenance. The government blamed US sabotage and gave no evidence (press reports summarized by Wikipedia). More blackouts followed on 25, 29, 30 and 31 March.

    NetBlocks, a group that measures internet connectivity, published readings through the month. Without power, phone towers and home routers go down, so its readings follow the blackout.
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
def _(mo, net):
    _n = net.set_index("time_utc")["connectivity_pct"]
    mo.md(
        rf"""
    On the first night only **{_n.min():.0f}%** of the country was online. On 11 March, 76 hours after the outage began, connectivity was back to {_n.loc['2019-03-11 12:50']:.0f}%. On 12 March, after 119 hours, it had reached {_n.loc['2019-03-12 19:55']:.0f}%. The blackout on 29 March cut it back to {_n.loc['2019-03-29 23:10']:.0f}%.
    """
    )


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
    _rest = _e.loc["2019-04-01":"2019-12-01"].max()
    mo.md(
        rf"""
    Oil output was already falling before the lights went out. On 28 January 2019 the US imposed sanctions on PDVSA, the state oil company, and output dropped from {_jan:,} thousand barrels a day in January to {_feb:,} in February (EIA). In March, the month of the blackouts, it fell to **{_mar:,}**, {(1 - _mar / _feb) * 100:.0f}% below February. OPEC's count, compiled from analysts and tanker tracking, shows a sharper fall, from {_o.loc['2019-02-01']:,} to {_o.loc['2019-03-01']:,}, or {(1 - _o.loc['2019-03-01'] / _o.loc['2019-02-01']) * 100:.0f}%.

    Bloomberg, citing people it did not name, reported output below 600,000 barrels a day while the power was out, and 890,000 for the month as a whole ([MercoPress, republishing Bloomberg](https://en.mercopress.com/2019/04/06/blackouts-hit-venezuela-oil-output-and-clog-orinoco-basin-tar-oil-pipelines)). For the rest of 2019 output never rose above {_rest:,} thousand barrels a day (EIA), well short of January.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. The way back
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
    The economy has grown every year since 2021. By {LAST} it was at **{_now:.0f}%** of its 2013 size on the IMF's figures. The IMF projects growth of {' and '.join(f'{v:g}% in {y}' for y, v in _g.items())}. If growth stayed at {_last_rate:g}% a year after that, the economy would reach its 2013 size around **{_back}**.

    The power cuts did not end in 2019. The Comité de Afectados por los Apagones, a citizens' group, counted 192,310 power failures from January to November 2022 ([El Diario](https://eldiario.com/2022/12/14/casi-200-000-fallas-electricas-se-han-registrado-en-venezuela-durante-el-ano-2022/)). In the 2025 ENCOVI household survey by the Universidad Católica Andrés Bello, 39% of households said they had blackouts every day, lasting hours ([ENCOVI 2025 presentation](https://morfema.press/wp-content/uploads/2026/05/ENCOVI-2025_presentacion_UCAB-07-05-2026.pdf)).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Summary

    - From 2013 to 2020 Venezuela's economy shrank by about three quarters. The US lost 26% in the Great Depression. Syria lost 55% at the worst point of its civil war.
    - Corruption cases tied to the state run to billions of dollars. The four cases with guilty pleas are each \$1.2 billion or less. The largest, PDVSA-Cripto, with \$21 billion to \$23 billion in damage alleged by prosecutors, is still on trial.
    - Installed power capacity grew while the power produced fell by more than a third. In March 2019 the grid failed for a week, internet connectivity fell to 2% and oil output fell by 21% to 28% in a month.
    - At the IMF's projected pace, the economy returns to its 2013 size around 2041.

    ## Signals to watch

    - The IMF's and the central bank's growth figures, and whether the central bank publishes full national accounts, not only growth rates.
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
