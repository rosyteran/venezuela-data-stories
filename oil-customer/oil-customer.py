import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(LAST_HIGHER, TOP, mo):
    mo.md(rf"""
    # The customer that came back

    *For half a century the United States was the main customer for Venezuela's oil. Sanctions on PDVSA stopped that trade in 2019. In {TOP:%B %Y} American refineries bought more Venezuelan crude than in any month since {LAST_HIGHER:%B %Y}. This story follows the barrels.*

    [Leer en español](es/)
    """)


@app.cell
def _(m, mo, pd, peak, tiles):
    # The highest month this year, and the last month before it that was higher still.
    TOP = m.loc["2026-01-01":, "venezuela_kbd"].idxmax()
    _before = m.loc[: TOP - pd.DateOffset(months=1), "venezuela_kbd"]
    LAST_HIGHER = _before[_before > m.loc[TOP, "venezuela_kbd"]].index.max()
    tiles([
        (f"{m.loc[TOP, 'venezuela_kbd']:,.0f}", f"thousand barrels a day of Venezuelan crude bought by US refineries in {TOP:%B %Y}"),
        (f"{LAST_HIGHER:%B %Y}", "the last month the US bought more, before the sanctions on PDVSA"),
        (f"{peak['venezuela_kbd']:,.0f}", f"thousand barrels a day at the peak, in {int(peak['year'])}"),
        ("None", "of Venezuela's crude went to China in 2026, says the EIA. In 2025 most of it did"),
    ])
    return LAST_HIGHER, TOP


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/oil-customer/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    RAW = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    # EIA, US crude oil imports from Venezuela and from the world, thousand barrels a day. Saved 30 Nov 2026.
    # EIA has no figure for June 2019 to December 2022; those months are zero here and flagged in blank_in_eia.
    yearly = pd.read_csv(f"{HERE}/us_crude_imports_annual.csv")
    monthly = pd.read_csv(f"{HERE}/us_crude_imports_monthly.csv", parse_dates=["month"])
    # Dated US sanctions, licences and policy steps, typed in by hand with the source URL and the quoted passage.
    events = pd.read_csv(f"{HERE}/events.csv", parse_dates=["date"]).drop(columns=["label_y"])
    # EIA, Venezuela's crude oil output, thousand barrels a day (from venezuela-in-data).
    output = pd.read_csv(f"{RAW}/oil_production.csv")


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

    return T, alt, events, frame, monthly, output, pd, show, tiles, yearly


