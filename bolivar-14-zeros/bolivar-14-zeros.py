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

    *How Venezuela cut zeros from its currency three times, and why they kept coming back. A data story, 2007-2026.*

    [Leer en español](es/)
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
                              labelFontSize=12, symbolStrokeWidth=3)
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
        tiles,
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
    money,
    tiles,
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

    tiles(
        [
            (f"${saved_2007:,.0f}", "1,000,000 bolívares at the end of 2007"),
            (money(saved_now), f"the same savings, {last['date']:%B %Y}"),
            (f"{total_zeros} zeros", "removed from the currency, 2008-2021"),
            (f"{big_number(rise)}×", "rise in the price of a dollar since 2007"),
        ]
    )
    return detected, factor_today, rise, total_zeros


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Venezuela's government removed zeros from the currency three times, in 2008, 2018 and 2021 (economists call this a redenomination). Removing three zeros turns 1,000 old bolívares into 1 new bolívar. In all, **14 zeros** came off. Each cut was meant to make prices readable again, and each time inflation brought the zeros back. In my reading, the cause was a government paying its bills by printing money ([Georgetown Journal of International Affairs, 2020](https://gjia.georgetown.edu/2020/02/26/political-economy-of-venezuela-and-pdvsa/)).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Three cuts in 13 years, each bigger than the last

    The second cut came ten years after the first, and the third only three years after the second. The third was the biggest.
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
    fig_cuts = frame(_line + _dots + _labels, "Zeros removed: 3 in 2008, 5 in 2018, 6 in 2021", "Zeros removed from the bolívar, cumulative", height=260)
    show(fig_cuts, "Venezuelan currency decrees (dates as used by vzdata, the author's Python package, venezuela-in-data)")


