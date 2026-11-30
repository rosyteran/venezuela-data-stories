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
    # The dollar with two prices

    *Venezuela's government fixed the price of a dollar in 2003. The street set its own. This is how far apart they drifted, 2003-2026.*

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
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/street-dollar/public"
    else:
        HERE = str(mo.notebook_location() / "public")

    import altair as alt
    import matplotlib  # noqa: F401  vzdata imports it; importing it here makes the browser app install it
    import pandas as pd
    from vzdata.style import LIGHT as T

    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    fx = pd.read_csv(f"{VZ}/bolivar_per_dollar_daily.csv", parse_dates=["date"])[["date", "rate_old_bolivares"]]
    # Typed in by hand from press reports; every row has its source URL, the quoted passage and a check status.
    snaps = pd.read_csv(f"{HERE}/street_snapshots.csv", parse_dates=["date"]).sort_values("date", kind="stable").reset_index(drop=True)
    timeline = pd.read_csv(f"{HERE}/fx_timeline.csv", parse_dates=["date"])

    # One unit for every bolívar amount: pre-2008 ("old") bolívares, as in vzdata.
    OLD = {"VEB": 1, "VEF": 1e3, "VES": 1e8, "VED": 1e14}
    SYMBOL = {"VEB": "Bs", "VEF": "Bs.F", "VES": "Bs.S", "VED": "Bs."}
    # Two kinds of street market: trackers that publish an average price, and person-to-person crypto markets.
    GROUP = {"parallel": "Street-rate trackers", "dolartoday": "Street-rate trackers", "monitor_dolar": "Street-rate trackers",
             "yadio": "Street-rate trackers", "cash": "Street-rate trackers",
             "localbitcoins": "Bitcoin and USDT markets", "binance_p2p": "Bitcoin and USDT markets"}
    MARKET = {"parallel": "street rate", "dolartoday": "DolarToday", "monitor_dolar": "Monitor Dólar", "yadio": "Yadio",
              "cash": "cash", "localbitcoins": "LocalBitcoins", "binance_p2p": "Binance P2P (USDT)"}

    # The official rate is FRED's series DEXVZUS (via vzdata): the main rate the government sold dollars at,
    # on the snapshot's date or the last trading day before it.
    snaps["street_old"] = snaps["street_rate"] * snaps["currency"].map(OLD)
    snaps = pd.merge_asof(snaps, fx, on="date")
    snaps["official"] = snaps["rate_old_bolivares"] / snaps["currency"].map(OLD)
    # FRED lags two reports: on 11 Jan 2010 it still showed the pre-devaluation 2.15 (it moved to 4.29 the next day),
    # and on 24 Nov 2020 it was 9% below the BCV's 782,025 given in the same EFE report. Use the reported rate there.
    LAGS = pd.to_datetime(["2010-01-11", "2020-11-24"])
    _lag = snaps["date"].isin(LAGS)
    snaps.loc[_lag, "official"] = snaps.loc[_lag, "official_rate_stated"]
    snaps.loc[_lag, "rate_old_bolivares"] = snaps.loc[_lag, "official"] * snaps.loc[_lag, "currency"].map(OLD)
    # How many times the official price a dollar cost on the street. Both sides are in the same currency on the same day,
    # so the three cuts of zeros (2008, 2018, 2021) do not affect it.
    snaps["times"] = snaps["street_old"] / snaps["rate_old_bolivares"]
    snaps["gap_pct"] = (snaps["times"] - 1) * 100
    snaps["group"] = snaps["market"].map(GROUP)
    snaps["label"] = snaps["date"].dt.strftime("%-d %b %Y")


    def times_text(x):
        if x >= 100:
            return f"{x:,.0f} times"
        if x >= 2:
            return f"{x:,.1f} times"
        return f"{(x - 1) * 100:+.0f}%"


    def bs(value, currency):
        digits = 0 if value >= 100 or float(value).is_integer() else 2
        return f"{SYMBOL[currency]} {value:,.{digits}f}"


    snaps["street_text"] = [bs(v, c) for v, c in zip(snaps["street_rate"], snaps["currency"])]
    snaps["official_text"] = [bs(v, c) for v, c in zip(snaps["official"], snaps["currency"])]
    snaps["times_text"] = snaps["times"].map(times_text)
    snaps["market_text"] = snaps["market"].map(MARKET)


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
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover or tap a dot for exact values.</span>'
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


    def snap(date, market=None):
        """The snapshot on a given day (and market, when two sources share a day)."""
        rows = snaps[snaps["date"] == pd.Timestamp(date)]
        if market is not None:
            rows = rows[rows["market"] == market]
        assert len(rows) == 1, (date, market, len(rows))
        return rows.iloc[0]


    COLORS = alt.Scale(domain=["Street-rate trackers", "Bitcoin and USDT markets"], range=[T.series[0], T.series[1]])
    TOOLTIP = [alt.Tooltip("label:N", title="Date"), alt.Tooltip("market_text:N", title="Market"),
               alt.Tooltip("street_text:N", title="Street price of $1"), alt.Tooltip("official_text:N", title="Official price of $1"),
               alt.Tooltip("times_text:N", title="Street vs official"), alt.Tooltip("source_name:N", title="Source")]
    # Only the columns the charts use: an empty text cell (such as "notes") breaks the chart in the browser app.
    PLOT = ["date", "label", "market_text", "street_text", "official_text", "times_text", "source_name", "group", "times", "gap_pct"]
    return COLORS, LAGS, PLOT, SYMBOL, T, TOOLTIP, alt, bs, frame, fx, mo, pd, show, snap, snaps, tiles, times_text, timeline


