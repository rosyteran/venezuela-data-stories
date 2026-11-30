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
    # Fourteen zeros

    *How Venezuela erased its currency three times, and why the zeros kept coming back. A data story, 2007–2026.*
    """)


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and helpers, and the data. Hidden in the app.
    import math
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.charts import big_number
    from vzdata.style import LIGHT as T
    from vzdata.transform import FRED_2008_REBASE, REDENOMINATIONS, detect_redenominations

    # The data comes from the public vzdata repo on GitHub, so the notebook runs the same locally and in a browser.
    # Locally refreshed data shows up here only after it is pushed to GitHub.
    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data"
    fx = pd.read_csv(f"{VZ}/processed/bolivar_per_dollar_daily.csv", parse_dates=["date"])
    imf = pd.read_csv(f"{VZ}/processed/inflation_annual_imf.csv")
    retrieved = pd.read_csv(f"{VZ}/raw/RETRIEVED.txt", header=None).iloc[0, 0]

    CURRENCY = ["old bolívares", "bolívares fuertes", "bolívares soberanos", "bolívares digitales"]
    NEW_NAME = ["bolívar fuerte", "bolívar soberano", "bolívar digital"]


    def frame(chart, title, subtitle, height=300, width="container"):
        """vzdata's look for an Altair chart: left-aligned title, quiet axes, no border."""
        if height is not None:
            chart = chart.properties(width=width, height=height)
        return (
            chart.properties(
                title=alt.TitleParams(title, subtitle=subtitle, anchor="start", fontSize=17, fontWeight=600,
                                      color=T.text, subtitleColor=T.text_secondary, subtitleFontSize=12, offset=14)
            )
            .configure(background=T.surface, font="Helvetica Neue, Helvetica, Arial, sans-serif")
            .configure_view(stroke=None)
            .configure_axis(gridColor=T.grid, domainColor=T.axis, tickColor=T.axis, labelColor=T.text_secondary,
                            titleColor=T.text_secondary, labelFontSize=11, titleFontSize=11, titleFontWeight="normal")
            .configure_legend(orient="top", direction="horizontal", labelColor=T.text, titleColor=T.text_secondary,
                              labelFontSize=12, symbolStrokeWidth=3)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover for exact values.</span>'
        return mo.vstack([chart, mo.md(note)], gap=0.25)


    def hover_rule(data, x, field, tooltip):
        """A vertical rule that follows the pointer and carries the tooltip (Altair's standard multi-line tooltip)."""
        pick = alt.selection_point(fields=[field], nearest=True, on="pointerover", empty=False, clear="pointerout")
        rule = alt.Chart(data).mark_rule(color=T.axis, strokeWidth=1).encode(
            x=x, opacity=alt.condition(pick, alt.value(1), alt.value(0)), tooltip=tooltip
        ).add_params(pick)
        return rule, pick


    def money(x):
        """US dollars in words a reader can picture, down to fractions of a cent."""
        if x >= 1:
            return f"${x:,.0f}" if x >= 10 else f"${x:,.2f}"
        cents = x * 100
        if cents >= 1:
            return f"{cents:,.0f}¢"
        return f"1/{1 / cents:,.0f} of a cent" if 1 / cents < 1e6 else f"1/{big_number(1 / cents)} of a cent"


    # Price of a dollar in the currency people used that day: old bolívares with the zeros removed so far taken out.
    zeros_so_far = sum((fx["date"] >= d).astype(int) * z for d, z in REDENOMINATIONS)
    fx["day_rate"] = fx["rate_old_bolivares"] / 10.0**zeros_so_far
    fx["currency"] = [CURRENCY[i] for i in sum((fx["date"] >= d).astype(int) for d, _ in REDENOMINATIONS)]
    last = fx.iloc[-1]
    end_2007 = fx[fx["date"].dt.year == 2007].iloc[-1]
    return (
        FRED_2008_REBASE,
        NEW_NAME,
        REDENOMINATIONS,
        T,
        alt,
        big_number,
        detect_redenominations,
        end_2007,
        frame,
        fx,
        hover_rule,
        imf,
        last,
        math,
        money,
        pd,
        retrieved,
        show,
    )


@app.cell
def _(
    FRED_2008_REBASE,
    REDENOMINATIONS,
    big_number,
    detect_redenominations,
    end_2007,
    fx,
    last,
    math,
    mo,
):
    # Check the headline before telling it: the three cuts must multiply to 10^14.
    detected = detect_redenominations(fx.set_index("date")["rate_reported"])
    total_zeros = round(math.log10(FRED_2008_REBASE)) + sum(z for _, z in detected)
    factor_today = fx["rate_old_bolivares"].iloc[-1] / fx["rate_reported"].iloc[-1]
    assert [z for _, z in detected] == [5, 6], detected
    assert total_zeros == 14 == sum(z for _, z in REDENOMINATIONS)
    assert math.isclose(factor_today, 1e14, rel_tol=1e-9), factor_today

    rise = last["rate_old_bolivares"] / end_2007["rate_old_bolivares"]
    saved_2007 = 1_000_000 / end_2007["rate_old_bolivares"]
    saved_now = 1_000_000 / last["rate_old_bolivares"]

    mo.hstack(
        [
            mo.stat(value=f"${saved_2007:,.0f}", label="1,000,000 bolívares at the end of 2007", bordered=True),
            mo.stat(value="1 billionth of a cent", label=f"the same savings, {last['date']:%B %Y}", bordered=True),
            mo.stat(value=f"{total_zeros} zeros", label="removed from the currency, 2008–2021", bordered=True),
            mo.stat(value=f"{big_number(rise)}×", label="rise in the price of a dollar since 2007", bordered=True),
        ],
        widths="equal",
        gap=1,
    )
    return detected, factor_today, saved_2007, total_zeros


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Nobody stole the money. Venezuela's government removed zeros from the currency three times, in 2008, 2018 and 2021: **14 zeros** in all. Each cut was meant to make prices readable again. Each time, inflation brought the zeros back, because the government kept paying its bills by printing money.

    This story follows the zeros in five steps:

    1. **The cuts.** Three in 13 years, each bigger than the last.
    2. **The dollar.** What one US dollar cost, counted in the bolívares of 2007.
    3. **The comeback.** How fast the removed zeros returned.
    4. **The people.** What happened to savings, wages, pensions and cash. You can try it with your own savings.
    5. **The world.** How Venezuela compares with Germany, Hungary and Zimbabwe, and what the collapse did to its neighbours.

    Every chart is interactive: hover over it to read the exact values.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Three cuts in 13 years, each bigger than the last

    The first cut waited ten years for the second. The third came only three years after that, and it was the biggest.
    """)


@app.cell
def _(NEW_NAME, REDENOMINATIONS, T, alt, frame, last, pd, show):
    _steps = pd.DataFrame(
        {"date": [pd.Timestamp("2006-01-01")] + [d for d, _ in REDENOMINATIONS] + [last["date"]],
         "total": [0, 3, 8, 14, 14]}
    )
    _cuts = pd.DataFrame(
        [
            {"date": d, "zeros": z, "total": t, "label": f"{d:%b %Y}: −{z} zeros", "ratio": f"{10**z:,} → 1", "name": n}
            for (d, z), t, n in zip(REDENOMINATIONS, (3, 8, 14), NEW_NAME)
        ]
    )
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=6))
    _y = alt.Y("total:Q", title="Zeros removed so far", scale=alt.Scale(domain=[0, 16]), axis=alt.Axis(values=[0, 3, 8, 14]))
    _line = alt.Chart(_steps).mark_line(interpolate="step-after", color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _tips = [
        alt.Tooltip("date:T", title="Took effect", format="%d %B %Y"),
        alt.Tooltip("zeros:Q", title="Zeros removed"),
        alt.Tooltip("ratio:N", title="Old → new"),
        alt.Tooltip("name:N", title="New currency"),
        alt.Tooltip("total:Q", title="Zeros removed so far"),
    ]
    _dots = alt.Chart(_cuts).mark_point(filled=True, size=140, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(
        x=_x, y=_y, tooltip=_tips
    )
    _labels = alt.Chart(_cuts).mark_text(align="left", dx=10, dy=-14, fontSize=12, color=T.text).encode(x=_x, y=_y, text="label:N")
    fig_cuts = frame(_line + _dots + _labels, "Each cut was bigger, and came sooner", "Zeros removed from the bolívar, cumulative", height=260)
    show(fig_cuts, "Venezuelan redenomination decrees (dates as used by vzdata)")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    | Cut | Took effect | Old → new | New currency |
    |---|---|---|---|
    | 1 | 1 January 2008 | 1,000 → 1 | *bolívar fuerte* ("strong bolívar") |
    | 2 | 20 August 2018 | 100,000 → 1 | *bolívar soberano* ("sovereign bolívar") |
    | 3 | 1 October 2021 | 1,000,000 → 1 | *bolívar digital* (informal name; the decree calls it a "new monetary expression" and keeps the Bs. symbol) |
    """)


