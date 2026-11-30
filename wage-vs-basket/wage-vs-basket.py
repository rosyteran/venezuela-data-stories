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
    # A month of work, nine minutes of food

    *Venezuela's minimum wage ran a fourteen-year race against the price of food. This is how it lost, 2012-2026.*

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
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/wage-vs-basket/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    fx = pd.read_csv(f"{VZ}/bolivar_per_dollar_daily.csv", parse_dates=["date"])[["date", "rate_old_bolivares"]]
    # Typed in by hand from decrees and press reports; every row has its source URL and a confidence flag.
    wages = pd.read_csv(f"{HERE}/minimum_wage.csv", parse_dates=["effective_date"]).sort_values("effective_date")
    basket = pd.read_csv(f"{HERE}/food_basket_cendas.csv")

    # One unit for every bolívar amount: pre-2008 ("old") bolívares, as in vzdata. 1 VEF = 10^3, 1 VES = 10^8, 1 VED = 10^14.
    OLD = {"VEF": 1e3, "VES": 1e8, "VED": 1e14}


    def in_force(dates, data):
        """For each date, the wage decree in force and the official rate on that day (or the last day before it)."""
        _d = pd.DataFrame({"date": pd.to_datetime(dates)}).reset_index().sort_values("date")
        _d = pd.merge_asof(_d, wages, left_on="date", right_on="effective_date")
        _d = pd.merge_asof(_d, fx, on="date")
        _d = _d.sort_values("index").set_index("index")
        _d.index = data.index
        base = _d["base_wage"] * _d["currency"].map(OLD)
        is_usd = _d["food_bonus_currency"].eq("USD")
        food = (_d["food_bonus"] * _d["food_bonus_currency"].map(OLD)).where(~is_usd, _d["food_bonus"] * _d["rate_old_bolivares"])
        public = _d["public_sector_bonus_usd"].fillna(0) * _d["rate_old_bolivares"]
        return pd.DataFrame({"base_old": base, "food_old": base + food, "total_old": base + food + public, "rate_old": _d["rate_old_bolivares"]})


    # Each basket month against the decree in force on the last day of that month.
    basket["end"] = pd.to_datetime(basket["month"]) + pd.offsets.MonthEnd(0)
    basket = basket.join(in_force(basket["end"], basket))
    basket["basket_old"] = basket["basket_bs"] * basket["currency"].map(OLD)
    # When CENDAS gave only a dollar figure, compare in dollars at the official rate instead.
    _basket_old = basket["basket_old"].fillna(basket["basket_usd"] * basket["rate_old"])
    basket["wages_base"] = _basket_old / basket["base_old"]
    # Two bonus lines, because they describe different workers: the food bonus goes to every worker,
    # the economic war bonus (from May 2023) only to the public sector.
    basket["wages_food"] = _basket_old / basket["food_old"]
    basket["wages_public"] = (_basket_old / basket["total_old"]).where(basket["total_old"] > basket["food_old"])
    basket["label"] = pd.to_datetime(basket["month"]).dt.strftime("%b %Y")
    latest = basket.iloc[-1]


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


    def dollars(x):
        return f"${x:,.0f}" if x >= 10 else f"${x:,.2f}"

    return T, alt, basket, dollars, frame, fx, hover_rule, in_force, latest, pd, show, wages


@app.cell
def _(basket):
    # Check the method before telling the story: where CENDAS states how many base wages its basket costs,
    # the figure computed here from the bolívar amounts must match. Known exceptions: in Aug 2016, Feb 2018 and Apr 2018
    # CENDAS divided by a raise that took effect the next month; in Oct 2020 it kept the old Bs 400,000 wage
    # because the Bs 1,200,000 raise was paid without a published decree.
    _check = basket.dropna(subset=["basket_bs", "min_wages_stated"])
    _check = _check[~_check["month"].isin(["2016-08", "2018-02", "2018-04", "2020-10"])]
    _off = (_check["wages_base"] / _check["min_wages_stated"] - 1).abs()
    assert len(_check) >= 20 and _off.max() < 0.06, _check.loc[_off.idxmax(), ["month", "wages_base", "min_wages_stated"]]