@app.cell
def _(LAGS, snaps):
    # Check the method before telling the story: where a source states the main official rate for its date,
    # FRED's rate must match it. Other official rates (SITME, SIMADI, DICOM before 2018) are not the main rate and are skipped.
    # The two dates where FRED lags (LAGS, set in the setup cell) already use the reported rate, so they are skipped here.
    _main = snaps["official_label"].isin(["CADIVI", "DIPRO", "BCV"]) | (snaps["official_label"].eq("DICOM") & (snaps["date"] >= "2018-02-05"))
    _main |= snaps["official_label"].isna() & snaps["official_rate_stated"].notna()
    _check = snaps[_main & ~snaps["date"].isin(LAGS)]
    _off = (_check["official"] / _check["official_rate_stated"] - 1).abs()
    assert len(_check) >= 25 and _off.max() < 0.05, _check.loc[_off.idxmax(), ["date", "official", "official_rate_stated"]]


@app.cell
def _(snap, tiles, times_text):
    s2015 = snap("2015-10-27")
    s2018 = snap("2018-01-26")
    s2023 = snap("2023-02-22")
    latest = snap("2026-09-08")
    tiles(
        [
            (times_text(s2018["times"]), f"what a dollar cost on the street, against the official rate, {s2018['label']}"),
            (times_text(s2015["times"]), f"the same comparison, {s2015['label']}"),
            (times_text(s2023["times"]), f"street over official, {s2023['label']}: almost one price"),
            (times_text(latest["times"]), f"street over official, {latest['label']}, the latest snapshot"),
        ]
    )
    return latest, s2015, s2018, s2023