@app.cell
def _(detected, factor_today, mo, total_zeros):
    mo.accordion(
        {
            "How each cut worked: the decrees": mo.md(r"""
    In each case the government announced the cut weeks or months in advance by decree in the *Gaceta Oficial*. Shops had to show prices in both currencies for a while, and old and new notes circulated together.

    - **2008.** First announced by President Chávez on 15 February 2007. Decree 5.229 was published on 6 March 2007. New notes ran from Bs.F 2 to Bs.F 100. At the official rate of 2.15 Bs.F per dollar, the Bs.F 100 note was worth about \$46.50 at launch (my calculation).
    - **2018.** In March 2018 the government decreed a cut of only three zeros (Decree 3.332, Gaceta Oficial 41.366), postponed it twice (from 4 June to 4 August, then to 20 August), and on 25 July replaced it with a five-zero cut. The five-zero cut is Decree 3.548 (Gaceta Oficial 41.446). That is why some outlets say "three zeros" for 2018, and others count "eight zeros" by 2021 (3 + 5). On the same weekend, the bolívar was devalued by about 95–96%, to about 60 per dollar, and pegged to the government's cryptocurrency, the Petro (1 Petro = 3,600 Bs.S).
    - **2021.** Announced 5 August 2021. Decree 4.553 was published the next day, 6 August 2021 (Gaceta Oficial 42.185). Dual pricing began on 1 September 2021.

    **Notes worth less than their paper.** The largest note before the 2018 cut, Bs.F 100,000, was worth about \$2.42 at the street rate when it was announced in November 2017 ([Bloomberg](https://www.bloomberg.com/news/articles/2017-11-02/new-100-000-bolivar-note-worth-2-42-now-coming-to-venezuela)). In March 2021 the new Bs.S 1,000,000 note was worth about \$0.52 at the official rate. By 2016 notes of Bs. 20 and below cost more to print than they were worth, and Venezuela imported banknotes by the planeload, mostly printed abroad. These printing figures come from secondary press. See the research notes before you reuse them.
    """),
            "How the data confirms 14 zeros": mo.md(
                rf"""
    The exchange-rate series (FRED `DEXVZUS`) already quotes pre-2008 rates in the 2008 currency, so `vzdata` multiplies them by 1,000: that is the 2008 cut, 3 zeros. The 2018 and 2021 cuts show up in the data as one-day drops of the rate, found on **{detected[0][0]:%d %B %Y}** ({detected[0][1]} zeros) and **{detected[1][0]:%d %B %Y}** ({detected[1][1]} zeros). The 2021 date is the first trading day after the cut took effect on Friday 1 October.

    3 + {detected[0][1]} + {detected[1][1]} = **{total_zeros} zeros**, and one bolívar today equals {factor_today:.0e} bolívares of 2007 (100 trillion). The notebook stops with an error if any of these checks fails.
    """
            ),
        }
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. The dollar became 43 trillion times more expensive

    The cuts hide the rise: after each one, the price of a dollar starts again from a small number. This chart puts the zeros back. It shows the official price of one US dollar, counted in the bolívares of 2007. Each step up the scale is 1,000 times the one below.
    """)


@app.cell
def _(
    REDENOMINATIONS,
    T,
    alt,
    big_number,
    end_2007,
    frame,
    fx,
    hover_rule,
    last,
    pd,
    show,
):
    _weekly = fx.set_index("date").resample("W").last().dropna().reset_index()
    _weekly = pd.concat([_weekly, fx.tail(1)]).drop_duplicates("date")
    _weekly["old_text"] = _weekly["rate_old_bolivares"].map(big_number)
    _weekly["day_text"] = [f"{r:,.2f} {c}" if r < 100 else f"{r:,.0f} {c}" for r, c in zip(_weekly["day_rate"], _weekly["currency"])]

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=10))
    _y = alt.Y(
        "rate_old_bolivares:Q",
        title=None,
        scale=alt.Scale(type="log", domain=[100, 1e19]),
        axis=alt.Axis(
            values=[1e3, 1e6, 1e9, 1e12, 1e15, 1e18],
            labelExpr="{'1000': '1 thousand', '1000000': '1 million', '1000000000': '1 billion', '1000000000000': '1 trillion', '1000000000000000': '1 quadrillion', '1000000000000000000': '1 quintillion'}[datum.value]",
        ),
    )
    _line = alt.Chart(_weekly).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _rule, _pick = hover_rule(
        _weekly, _x, "date",
        [
            alt.Tooltip("date:T", title="Week of", format="%d %b %Y"),
            alt.Tooltip("old_text:N", title="$1 in bolívares of 2007"),
            alt.Tooltip("day_text:N", title="$1 in that day's currency"),
        ],
    )
    _dot = alt.Chart(_weekly).mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    _cuts = pd.DataFrame([{"date": d, "label": f"{d:%b %Y}: −{z} zeros"} for d, z in REDENOMINATIONS])
    _cut_rules = alt.Chart(_cuts).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="date:T")
    _cut_text = alt.Chart(_cuts.iloc[[0, 2]]).mark_text(align="left", dx=4, y=8, fontSize=11, color=T.text_secondary).encode(
        x="date:T", text="label:N"
    ) + alt.Chart(_cuts.iloc[[1]]).mark_text(align="right", dx=-4, y=8, fontSize=11, color=T.text_secondary).encode(x="date:T", text="label:N")

    # In February 2018 the official series stops quoting a fixed rate and starts quoting an auction rate (DICOM).
    _jump = fx.loc[[(fx["rate_reported"] / fx["rate_reported"].shift()).idxmax()]]
    _jump = _jump.assign(label=f"Feb 2018: official rate jumps from {fx.loc[_jump.index[0] - 1, 'rate_reported']:,.0f} to {_jump['rate_reported'].iloc[0]:,.0f}")
    _jump_dot = alt.Chart(_jump).mark_point(size=90, color=T.text_secondary, strokeWidth=1.5).encode(x="date:T", y=_y)
    _jump_text = alt.Chart(_jump).mark_text(align="right", dx=-10, fontSize=11, color=T.text_secondary).encode(x="date:T", y=_y, text="label:N")

    _ends = pd.DataFrame(
        [
            {"date": end_2007["date"], "rate_old_bolivares": end_2007["rate_old_bolivares"], "label": f"2007: {end_2007['rate_old_bolivares']:,.0f}"},
            {"date": last["date"], "rate_old_bolivares": last["rate_old_bolivares"], "label": f"{last['date']:%b %Y}: {big_number(last['rate_old_bolivares'])}"},
        ]
    )
    _end_dots = alt.Chart(_ends).mark_point(filled=True, size=70, color=T.series[0], opacity=1).encode(x="date:T", y=_y)
    _end_text = alt.Chart(_ends.iloc[[0]]).mark_text(align="left", dx=-4, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(
        x="date:T", y=_y, text="label:N"
    ) + alt.Chart(_ends.iloc[[1]]).mark_text(align="right", dx=4, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(
        x="date:T", y=_y, text="label:N"
    )

    fig_dollar = frame(
        _cut_rules + _cut_text + _line + _jump_dot + _jump_text + _end_dots + _end_text + _rule + _dot,
        "What one US dollar cost, in the bolívares of 2007",
        "Official exchange rate, with the removed zeros put back (log scale)",
        height=340,
    )
    show(fig_dollar, "FRED series DEXVZUS (Federal Reserve Bank of St. Louis) via vzdata; redenomination dates from Venezuelan law")


@app.cell
def _(big_number, end_2007, last, mo):
    mo.md(
        rf"""
    At the end of 2007 a dollar cost about **{end_2007['rate_old_bolivares']:,.0f}** bolívares, at a rate the government fixed. By {last['date']:%B %Y} it cost about **{big_number(last['rate_old_bolivares'])}** bolívares of 2007. In today's money that is about {last['rate_reported']:,.0f} bolívares digitales.

    One caveat makes the real story worse, not better. Until February 2018 the government fixed the official rate, and it hid most of the fall. The street (parallel) rate was much higher, so the real collapse started years before this line shows it.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The zeros came back

    Removing zeros changes the units, not the economy. If the central bank keeps printing money, prices and the dollar keep rising, and the new currency fills up with zeros again.

    This chart measures that directly. On the day of each cut, the line starts at zero. Then it counts how many zeros the price of a dollar has added back since that day. When a line reaches its dashed line, that cut has been undone.

    The 2008 cut is left out: the government froze the official rate from 2008 to 2018, so it says nothing about market prices.
    """)


@app.cell
def _(T, alt, detected, frame, fx, hover_rule, math, pd, show):
    _rate = fx.set_index("date")["rate_reported"]
    _cut_dates = [d for d, _ in detected] + [None]
    _frames, undone = [], {}
    for (_cut, _zeros), _next in zip(detected, _cut_dates[1:]):
        _after = _rate.loc[_cut : _next - pd.Timedelta(days=1)] if _next else _rate.loc[_cut:]  # stop the day before the next cut
        _s = pd.DataFrame({"day": (_after.index - _cut).days, "date": _after.index, "back": (_after / _after.iloc[0]).map(math.log10)})
        _s["cut"], _s["removed"] = f"{_cut:%Y} cut", _zeros
        _full = _s[_s["back"] >= _zeros]
        undone[_cut.year] = _full.iloc[0] if len(_full) else None
        _frames.append(_s)
    comeback = pd.concat(_frames)
    back_2021 = comeback[comeback["cut"] == "2021 cut"].iloc[-1]
    _s18 = comeback[comeback["cut"] == "2018 cut"]
    back_2018_2weeks = _s18[_s18["day"] <= 14]["back"].iloc[-1]

    _weekly = comeback[comeback["day"] % 7 == 0]
    _wide = _weekly.pivot(index="day", columns="cut", values="back").reset_index()
    _wide["text_2018"] = _wide["2018 cut"].map(lambda v: "" if pd.isna(v) else f"{v:.1f} of 5 zeros back")
    _wide["text_2021"] = _wide["2021 cut"].map(lambda v: "" if pd.isna(v) else f"{v:.1f} of 6 zeros back")

    _color = alt.Color("cut:N", title=None, scale=alt.Scale(domain=["2018 cut", "2021 cut"], range=[T.series[0], T.series[1]]))
    _x = alt.X("day:Q", title="Days since the cut", axis=alt.Axis(tickCount=8))
    _y = alt.Y("back:Q", title="Zeros added back", scale=alt.Scale(domain=[0, 6.5]), axis=alt.Axis(values=[0, 1, 2, 3, 4, 5, 6]))
    _lines = alt.Chart(_weekly).mark_line(strokeWidth=2.5).encode(x=_x, y=_y, color=_color)
    _targets = pd.DataFrame([{"cut": "2018 cut", "removed": 5, "label": "2018 cut removed 5 zeros"},
                             {"cut": "2021 cut", "removed": 6, "label": "2021 cut removed 6 zeros"}])
    _target_rules = alt.Chart(_targets).mark_rule(strokeDash=[4, 4], strokeWidth=1.5).encode(y="removed:Q", color=_color)
    _target_text = alt.Chart(_targets).mark_text(align="left", x=4, dy=-8, fontSize=11, color=T.text_secondary).encode(y="removed:Q", text="label:N")
    _u = undone[2018]
    _undone = pd.DataFrame([{"day": _u["day"], "back": 5, "label": f"Undone after {_u['day']} days ({_u['date']:%b %Y})"}])
    _undone_dot = alt.Chart(_undone).mark_point(filled=True, size=120, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _undone_text = alt.Chart(_undone).mark_text(align="left", dx=10, dy=14, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    _now = pd.DataFrame([{"day": back_2021["day"], "back": back_2021["back"], "label": f"{back_2021['back']:.1f} of 6 back so far"}])
    _now_dot = alt.Chart(_now).mark_point(filled=True, size=120, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _now_text = alt.Chart(_now).mark_text(align="right", dx=-8, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    _rule, _pick = hover_rule(
        _wide, _x, "day",
        [alt.Tooltip("day:Q", title="Days since the cut"), alt.Tooltip("text_2018:N", title="2018 cut"), alt.Tooltip("text_2021:N", title="2021 cut")],
    )
    _dots = alt.Chart(_weekly).mark_point(filled=True, size=60, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, color=_color, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_comeback = frame(
        _target_rules + _target_text + _lines + _undone_dot + _undone_text + _now_dot + _now_text + _rule + _dots,
        "The zeros came back",
        "Zeros the price of a dollar has added back since each cut",
        height=320,
    )
    show(fig_comeback, "FRED series DEXVZUS via vzdata; cut dates found in the data")
    return back_2018_2weeks, back_2021, undone


@app.cell
def _(back_2018_2weeks, back_2021, fx, mo, undone):
    mo.md(
        rf"""
    **The 2018 cut was swallowed twice.** On the day of the cut, the old rate of 248,210 bolívares per dollar became **2.48** sovereign bolívares. The next day the government devalued the new currency by about 95%, to **59.85** per dollar. That devaluation alone brought back {back_2018_2weeks:.1f} zeros within two weeks ([Bloomberg, 18 Aug 2018](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)). Inflation did the rest. Measured from the rate on the day of the cut, all five zeros were back in **{undone[2018]['day']} days**: on {undone[2018]['date']:%d %B %Y} a dollar cost {fx.set_index('date').loc[undone[2018]['date'], 'rate_reported']:,.0f} sovereign bolívares, more than the 248,210 bolívares fuertes of the day before the cut. Measured from the devalued rate of 59.85, about 3.7 zeros were back after two years and about 4.8 by September 2021, just before the next cut.

    **The 2021 cut is slower, but not stopped.** About five years later, {back_2021['back']:.1f} of its six zeros are back. Inflation fell from hyperinflation to "only" a few hundred percent a year, so the zeros return more slowly. They are still returning.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Why the zeros came back: inflation

    Every cut came in the middle of high inflation. The 2008 cut came with inflation at about 30% a year. The 2018 cut came in the middle of hyperinflation. The 2021 cut came as hyperinflation was ending, but prices still rose by more than 1,500% that year.
    """)


@app.cell
def _(REDENOMINATIONS, T, alt, frame, hover_rule, imf, pd, show):
    _inf = imf[imf["year"] >= 1999].copy()
    _inf["kind"] = _inf["is_projection"].map({False: "Actual", True: "IMF projection"})
    _inf["text"] = _inf["inflation_pct"].map(lambda v: f"{v:,.0f}% a year")
    _proj = _inf[_inf["year"] >= _inf.loc[~_inf["is_projection"], "year"].max()]
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=alt.Scale(domain=[1999, int(_inf["year"].max()) + 1]))
    _y = alt.Y(
        "inflation_pct:Q", title=None, scale=alt.Scale(type="log", domain=[5, 200_000]),
        axis=alt.Axis(values=[10, 100, 1000, 10_000, 100_000], labelExpr="format(datum.value, ',') + '%'"),
    )
    _actual = alt.Chart(_inf[~_inf["is_projection"]]).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _future = alt.Chart(_proj).mark_line(color=T.series[0], strokeWidth=2.5, strokeDash=[4, 4]).encode(x=_x, y=_y)
    _cut_years = pd.DataFrame(
        [{"year": d.year, "zeros": z, "inflation_pct": imf.loc[imf["year"] == d.year, "inflation_pct"].item()} for d, z in REDENOMINATIONS]
    )
    _cut_years["label"] = [f"{y} cut (−{z} zeros): {v:,.0f}%" for y, z, v in zip(_cut_years["year"], _cut_years["zeros"], _cut_years["inflation_pct"])]
    _cut_dots = alt.Chart(_cut_years).mark_point(filled=True, size=130, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _cut_text = alt.Chart(_cut_years).mark_text(align="right", dx=-10, dy=-10, fontSize=12, color=T.text).encode(x=_x, y=_y, text="label:N")
    _rule, _pick = hover_rule(_inf, _x, "year", [alt.Tooltip("year:Q", title="Year"), alt.Tooltip("text:N", title="Inflation"), alt.Tooltip("kind:N", title="Series")])
    _dot = alt.Chart(_inf).mark_point(filled=True, size=60, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_inflation = frame(
        _actual + _future + _cut_dots + _cut_text + _rule + _dot,
        "Every cut came during high inflation",
        "Average consumer price inflation, % a year (log scale). Dashed: IMF projection",
        height=320,
    )
    show(fig_inflation, "IMF World Economic Outlook (series PCPIPCH) via vzdata")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Sources disagree on how bad 2018 was.** The IMF's current series gives about 65,000% for 2018. The central bank (BCV) reported 130,060%, the opposition-led National Assembly about 1.7 million%, and an early IMF estimate 929,790% ([Wikipedia, Hyperinflation in Venezuela](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), a secondary source that collects all of them). The BCV stopped publishing inflation data for several years (sources date the gap from 2015 or 2016) and released it only in May 2019. Whichever source you trust, prices rose by tens of thousands of percent in one year.

    ## 4. The people: savings, wages, pensions and cash

    Removing zeros changes only the numbers printed on notes. The inflation that caused the zeros wiped out everything people held in bolívares.

    ### Try it: what would your savings be worth?

    Pick a year and an amount. The calculator changes your dollars into bolívares at the end of that year, keeps them as cash with no interest, and converts them back at the official rate on each day since.
    """)