@app.cell
def _(basket, dollars, latest, mo, tiles):
    first = basket.iloc[0]
    minutes = 30 * 24 * 60 / latest["wages_base"]
    tiles(
        [
            (f"{first['wages_base']:.1f} → {latest['wages_base']:,.0f}", f"minimum wages per month of a family's food, {first['label']} → {latest['label']}"),
            (f"{minutes:.0f} minutes", f"of a family's food paid for by a month's base wage, {latest['label']}"),
            (dollars(latest["base_old"] / latest["rate_old"]), f"the base wage, Bs 130 (bolívares), in dollars, {latest['label']}"),
            (f"{dollars(latest['total_old'] / latest['rate_old'])} vs {dollars(latest['basket_usd'])}", f"public-sector pay with every bonus vs the food basket, {latest['label']}"),
        ]
    )
    return first, minutes


@app.cell
def _(first, latest, minutes, mo):
    mo.md(
        rf"""
    CENDAS-FVM, the research centre of the teachers' federation, prices the food a family of five needs each month: about 60 products, from cornmeal to cheese. Coverage is uneven (see Sources and caveats below). In {first['label']}, that basket cost **{first['wages_base']:.1f}** monthly minimum wages. In {latest['label']} it cost **{latest['wages_base']:,.0f}**.

    Put another way: in {latest['label']}, a month's base minimum wage paid for about **{minutes:.0f} minutes** of the family's 30-day food basket.

    The base wage is the legal minimum wage. No worker lives on it alone. Since 2022 the government has frozen the wage and paid bonuses instead. This story shows both, because bonuses do not count toward severance or holiday pay.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Two paychecks, then five thousand

    Food prices outran the wage from 2015. The chart counts how many monthly minimum wages the CENDAS food basket cost. Where CENDAS gave a bolívar figure, both are in bolívares and the count needs no exchange rate. Where it gave only dollars (most months from 2022), the wage is converted at the official rate (the government's exchange rate). The scale is logarithmic: each gridline is ten times the one below.
    """)


@app.cell
def _(T, alt, basket, frame, hover_rule, pd, show):
    # Leave the line open where no CENDAS report was found for more than six months, so it does not draw a path the data lacks.
    _seg = (basket["end"].diff() > pd.Timedelta(days=200)).cumsum()
    _long = basket.assign(seg=_seg).melt(
        id_vars=["end", "label", "seg"], value_vars=["wages_base", "wages_food", "wages_public"], var_name="kind", value_name="wages"
    ).dropna()
    _names = {"wages_base": "Base wage only", "wages_food": "Plus food bonus (all workers)", "wages_public": "Plus public-sector bonus"}
    _long["kind"] = _long["kind"].map(_names)


    def _count(v, unit):
        return "not paid" if pd.isna(v) else (f"{v:,.1f}" if v < 10 else f"{v:,.0f}") + unit


    _wide = basket[["end", "label"]].assign(
        base_text=basket["wages_base"].map(lambda v: _count(v, " wages")),
        food_text=basket["wages_food"].map(lambda v: "not known" if pd.isna(v) else _count(v, " incomes")),
        public_text=basket["wages_public"].map(lambda v: _count(v, " incomes")),
    )
    _color = alt.Color("kind:N", title=None, scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[2], T.series[1]]))
    _x = alt.X("end:T", title=None, axis=alt.Axis(format="%Y", tickCount=10))
    _y = alt.Y("wages:Q", title="Minimum wages needed (log scale)", scale=alt.Scale(type="log", domain=[1, 10000]), axis=alt.Axis(format=",.0f"))
    _lines = alt.Chart(_long).mark_line(strokeWidth=2.5, point=alt.OverlayMarkDef(size=18, filled=True)).encode(x=_x, y=_y, color=_color, detail="seg:N")
    _events = pd.DataFrame(
        [{"end": pd.Timestamp("2018-08-20"), "label": "Aug 2018:\n5 zeros removed\nfrom the bolívar", "y": 8},
         {"end": pd.Timestamp("2022-03-15"), "label": "Mar 2022:\nwage frozen\nat Bs 130", "y": 58}]
    )
    _event_rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="end:T")
    _event_text = alt.Chart(_events).mark_text(align="right", dx=-4, baseline="top", lineBreak="\n", fontSize=11, color=T.text_secondary).encode(
        x="end:T", y=alt.Y("y:Q", scale=None), text="label:N"
    )
    _ends = _long[(_long["kind"] == "Base wage only") & _long["end"].isin([basket["end"].iloc[0], basket["end"].iloc[-1]])]
    _end_text = alt.Chart(_ends).mark_text(align="left", dx=6, dy=-10, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("wages:Q", format=",.1~f")
    )
    _rule, _pick = hover_rule(
        _wide, _x, "end",
        [alt.Tooltip("label:N", title="Month"), alt.Tooltip("base_text:N", title=_names["wages_base"]),
         alt.Tooltip("food_text:N", title=_names["wages_food"]), alt.Tooltip("public_text:N", title=_names["wages_public"])],
    )
    fig_wages = frame(
        _event_rules + _event_text + _lines + _end_text + _rule,
        f"Feeding a family took {basket['wages_base'].iloc[0]:.1f} minimum wages. Now it takes {basket['wages_base'].iloc[-1]:,.0f}",
        ["Monthly minimum wages needed to buy the CENDAS family food basket.", "Gaps: no CENDAS report found for more than six months"],
        height=340,
    )
    show(fig_wages, "CENDAS-FVM food basket and minimum wage decrees, typed in from press reports (see Sources and caveats below)")
    return (fig_wages,)


