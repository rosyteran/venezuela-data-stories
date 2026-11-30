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
    # Four inflation numbers for one year

    *In 2018 Venezuela's inflation was 80,000%, 130,060%, 833,997% or 929,790%, depending on who you asked. Each number answers a different question. This is how to read them.*

    [Leer en español](es/)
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
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/four-inflation-numbers/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    imf = pd.read_csv(f"{VZ}/inflation_annual_imf.csv")
    monthly = pd.read_csv(f"{VZ}/inflation_monthly_bcv_vs_ovf.csv", parse_dates=["month"])
    # Typed in by hand from press reports and the IMF; every row has its source URL and a confidence flag.
    figs = pd.read_csv(f"{HERE}/inflation_2018_figures.csv")
    figs["reported"] = pd.to_datetime(figs["reported"], format="%Y-%m")
    fig_by_id = figs.set_index("figure_id")

    # The IMF's annual average for 2018 comes live from vzdata (WEO series PCPIPCH), so it follows IMF revisions.
    imf_2018_avg = imf.loc[imf["year"] == 2018, "inflation_pct"].item()

    # One color per question a figure answers. Forecasts and figures with no stated basis are grey.
    QUESTIONS = ["December to December", "Annual average", "12 months to October", "Forecast", "Not stated"]
    QCOLOR = alt.Scale(domain=QUESTIONS, range=[T.series[0], T.series[1], T.series[2], T.axis, T.text_secondary])


    def pct(v):
        """A percentage as the sources print it: whole numbers without decimals, others with one."""
        return f"{v:,.0f}%" if float(v).is_integer() else f"{v:,.1f}%"


    def times(a, b):
        r = a / b
        return f"{r:,.1f}" if r < 100 else f"{r:,.0f}"


    def log_axis(title, values=(10_000, 100_000, 1_000_000)):
        """A log axis labelled only at powers of ten (10k%, 100k%, 1M%), so minor ticks stay unlabelled."""
        return alt.Axis(title=title, values=list(values), labelExpr="datum.value >= 1e6 ? format(datum.value / 1e6, '~') + 'M%' : format(datum.value / 1e3, '~') + 'k%'")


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


    def dots(data, title_y="Inflation (log scale)", domain=(10_000, 3_000_000)):
        """One dot per figure on a log scale, colored by the question it answers, with its value printed beside it."""
        _d = data.assign(text=data["figure_pct"].map(pct))[["producer", "figure_pct", "question", "period", "confidence", "text"]]
        _x = alt.X("figure_pct:Q", scale=alt.Scale(type="log", domain=list(domain)), axis=log_axis(title_y))
        _y = alt.Y("producer:N", title=None, sort=alt.EncodingSortField("figure_pct", order="ascending"), axis=alt.Axis(labelLimit=160, labelFontSize=12, labelColor=T.text))
        _tip = [alt.Tooltip("producer:N", title="Who"), alt.Tooltip("text:N", title="Figure"), alt.Tooltip("question:N", title="Measures"),
                alt.Tooltip("period:N", title="Period"), alt.Tooltip("confidence:N", title="Source confidence")]
        _points = alt.Chart(_d).mark_point(filled=True, size=260, opacity=1, stroke=T.surface, strokeWidth=1.5).encode(
            x=_x, y=_y, color=alt.Color("question:N", title=None, scale=QCOLOR), tooltip=_tip
        )
        _text = alt.Chart(_d).mark_text(dy=-16, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
        return _points + _text

    return (
        QCOLOR,
        QUESTIONS,
        T,
        alt,
        dots,
        fig_by_id,
        figs,
        frame,
        hover_rule,
        imf,
        imf_2018_avg,
        monthly,
        pct,
        pd,
        show,
        tiles,
        times,
    )


@app.cell
def _(fig_by_id, imf, monthly, pd):
    # Check the method before telling the story.
    # 1. The BCV's 2018 figure is the IMF's end-of-period (December to December) figure, digit for digit.
    assert fig_by_id.loc["bcv_2018", "figure_pct"] == fig_by_id.loc["imf_now_eop", "figure_pct"]

    # 2. From the BCV's monthly rates, a price index; from it, each full year two ways.
    bcv_index = monthly[["month", "bcv_pct"]].assign(index=(1 + monthly["bcv_pct"] / 100).cumprod())
    bcv_index["index"] = bcv_index["index"] / bcv_index.loc[bcv_index["month"] == "2023-12-01", "index"].item() * 100
    _rows = []
    for _y in (2024, 2025):
        _i = bcv_index.set_index("month")["index"]
        _dd = _i[f"{_y}-12-01"] / _i[f"{_y - 1}-12-01"] - 1
        _avg = _i[str(_y)].mean() / _i[str(_y - 1)].mean() - 1
        _rows.append({"year": _y, "dec_to_dec": _dd * 100, "average": _avg * 100, "imf_average": imf.loc[imf["year"] == _y, "inflation_pct"].item()})
    years = pd.DataFrame(_rows).set_index("year")
    # The annual average computed here must match the IMF's annual average (PCPIPCH), which uses the BCV's prices.
    _off = (years["average"] - years["imf_average"]).abs()
    assert _off.max() < 0.5, years
    return bcv_index, years


@app.cell
def _(fig_by_id, figs, imf_2018_avg, pct, tiles, times):
    four = figs[figs["in_question"]]
    tiles(
        [
            (f"{pct(four['figure_pct'].min())} to {pct(four['figure_pct'].max())}", f"the four figures for 2018: the highest is {times(four['figure_pct'].max(), four['figure_pct'].min())} times the lowest"),
            (pct(fig_by_id.loc["bcv_2018", "figure_pct"]), "the central bank, December 2017 to December 2018; the IMF's end-of-period figure is the same"),
            (pct(imf_2018_avg), "the IMF's annual average for 2018, from the same prices"),
            (pct(fig_by_id.loc["assembly_2018", "figure_pct"]), f"the National Assembly, December to December: {times(fig_by_id.loc['assembly_2018', 'figure_pct'], fig_by_id.loc['bcv_2018', 'figure_pct'])} times the central bank's"),
        ]
    )
    return (four,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Venezuela's central bank (Banco Central de Venezuela, BCV) published no inflation figures for about three years before May 2019. In that gap, other people filled the gap: the opposition-led National Assembly, the IMF, and economists such as Steve Hanke of Johns Hopkins University. By the end of 2018 there were four headline numbers for the same year, and the largest was more than ten times the smallest.

    The numbers are not four guesses at one quantity. They answer different questions: prices this December against last December, the average price this year against the average last year, the 12 months to October, or a forecast made before the year was over. This story sorts them by question, then asks who to believe where two answer the same one.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Four numbers, one year

    Each dot is one of the four figures. The color says which question it answers. The scale is logarithmic: each gridline is ten times the one before.
    """)


@app.cell
def _(dots, four, frame, show, times):
    fig_four = frame(
        dots(four),
        f"Four figures for 2018, {times(four['figure_pct'].max(), four['figure_pct'].min())} times apart",
        "Venezuela's consumer price inflation in 2018, as each producer reported it. Color: the question each figure answers",
        height=200,
    )
    show(fig_four, "BCV via Central Banking; IMF via The Wall Street Journal and Wikipedia; National Assembly via Reuters; Steve Hanke, Cato Institute. Typed in by hand (see Sources and caveats below)")
    return (fig_four,)


@app.cell
def _(fig_by_id, mo, pct):
    mo.md(
        rf"""
    Only one of the four states the months it covers: the National Assembly's **{pct(fig_by_id.loc['assembly_oct', 'figure_pct'])}** is the rise in prices over the 12 months to October 2018. Steve Hanke's **{pct(fig_by_id.loc['hanke_2018', 'figure_pct'])}** is the annual rate on 31 December 2018, worked out from black-market exchange rates rather than shop prices. The central bank's **{pct(fig_by_id.loc['bcv_2018', 'figure_pct'])}** did not name its basis. The IMF's **{pct(fig_by_id.loc['imf_2019', 'figure_pct'])}**, reported in May 2019, has no source in IMF publications that this story could find.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Same prices, two answers

    "Inflation in 2025" can mean two things. December to December compares prices at the end of the year with prices at the end of the year before. The annual average compares the average price over the whole year with the average over the year before. When prices speed up during a year, December to December is higher, because the average still carries the cheaper early months.

    The chart uses the central bank's own monthly figures for 2024 and 2025, from vzdata, to show the gap.
    """)


@app.cell
def _(T, alt, bcv_index, frame, hover_rule, pd, show, years):
    _d = bcv_index[(bcv_index["month"] >= "2023-12-01") & (bcv_index["month"] <= "2025-12-01")].copy()
    _d["label"] = _d["month"].dt.strftime("%b %Y")
    _d["text"] = _d["index"].map(lambda v: f"{v:,.0f}")
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=6))
    _y = alt.Y("index:Q", title="Price index, December 2023 = 100")
    _line = alt.Chart(_d).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _decembers = _d[_d["month"].dt.month == 12]
    _dec_dots = alt.Chart(_decembers[["month", "index", "label", "text"]]).mark_point(filled=True, size=90, color=T.series[0], opacity=1).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("label:N", title="December"), alt.Tooltip("text:N", title="Price index")]
    )
    # Each year's average level, drawn across that year.
    _avg = pd.DataFrame(
        [{"start": pd.Timestamp(f"{y}-01-01"), "end": pd.Timestamp(f"{y}-12-01"), "index": _d[_d["month"].dt.year == y]["index"].mean(), "label": f"{y} average"} for y in (2024, 2025)]
    )
    _avg["text"] = _avg["index"].map(lambda v: f"{v:,.0f}")
    _avg_rules = alt.Chart(_avg).mark_rule(color=T.series[1], strokeWidth=2.5, strokeDash=[6, 3]).encode(
        x="start:T", x2="end:T", y="index:Q", tooltip=[alt.Tooltip("label:N", title="Year"), alt.Tooltip("text:N", title="Average price index")]
    )
    _avg_text = alt.Chart(_avg).mark_text(align="left", dy=-8, fontSize=11, color=T.series[1], fontWeight=600).encode(x="start:T", y="index:Q", text="label:N")
    _rule, _pick = hover_rule(_d[["month", "label", "text"]], _x, "month", [alt.Tooltip("label:N", title="Month"), alt.Tooltip("text:N", title="Price index")])
    _y25 = years.loc[2025]
    fig_average = frame(
        _avg_rules + _avg_text + _line + _dec_dots + _rule,
        f"Same prices, two answers for 2025: {_y25['dec_to_dec']:.0f}% or {_y25['average']:.0f}%",
        "Blue: the BCV's consumer price index by month; dots mark each December. Orange dashes: each year's average level",
        height=300,
    )
    show(fig_average, "BCV monthly inflation via the Observatorio Venezolano de Finanzas, in venezuela-in-data; annual averages checked against IMF WEO series PCPIPCH")
    return (fig_average,)


@app.cell
def _(fig_by_id, imf_2018_avg, mo, pct, times, years):
    _y24, _y25 = years.loc[2024], years.loc[2025]
    mo.md(
        rf"""
    In 2025, prices in December were **{_y25['dec_to_dec']:.0f}%** higher than in December 2024. The average price over 2025 was **{_y25['average']:.0f}%** higher than the average over 2024. The IMF's figure for 2025 is **{_y25['imf_average']:.1f}%**, which matches the annual average computed here from the central bank's prices. In 2024, a calmer year, the two measures nearly agree ({_y24['dec_to_dec']:.1f}% and {_y24['average']:.1f}%).

    The same split runs through 2018. The IMF now gives two figures for that year, both built on the central bank's prices: **{pct(fig_by_id.loc['imf_now_eop', 'figure_pct'])}** from December to December, which is exactly the central bank's own figure, and **{pct(imf_2018_avg)}** as the annual average. One year, one set of prices, and the answers are {times(fig_by_id.loc['imf_now_eop', 'figure_pct'], imf_2018_avg)} times apart.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. A forecast is not a result

    The IMF's best-known numbers for 2018 were made while the year was under way, when the central bank published nothing. Each dot is a figure for 2018, placed on the date it was reported.
    """)


@app.cell
def _(QCOLOR, T, alt, figs, frame, imf_2018_avg, pct, pd, show):
    _now = figs.loc[figs["figure_id"] == "imf_now_eop", "reported"].item()
    _d = pd.concat(
        [
            figs[figs["producer"].eq("IMF")][["figure_id", "figure_pct", "question", "period", "reported"]],
            pd.DataFrame([{"figure_id": "imf_now_avg", "figure_pct": imf_2018_avg, "question": "Annual average", "period": "2018 average over 2017 average", "reported": _now}]),
        ],
        ignore_index=True,
    ).sort_values("reported")
    _d["text"] = _d["figure_pct"].map(pct)
    _d["when"] = _d["reported"].dt.strftime("%b %Y")
    # Labels go above each dot, except below the lower current figure and below July 2018's (it sits next to October's).
    _below = _d["figure_id"].isin(["imf_now_avg", "imf_2018_07"])
    # The dotted path joins only the figures made in 2018-2019; nothing was reported in between, so it stops there.
    _early = _d["reported"] < "2020-01-01"
    _d = _d[["reported", "figure_pct", "question", "period", "text", "when"]]
    _x = alt.X("reported:T", title="Date reported", scale=alt.Scale(domain=[pd.Timestamp("2017-07-01"), pd.Timestamp("2027-06-30")]), axis=alt.Axis(format="%Y", tickCount=8))
    _y = alt.Y("figure_pct:Q", scale=alt.Scale(type="log", domain=[5_000, 3_000_000]), axis=log_axis("Inflation in 2018 (log scale)"))
    _tip = [alt.Tooltip("when:N", title="Reported"), alt.Tooltip("text:N", title="Figure for 2018"), alt.Tooltip("question:N", title="Measures"), alt.Tooltip("period:N", title="Period")]
    _path = alt.Chart(_d[_early]).mark_line(color=T.axis, strokeWidth=1.5, strokeDash=[2, 3]).encode(x=_x, y=_y)
    _points = alt.Chart(_d).mark_point(filled=True, size=200, opacity=1, stroke=T.surface, strokeWidth=1.5).encode(
        x=_x, y=_y, color=alt.Color("question:N", title=None, scale=QCOLOR), tooltip=_tip
    )
    _above = alt.Chart(_d[~_below]).mark_text(dy=-15, fontSize=11, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    _under = alt.Chart(_d[_below]).mark_text(dy=17, fontSize=11, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    fig_imf = frame(
        _path + _points + _above + _under,
        f"The IMF's figure for 2018 went from {pct(_d['figure_pct'].iloc[0])} to {pct(_d['figure_pct'].max())}, then down to {pct(imf_2018_avg)}",
        "IMF figures for Venezuela's 2018 inflation, by the date each was reported. Log scale",
        height=320,
    )
    show(fig_imf, "Bloomberg, The Irish Times, The Wall Street Journal via Wikipedia; IMF World Economic Outlook series PCPIPCH and PCPIEPCH (see Sources and caveats below)")
    return (fig_imf,)


@app.cell
def _(fig_by_id, mo, pct):
    mo.md(
        rf"""
    In January 2018 the IMF expected about **{pct(fig_by_id.loc['imf_2018_01', 'figure_pct'])}** for the year. By July it said one million percent, and by October **{pct(fig_by_id.loc['imf_2018_10', 'figure_pct'])}**. These were forecasts, made with months of the year still to come. The **{pct(fig_by_id.loc['imf_2019', 'figure_pct'])}** reported in May 2019 came after the year ended but before the central bank published its own figures. The IMF's figures today match the central bank's: its December-to-December figure for 2016, 2017 and 2018 is, to the decimal, what the central bank published.

    So the IMF's "929,790%" and its "65,374%" are not two opinions from the same institution. They are figures from different editions, built on different data.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Same question, three answers

    Once each figure is sorted by question, real disagreements show. Three producers answered the same question for 2018: how much higher were prices in December 2018 than in December 2017?
    """)


@app.cell
def _(dots, figs, frame, pct, show):
    _same = figs[figs["figure_id"].isin(["hanke_2018", "bcv_2018", "assembly_2018"])]
    fig_same = frame(
        dots(_same),
        f"Same question, three answers: {pct(_same['figure_pct'].min())} to {pct(_same['figure_pct'].max())}",
        "Consumer price inflation from December 2017 to December 2018, by producer. Log scale",
        height=170,
    )
    show(fig_same, "Steve Hanke, Cato Institute; BCV via Central Banking; National Assembly via El Mostrador")
    return (fig_same,)


@app.cell
def _(fig_by_id, mo, pct, times):
    _b, _a, _h = (fig_by_id.loc[k, "figure_pct"] for k in ("bcv_2018", "assembly_2018", "hanke_2018"))
    mo.md(
        rf"""
    The National Assembly's figure for the whole of 2018, **{pct(_a)}**, is {times(_a, _b)} times the central bank's **{pct(_b)}**. Steve Hanke's **{pct(_h)}** is the lowest of the three.

    Each producer measured something different to reach its answer:

    - **The central bank** priced goods in shops, as statistical offices do. It is the only official figure, but it came out in May 2019, after three years without any, and the bank did not publish the detail behind it.
    - **The National Assembly**, then led by the opposition, published figures through its Finance Commission but never published its method.
    - **Steve Hanke** did not price goods. He used the black-market exchange rate and the idea that prices follow the dollar (purchasing-power parity). That method needs no price survey, but it measures what the currency lost against the dollar, which is not the same thing as what happened to shop prices.

    None of them can be checked line by line from what was published. What can be checked is that they disagree by more than tenfold on the same question, so "who do you believe" is a real question here, and the next section shows it has not gone away.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### The gap today: central bank against an independent count

    The central bank publishes again, and so does an independent counter, the Observatorio Venezolano de Finanzas (OVF). Both counted the same 17 months, January 2024 to May 2025.
    """)


@app.cell
def _(T, alt, frame, hover_rule, monthly, show):
    _both = monthly.dropna(subset=["ovf_pct"]).copy()
    _both["BCV (central bank)"] = ((1 + _both["bcv_pct"] / 100).cumprod() - 1) * 100
    _both["OVF (independent)"] = ((1 + _both["ovf_pct"] / 100).cumprod() - 1) * 100
    _names = ["BCV (central bank)", "OVF (independent)"]
    _long = _both.melt(id_vars=["month"], value_vars=_names, var_name="who", value_name="cum")
    _wide = _both[["month"]].assign(
        label=_both["month"].dt.strftime("%b %Y"),
        bcv_text=_both["BCV (central bank)"].map(lambda v: f"{v:,.0f}%"),
        ovf_text=_both["OVF (independent)"].map(lambda v: f"{v:,.0f}%"),
    )
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=6))
    _y = alt.Y("cum:Q", title="Prices since December 2023, % higher")
    _lines = alt.Chart(_long).mark_line(strokeWidth=2.5).encode(
        x=_x, y=_y, color=alt.Color("who:N", title=None, scale=alt.Scale(domain=_names, range=[T.series[0], T.series[1]]))
    )
    _ends = _long[_long["month"] == _long["month"].max()].assign(text=lambda d: d["cum"].map(lambda v: f"{v:,.0f}%"))
    _end_text = alt.Chart(_ends).mark_text(align="right", dx=-6, dy=-10, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    _rule, _pick = hover_rule(_wide, _x, "month", [alt.Tooltip("label:N", title="Month"), alt.Tooltip("bcv_text:N", title="BCV"), alt.Tooltip("ovf_text:N", title="OVF")])
    _higher = int((_both["ovf_pct"] > _both["bcv_pct"]).sum())
    fig_today = frame(
        _lines + _end_text + _rule,
        f"Same 17 months, two counts: {_both['OVF (independent)'].iloc[-1]:,.0f}% or {_both['BCV (central bank)'].iloc[-1]:,.0f}%",
        f"Cumulative inflation from January 2024, compounding each month's estimate. The OVF was higher in {_higher} of {len(_both)} months",
        height=300,
    )
    show(fig_today, "Observatorio Venezolano de Finanzas (BCV and OVF monthly series), via venezuela-in-data")
    return (fig_today,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The OVF's series in vzdata ends in May 2025. The two organizations measure prices in different ways, so neither line is the true one by default. In most months, the independent count was the higher one.

    ## 5. Pick a question

    Choose the question you want answered for 2018. The table lists every figure in this story that answers it, with its source.
    """)


@app.cell
def _(QUESTIONS, mo):
    pick_question = mo.ui.dropdown(options=QUESTIONS, value="December to December", label="Question")
    pick_question
    return (pick_question,)


@app.cell
def _(figs, imf_2018_avg, mo, pct, pd, pick_question):
    _all = pd.concat(
        [
            figs,
            pd.DataFrame([{"producer": "IMF", "figure_pct": imf_2018_avg, "question": "Annual average", "period": "2018 average over 2017 average",
                           "reported": figs["reported"].max(), "confidence": "high", "source_url": "https://www.imf.org/external/datamapper/PCPIPCH@WEO/VEN"}]),
        ],
        ignore_index=True,
    )
    _rows = _all[_all["question"] == pick_question.value].sort_values("figure_pct")
    _lines = [f"| {r.producer} | {pct(r.figure_pct)} | {r.period} | {r.reported:%b %Y} | {r.confidence} | [source]({r.source_url}) |" for r in _rows.itertuples()]
    _table = "\n".join(["| Producer | Figure | Period | Reported | Source confidence | Source |", "|---|---|---|---|---|---|", *_lines])
    _what = {
        "December to December": "Prices in December 2018 against December 2017. The figures that can be compared with each other directly.",
        "Annual average": "The average price level in 2018 against 2017. Lower than December to December when prices speed up during the year.",
        "12 months to October": "Prices in October 2018 against October 2017. It leaves out November and December, when prices rose fastest.",
        "Forecast": "Made during 2018, before the year's prices were known. Not a measurement.",
        "Not stated": "Figures whose basis could not be found. Do not compare them with the others.",
    }[pick_question.value]
    mo.md(f"**{pick_question.value}.** {_what}\n\n{_table}")


@app.cell
def _(fig_by_id, imf_2018_avg, mo, pct):
    _f = fig_by_id["figure_pct"]
    mo.md(
        rf"""
    ## Conclusions: believe the question first

    The four numbers in the headline are not one answer measured badly by three people. They are answers to four questions, from four kinds of evidence. A 12-month rate to October, a December-to-December rate, an exchange-rate estimate and a figure with no stated basis cannot be ranked against each other.

    Sorted by question, the picture is clearer. For December 2017 to December 2018, the central bank says **{pct(_f['bcv_2018'])}**, and the IMF now gives the same figure. The National Assembly said **{pct(_f['assembly_2018'])}**, and Steve Hanke, measuring the currency instead of prices, **{pct(_f['hanke_2018'])}**. For the annual average, the IMF says **{pct(imf_2018_avg)}**. The {pct(_f['imf_2019'])} and the {pct(_f['imf_2018_10'])} came from earlier IMF figures, made before the central bank published.

    So who do you believe? The central bank's figure is the only one built on official price collection, and the IMF has adopted it. It also came after three years without any official figure, and the bank did not publish the detail behind it. The OVF's higher count for 2024-2025 shows that the gap between official and independent figures did not end in 2018.

    ### Signals to watch

    - Whether the central bank keeps publishing monthly, and whether it publishes the detail behind its index.
    - The OVF series after May 2025, to see whether the gap with the central bank has closed or widened.
    - Each new IMF World Economic Outlook: its figures for past years can change between editions.
    """
    )


@app.cell
def _(mo):
    mo.accordion(
        {
            "Sources and caveats": mo.md(
                r"""
    #### Sources

    - **The 2018 figures table.** No single source lists them, so the table (`public/inflation_2018_figures.csv`) was typed in by hand from press reports and the IMF. Each row has its source URL, a confidence flag and a note on what was verified.
    - **Central bank (BCV), 130,060.2%.** Published 28-29 May 2019 with 274.4% for 2016 and 862.6% for 2017 ([Central Banking](https://www.centralbanking.com/node/4230871), [El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/)). The release found in the press does not name its basis.
    - **IMF, annual average and end of period.** The annual average (WEO series `PCPIPCH`) comes from [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). The end-of-period figure (`PCPIEPCH`) was read from the [IMF DataMapper](https://www.imf.org/external/datamapper/PCPIEPCH@WEO/VEN) on 30 November 2026 and typed in.
    - **IMF, 929,790%.** Only one source was found: [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), citing The Wall Street Journal of 28 May 2019. The IMF edition it came from, and whether it is an average or end-of-period figure, were not found.
    - **IMF forecasts.** About 13,000% in January 2018 ([Bloomberg headline](https://www.bloomberg.com/news/articles/2018-01-25/imf-sees-venezuela-inflation-soaring-to-13-000-percent-in-2018)), one million percent in July 2018 ([The Irish Times](https://www.irishtimes.com/business/economy/venezuela-s-inflation-skyrockets-to-1-million-per-cent-1.3574871)) and 1.37 million percent in the October 2018 World Economic Outlook ([Bloomberg headline](https://www.bloomberg.com/news/articles/2018-10-09/venezuela-s-2018-inflation-to-hit-1-37-million-percent-imf-says)).
    - **National Assembly.** 833,997% for the 12 months to October 2018 ([NBC News, from Reuters](https://www.nbcnews.com/news/world/venezuela-s-consumer-prices-rose-833-997-percent-past-12-n933836)); 1,698,844.2% for the whole of 2018, reported in January 2019 ([El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/)).
    - **Steve Hanke.** 80,000% a year on 31 December 2018, from the Johns Hopkins-Cato Troubled Currencies Project ([Cato Institute](https://www.cato.org/commentary/venezuelas-hyperinflation-hits-80000-year-2018), 1 January 2019).
    - **Monthly inflation, BCV and OVF.** The Observatorio Venezolano de Finanzas's [data file](https://www.observatoriodefinanzas.org/datos/inflacion-venezuela.csv), via venezuela-in-data. It holds both the central bank's and the OVF's monthly figures.

    #### Method and checks

    - **Which question each figure answers.** The Assembly's October figure and Hanke's figure state their period. The BCV's does not; the story reads it as December to December because the IMF's end-of-period series gives the same figure, to the decimal, for 2016, 2017 and 2018. The notebook checks the 2018 match.
    - **December to December and annual average** in section 2 are computed from the central bank's monthly rates: chained into a price index, then December against December, and the year's average against the year before. The notebook checks that its annual averages for 2024 and 2025 match the IMF's to within half a percentage point.
    - **The OVF comparison** compounds each organization's monthly rates over the 17 months both cover.

    #### Open items

    - **929,790%.** Find the IMF edition (probably the April 2019 World Economic Outlook) and its series. The IMF's database download refused automated requests.
    - **Hanke's article** could not be opened; its figure, date and method come from search results.
    - **The BCV's basis** is inferred from the IMF's matching figures, not from the BCV's own release, which was not found.
    - **The Assembly's full-year figure** has one source; some outlets print 1,698,488.2%.
    - **The 2018 research** used news reports only, checked on 30 November 2026 by a multi-source search with three independent reviewers per claim ([notes](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Four%20inflation%20numbers%20November%202026/)).
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