@app.cell
def _(last, mo):
    save_year = mo.ui.dropdown(options=[str(y) for y in range(2007, int(last["date"].year))], value="2007", label="Year you saved")
    save_amount = mo.ui.number(start=1, stop=10_000_000, step=1, value=1000, label="US dollars changed into bolívares")
    mo.hstack([save_year, save_amount], justify="start", gap=2)
    return save_amount, save_year


@app.cell
def _(
    T,
    alt,
    frame,
    fx,
    hover_rule,
    last,
    mo,
    money,
    pd,
    save_amount,
    save_year,
    show,
):
    _start = fx[fx["date"].dt.year == int(save_year.value)].iloc[-1]
    _path = fx[fx["date"] >= _start["date"]].set_index("date")["rate_old_bolivares"].resample("W").last().dropna()
    _path = pd.concat([_path, fx.set_index("date")["rate_old_bolivares"].tail(1)])
    _path = _path[~_path.index.duplicated()].reset_index()
    _path["usd"] = save_amount.value * _start["rate_old_bolivares"] / _path["rate_old_bolivares"]
    _path["text"] = _path["usd"].map(money)
    worth_now = _path["usd"].iloc[-1]
    _lost = 1 - worth_now / save_amount.value
    _lost = f"{_lost:.1%}" if _lost < 0.999 else "more than 99.9%"

    _ticks = [10.0**k for k in range(7, -15, -3)]
    _lo, _hi = max(worth_now / 10, 1e-14), save_amount.value * 10
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8))
    _y = alt.Y(
        "usd:Q", title=None, scale=alt.Scale(type="log", domain=[_lo, _hi]),
        axis=alt.Axis(
            values=[v for v in _ticks if _lo <= v <= _hi],
            labelExpr="datum.value >= 1 ? '$' + format(datum.value, ',') : datum.value >= 0.01 ? format(datum.value * 100, ',') + '¢' : '1/' + format(1 / (datum.value * 100), ',.0f') + ' of a cent'",
        ),
    )
    _line = alt.Chart(_path).mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}).encode(
        x=_x, y=_y, y2=alt.datum(_lo)
    )
    _rule, _pick = hover_rule(_path, _x, "date", [alt.Tooltip("date:T", title="Week of", format="%d %b %Y"), alt.Tooltip("text:N", title="Your savings, in US dollars")])
    _dot = alt.Chart(_path).mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    _ends = _path.iloc[[0, -1]]
    _end_dots = alt.Chart(_ends).mark_point(filled=True, size=90, color=T.series[0], opacity=1).encode(x=_x, y=_y)
    _end_text = alt.Chart(_ends.iloc[[0]]).mark_text(align="left", dx=8, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text="text:N"
    ) + alt.Chart(_ends.iloc[[1]]).mark_text(align="right", dx=-8, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text="text:N"
    )
    fig_savings = frame(
        _line + _end_dots + _end_text + _rule + _dot,
        f"${save_amount.value:,.0f} saved in bolívares in {save_year.value} is worth {money(worth_now)} today",
        "Value in US dollars at the official rate, no interest (log scale: each step is 1,000 times smaller)",
        height=300,
    )
    mo.vstack(
        [
            mo.hstack(
                [
                    mo.stat(value=f"${save_amount.value:,.0f}", label=f"changed into bolívares, end of {save_year.value}", bordered=True),
                    mo.stat(value=money(worth_now), label=f"worth on {last['date']:%d %b %Y}", bordered=True),
                    mo.stat(value=_lost, label="of the value lost", bordered=True),
                ],
                widths="equal",
                gap=1,
            ),
            show(fig_savings, "FRED series DEXVZUS via vzdata; no interest assumed"),
        ]
    )