@app.cell
def _(bs, latest, mo, s2015, s2018, snaps):
    mo.md(
        rf"""
    In October 2015 a Venezuelan importer with government approval paid **{bs(s2015['official_rate_stated'], 'VEF')}** for a dollar. Anyone else paid what the street asked: **{s2015['street_text']}** on DolarToday that week ([{s2015['source_name']}]({s2015['source_url']})), about **{s2015['times']:,.0f} times** more. In January 2018 the street price was about **{s2018['times']:,.0f} times** the protected official rate.

    Two prices for one dollar run through Venezuela's last two decades. The government's price is easy to find: FRED, the Federal Reserve Bank of St. Louis database, has it for every trading day. The street price has no official record. It lives in news reports, on websites the government blocked, and in apps. This story puts together {len(snaps)} dated street prices from {snaps['source_name'].nunique()} sources and lines each one up with the official rate on the same day.

    Each dot is one report, not a continuous series, and different trackers measured the street price in different ways. Hover or tap a dot to see its source.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Twenty-three years in one ratio

    The chart divides each street price by the official price on the same day. A value of 1 means one price. A value of 10 means a dollar cost ten times more on the street. Both prices are in the bolívares of that day, so the three times the government cut zeros from the currency do not affect the ratio. The scale is logarithmic: each gridline is ten times the one below.
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, pd, show, snap, snaps, timeline):
    _eras = pd.DataFrame(
        [
            {"start": timeline.loc[timeline["name"].eq("CADIVI"), "date"].iloc[0], "end": timeline.loc[timeline["name"].eq("SITME"), "date"].iloc[0], "era": "One fixed rate"},
            {"start": timeline.loc[timeline["name"].eq("SITME"), "date"].iloc[0], "end": timeline.loc[timeline["name"].eq("End of DIPRO"), "date"].iloc[0], "era": "Several official rates"},
            {"start": timeline.loc[timeline["name"].eq("End of DIPRO"), "date"].iloc[0], "end": pd.Timestamp("2026-11-30"), "era": "One official rate, set by the BCV"},
        ]
    )
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=12), scale=alt.Scale(domain=["2003-01-01", "2026-12-31"]))
    _y = alt.Y("times:Q", title="Street price ÷ official price (log scale)", scale=alt.Scale(type="log", domain=[0.8, 100000]),
               axis=alt.Axis(values=[1, 10, 100, 1000, 10000, 100000], format=",.0f"))
    # Shade only the middle era with a fixed color: a color encoding here would share its scale with the dots.
    _bands = alt.Chart(_eras[_eras["era"] == "Several official rates"]).mark_rect(color=T.grid, opacity=0.5).encode(x="start:T", x2="end:T")
    _band_text = alt.Chart(_eras).mark_text(align="left", baseline="top", dx=4, y=4, fontSize=11, lineBreak="\n", color=T.text_secondary).encode(
        x="start:T", text=alt.Text("era:N")
    )
    _one = alt.Chart(pd.DataFrame({"times": [1]})).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="times:Q")
    _dots = alt.Chart(snaps[PLOT]).mark_point(filled=True, size=70, opacity=0.9, stroke=T.surface, strokeWidth=1).encode(
        x=_x, y=_y, color=alt.Color("group:N", title=None, scale=COLORS), tooltip=TOOLTIP
    )
    # Only the turning points: the 2003 and latest values are in the text, and their labels would sit on other dots on a phone.
    _marks = pd.DataFrame([snap("2015-10-27"), snap("2018-01-26"), snap("2023-02-22")])
    _marks["note"] = [f"{r['label']}: {r['times_text']}" for _, r in _marks.iterrows()]
    # (align, dy) per note: the 2023 note goes below its dot, clear of the dots along the 1 line.
    _marks["align"] = ["right", "left", "right"]
    _marks["dy"] = [-10, -10, 16]
    _notes = alt.layer(
        *[
            alt.Chart(_marks[(_marks["align"] == a) & (_marks["dy"] == d)][["date", "times", "note"]]).mark_text(
                align=a, dx=8 if a == "left" else -8, dy=d, fontSize=11, fontWeight=600, color=T.text
            ).encode(x=_x, y=_y, text="note:N")
            for a, d in sorted(set(zip(_marks["align"], _marks["dy"])))
        ]
    )
    fig_ratio = frame(
        _bands + _band_text + _one + _dots + _notes,
        f"In January 2018 a dollar cost about {snaps['times'].max():,.0f} times more on the street",
        "Street price of a dollar divided by the official price on the same day. Each dot is one dated report.",
        height=340,
    )
    show(fig_ratio, "street prices typed in from press reports (table below); official rate FRED series DEXVZUS via venezuela-in-data")
    return (fig_ratio,)


@app.cell
def _(mo, s2023, snap, snaps):
    _first = snap("2003-03-20")
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    _peak = snaps.loc[snaps["times"].idxmax()]
    mo.md(
        rf"""
    Six weeks after the government fixed the rate, in March 2003, a dollar already cost **{_first['times']:.2f} times** the official price on the street ({_src(_first)}). The gap widened over the next fifteen years and peaked in the weeks before the government dropped its protected rate in early 2018: on {_peak['label']}, {_peak['market_text']} quoted **{_peak['street_text']}** against an official **{_peak['official_text']}**.

    Then the two prices came together. By February 2023 the street paid only **{s2023['gap_pct']:.0f}%** more than the official rate ({_src(s2023)}). Since 2024 the gap has opened again, though nowhere near its old size.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. A menu of dollars

    From 2010 the government ran several official rates at once. A cheap one, CADIVI and later DIPRO, was for approved imports of food and medicine. Dearer ones (SITME, SICAD, SICAD II, SIMADI, DICOM) were sold at auctions or to some buyers. Everyone else went to the street. The chart shows them all in bolívares fuertes, the currency from 2008 to August 2018.
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, fx, pd, show, snaps, timeline):
    _end = pd.Timestamp("2018-08-19")
    _main = fx[(fx["date"] >= "2003-01-01") & (fx["date"] <= _end)].assign(rate=lambda d: d["rate_old_bolivares"] / 1e3)
    _main = _main[["date", "rate"]]
    _street = snaps[snaps["date"] <= _end].copy()
    _street["rate"] = _street["street_rate"] / _street["currency"].map({"VEB": 1e3, "VEF": 1})
    _tiers = timeline[(timeline["kind"] == "regime") & timeline["official_rate"].notna() & (timeline["date"] <= _end)].copy()
    _tiers["rate"] = _tiers["official_rate"] / _tiers["currency"].map({"VEB": 1e3, "VEF": 1})
    # Keep only the other official rates; the main rate is the line.
    _tiers = _tiers[_tiers["name"].isin(["SITME", "SICAD II", "DICOM auction"])][["date", "rate", "name"]]
    # SIMADI and the last DIPRO-era DICOM price are stated in the same reports as street snapshots.
    _stated = snaps[snaps["official_label"].isin(["SIMADI", "DICOM"]) & (snaps["date"] < "2018-02-05")]
    _tiers = pd.concat([_tiers, pd.DataFrame({"date": _stated["date"], "rate": _stated["official_rate_stated"], "name": _stated["official_label"]})])
    _tiers["text"] = [f"{n}: Bs.F {r:,.2f}" if r < 100 else f"{n}: Bs.F {r:,.0f}" for n, r in zip(_tiers["name"], _tiers["rate"])]

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8), scale=alt.Scale(domain=["2003-01-01", "2018-09-01"]))
    _y = alt.Y("rate:Q", title="Bolívares fuertes per US dollar (log scale)", scale=alt.Scale(type="log", domain=[1, 1000000]),
               axis=alt.Axis(values=[1, 10, 100, 1000, 10000, 100000, 1000000], format=",.0f"))
    _line = alt.Chart(_main).mark_line(interpolate="step-after", color=T.text_secondary, strokeWidth=2).encode(x=_x, y=_y)
    _line_label = alt.Chart(pd.DataFrame({"date": [pd.Timestamp("2004-06-01")], "rate": [1.3]})).mark_text(
        align="left", fontSize=11, color=T.text_secondary
    ).encode(x=_x, y=_y, text=alt.value("Main official rate (CADIVI, then DIPRO)"))
    _tier_pts = alt.Chart(_tiers).mark_point(shape="diamond", size=70, filled=False, color=T.text, strokeWidth=1.5).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("text:N", title="Other official rate"), alt.Tooltip("date:T", title="Date", format="%-d %b %Y")]
    )
    _dots = alt.Chart(_street[PLOT + ["rate"]]).mark_point(filled=True, size=70, opacity=0.9, stroke=T.surface, strokeWidth=1).encode(
        x=_x, y=_y, color=alt.Color("group:N", title=None, scale=COLORS), tooltip=TOOLTIP
    )
    fig_menu = frame(
        _line + _line_label + _tier_pts + _dots,
        "The government had several official prices for a dollar. The street paid more than any of them",
        "Bolívares fuertes per US dollar, 2003 to August 2018. Line: main official rate. Diamonds: other official rates. Dots: street prices.",
        height=360,
    )
    show(fig_menu, "official rates from decrees and press reports (fx_timeline.csv); FRED DEXVZUS via venezuela-in-data; street prices from press reports")
    return (fig_menu,)