@app.cell
def _(basket, mo):
    _y = basket.assign(year=basket["end"].dt.year).groupby("year")
    _bonus = basket[basket["end"] >= "2023-05-01"]
    mo.md(
        rf"""
    Until 2014 the basket cost two to four minimum wages. From 2015 food prices ran away from the wage, and the raises never caught up. By July 2018, the last report before the August 2018 cut of five zeros from the bolívar, the basket cost **{basket.loc[basket['month'] == '2018-07', 'wages_base'].item():,.0f}** wages.

    Since March 2022 the base wage has stayed at Bs 130, while prices kept rising. In bolívares that is the whole story of the Base wage only line after 2022: one fixed number divided into a rising one.

    The two bonus lines describe different workers, so they are kept apart. The food bonus (cestaticket) goes to every worker with a formal job; the line starts in November 2015 because earlier amounts could not be sourced. From May 2023 a third line adds the economic war bonus, which only public-sector workers get. Both bonus lines drop in May 2023, when the food bonus rose to US\$40 and was fixed in dollars.

    Between May 2023 and {basket['label'].iloc[-1]}, the basket cost **{_bonus['wages_food'].min():.1f} to {_bonus['wages_food'].max():.1f}** monthly incomes for a worker with the wage and the food bonus, and **{_bonus['wages_public'].min():.1f} to {_bonus['wages_public'].max():.1f}** for a public-sector worker with every bonus. Bonuses raise pay but do not cover the basket.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Raises with a half-life

    Most raises lost value fast. Here the base wage is in US dollars, at the official rate on each day. The chart starts with the first raise after February 2018, when the official rate stopped being a near-fixed price set by the government. Before that, the official rate was far below what dollars cost on the street, so wages converted at it look much higher than they were. Each dot is a decree.
    """)