@app.cell
def _(big_number, end_2007, last, mo, saved_2007):
    mo.md(
        rf"""
    The default story is starker still. **1,000,000 bolívares** saved at the end of 2007 were worth **\${saved_2007:,.0f}**. In {last['date']:%B %Y} they were worth about **one billionth of a cent**. To hold **one dollar** today, you would have needed to save about {big_number(last['rate_old_bolivares'])} bolívares in 2007: about **{big_number(last['rate_old_bolivares'] / end_2007['rate_old_bolivares'])} dollars** at 2007 rates.

    The official rate makes these figures, if anything, too kind. For most of the 2010s, people could only buy dollars on the street, at a far higher price.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Wages and pensions

    | When | Pay | In US dollars | Source |
    |---|---|---|---|
    | Sep 2017 | Bs. 150,000 a month, one motorcycle messenger's pay (not the minimum wage) | about \$5.55, at about Bs. 27,000 per dollar | [Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/) |
    | Sep 2018, after the 2018 cut | Bs.S 1,800 a month | about \$28–30 (official rate) | [Bloomberg](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation) |
    | Jan 2019 | Bs.S 18,000 minimum wage | about \$6 (parallel rate) | [UPI](https://www.upi.com/Top_News/World-News/2019/01/15/Maduro-raises-minimum-wage-in-Venezuela-to-6-per-month/9171547575404/) |
    | Jun 2021, before the 2021 cut | Bs.S 10,000,000 "integral" minimum income (7,000,000 wage + 3,000,000 food bonus) | about \$3.30–3.54, depending on the rate | [Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/); [EFE via Chilevisión](https://www.chilevision.cl/noticias/internacional/venezuela-aumenta-el-salario-minimo-integral-en-17778-y-lo-ubica-en-10-millones-de-bolivares-equivalen-a-us-354/) |
    | Mar 2022 to today | Bs. 130 base wage, frozen | about \$30 then, under \$0.50 in Apr 2026 | [Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026) |
    | From 30 Apr 2026 | "integral" minimum income, paid as bonuses (base wage still Bs. 130) | \$240, up from about \$190 | [El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/); [Infobae](https://www.infobae.com/venezuela/2026/05/05/venezuela-aplaza-de-nuevo-la-reforma-salarial-el-aumento-a-240-dolares-ira-en-bonos-no-en-salario/) |

    The base wage still exists, but almost nobody lives on it. Income now comes as bonuses fixed in dollars, and those bonuses **do not count toward pensions, severance or vacation pay** ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    Pensions are tied to the base wage. In April 2026 the state pension was **130 bolívares, about \$0.30 a month**, plus a bonus of about \$58 ([Latin Times](https://www.latintimes.com/inflation-devastates-venezuelas-elderly-monthly-pensions-become-worthless-596519)). A charity for the elderly estimates that a pensioner needs \$450–500 a month for food alone (same source). A basic food basket for a family of five costs about \$570 a month ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    ### Cash: from too many notes to no notes

    - **Weighing money.** By October 2016 the largest note was worth less than 10 US cents. Shops began weighing stacks of notes instead of counting them ([Bloomberg headline](https://www.bloomberg.com/news/articles/2016-10-31/tired-of-counting-piles-of-cash-venezuelans-start-weighing-them)).
    - **ATM queues.** In September 2017 the ATM withdrawal limit was Bs. 20,000, under one US dollar, and people stood in long lines at cash machines ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - **Notes worth less than paper.** In 2019, artisans in Colombia wove handbags from up to 1,200 old notes and sold them to tourists for about \$12. The notes themselves were worth almost nothing ([Al Jazeera, Dec 2019](https://www.aljazeera.com/economy/2019/12/24/venezuelas-currency-worth-more-as-craft-paper-than-as-money)).
    - **Bread by the stack.** Just before the 2021 cut, one loaf of bread cost seven 1,000,000-bolívar notes ([Al Jazeera, Oct 2021](https://www.aljazeera.com/economy/2021/10/1/venezuela-introduces-new-currency-drops-six-zeros)).
    - **Cash disappears.** By 2021 physical cash was only about **2–3% of the money supply**: Al Jazeera put it at 2% in March 2021, citing the central bank, down from 7% a few years earlier, and the consultancy Ecoanalítica at just under 3% in February 2021 ([Al Jazeera, Mar 2021](https://www.aljazeera.com/economy/2021/3/15/cashless-venezuela-maduro-pushes-for-digital-money-amid-shortage); [El Diario, Feb 2021](https://eldiario.com/2021/02/13/no-hay-bolivar-venezuela-operaciones/)).

    ### People stopped using the bolívar

    When a currency loses value this fast, people stop using it. In 2012, about **5%** of commercial transactions in Venezuela were in foreign currency. By 2021 it was about **66%**, according to the consultancy Ecoanalítica ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/)). Its later surveys found 53% in May 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/06/09/en-venezuela-circulan-us4825-millones-en-efectivo-mientras-aumentan-transacciones-en-divisas/)) and 45% in February 2024 ([La Patilla](https://lapatilla.com/2024/03/20/dolarizacion-en-venezuela-el-45-de-las-transacciones-en-el-pais-son-en-divisas-segun-estudio/)). All four figures are Ecoanalítica's share of sampled transactions paid in foreign currency. The February 2024 survey covered 10 cities and about 41,000 transactions; the sources do not describe the earlier samples. The 2012 figure comes from a single secondary source. The samples change between surveys, so they are listed here as points and not drawn as one trend. In May 2023 Ecoanalítica estimated about **\$4.8 billion in US dollar notes** circulating in Venezuela, against the equivalent of \$1.3 billion in bolívar notes (Bloomberg Línea, same article).

    People with dollars from remittances, tips or exports got by. People paid only in bolívares, such as pensioners and public employees, did not.

    ## 5. The world: how 14 zeros compare

    Venezuela is not the worst case in history. Zimbabwe removed 25 zeros in three cuts, and Hungary in 1946 ended with a ratio of about 4 × 10<sup>29</sup> old pengő per forint. But Venezuela removed more zeros than Germany in 1923.
    """)