@app.cell
def _(mo, snap, timeline):
    _s14a, _s14b = snap("2014-03-15"), snap("2014-03-24")
    _d18, _lb18 = snap("2018-03-31", "dolartoday"), snap("2018-03-31", "localbitcoins")
    _sicad2 = timeline[timeline["name"].eq("SICAD II")].iloc[0]
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    mo.md(
        rf"""
    The cheap rate barely moved: Bs.F 2.15 in 2008, 4.30 from 2011, 6.30 from February 2013 and 10 from March 2016. The auction rates were higher, and the street was higher still. In March 2014, when the government opened SICAD II at about Bs.F {_sicad2['official_rate']:,.2f} ({_src(_sicad2)}), the street price was **{_s14b['street_text']}** in NPR's report ({_src(_s14b)}) and **{_s14a['street_text']}** in Fortune's ({_src(_s14a)}), dated nine days earlier. Street sources often disagree, which is why this story shows every report as its own dot.

    Different trackers also measured different things. On 31 March 2018 DolarToday showed about **{_d18['street_text']}** while bitcoin trades on LocalBitcoins implied more than **{_lb18['street_text']}**, about {_lb18['street_rate'] / _d18['street_rate'] * 100 - 100:.0f}% higher ({_src(_d18)}). DolarToday, the best-known tracker, may have understated the street price from early 2018.
    """
    )