@app.cell
def _(T, alt, dollars, frame, fx, hover_rule, in_force, pd, show, wages):
    # The fixed official rate ends where the series jumps most in one day (February 2018: DIPRO to DICOM, as in vzdata).
    _jump = fx.set_index("date")["rate_old_bolivares"]
    floating_from = (_jump / _jump.shift()).idxmax()
    # Start at the first raise after the switch: the switch itself took several days and would show as a spike.
    _decrees = wages[wages["effective_date"] > floating_from].copy()
    _decrees["base_old"] = _decrees["base_wage"] * _decrees["currency"].map({"VEF": 1e3, "VES": 1e8, "VED": 1e14})
    _decrees = _decrees.drop_duplicates("base_old")  # bonus-only changes are not wage raises
    _days = fx[fx["date"] >= _decrees["effective_date"].iloc[0]].reset_index(drop=True)
    _days = _days.join(in_force(_days["date"], _days)[["base_old", "rate_old"]])
    _days["usd"] = _days["base_old"] / _days["rate_old"]
    _days["text"] = _days["usd"].map(dollars) + " a month"

    # Put each decree on the first day the rate series has after it (decrees often start on a weekend).
    _decrees = pd.merge_asof(_decrees, _days[["date", "usd"]], left_on="effective_date", right_on="date", direction="forward")
    _decrees["text"] = [f"Bs {w:,.2f} ({ {'VEF': 'bolívar fuerte', 'VES': 'bolívar soberano', 'VED': 'bolívar digital'}[c]}) = {dollars(u)}" for w, c, u in zip(_decrees["base_wage"], _decrees["currency"], _decrees["usd"])]

    # How long each raise kept half its dollar value, until the next raise.
    _halves = []
    for _start, _end, _usd in zip(_decrees["date"], list(_decrees["date"].iloc[1:]) + [_days["date"].iloc[-1]], _decrees["usd"]):
        _span = _days[(_days["date"] >= _start) & (_days["date"] < _end)]
        _below = _span[_span["usd"] < _usd / 2]
        _halves.append((_below["date"].iloc[0] - _start).days if len(_below) else None)
    halving = pd.Series(_halves, index=_decrees["effective_date"].values)

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=9))
    _y = alt.Y("usd:Q", title="US$ a month (log scale)", scale=alt.Scale(type="log", domain=[0.05, 100]), axis=alt.Axis(format="$,.2~f"))
    _line = alt.Chart(_days).mark_line(color=T.series[0], strokeWidth=2, interpolate="step-after").encode(x=_x, y=_y)
    _dots = alt.Chart(_decrees[["date", "effective_date", "usd", "text"]]).mark_point(filled=True, size=70, color=T.series[1], stroke=T.surface, strokeWidth=1.5, opacity=1).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("effective_date:T", title="Raise", format="%d %b %Y"), alt.Tooltip("text:N", title="New wage")]
    )
    _rule, _pick = hover_rule(_days, _x, "date", [alt.Tooltip("date:T", title="Day", format="%d %b %Y"), alt.Tooltip("text:N", title="Base wage")])
    _dot = alt.Chart(_days).mark_point(filled=True, size=60, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    _last = _days.iloc[[-1]]
    _last_text = alt.Chart(_last).mark_text(align="right", dx=-4, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    fig_melt = frame(
        _line + _rule + _dot + _dots + _last_text,
        f"{halving.notna().sum()} of {len(halving)} raises lost half their dollar value before the next one; those took a median of {halving.median():.0f} days",
        "Monthly base minimum wage in US dollars at the official rate, by day. Dots mark wage decrees. Log scale: each gridline is ten times the one below",
        height=330,
    )
    show(fig_melt, "Wage decrees typed in from press reports; official rate FRED (Federal Reserve Economic Data) series DEXVZUS, via venezuela-in-data")
    return fig_melt, floating_from, halving


@app.cell
def _(dollars, floating_from, halving, in_force, mo, pd, wages):
    _frozen = wages[wages["effective_date"] == "2022-03-15"]
    _then = in_force(_frozen["effective_date"], _frozen).iloc[0]
    _now = in_force([pd.Timestamp.today()], pd.DataFrame(index=[0])).iloc[0]
    mo.md(
        rf"""
    Raises came fast: {len(halving)} since {floating_from:%B %Y}. {halving.notna().sum()} of them lost half their dollar value before the next one. A raise that lost half its value did so in a median of **{halving.median():.0f} days**. The other {halving.isna().sum()} were replaced by a new raise before they lost half, so this median describes only the raises that halved.

    The last base-wage raise, on 15 March 2022, set the base wage at Bs 130, worth about **\{dollars(_then['base_old'] / _then['rate_old'])}** that day. At the latest official rate in the data the same Bs 130 is worth **\{dollars(_now['base_old'] / _now['rate_old'])}**.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. A wage in name only

    Since 2022, raises have come as bonuses set in dollars and paid in bolívares at the official rate. The bars split a month's income into its parts, for a public-sector worker who gets every bonus. The line is the food basket.
    """)


@app.cell
def _(T, alt, basket, dollars, frame, fx, in_force, pd, show, wages):
    _months = pd.date_range("2022-03-31", basket["end"].iloc[-1], freq="ME")
    _m = pd.DataFrame({"end": _months})
    _m = _m.join(in_force(_m["end"], _m))
    _m = pd.merge_asof(_m, wages[["effective_date", "food_bonus", "food_bonus_currency", "public_sector_bonus_usd"]], left_on="end", right_on="effective_date")
    _m["Base wage"] = _m["base_old"] / _m["rate_old"]
    _m["Economic war bonus (public sector)"] = _m["public_sector_bonus_usd"].fillna(0)
    _m["Food bonus (cestaticket)"] = _m["total_old"] / _m["rate_old"] - _m["Base wage"] - _m["Economic war bonus (public sector)"]
    _parts = ["Base wage", "Food bonus (cestaticket)", "Economic war bonus (public sector)"]
    _long = _m.melt(id_vars=["end"], value_vars=_parts, var_name="part", value_name="usd")
    _long["text"] = _long["usd"].map(dollars)
    _x = alt.X("yearmonth(end):T", title=None, axis=alt.Axis(format="%Y", tickCount=5))
    _y = alt.Y("usd:Q", title="US$ a month", scale=alt.Scale(domain=[0, 800]), axis=alt.Axis(format="$,.0f"))
    _bars = alt.Chart(_long).mark_bar().encode(
        x=_x, y=alt.Y("sum(usd):Q", title="US$ a month", scale=alt.Scale(domain=[0, 800]), axis=alt.Axis(format="$,.0f")),
        color=alt.Color("part:N", title=None, sort=_parts, scale=alt.Scale(domain=_parts + ["CENDAS food basket"], range=[T.series[0], T.series[2], T.series[1], T.text])),
        order=alt.Order("part_order:Q"),
        tooltip=[alt.Tooltip("yearmonth(end):T", title="Month", format="%b %Y"), alt.Tooltip("part:N", title="Part"), alt.Tooltip("text:N", title="Amount")],
    ).transform_calculate(part_order=f"indexof({_parts}, datum.part)")
    _b = basket[basket["end"] >= "2022-03-01"].dropna(subset=["basket_usd"]).assign(part="CENDAS food basket")
    _b["text"] = _b["basket_usd"].map(dollars)
    _line = alt.Chart(_b[["end", "basket_usd", "part", "text", "label"]]).mark_line(color=T.text, strokeWidth=2, point=alt.OverlayMarkDef(size=30, filled=True, color=T.text)).encode(
        x=alt.X("yearmonth(end):T"), y=alt.Y("basket_usd:Q"), color=alt.Color("part:N"),
        tooltip=[alt.Tooltip("label:N", title="Month"), alt.Tooltip("text:N", title="Food basket")],
    )
    _gap = _b.iloc[-1]
    fig_bonus = frame(
        _bars + _line,
        f"Even with every bonus, a month's pay buys {_gap['total_old'] / _gap['rate_old'] / _gap['basket_usd']:.0%} of a family's food ({_gap['label']})",
        "Monthly minimum income in US dollars at the official rate, by part, against the CENDAS family food basket",
        height=320,
    )
    show(fig_bonus, "Decrees and announcements typed in from press reports; CENDAS-FVM; official rate FRED (Federal Reserve Economic Data) series DEXVZUS, via venezuela-in-data")
    return (fig_bonus,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    The Base wage sliver at the bottom of each bar is the wage itself. It shrinks to almost nothing. The package of food bonus plus economic war bonus grows in steps: \$70 a month in May 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/05/13/claves-del-decreto-que-establece-aumento-del-ingreso-minimo-mensual-en-venezuela/)), \$100 in February 2024 ([Expansión](https://expansion.mx/mundo/2024/01/15/maduro-eleva-a-100-dolares-de-bonificaciones-mensuales-a-trabajadores)), \$130 in May 2024 ([El Diario](https://eldiario.com/2024/05/13/cuando-comenzaran-pagar-bono-guerra-economica-mayo/)), \$160 in May 2025 ([El Diario](https://eldiario.com/2025/04/30/maduro-aumento-salario-indexado/)), \$190 in March 2026 ([Finanzas Digital](https://finanzasdigital.com/bono-guerra-marzo-aumento/)) and \$240, announced on 30 April 2026 ([El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/)). The source of each step is in the matching row of `public/minimum_wage.csv`.

    Bonuses are announced, not written into the wage. They do not count when severance pay (prestaciones sociales) or holiday pay is calculated ([La Patilla](https://lapatilla.com/2026/05/01/salarios-congelados-y-bonos-devaluados-trabajadores-seguiran-calentando-las-calles/), [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/venezuela/como-se-pagara-el-salario-minimo-2026-en-venezuela-aumento-funcionara-con-bonos/); both report the same 30 April announcement, May 2026). No source found says whether they count toward pensions. The largest one, the economic war bonus, goes to public-sector workers, with smaller amounts for retirees and pensioners ([El Diario](https://eldiario.com/2026/05/01/aumento-ingreso-minimo-integral-claves/)). The 2023 decree sets the food bonus for public and private workers alike ([Gaceta Oficial 6.746](https://impactovecdn.eleco.com.ar/media/2023/05/645028665-GOE-6-746-Decreto-Ingreso-Mi-nimo-Mensual.pdf)).

    ## 4. A month's minimum pay, in days of food

    Pick a month to see how many days of the family's food a month of minimum pay covered.
    """)


@app.cell
def _(basket, mo):
    _options = {row["label"]: row["month"] for _, row in basket.iloc[::-1].iterrows()}
    pick_month = mo.ui.dropdown(options=_options, value=basket["label"].iloc[-1], label="Month")
    pick_month
    return (pick_month,)


@app.cell
def _(T, alt, basket, frame, mo, pd, pick_month, show):
    _row = basket[basket["month"] == pick_month.value].iloc[0]
    _pays = ["Base wage only", "Plus food bonus", "Plus public-sector bonus"]
    _days = pd.DataFrame(
        {"pay": _pays, "days": [30 / _row[c] for c in ("wages_base", "wages_food", "wages_public")]}
    ).dropna()


    def _say(days):
        if days >= 1:
            return f"{days:.1f} days"
        if days * 24 >= 1:
            return f"{days * 24:.1f} hours"
        return f"{days * 24 * 60:.0f} minutes"


    _days["text"] = _days["days"].map(_say)
    _x = alt.X("days:Q", title="Days of food for a family of five", scale=alt.Scale(domain=[0, 30], clamp=True))
    _y = alt.Y("pay:N", title=None, sort=_pays)
    _month = alt.Chart(pd.DataFrame({"days": [30]})).mark_bar(color=T.grid, height=18).encode(x=_x)
    _bars = alt.Chart(_days).mark_bar(height=18, cornerRadiusEnd=3).encode(
        x=_x, y=_y, color=alt.Color("pay:N", legend=None, scale=alt.Scale(domain=_pays, range=[T.series[0], T.series[2], T.series[1]])),
        tooltip=[alt.Tooltip("pay:N", title="Pay"), alt.Tooltip("text:N", title="Covers")],
    )
    _text = alt.Chart(_days).mark_text(align="left", dx=6, fontSize=12, fontWeight=600, color=T.text).encode(
        x=alt.X("days:Q", scale=alt.Scale(domain=[0, 30], clamp=True)), y=_y, text="text:N"
    )
    _grey = alt.Chart(_days).mark_bar(color=T.grid, height=18).encode(x=alt.datum(30), x2=alt.datum(0), y=_y)
    _fig = frame(
        _grey + _bars + _text,
        f"{_row['label']}: a month on the base wage fed a family for {_say(30 / _row['wages_base'])}",
        "Grey bar: a 30-day month. The basket is the monthly cost of food for a family of five",
        height=55 * len(_days),
    )
    mo.vstack([show(_fig, "CENDAS-FVM; minimum wage decrees"), mo.md(f"CENDAS figure for {_row['label']}: [source]({_row['source_url']}).")])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusions: a race lost twice

    In 2013 a minimum-wage worker could feed a family of five for a month with a little over two months' pay. By late 2026 the base wage bought minutes of that food.

    The fall had two stages. From 2016 to 2021, food prices outran the wage. The government decreed raises every few months, and after February 2018 most lost half their dollar value before the next one. From 2022, the government stopped raising the wage at all. It froze it at Bs 130 and paid bonuses in dollars instead.

    Bonuses raised pay but not to the basket's cost: with every bonus, a public-sector worker earned about a third of what the basket cost in October 2026. And because bonuses are not wages, they leave severance and holiday pay tied to Bs 130.

    ### Signals to watch

    - The base wage: any decree that moves it from Bs 130, or folds the bonuses into it.
    - The bonuses: the next step after \$240, and whether private-sector workers get more than the food bonus.
    - The CENDAS basket report; none was found for May to December 2025, and reports resume with January 2026.
    """)


@app.cell
def _(mo):
    mo.accordion(
        {
            "Sources and caveats": mo.md(
                r"""
    #### Sources

    - **Minimum wage table.** No ready-made wage series exists. The table (`public/minimum_wage.csv`) was typed in by hand from Gaceta Oficial decrees as reported by the press, law firms (KPMG, Forvis Mazars, Littler) and Wikipedia. Each row has its source URL and a confidence flag. No source states the food bonus amounts before November 2015, so "wage plus bonuses" starts then. The 2023-2026 bonus steps are announcements; only the 2023 one was found in the Gaceta Oficial. The US\$190 step is dated by its first payment, 13 March 2026. The US\$240 step is dated by its announcement, 30 April 2026, so April 2026 counts it; the date of its first payment was not found.
    - **Food basket.** CENDAS-FVM's Canasta Alimentaria Familiar, the monthly cost of about 60 foods for a family of five (57 in 2013, 58 in 2016). It is food only; CENDAS's wider basket (Canasta Básica Familiar) adds services and other goods, and headlines often mix the two. The table (`public/food_basket_cendas.csv`) was typed in from press reports of CENDAS releases, because the CENDAS website could not be opened. Two values (December 2014, June 2015) are the food part of the wider basket, matched to the food basket through later CENDAS figures. No figure from CENDA, a different organisation, is used. In March 2022 the source's headline and body disagree (US\$417.16 vs 471.16); 471.16 is used.
    - **Dollar values.** The official rate (FRED `DEXVZUS`, via [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data)). The street rate was higher for most of these years, so dollar values here are, if anything, too generous. Before February 2018 the official rate barely moved: about Bs 4.29 a dollar until February 2013, 6.28 until March 2016 and about 10 until February 2018 (visible in the FRED series itself). Section 2 starts after that.

    #### Method and checks

    - **Wages needed.** The basket's cost divided by the wage decree in force on the last day of that month. Where CENDAS gave a bolívar figure, both are in bolívares and no exchange rate is used. Where it gave only a dollar figure (most months from 2022), the wage is converted at the official rate on the last day of the month, so the count can differ from CENDAS's own by a few percent. The notebook checks its counts against the ones CENDAS publishes, and all but four agree within 6%. In August 2016, February 2018 and April 2018 CENDAS divided by the next month's raise. In October 2020 CENDAS kept the old wage (Bs 400,000), because the raise to Bs 1,200,000 was paid without a published decree. This story counts the raise from October 2020, when it applied retroactively. Some reports date it 1 November.
    - **One earner, one family.** "Wages needed" sets one worker's pay against the food of a family of five, as CENDAS does. Many households have more than one earner, so a household's position can be better than the count suggests.
    - **The bonus lines.** "Plus food bonus" is what any formally employed minimum-wage worker should get. "Plus public-sector bonus" is the most a minimum-wage worker could receive, not what a typical private-sector worker gets.
    - **Currencies.** Amounts are in the bolívar of the day: bolívar fuerte (to August 2018), bolívar soberano (to September 2021), bolívar digital (since). The notebook converts all of them to pre-2008 bolívares before dividing, as in the [Fourteen zeros](../bolivar-14-zeros/) story.

    #### Open items

    - **Coverage is uneven:** one value for 2012, a few a year until 2021, monthly from 2022, and **no report found for May to December 2025**.
    - **Fact check (29 November 2026).** Every row's source was re-opened ([report](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/wage_story.md)). Each row's `fact_check` column says what was verified and what is still open. Still open: the exact dates of the January and May 2014 raises, the March 2018 raise date (1 March or 15 February), whether the May and September 2026 basket values exclude the new drinking-water add-on, and decree numbers for 2020 and 2022.
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