@app.cell
def _(T, alt, frame, pd, show, total_zeros):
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
    zeros_by_country["is_venezuela"] = zeros_by_country["country"].str.startswith("Venezuela")
    zeros_by_country["label"] = [f"{z:g}  ({n})" for z, n in zip(zeros_by_country["zeros"], zeros_by_country["note"])]

    _y = alt.Y("country:N", title=None, sort=None, axis=alt.Axis(labelColor=T.text, labelFontSize=12, ticks=False, domain=False))
    _x = alt.X("zeros:Q", title="Zeros removed", scale=alt.Scale(domain=[0, 38]))
    _bars = alt.Chart(zeros_by_country).mark_bar(cornerRadiusEnd=4, height=18).encode(
        x=_x, y=_y,
        color=alt.condition(alt.datum.is_venezuela, alt.value(T.series[1]), alt.value(T.series[0])),
        tooltip=[alt.Tooltip("country:N", title="Episode"), alt.Tooltip("zeros:Q", title="Zeros removed"), alt.Tooltip("note:N", title="Cuts")],
    )
    _text = alt.Chart(zeros_by_country).mark_text(align="left", dx=6, fontSize=11, color=T.text).encode(x=_x, y=_y, text="label:N")
    fig_world = frame(
        _bars + _text,
        "Venezuela's 14 zeros among selected currency cuts",
        "Zeros removed through redenominations. Not shown: Brazil (about 12, 1986–94), Yugoslavia",
        height=300,
    )
    show(fig_world, 'Wikipedia, "Redenomination" and "Hyperinflation in Zimbabwe" (secondary sources)')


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

    Venezuela's row is not in the 2012 table. Its peak comes from the National Assembly's index, via a secondary source ([Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela)). The doubling time uses the same idea as the table: 30 × ln 2 ÷ ln(1 + 2.33) ≈ 17.3 days. The economist Steve Hanke ranked Venezuela's episode 23rd of 58 for severity, based on its peak in mid-2018, but among the longest: 29 months and counting when he wrote in 2019 ([Cato](https://www.cato.org/articles/venezuelas-hyperinflation-29-months-counting); snippet only, page not fetched). Venezuela's was a long, grinding hyperinflation, not a short explosion.

    ### Why other cuts worked and Venezuela's did not

    Removing zeros has worked elsewhere, but only **after** inflation was brought under control:

    - **Turkey, 2005.** Turkey removed six zeros after an IMF-backed program, signed in 2002, had cut inflation from rates often above 60% in the 1990s to about 9% by late 2004 ([NPR, May 2005](https://www.npr.org/2005/05/05/4632069/turkey-to-drop-currency-zeros-to-battle-inflation)). The new lira kept its value for years.
    - **Brazil, 1994.** The *Plano Real* first introduced a temporary unit tied to the dollar, the URV, alongside a fiscal clean-up, and only then launched the new currency. Monthly inflation fell from 48% in June 1994 to 1.9% in August ([Wikipedia, Hyperinflation in Brazil](https://en.wikipedia.org/wiki/Hyperinflation_in_Brazil); background in [Wikipedia, Plano Real](https://en.wikipedia.org/wiki/Plano_Real)).

    In this story's reading, none of Venezuela's cuts came with a stabilisation plan like Turkey's or Brazil's, and money printing kept financing government spending. The economist José Manuel Puente told Reuters in 2021 that the zeros "being removed today will soon return" ([Reuters via Yahoo](https://www.yahoo.com/news/venezuela-subtract-six-zeros-currency-110646118.html)). Section 3 shows they did.

    ### What it did to the neighbours

    - **The largest displacement crisis in the Americas.** About **7.9 million** Venezuelans live abroad, and more than 6.9 million of them are in 17 Latin American and Caribbean countries (the UNHCR series in `vzdata` counts 7.73 million for 2026; [UNHCR Global Appeal 2026, PDF](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)). Colombia alone hosted about 2.9 million in 2023 and gave ten-year protection status to more than 1.9 million ([UNHCR 2024 summary, PDF](https://www.unhcr.org/sites/default/files/2025-06/Venezuela%20GR2024%20Situation%20Summary%20FINAL%20v3.pdf)). The World Bank put US\$1.6 billion into Colombia's response ([World Bank](https://www.worldbank.org/en/results/2021/10/31/supporting-colombian-host-communities-and-venezuelan-migrants-during-the-covid-19-pandemic)).
    - **A border economy built on worthless notes.** In Cúcuta, the Colombian city where most people cross the border, migrants made paper wallets, belts and purses from about 800–1,000 old bolívar notes each and sold them on the street ([AP via Fox News](https://www.foxnews.com/us/venezuelans-recycle-worthless-bolivar-bills-into-crafts)).
    - **Smuggling.** Subsidised gasoline cost about 5 US cents a gallon in Venezuela, against \$4.36 in Colombia in 2014 (one outlet's figures), so fuel and goods were smuggled across the border on a large scale ([Christian Science Monitor](https://m.csmonitor.com/World/Americas/2014/0509/As-cost-of-Venezuelan-goods-go-up-Colombian-smugglers-feel-the-pinch)).
    - **Default.** In November 2017 Venezuela announced it would restructure its debt and then missed bond payments, and S&P declared a default ([Fortune/Reuters](https://fortune.com/2017/11/21/venezuela-debt-restructure-maduro-default/)). The IMF froze relations in 2019 over which government to recognise ([Bloomberg](https://www.bloomberg.com/news/articles/2019-04-10/imf-freezes-venezuela-funds-as-members-debate-who-s-president)). They were reported restored in April 2026 ([IMF FAQ](https://www.imf.org/en/countries/ven/faq-imf-reengagement-with-venezuela)).

    ## What the 14 zeros teach

    1. **Zeros are a symptom.** Each cut removed zeros from the notes but not the cause, which was a government paying its bills by printing money. Measured from the rate on the day of the 2018 cut, all five zeros were back in 709 days. Measured from the devalued rate, about 4.8 were back by September 2021.
    2. **The cost fell on people who held bolívares.** Savings, pensions and wages paid in bolívares were wiped out. People with access to dollars got by, so the collapse also widened inequality.
    3. **Fix inflation first, then cut zeros.** Turkey and Brazil show that a new currency holds its value only when it follows a real stabilisation.

    **Where things stand (November 2026).** The 2021 bolívar has lost a bit more than two of its six zeros. The IMF projects inflation of about 470% for 2026, as an annual average (about 337% December to December; dashed line in the inflation chart). Unless that changes, this story's view is that a fourth cut is likely.

    ### What to watch next

    - **The dollar rate.** When `vzdata` refreshes its data, section 3 updates on its own and shows how many zeros are back.
    - **Monthly inflation from the BCV.** Gaps in the data have come before every crisis.
    - **Any new currency plan.** Whether it comes with a fiscal plan decided the outcome in Turkey and Brazil.
    """)


@app.cell
def _(mo, retrieved):
    mo.accordion(
        {
            "Sources and caveats": mo.md(
                rf"""
    **Data:** FRED series `DEXVZUS` (Federal Reserve Bank of St. Louis), the official bolívar per US dollar rate, and IMF World Economic Outlook series `PCPIPCH`, annual inflation. Both are downloaded and cleaned by [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data) (data retrieved {retrieved}).

    - **Official rate.** Every dollar value here uses the official rate. Until 2018 the government fixed it, and the street rate was much higher, so these figures understate how fast bolívares lost value before 2018.
    - **Inflation sources disagree.** BCV (130,060%), IMF and National Assembly (about 1.7 million %) figures for 2018 differ by more than an order of magnitude. The chart uses the IMF WEO series as downloaded by `vzdata` (65,374% for 2018, an annual average). Older IMF vintages differ widely: the October 2018 WEO projected 1.37 million %. The BCV and National Assembly figures are December over December.
    - **Secondary and unfetched sources.** Several numbers come from news articles or Wikipedia rather than primary documents. Some pages blocked automated checks, so these figures rest on earlier research or search snippets: the Bloomberg 2016 and August 2018 articles, the Cato rankings ("of 58", "29 months"), the UNHCR and Colombia migration figures, the NPR article on Turkey and the 2014 gasoline prices. Check them against the original before republishing.
    - **Hand-entered comparisons.** The zeros-by-country chart uses ratios from Wikipedia's "Redenomination" page. Germany's total counts the single 1923 cut. Argentina and Peru are sums of their cuts.
    - **Research notes and fact check.** The notes with every URL are in [research_notes](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes). The story was fact-checked twice, the second time on 29 November 2026 against every source that could be fetched ([first check](https://github.com/rosyteran/venezuela-data-stories/blob/main/reports/Bol%C3%ADvar%20story%20fact%20check.md); [second check, part 1](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part1.md) and [part 2](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part2.md)). The items above remain open.
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