@app.cell
def _(mo, timeline):
    _ev = {n: timeline[timeline["name"].eq(n)].iloc[0] for n in ["DolarToday blocked", "DolarToday lawsuit", "DolarToday lawsuit dismissed", "Monitor Dolar arrests"]}
    _src = lambda n: f"[{_ev[n]['source_name']}]({_ev[n]['source_url']})"
    mo.md(
        rf"""
    ## 3. Blaming the thermometer

    The government treated the street price as an attack rather than a measurement. In November 2013 state internet providers blocked DolarToday and other street-rate sites ({_src('DolarToday blocked')}). In October 2015 the central bank sued DolarToday in a US court over the rates it published ({_src('DolarToday lawsuit')}); a judge dismissed the case in February 2016 ({_src('DolarToday lawsuit dismissed')}). In late May and early June 2025, after the street price pulled away from the official one again, the authorities jailed the administrators of Monitor Dólar, another street-rate publisher ({_src('Monitor Dolar arrests')}). The government said 20 people were detained; later reports give higher counts.

    Blocking the messenger did not change the price. People kept paying the street rate because the official rate was only for those the government chose to sell dollars to.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. The gap closes, then comes back

    In August 2018 the Constituent Assembly repealed the law that made trading dollars outside official channels a crime, and in May 2019 it let banks run currency desks. The official rate stopped being a fixed price and began to follow the market. The chart shows the street premium since 2019: how much more, in percent, a dollar cost on the street than at the BCV (Banco Central de Venezuela, the central bank).
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, pd, show, snap, snaps, timeline):
    _recent = snaps[snaps["date"] >= "2019-01-01"][PLOT]
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8), scale=alt.Scale(domain=["2019-01-01", "2026-12-31"]))
    _y = alt.Y("gap_pct:Q", title="Street premium over the BCV rate, %", scale=alt.Scale(domain=[-10, 200]), axis=alt.Axis(values=[0, 50, 100, 150, 200]))
    _zero = alt.Chart(pd.DataFrame({"gap_pct": [0]})).mark_rule(color=T.axis).encode(y="gap_pct:Q")
    _events = timeline[timeline["name"].isin(["Bank currency desks", "Binance DNS block", "Monitor Dolar arrests"])][["date", "name"]].copy()
    _events["text"] = _events["name"].map({"Bank currency desks": "May 2019:\nbanks open\ncurrency desks",
                                          "Binance DNS block": "Aug 2024:\nBinance\nblocked",
                                          "Monitor Dolar arrests": "Jun 2025:\nMonitor Dólar\narrests"})
    _rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="date:T")
    # Placed so they clear each other and the January 2026 dot: (align, pixels from the top).
    _place = {"Bank currency desks": ("left", 4), "Binance DNS block": ("right", 150), "Monitor Dolar arrests": ("left", 110)}
    _event_text = alt.layer(
        *[
            alt.Chart(_events[_events["name"] == n][["date", "text"]]).mark_text(
                align=a, dx=4 if a == "left" else -4, baseline="top", y=y, lineBreak="\n", fontSize=11, color=T.text_secondary
            ).encode(x="date:T", text="text:N")
            for n, (a, y) in _place.items()
        ]
    )
    _dots = alt.Chart(_recent).mark_point(filled=True, size=80, opacity=0.9, stroke=T.surface, strokeWidth=1).encode(
        x=_x, y=_y, color=alt.Color("group:N", title=None, scale=COLORS), tooltip=TOOLTIP
    )
    _marks = pd.DataFrame([snap("2023-02-22"), snap("2026-01-07"), snap("2026-09-08")])
    _marks["note"] = [f"{r['label']}: {r['gap_pct']:+.0f}%" for _, r in _marks.iterrows()]
    _notes = alt.Chart(_marks[["date", "gap_pct", "note"]]).mark_text(align="right", dx=-8, dy=-8, fontSize=11, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text="note:N"
    )
    fig_gap = frame(
        _zero + _rules + _event_text + _dots + _notes,
        "The street premium fell to a few percent in 2023, then came back",
        "How much more a dollar cost on the street than at the BCV rate, 2019-2026, in percent",
        height=340,
    )
    show(fig_gap, "street prices typed in from press reports; official rate FRED DEXVZUS via venezuela-in-data")
    return (fig_gap,)


@app.cell
def _(mo, snap):
    _j26, _j19 = snap("2026-01-07"), snap("2026-01-19")
    _a26, _s21, _f23 = snap("2026-08-19"), snap("2021-09-20"), snap("2023-02-22")
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    mo.md(
        rf"""
    From late 2021 to early 2023 the two prices were almost the same. On {_s21['label']} the street rate was even slightly below the official one ({_src(_s21)}). In February 2023 the premium was about {_f23['gap_pct']:.0f}%, after heavy dollar sales by the BCV to hold the official rate ({_src(_f23)}).

    From 2024 the premium returned. In the first days of January 2026 Binance P2P, the person-to-person market where Venezuelans trade bolívares for USDT (a cryptocurrency pegged to the dollar), quoted up to **{_j26['street_text']}** per dollar against an official **{_j26['official_text']}**, a premium of **{_j26['gap_pct']:.0f}%** ({_src(_j26)}). Two weeks later the premium was down to **{_j19['gap_pct']:.0f}%**. By August 2026 it was **{_a26['gap_pct']:.0f}%** ({_src(_a26)}).

    Binance P2P has replaced DolarToday and the other trackers as the usual reference for the street price ({_src(_j19)}). It is a market of private ads with no published average, so recent street prices come from news reports of what the ads showed on a given day.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. What \$100 cost you

    Pick a report to see what a \$100 purchase cost in bolívares at the official rate and on the street that day.
    """)


@app.cell
def _(mo, snaps):
    _options = {f"{r['label']}: {r['market_text']} ({r['source_name']})": i for i, r in snaps.iterrows()}
    pick = mo.ui.dropdown(options=_options, value=list(_options)[list(_options.values()).index(snaps["times"].idxmax())], label="Report")
    pick
    return (pick,)


@app.cell
def _(bs, mo, pick, snaps, tiles):
    _r = snaps.loc[pick.value]
    mo.vstack(
        [
            tiles(
                [
                    (bs(100 * _r["official"], _r["currency"]), "for $100 at the official rate"),
                    (bs(100 * _r["street_rate"], _r["currency"]), f"for $100 on the street ({_r['market_text']})"),
                    (_r["times_text"], "street over official"),
                ]
            ),
            mo.md(f"Source: [{_r['source_name']}]({_r['source_url']})."),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusions: two prices, one dollar

    For fifteen years the government sold dollars at a price far below what they cost on the street, and only to some buyers. The gap reached tens of thousands of times in early 2018, when the cheap rate was still 10 bolívares fuertes and the street paid hundreds of thousands.

    When the government stopped fixing the price, the two rates met, helped by heavy dollar sales from the central bank. From 2024 the street price pulled away again, and in 2025 the government jailed people who published it.

    The street price has never had an official record. Each number here comes from a news report, and trackers measured it differently. The pattern holds across all of them.

    ## Signals to watch

    - The BCV rate against Binance P2P, the street price most Venezuelans now check.
    - Whether the central bank keeps selling dollars, and how much.
    - Any new rule on crypto trading or on publishing exchange rates.
    """)