@app.cell
def _(detected, factor_today, mo, total_zeros):
    mo.accordion(
        {
            "How each cut worked: the decrees": mo.md(r"""
    | Cut | Took effect | Old → new | New currency |
    |---|---|---|---|
    | 1 | 1 January 2008 | 1,000 → 1 | *bolívar fuerte* ("strong bolívar") |
    | 2 | 20 August 2018 | 100,000 → 1 | *bolívar soberano* ("sovereign bolívar") |
    | 3 | 1 October 2021 | 1,000,000 → 1 | *bolívar digital* |

    *Bolívar digital* is an informal name; the decree calls it a "new monetary expression" and keeps the Bs. symbol. Bs.F stands for bolívar fuerte and Bs.S for bolívar soberano.

    In each case the government announced the cut weeks or months in advance by decree in the *Gaceta Oficial* (the official gazette). Shops had to show prices in both currencies for a while, and old and new notes circulated together.

    - **2008.** First announced by President Chávez on 15 February 2007. Decree 5.229 was published on 6 March 2007. New notes ran from Bs.F 2 to Bs.F 100. At the official rate of 2.15 Bs.F per dollar ([Expansión, 7 Mar 2007](https://expansion.mx/economia/2007/3/7/quitan-3-ceros-al-bolivar-venezolano)), the Bs.F 100 note was worth about \$46.50 at launch (my calculation).
    - **2018.** In March 2018 the government decreed a cut of only three zeros (Decree 3.332, Gaceta Oficial 41.366) and postponed it twice (from 4 June to 4 August, then to 20 August). On 25 July it replaced the plan with a five-zero cut. The five-zero cut is Decree 3.548 (Gaceta Oficial 41.446). That is why some outlets say "three zeros" for 2018, and others count "eight zeros" by 2021 (3 + 5). On the weekend before the cut took effect, the bolívar was devalued (its official value was cut) by about 95-96%, to about 60 per dollar ([Investing.com](https://www.investing.com/news/economy-news/venezuela-launchesone-of-greatest-fx-devaluations-in-history-1580080)), and pegged to the government's cryptocurrency, the Petro (1 Petro = 3,600 Bs.S; [Fortune](https://fortune.com/2018/08/22/venezuela-redenomination-sovereign-bolivar/)).
    - **2021.** Announced 5 August 2021. Decree 4.553 was published the next day, 6 August 2021 (Gaceta Oficial 42.185). Dual pricing began on 1 September 2021.

    The largest note before the 2018 cut, Bs.F 100,000, was worth about \$2.42 at the parallel rate (also called the street rate) when it was announced in November 2017 ([Bloomberg](https://www.bloomberg.com/news/articles/2017-11-02/new-100-000-bolivar-note-worth-2-42-now-coming-to-venezuela)). In March 2021 the new Bs.S 1,000,000 note was worth about \$0.52 at the official rate ([Reuters via Oman Observer](https://www.omanobserver.om/ampArticle/2538)). By 2016 notes of Bs. 20 and below cost more to print than they were worth, and Venezuela imported banknotes by the planeload, mostly printed abroad ([Latin Post, Feb 2016](https://www.latinpost.com/articles/113330/20160204/venezuela-up-for-more-inflation-country-orders-banknotes-by-the-planeload.htm); secondary press).
    """),
            "How the data confirms 14 zeros": mo.md(
                rf"""
    The exchange-rate series (FRED `DEXVZUS`) already quotes pre-2008 rates in the 2008 currency, so `vzdata` multiplies them by 1,000: that is the 2008 cut, 3 zeros. The 2018 and 2021 cuts show up in the data as one-day drops of the rate, found on **{detected[0][0]:%d %B %Y}** ({detected[0][1]} zeros) and **{detected[1][0]:%d %B %Y}** ({detected[1][1]} zeros). The 2021 date is the first trading day after the cut took effect on Friday 1 October.

    3 + {detected[0][1]} + {detected[1][1]} = **{total_zeros} zeros**, and one bolívar today equals 100 trillion bolívares of 2007. The notebook stops with an error if any of these checks fail.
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
    rise,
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
    # The 2018 label sits on a second row so it cannot run into the 2008 label on a narrow screen.
    _cut_text = alt.Chart(_cuts.iloc[[0, 2]]).mark_text(align="left", dx=4, y=8, fontSize=11, color=T.text_secondary).encode(
        x="date:T", text="label:N"
    ) + alt.Chart(_cuts.iloc[[1]]).mark_text(align="right", dx=-4, y=24, fontSize=11, color=T.text_secondary).encode(x="date:T", text="label:N")

    # In February 2018 the official series stops quoting a fixed rate and starts quoting an auction rate (DICOM).
    _jump = fx.loc[[(fx["rate_reported"] / fx["rate_reported"].shift()).idxmax()]]
    _jump = _jump.assign(label=f"Feb 2018: official rate jumps\nfrom {fx.loc[_jump.index[0] - 1, 'rate_reported']:,.0f} to {_jump['rate_reported'].iloc[0]:,.0f} bolívares fuertes per dollar")
    _jump_dot = alt.Chart(_jump).mark_point(size=90, color=T.text_secondary, strokeWidth=1.5).encode(x="date:T", y=_y)
    _jump_text = alt.Chart(_jump).mark_text(align="right", dx=-10, lineBreak="\n", fontSize=11, color=T.text_secondary).encode(x="date:T", y=_y, text="label:N")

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
        f"A dollar cost {big_number(rise)} times more bolívares of 2007 by {last['date']:%Y}",
        "Official exchange rate, with the removed zeros put back (log scale)",
        height=340,
    )
    show(fig_dollar, "FRED series DEXVZUS (Federal Reserve Bank of St. Louis) via vzdata; redenomination dates from Venezuelan law")


@app.cell
def _(big_number, end_2007, last, mo):
    mo.md(
        rf"""
    At the end of 2007 a dollar cost about **{end_2007['rate_old_bolivares']:,.0f}** bolívares, at a rate the government fixed. By {last['date']:%B %Y} it cost about **{big_number(last['rate_old_bolivares'])}** bolívares of 2007. In the bolívar digital, today's currency, that is about {last['rate_reported']:,.0f} bolívares.

    The official rate understates the collapse. Until February 2018 the government fixed the official rate, and the fixed rate hid most of the fall. In February 2018 the official series switched to the rate of a government auction system (DICOM), which is why the line jumps. The parallel rate (also called the street rate) was much higher, so the real collapse started years before this line shows it.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The zeros came back

    Removing zeros changes the units that prices are written in. If the government keeps printing money, prices and the dollar keep rising, and the new currency fills up with zeros again.

    This chart measures that directly. On the day of each cut, the line starts at zero. Then it counts how many zeros the price of a dollar has added back since that day. When a line reaches its dashed line, that cut has been undone.

    The 2008 cut is left out: the government fixed the official rate from 2008 to 2018, so it says nothing about market prices.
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
    # The day after the 2018 cut the official rate went from 2.48 to 59.85: a devaluation, not inflation.
    _dev = _s18[_s18["day"] >= 1].iloc[0]
    _deval = pd.DataFrame([{"day": _dev["day"], "back": _dev["back"], "label": f"{_dev['date']:%d %b %Y}: devaluation, +{_dev['back']:.1f} zeros in a day"}])
    _deval_dot = alt.Chart(_deval).mark_point(filled=True, size=90, color=T.text_secondary, stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _deval_text = alt.Chart(_deval).mark_text(align="left", dx=10, dy=4, fontSize=11, color=T.text_secondary).encode(x=_x, y=_y, text="label:N")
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
        _target_rules + _target_text + _lines + _deval_dot + _deval_text + _undone_dot + _undone_text + _now_dot + _now_text + _rule + _dots,
        f"The 2018 cut was undone in {undone[2018]['day']} days",
        ["Zeros the price of a dollar has added back since each cut.",
         f"The 2018 line includes the devaluation the day after the cut ({_dev['back']:.1f} zeros)"],
        height=320,
    )
    show(fig_comeback, "FRED series DEXVZUS via vzdata; cut dates found in the data")
    return back_2018_2weeks, back_2021, undone


@app.cell
def _(back_2018_2weeks, back_2021, fx, mo, undone):
    mo.md(
        rf"""
    The 2018 cut was undone in two stages. On the day of the cut, the old rate of 248,210 bolívares per dollar became **2.48** sovereign bolívares. The next day the government devalued the new currency, cutting its official value by about 95%, to **59.85** per dollar. That devaluation alone brought back {back_2018_2weeks:.1f} zeros within two weeks ([Bloomberg, 18 Aug 2018](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)).

    Inflation did the rest. Counted from the rate on the day of the cut, all five zeros were back in **{undone[2018]['day']} days**. On {undone[2018]['date']:%d %B %Y} a dollar cost {fx.set_index('date').loc[undone[2018]['date'], 'rate_reported']:,.0f} sovereign bolívares, more than the 248,210 bolívares fuertes of the day before the cut. Counted from the devalued rate of 59.85, about 3.7 zeros were back after two years and about 4.8 by September 2021, just before the next cut (FRED data, chart above).

    The 2021 cut is being undone more slowly. About five years later, {back_2021['back']:.1f} of its six zeros are back. Inflation fell from hyperinflation to tens or hundreds of percent a year, so the zeros return more slowly, but they still return.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Inflation at each cut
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
    # The 2021 label goes below the line (the line falls to the right of that point); the older labels sit above it.
    _cut_text = alt.Chart(_cut_years.iloc[:2]).mark_text(align="right", dx=-10, dy=-10, fontSize=12, color=T.text).encode(
        x=_x, y=_y, text="label:N"
    ) + alt.Chart(_cut_years.iloc[2:].assign(label=lambda d: d["label"].str.replace(": ", ":\n"))).mark_text(
        align="left", dx=10, dy=-20, lineBreak="\n", fontSize=12, color=T.text
    ).encode(x=_x, y=_y, text="label:N")  # two lines, so the label fits right of the point on a phone
    _rule, _pick = hover_rule(_inf, _x, "year", [alt.Tooltip("year:Q", title="Year"), alt.Tooltip("text:N", title="Inflation"), alt.Tooltip("kind:N", title="Series")])
    _dot = alt.Chart(_inf).mark_point(filled=True, size=60, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_inflation = frame(
        _actual + _future + _cut_dots + _cut_text + _rule + _dot,
        "Every cut came during high inflation",
        ["Average consumer price inflation, % a year", "(log scale: each step is 10 times the one below).", "Dashed: projection by the International Monetary Fund (IMF)"],
        height=320,
    )
    show(fig_inflation, "IMF World Economic Outlook (series PCPIPCH) via vzdata")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. The people: savings, wages, pensions and cash

    Removing zeros changes only the numbers printed on notes. The inflation behind each cut wiped out the value of what people held in bolívares.

    ### Savings calculator

    Pick a year and an amount. The calculator changes your dollars into bolívares at the end of that year, keeps them as cash with no interest, and converts them back at the official rate on each day since.

    Before 2018 few people could buy or sell dollars at the official rate; most paid the much higher parallel rate. Treat the result as the loss at the government's own rate, not what a saver actually got.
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
    tiles,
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
            tiles(
                [
                    (f"${save_amount.value:,.0f}", f"changed into bolívares, end of {save_year.value}"),
                    (money(worth_now), f"worth on {last['date']:%d %b %Y}"),
                    (_lost, "of the value lost"),
                ]
            ),
            show(fig_savings, "FRED series DEXVZUS via vzdata; no interest assumed"),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Wages and pensions

    - Sep 2017: Bs. 150,000 a month, one motorcycle messenger's pay (not the minimum wage), about \$5.55, at about Bs. 27,000 per dollar ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - Sep 2018, after the 2018 cut: Bs.S 1,800 a month, about \$28-30 (official rate) ([Bloomberg](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)).
    - Jan 2019: Bs.S 18,000 minimum wage, about \$6 (parallel rate) ([UPI](https://www.upi.com/Top_News/World-News/2019/01/15/Maduro-raises-minimum-wage-in-Venezuela-to-6-per-month/9171547575404/)).
    - Jun 2021, before the 2021 cut: Bs.S 10,000,000 "integral" minimum income (7,000,000 wage + 3,000,000 food bonus), about \$3.30-3.54 depending on the rate ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/); [EFE via Chilevisión](https://www.chilevision.cl/noticias/internacional/venezuela-aumenta-el-salario-minimo-integral-en-17778-y-lo-ubica-en-10-millones-de-bolivares-equivalen-a-us-354/)).
    - Mar 2022 to today: Bs. 130 base wage, frozen, about \$30 then and under \$0.50 in Apr 2026 ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).
    - From 30 Apr 2026: "integral" minimum income, paid as bonuses (base wage still Bs. 130), \$240, up from about \$190 ([El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/); [Infobae](https://www.infobae.com/venezuela/2026/05/05/venezuela-aplaza-de-nuevo-la-reforma-salarial-el-aumento-a-240-dolares-ira-en-bonos-no-en-salario/)).

    The base wage still exists. Income now comes as bonuses fixed in dollars, and those bonuses **do not count toward pensions, severance or vacation pay** ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    Pensions are tied to the base wage. In April 2026 the state pension was **130 bolívares, about \$0.30 a month**, plus a bonus of about \$58 ([Latin Times](https://www.latintimes.com/inflation-devastates-venezuelas-elderly-monthly-pensions-become-worthless-596519)). The charity Convite AC estimates that a pensioner needs \$450-500 a month for food alone (same source). A basic food basket for a family of five costs about \$570 a month ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    ### Cash shrank to 2-3% of the money supply

    - In September 2017 the ATM withdrawal limit was Bs. 20,000, under one US dollar, and people stood in long lines at cash machines ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - Just before the 2021 cut, one loaf of bread cost seven 1,000,000-bolívar notes ([Al Jazeera, Oct 2021](https://www.aljazeera.com/economy/2021/10/1/venezuela-introduces-new-currency-drops-six-zeros)).
    - By 2021 physical cash was only about **2-3% of the money supply**. Al Jazeera put it at 2% in March 2021, citing the central bank, down from 7% a few years earlier. The consultancy Ecoanalítica put it at just under 3% in February 2021 ([Al Jazeera, Mar 2021](https://www.aljazeera.com/economy/2021/3/15/cashless-venezuela-maduro-pushes-for-digital-money-amid-shortage); [El Diario, Feb 2021](https://eldiario.com/2021/02/13/no-hay-bolivar-venezuela-operaciones/)).

    ### Foreign currency took a large share of payments

    In 2012, about **5%** of commercial transactions in Venezuela were in foreign currency. By 2021 it was about **66%**, according to the consultancy Ecoanalítica ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/)). Its later surveys found 53% in May 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/06/09/en-venezuela-circulan-us4825-millones-en-efectivo-mientras-aumentan-transacciones-en-divisas/)) and 45% in February 2024 ([La Patilla](https://lapatilla.com/2024/03/20/dolarizacion-en-venezuela-el-45-de-las-transacciones-en-el-pais-son-en-divisas-segun-estudio/)). In May 2023 Ecoanalítica estimated about **\$4.8 billion in US dollar notes** circulating in Venezuela, against the equivalent of \$1.3 billion in bolívar notes (Bloomberg Línea, same article).

    People paid only in bolívares, such as pensioners and public employees, bore the loss.

    ## 5. Venezuela's 14 zeros are among the most on record

    Zimbabwe removed 25 zeros in three cuts. Hungary in 1946 ended with a ratio of about 4 × 10<sup>29</sup> (a 4 followed by 29 zeros) old pengő per forint, the largest ratio shown. Venezuela removed more zeros than Germany in 1923 and Brazil in 1986-94. Yugoslavia probably removed more than Venezuela (more than 20 zeros in 1990-94), but that total is my own arithmetic and no source confirms it, so it is not in the chart.
    """)


@app.cell
def _(T, alt, frame, pd, show, total_zeros):
    # Hand-entered from the research notes. Source: Wikipedia "Redenomination" (secondary), Zimbabwe
    # confirmed by Wikipedia "Hyperinflation in Zimbabwe". Hungary's 4e29 is a theoretical ratio.
    # Brazil: 1,000 x 1,000 x 1,000 x 2,750 (1986, 1989, 1993, 1994), from the central bank (BCB) via the first fact check.
    zeros_by_country = pd.DataFrame(
        [
            ("Hungary (1946)", 29.6, "1 cut, theoretical ratio"),
            ("Zimbabwe (2006-09)", 25, "3 cuts"),
            ("Venezuela (2008-21)", 14, "3 cuts"),
            ("Brazil (1986-94)", 12.4, "4 cuts"),
            ("Germany (1923)", 12, "1 cut"),
            ("Argentina (1983-92)", 11, "3 cuts"),
            ("Peru (1985-91)", 9, "2 cuts"),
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
        "Venezuela's 14 zeros: among the most on record",
        "Zeros removed from the currency, selected cases. Not shown: Yugoslavia (more than 20, 1990-94, my unconfirmed arithmetic)",
        height=330,
    )
    show(fig_world, 'Wikipedia, "Redenomination" and "Hyperinflation in Zimbabwe" (secondary sources); Brazil from its central bank (BCB)')


@app.cell(hide_code=True)
def _(back_2021, last, mo):
    mo.md(rf"""
    The number of zeros reflects how long inflation lasted. By peak monthly inflation, a measure of how intense it was, Venezuela was far from the extremes.

    At its peak, in September 2018, prices in Venezuela doubled about every 17 days (monthly inflation of 233% in the National Assembly index, via [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela); the doubling time is my calculation, and the formula is in the [research notes](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes)). In the Hanke-Krus table of world hyperinflations, prices doubled every 3.7 days in Germany in October 1923 ([Hanke-Krus, 2012, PDF](https://www.bcci.bg/resources/files/hanke-krus-hyperinflation-table.pdf)). In Zimbabwe in November 2008 they doubled every 24.7 hours. In Hungary in July 1946 they doubled every 15 hours.

    ### Turkey and Brazil: cuts paired with a plan against inflation

    Turkey and Brazil removed zeros together with, or after, a plan to bring inflation under control:

    - **Turkey, 2005.** Turkey removed six zeros after an IMF-backed program, signed in 2002, had cut inflation from rates often above 60% in the 1990s to about 9% by late 2004 ([NPR, May 2005](https://www.npr.org/2005/05/05/4632069/turkey-to-drop-currency-zeros-to-battle-inflation)).
    - **Brazil, 1994.** The *Plano Real* first introduced a temporary unit tied to the dollar, the URV, alongside a fiscal clean-up, and only then launched the new currency. Monthly inflation fell from 48% in June 1994 to 1.9% in August ([Wikipedia, Hyperinflation in Brazil](https://en.wikipedia.org/wiki/Hyperinflation_in_Brazil); background in [Wikipedia, Plano Real](https://en.wikipedia.org/wiki/Plano_Real)).

    In my reading, none of Venezuela's cuts came with a stabilization plan like Turkey's or Brazil's, and money printing kept financing government spending. The economist José Manuel Puente told Reuters in 2021 that the zeros "being removed today will soon return" ([Reuters via Yahoo](https://www.yahoo.com/news/venezuela-subtract-six-zeros-currency-110646118.html)). Section 3 shows they did.

    ## 6. Effects on neighboring countries

    - Venezuela's is the largest displacement crisis in the Americas. About **7.9 million** Venezuelans live abroad ([UNHCR Global Appeal 2026, PDF](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)). More than 6.9 million of them are in 17 Latin American and Caribbean countries. The UNHCR series in `vzdata` counts 7.73 million for 2026.
    - Colombia alone hosted about 2.9 million in 2023 and gave ten-year protection status to more than 1.9 million ([UNHCR 2024 summary, PDF](https://www.unhcr.org/sites/default/files/2025-06/Venezuela%20GR2024%20Situation%20Summary%20FINAL%20v3.pdf)). The World Bank put \$1.6 billion into Colombia's response ([World Bank](https://www.worldbank.org/en/results/2021/10/31/supporting-colombian-host-communities-and-venezuelan-migrants-during-the-covid-19-pandemic)).
    - In Cúcuta, the Colombian city where most people cross the border, migrants made paper wallets, belts and purses from about 800-1,000 old bolívar notes each and sold them on the street ([AP via Fox News](https://www.foxnews.com/us/venezuelans-recycle-worthless-bolivar-bills-into-crafts)).

    ## Conclusions

    The cost fell on people who held bolívares. Savings, pensions and wages paid in bolívares were wiped out.

    By {last['date']:%B %Y} the 2021 bolívar has lost {back_2021['back']:.1f} of its six zeros. The IMF projects inflation of about 470% for 2026, as an annual average (about 337% measured from one December to the next; dashed line in the inflation chart). Unless that changes, my view is that a fourth cut is likely.

    ### Indicators to watch

    - The dollar rate: when `vzdata` refreshes its data, section 3 updates on its own and shows how many zeros are back.
    - Monthly inflation from the central bank (BCV): gaps in the data have come before every crisis.
    - Any new currency plan: whether it comes with a fiscal plan decided the outcome in Turkey and Brazil.
    """)


@app.cell
def _(mo, retrieved):
    mo.accordion(
        {
            "Sources and caveats": mo.md(
                rf"""
    **Data:** FRED series `DEXVZUS` (Federal Reserve Bank of St. Louis), the official bolívar per US dollar rate, and IMF World Economic Outlook series `PCPIPCH`, annual inflation. Both are downloaded and cleaned by [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data), the author's Python package, also called `vzdata` (data retrieved {retrieved}).

    - **Official rate.** Dollar values in the charts and the savings calculator use the official rate. Until 2018 the government fixed it, and the parallel rate was much higher, so these figures understate how fast bolívares lost value before 2018. Other dollar figures state which rate they use.
    - **Inflation sources disagree.** For 2018, the IMF's current series gives about 65,000%. The central bank (BCV) reported 130,060%, the opposition-led National Assembly about 1.7 million%, and an early IMF estimate 929,790% ([Wikipedia, Hyperinflation in Venezuela](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), a secondary source that collects all of them). Whichever source you trust, prices rose by tens of thousands of percent in one year.
    - **Gap in the BCV data.** The BCV stopped publishing inflation data for several years (sources date the gap from 2015 or 2016) and released it only in May 2019.
    - **Series used.** The chart uses the IMF WEO series as downloaded by `vzdata` (65,374% for 2018, an annual average). Older IMF vintages differ widely: the October 2018 WEO projected 1.37 million%. The BCV and National Assembly figures are December over December.
    - **Secondary and unfetched sources.** Several numbers come from news articles or Wikipedia rather than primary documents. The original pages could not be fetched for these figures: the Bloomberg August 2018 article, the UNHCR and Colombia migration figures and the NPR article on Turkey.
    - **Hand-entered comparisons.** The zeros-by-country chart uses ratios from Wikipedia's "Redenomination" page. Germany's total counts the single 1923 cut. Argentina, Peru and Brazil are sums of their cuts. Brazil's ratios come from its central bank ([BCB](https://bcb.gov.br/ingles/museu-espacos/refmone-i.asp?frame=1)).
    - **Research notes and fact check.** The notes with every URL are in [research_notes](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes). The fact checks are in [first check](https://github.com/rosyteran/venezuela-data-stories/blob/main/reports/Bol%C3%ADvar%20story%20fact%20check.md) and the second check, [part 1](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part1.md) and [part 2](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part2.md).
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