@app.cell
def _(monthly, output, pd, yearly):
    # The yearly table plus the share of Venezuela's own output that went to the US.
    years = yearly.merge(output.rename(columns={"crude_oil_kbd": "output_kbd"}), on="year", how="left")
    years["share_of_output"] = years["venezuela_kbd"] / years["output_kbd"] * 100
    years["share_of_us"] = years["venezuela_kbd"] / years["us_total_kbd"] * 100
    # This year so far, as an average of the months EIA has published.
    THIS = int(monthly["month"].dt.year.max())
    _m = monthly[monthly["month"].dt.year == THIS]
    so_far = pd.DataFrame({"year": [THIS], "venezuela_kbd": [_m["venezuela_kbd"].mean()],
                           "months": [len(_m)], "last": [_m["month"].max()]})
    peak = years.loc[years["venezuela_kbd"].idxmax()]
    by = years.set_index("year")
    m = monthly.set_index("month")
    # Checks: the 2017 monthly average equals EIA's yearly figure, and the gap years are zero, not missing.
    _avg17 = (monthly[monthly["month"].dt.year == 2017].set_index("month")["venezuela_kbd"] * monthly[monthly["month"].dt.year == 2017].set_index("month").index.days_in_month).sum() / 365
    assert abs(_avg17 - by.loc[2017, "venezuela_kbd"]) < 3, _avg17
    assert (by.loc[2020:2022, "venezuela_kbd"] == 0).all()
    return THIS, by, m, peak, so_far, years


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Half a century as the main customer
    """)


@app.cell
def _(THIS, T, alt, frame, pd, show, so_far, years):
    _bars = years[["year", "venezuela_kbd"]].assign(kind="Full year")
    _now = so_far.assign(kind=f"{THIS}, January to {so_far['last'].iloc[0]:%B}")[["year", "venezuela_kbd", "kind"]]
    _d = pd.concat([_bars, _now])
    _d["label"] = _d["venezuela_kbd"].round(0).astype(int).map("{:,}".format)
    fig_long = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(values=list(range(1975, THIS + 1, 5)), labelAngle=0)),
            y=alt.Y("venezuela_kbd:Q", title="Thousand barrels a day"),
            color=alt.Color("kind:N", title=None, sort=["Full year"], scale=alt.Scale(domain=["Full year", _now["kind"].iloc[0]], range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("year:O", title="Year"), alt.Tooltip("label:N", title="Thousand barrels a day"), alt.Tooltip("kind:N", title="Period")],
        ),
        "Fifty years of Venezuelan oil in US refineries",
        f"US crude oil imports from Venezuela, 1973 to {THIS}, thousand barrels a day",
        height=300,
    )
    show(fig_long, "US Energy Information Administration (EIA), series MCRIMUSVE2 and MCRIMUSVE1")
    return (fig_long,)


@app.cell
def _(by, events, mo, peak):
    _p = int(peak["year"])
    mo.md(
        rf"""
    Venezuela sold oil to the United States for decades before any of the events in this story. US refineries bought **{peak['venezuela_kbd']:,.0f} thousand barrels a day** of Venezuelan crude in {_p}, {by.loc[_p, 'share_of_us']:.1f}% of all the crude oil the US imported that year. By 2017 the flow was down to {by.loc[2017, 'venezuela_kbd']:,.0f} thousand barrels a day, because Venezuela was producing less: its output fell from {by.loc[_p, 'output_kbd']:,.0f} to {by.loc[2017, 'output_kbd']:,.0f} thousand barrels a day over the same years.

    The trade made sense for both sides. "Many refineries on the U.S. Gulf Coast (PADD 3) are configured to process heavy sour crude oil grades, such as those from Venezuela," the US Energy Information Administration wrote in November 2026 ([EIA]({events.set_index('date').loc['2026-11-06', 'source_url']})). For Venezuela the US was close by and paid in dollars.
    """
    )


@app.cell
def _(T, alt, frame, show, years):
    _d = years.dropna(subset=["share_of_output"])[["year", "share_of_output"]]
    # The longest run of years above 40%, for the title.
    _hi = _d[_d["share_of_output"] > 40]["year"]
    _runs = (_hi.diff() != 1).cumsum()
    _run = _hi.groupby(_runs).agg(["min", "max"]).assign(n=lambda r: r["max"] - r["min"]).sort_values("n").iloc[-1]
    _d["label"] = _d["share_of_output"].round(0).astype(int).astype(str) + "%"
    fig_share = frame(
        alt.Chart(_d).mark_line(strokeWidth=2.5, color=T.series[0]).encode(
            x=alt.X("year:Q", title=None, axis=alt.Axis(format="d"), scale=alt.Scale(domain=[int(_d["year"].min()), int(_d["year"].max())])),
            y=alt.Y("share_of_output:Q", title="% of Venezuela's crude output"),
            tooltip=[alt.Tooltip("year:Q", title="Year", format="d"), alt.Tooltip("label:N", title="Sold to the US")],
        ),
        f"From {_run['min']} to {_run['max']} the US took over 40% of Venezuela's oil",
        "US imports from Venezuela as a share of Venezuela's crude output, per year",
        height=260,
    )
    show(fig_share, "EIA: US imports from Venezuela (MCRIMUSVE2) and Venezuela's crude output (international data, via venezuela-in-data)")
    return (fig_share,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. The sanctions ladder
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    mo.md(
        rf"""
    The US did not cut off Venezuela's oil in one step. It climbed a ladder of executive orders. In 2015 it declared Venezuela a threat to national security and sanctioned officials ({_l('2015-03-08', 'Executive Order 13692')}). In August 2017 it closed US financial markets to new long-term borrowing by the government and PDVSA, the state oil company ({_l('2017-08-24', 'Executive Order 13808')}). In 2018 it banned the government's digital currency, the Petro, and the purchase of its debt, and opened the gold sector to sanctions. Oil still flowed.

    Then, on 28 January 2019, the Treasury sanctioned PDVSA itself. "Today's designation of PdVSA will help prevent further diverting of Venezuela's assets by Maduro and preserve these assets for the people of Venezuela," said the Treasury Secretary, Steven Mnuchin ({_l('2019-01-28', 'US Treasury')}).
    """
    )


@app.cell
def _(T, alt, events, frame, monthly, show):
    _d = monthly[monthly["month"] >= "2015-01-01"].copy()
    _d["label"] = _d["venezuela_kbd"].round(0).astype(int).map("{:,}".format)
    _line = alt.Chart(_d).mark_line(strokeWidth=2.5, color=T.series[0], interpolate="step-after").encode(
        x=alt.X("month:T", title=None),
        y=alt.Y("venezuela_kbd:Q", title="Thousand barrels a day"),
        tooltip=[alt.Tooltip("month:T", title="Month", format="%B %Y"), alt.Tooltip("label:N", title="Thousand barrels a day")],
    )
    _e = events[events["on_chart"]].copy().sort_values("date")
    _e["short_label"] = _e["short_label"].str.replace("\\n", "\n", regex=False)
    _top = float(_d["venezuela_kbd"].max())
    _e["label_y"] = [_top * h for h in [1.1, 0.95, 0.8] * len(_e)][: len(_e)]
    # Labels near the right edge go to the left of their line so they are not cut off.
    _e["right"] = _e["date"] >= "2025-01-01"
    _rules = alt.Chart(_e).mark_rule(color=T.text_secondary, strokeDash=[3, 3]).encode(
        x="date:T", tooltip=[alt.Tooltip("date:T", title="Date", format="%-d %B %Y"), alt.Tooltip("event:N", title="Event")]
    )
    _text = alt.Chart(_e[~_e["right"]]).mark_text(align="left", dx=4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(
        x="date:T", y=alt.Y("label_y:Q"), text="short_label:N"
    ) + alt.Chart(_e[_e["right"]]).mark_text(align="right", dx=-4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(
        x="date:T", y=alt.Y("label_y:Q"), text="short_label:N"
    )
    fig_ladder = frame(
        _line + _rules + _text,
        "Sanctions cut the flow; licences brought it back",
        "US crude oil imports from Venezuela per month, 2015 to 2026, thousand barrels a day. Dashed lines mark US decisions.",
        height=340,
    )
    show(fig_ladder, "EIA (MCRIMUSVE1), no figure for June 2019 to December 2022 (shown as zero); events from US Treasury, the Federal Register and the press, listed below")
    return (fig_ladder,)


@app.cell
def _(by, events, m, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _jan = m.loc["2019-01-01", "venezuela_kbd"]
    _zero = m[(m.index >= "2019-01-01") & (m["venezuela_kbd"] == 0)].index
    _trough = m.loc["2025-01-01":"2025-12-01", "venezuela_kbd"].idxmin()
    mo.md(
        rf"""
    The effect showed within months. In January 2019 the US imported {_jan:,.0f} thousand barrels a day from Venezuela. From {_zero.min():%B %Y} to {_zero.max():%B %Y} the EIA records none at all: {len(_zero)} months with no Venezuelan crude in US refineries. Venezuela sold to Asia instead. As of 2023, China received 69% of Venezuela's crude oil exports, according to the [EIA's country analysis](https://www.eia.gov/international/analysis/country/VEN).

    The flow came back under licences, not because the sanctions ended. In November 2022 the Treasury let Chevron "resume limited natural resource extraction operations in Venezuela" ({_l('2022-11-26', 'Treasury')}), and Chevron's cargoes reached the Gulf Coast again from January 2023. In October 2023 a six-month licence opened oil sales more broadly ({_l('2023-10-18', 'General License 44')}); it was not renewed in April 2024. In March 2025 Chevron's licence was turned into a wind-down ({_l('2025-03-04', 'Federal Register')}), and in {_trough:%B %Y} imports fell to {m.loc[_trough, 'venezuela_kbd']:,.0f} thousand barrels a day. In late July AP reported that Chevron had a new six-month licence ({_l('2025-07-26', 'AP via WLRN')}). For 2025 as a whole the US bought {by.loc[2025, 'venezuela_kbd']:,.0f} thousand barrels a day.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. The customer came back
    """)


@app.cell
def _(LAST_HIGHER, TOP, events, m, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _last = m.index.max()
    mo.md(
        rf"""
    On 3 January 2026 US forces captured President Nicolás Maduro in Caracas ({_l('2026-01-03', 'PBS NewsHour')}). Within weeks Washington moved from blocking Venezuela's oil to selling it. An executive order on 9 January set up accounts at the US Treasury to hold the oil money ({_l('2026-01-09', 'Executive Order 14373')}). On 29 January a licence let established US companies buy, ship and refine Venezuelan oil ({_l('2026-01-29', 'General License 46')}). The Treasury reissued that licence five times. The version of 28 September still requires payments to blocked persons to go into the Treasury accounts ({_l('2026-09-28', 'General License 46E')}).

    US imports from Venezuela rose from {m.loc['2026-01-01', 'venezuela_kbd']:,.0f} thousand barrels a day in January to **{m.loc[TOP, 'venezuela_kbd']:,.0f}** in {TOP:%B}, more than in any month since {LAST_HIGHER:%B %Y}. In {_last:%B} they were {m.loc[_last, 'venezuela_kbd']:,.0f}. The EIA gives two reasons: "high crude oil demand from U.S. refineries because of high global refinery margins and the easing of U.S. government restrictions on purchases from the country." It also notes the reversal: "{_e.loc['2026-11-06', 'quote']}" ({_l('2026-11-06', 'EIA')})

    The barrels are back. Where the money goes is a different question. Under the January order, payments are "{_e.loc['2026-01-09', 'quote']}." No source used for this story reports how much of that money reaches Venezuela's budget, its hospitals or its public-sector wages.
    """
    )


@app.cell(hide_code=True)
def _(LAST_HIGHER, TOP, by, m, mo, peak):
    mo.md(
        rf"""
    ## Summary

    - For decades the US was Venezuela's main oil customer: {peak['venezuela_kbd']:,.0f} thousand barrels a day at the peak in {int(peak['year'])}, and {by.loc[2017, 'venezuela_kbd']:,.0f} thousand in 2017.
    - Sanctions on PDVSA in January 2019 stopped the trade. For three and a half years the EIA records no Venezuelan crude in US refineries.
    - Licences to Chevron brought part of it back from 2023, and US policy turned it on and off again in 2024 and 2025.
    - After Maduro's capture in January 2026, the US licensed purchases broadly. In {TOP:%B %Y} imports reached {m.loc[TOP, 'venezuela_kbd']:,.0f} thousand barrels a day, the most since {LAST_HIGHER:%B %Y}.

    ## Signals to watch

    - The EIA's monthly import figures, and whether Venezuela's own output rises to supply them.
    - New or reissued Treasury licences for Venezuelan oil.
    - Reports on how much of the money in the Treasury accounts is paid out to Venezuela, and for what.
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
            "Timeline of US decisions": mo.md(
                "| Date | Decision or event | Source | Quoted passage | Source type |\n|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Sources and method": mo.md(
                r"""
    - **US imports:** EIA, US crude oil imports from Venezuela (MCRIMUSVE1, monthly; MCRIMUSVE2, yearly) and from all countries (MCRIMUS1, MCRIMUS2), downloaded on 30 November 2026. Monthly figures are thousand barrels a month, divided here by the days in the month. The latest month is the EIA's latest release and may be revised.
    - **Months with no figure:** the EIA's tables have no figure for Venezuela from June 2019 to December 2022 (and the yearly table none for 2020-2022). The story counts them as zero imports, flagged in the column `blank_in_eia`.
    - **Venezuela's output:** EIA international data, crude oil, from [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). The share sold to the US divides US imports by that output. Both are EIA figures but come from different EIA tables.
    - **Timeline:** typed in by hand into `public/events.csv`, one row per decision, with the source URL and the quoted passage. Executive orders and licences are cited to the US Treasury or the Federal Register. The 2025 Chevron licence and Maduro's capture are cited to the press.
    - **Not used:** yearly export figures for China and the October 2026 export total reported by secondary sites, which could not be checked against a primary source.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