@app.cell
def _(mo, snaps):
    _rows = "\n".join(
        f"| {r['label']} | {r['market_text']} | {r['street_text']} | {r['official_text']} | {r['times_text']} | [{r['source_name']}]({r['source_url']}) | {r['status'].lower()} |"
        for _, r in snaps.iterrows()
    )
    mo.accordion(
        {
            "All street prices in this story": mo.md(
                "| Date | Market | Street price of \\$1 | Official price of \\$1 | Street vs official | Source | Check |\n|---|---|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Sources and method": mo.md(
                r"""
    - **Official rate:** FRED (Federal Reserve Economic Data) series DEXVZUS, via [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). It is the main rate the government sold dollars at: CADIVI, then DIPRO, then from February 2018 DICOM and the BCV rate. Where a report states the main official rate for its date, FRED matches it within 5%, except on 11 January 2010 (FRED still showed the rate from before the devaluation) and 24 November 2020 (FRED 9% below the BCV figure in the same report). On those two dates the story uses the rate the report gives. The notebook stops with an error if any other report disagrees.
    - **Street prices:** typed in by hand from press reports and research into `public/street_snapshots.csv`, with the URL, the quoted passage and a check status for each. "Verified" means the figure was found on the source page; "paraphrase" means the page gives it in different words or the date was inferred. The fact check is in the [research notes](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes/Story%20fact%20check%20November%202026).
    - **Other official rates:** dates and rates from decrees and press reports in `public/fx_timeline.csv`.
    - **Ratio:** street price divided by the official price on the same day (or the last trading day before it), both in the bolívares of that day.
    - **What is not here:** no free daily history of the street rate was found. DolarToday's archive is no longer online and Binance publishes no history of its P2P prices. There is no street price for 2005 in this story.
    - **Trackers differ:** DolarToday, Monitor Dólar, other street-rate trackers and Binance P2P measured the street price in different ways, and two reports on nearly the same date can disagree (March 2014: Bs.F 58 or 88; March 2018: about 200,000 or more than 350,000). Both are shown.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
