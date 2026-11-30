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
    # El dólar con dos precios

    *El gobierno de Venezuela fijó el precio del dólar en 2003. La calle fijó el suyo. Así se fueron separando, de 2003 a 2026.*

    [Read in English](../)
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

    ES = alt.Locale(
        number=alt.NumberLocale(decimal=",", thousands=".", grouping=[3], currency=["$", ""]),
        time=alt.TimeLocale(dateTime="%A, %e de %B de %Y, %X", date="%d/%m/%Y", time="%H:%M:%S", periods=["AM", "PM"],
            days=["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"], shortDays=["dom", "lun", "mar", "mié", "jue", "vie", "sáb"],
            months=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
            shortMonths=["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]),
    )
    MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")


    def fecha(ts):
        """Long date: 7 de marzo de 2019."""
        return f"{ts.day} de {MESES[ts.month - 1]} de {ts.year}"


    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    fx = pd.read_csv(f"{VZ}/bolivar_per_dollar_daily.csv", parse_dates=["date"])[["date", "rate_old_bolivares"]]
    # Typed in by hand from press reports; every row has its source URL, the quoted passage and a check status.
    snaps = pd.read_csv(f"{HERE}/street_snapshots.csv", parse_dates=["date"]).sort_values("date", kind="stable").reset_index(drop=True)
    timeline = pd.read_csv(f"{HERE}/fx_timeline.csv", parse_dates=["date"])

    # One unit for every bolívar amount: pre-2008 ("old") bolívares, as in vzdata.
    OLD = {"VEB": 1, "VEF": 1e3, "VES": 1e8, "VED": 1e14}
    SYMBOL = {"VEB": "Bs", "VEF": "Bs.F", "VES": "Bs.S", "VED": "Bs."}
    # Two kinds of street market: trackers that publish an average price, and person-to-person crypto markets.
    GROUP = {"parallel": "Rastreadores del dólar paralelo", "dolartoday": "Rastreadores del dólar paralelo", "monitor_dolar": "Rastreadores del dólar paralelo",
             "yadio": "Rastreadores del dólar paralelo", "cash": "Rastreadores del dólar paralelo",
             "localbitcoins": "Mercados de bitcoin y USDT", "binance_p2p": "Mercados de bitcoin y USDT"}
    MARKET = {"parallel": "dólar paralelo", "dolartoday": "DolarToday", "monitor_dolar": "Monitor Dólar", "yadio": "Yadio",
              "cash": "efectivo", "localbitcoins": "LocalBitcoins", "binance_p2p": "Binance P2P (USDT)"}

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
    # label: short date for charts and tables; fecha: long date for prose.
    snaps["label"] = [f"{d.day} {ES.time.shortMonths[d.month - 1]} {d.year}" for d in snaps["date"]]
    snaps["fecha"] = snaps["date"].map(fecha)


    def times_text(x):
        if x >= 100:
            return f"{num(x)} veces"
        if x >= 2:
            return f"{num(x, 1)} veces"
        return f"{(x - 1) * 100:+.0f}%"


    def bs(value, currency):
        digits = 0 if value >= 100 or float(value).is_integer() else 2
        return f"{SYMBOL[currency]} {num(value, digits)}"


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
            .configure(background=T.surface, font="Helvetica Neue, Helvetica, Arial, sans-serif", locale=ES)
            .configure_view(stroke=None)
            .configure_axis(gridColor=T.grid, domainColor=T.axis, tickColor=T.axis, labelColor=T.text_secondary,
                            titleColor=T.text_secondary, labelFontSize=11, titleFontSize=11, titleFontWeight="normal")
            .configure_legend(orient="top", direction="horizontal", labelColor=T.text, titleColor=T.text_secondary,
                              labelFontSize=12, symbolStrokeWidth=3, labelLimit=0)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Fuente: {source}. Pase el cursor o toque un punto para ver los valores exactos.</span>'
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


    COLORS = alt.Scale(domain=["Rastreadores del dólar paralelo", "Mercados de bitcoin y USDT"], range=[T.series[0], T.series[1]])
    TOOLTIP = [alt.Tooltip("label:N", title="Fecha"), alt.Tooltip("market_text:N", title="Mercado"),
               alt.Tooltip("street_text:N", title="Precio de 1 $ en la calle"), alt.Tooltip("official_text:N", title="Precio oficial de 1 $"),
               alt.Tooltip("times_text:N", title="Calle frente a oficial"), alt.Tooltip("source_name:N", title="Fuente")]
    # Only the columns the charts use: an empty text cell (such as "notes") breaks the chart in the browser app.
    PLOT = ["date", "label", "market_text", "street_text", "official_text", "times_text", "source_name", "group", "times", "gap_pct"]
    return COLORS, ES, LAGS, PLOT, SYMBOL, T, TOOLTIP, alt, bs, frame, fecha, fx, mo, num, pd, show, snap, snaps, tiles, times_text, timeline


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
            (times_text(s2018["times"]), f"lo que costaba un dólar en la calle frente a la tasa oficial, {s2018['fecha']}"),
            (times_text(s2015["times"]), f"la misma comparación, {s2015['fecha']}"),
            (times_text(s2023["times"]), f"calle frente a oficial, {s2023['fecha']}: casi un solo precio"),
            (times_text(latest["times"]), f"calle frente a oficial, {latest['fecha']}, el dato más reciente"),
        ]
    )
    return latest, s2015, s2018, s2023


@app.cell
def _(bs, latest, mo, num, s2015, s2018, snaps):
    mo.md(
        rf"""
    En octubre de 2015, un importador venezolano con aprobación del gobierno pagaba **{bs(s2015['official_rate_stated'], 'VEF')}** por un dólar. Todos los demás pagaban lo que pedía la calle: **{s2015['street_text']}** según DolarToday esa semana ([{s2015['source_name']}]({s2015['source_url']})), unas **{num(s2015['times'])} veces** más. En enero de 2018, el precio en la calle era unas **{num(s2018['times'])} veces** la tasa oficial protegida.

    Dos precios para un mismo dólar atraviesan las últimas dos décadas de Venezuela. El precio del gobierno es fácil de encontrar: FRED, la base de datos del Banco de la Reserva Federal de San Luis, lo tiene para cada día hábil. El precio en la calle no tiene registro oficial. Está en reportes de prensa, en páginas web que el gobierno bloqueó y en aplicaciones. Esta historia reúne {len(snaps)} precios de la calle con fecha, tomados de {snaps['source_name'].nunique()} fuentes, y compara cada uno con la tasa oficial del mismo día.

    Cada punto es un reporte, no una serie continua, y los distintos rastreadores midieron el precio en la calle de maneras distintas. Pase el cursor o toque un punto para ver su fuente.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Veintitrés años en una sola razón

    El gráfico divide cada precio de la calle entre el precio oficial del mismo día. Un valor de 1 significa un solo precio. Un valor de 10 significa que el dólar costaba diez veces más en la calle. Ambos precios están en los bolívares de ese día, así que las tres veces que el gobierno le quitó ceros a la moneda no afectan la razón. La escala es logarítmica: cada línea de la cuadrícula vale diez veces la de abajo.
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, num, pd, show, snap, snaps, timeline):
    _eras = pd.DataFrame(
        [
            {"start": timeline.loc[timeline["name"].eq("CADIVI"), "date"].iloc[0], "end": timeline.loc[timeline["name"].eq("SITME"), "date"].iloc[0], "era": "Una sola tasa fija"},
            {"start": timeline.loc[timeline["name"].eq("SITME"), "date"].iloc[0], "end": timeline.loc[timeline["name"].eq("End of DIPRO"), "date"].iloc[0], "era": "Varias tasas oficiales"},
            {"start": timeline.loc[timeline["name"].eq("End of DIPRO"), "date"].iloc[0], "end": pd.Timestamp("2026-11-30"), "era": "Una tasa oficial, fijada por el BCV"},
        ]
    )
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=12), scale=alt.Scale(domain=["2003-01-01", "2026-12-31"]))
    _y = alt.Y("times:Q", title="Precio en la calle ÷ precio oficial (escala logarítmica)", scale=alt.Scale(type="log", domain=[0.8, 100000]),
               axis=alt.Axis(values=[1, 10, 100, 1000, 10000, 100000], format=",.0f"))
    # Shade only the middle era with a fixed color: a color encoding here would share its scale with the dots.
    _bands = alt.Chart(_eras[_eras["era"] == "Varias tasas oficiales"]).mark_rect(color=T.grid, opacity=0.5).encode(x="start:T", x2="end:T")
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
        f"En enero de 2018 un dólar costaba unas {num(snaps['times'].max())} veces más en la calle",
        "Precio de un dólar en la calle dividido entre el precio oficial del mismo día. Cada punto es un reporte con fecha.",
        height=340,
    )
    show(fig_ratio, "precios de la calle transcritos de reportes de prensa (tabla al final); tasa oficial: serie DEXVZUS de FRED vía venezuela-in-data")
    return (fig_ratio,)


@app.cell
def _(mo, num, s2023, snap, snaps):
    _first = snap("2003-03-20")
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    _peak = snaps.loc[snaps["times"].idxmax()]
    mo.md(
        rf"""
    Seis semanas después de que el gobierno fijara la tasa, en marzo de 2003, un dólar ya costaba **{num(_first['times'], 2)} veces** el precio oficial en la calle ({_src(_first)}). La brecha se amplió durante los quince años siguientes y llegó a su máximo en las semanas previas a que el gobierno abandonara su tasa protegida, a comienzos de 2018: el {_peak['fecha']}, el precio en la calle llegó a **{_peak['street_text']}** ({_peak['market_text']}) frente a una tasa oficial de **{_peak['official_text']}**.

    Luego los dos precios se juntaron. En febrero de 2023 la calle pagaba apenas **{num(s2023['gap_pct'])}%** más que la tasa oficial ({_src(s2023)}). Desde 2024 la brecha se abrió otra vez, aunque ni cerca de su tamaño anterior.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Un menú de dólares

    Desde 2010 el gobierno manejó varias tasas oficiales a la vez. Una barata, CADIVI y luego DIPRO, era para importaciones autorizadas de alimentos y medicinas. Otras más caras (SITME, SICAD, SICAD II, SIMADI, DICOM) se vendían en subastas o a algunos compradores. Todos los demás acudían a la calle. El gráfico las muestra todas en bolívares fuertes, la moneda de 2008 a agosto de 2018.
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, fx, num, pd, show, snaps, timeline):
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
    _tiers["text"] = [f"{n}: Bs.F {num(r, 2)}" if r < 100 else f"{n}: Bs.F {num(r)}" for n, r in zip(_tiers["name"].replace({"DICOM auction": "subasta DICOM"}), _tiers["rate"])]

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8), scale=alt.Scale(domain=["2003-01-01", "2018-09-01"]))
    _y = alt.Y("rate:Q", title="Bolívares fuertes por dólar estadounidense (escala logarítmica)", scale=alt.Scale(type="log", domain=[1, 1000000]),
               axis=alt.Axis(values=[1, 10, 100, 1000, 10000, 100000, 1000000], format=",.0f"))
    _line = alt.Chart(_main).mark_line(interpolate="step-after", color=T.text_secondary, strokeWidth=2).encode(x=_x, y=_y)
    _line_label = alt.Chart(pd.DataFrame({"date": [pd.Timestamp("2004-06-01")], "rate": [1.3]})).mark_text(
        align="left", fontSize=11, color=T.text_secondary
    ).encode(x=_x, y=_y, text=alt.value("Tasa oficial principal (CADIVI y luego DIPRO)"))
    _tier_pts = alt.Chart(_tiers).mark_point(shape="diamond", size=70, filled=False, color=T.text, strokeWidth=1.5).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("text:N", title="Otra tasa oficial"), alt.Tooltip("date:T", title="Fecha", format="%-d %b %Y")]
    )
    _dots = alt.Chart(_street[PLOT + ["rate"]]).mark_point(filled=True, size=70, opacity=0.9, stroke=T.surface, strokeWidth=1).encode(
        x=_x, y=_y, color=alt.Color("group:N", title=None, scale=COLORS), tooltip=TOOLTIP
    )
    fig_menu = frame(
        _line + _line_label + _tier_pts + _dots,
        "El gobierno tenía varios precios oficiales para el dólar. La calle pagaba más que cualquiera de ellos",
        "Bolívares fuertes por dólar estadounidense, de 2003 a agosto de 2018. Línea: tasa oficial principal. Rombos: otras tasas oficiales. Puntos: precios en la calle.",
        height=360,
    )
    show(fig_menu, "tasas oficiales de decretos y reportes de prensa (fx_timeline.csv); FRED DEXVZUS vía venezuela-in-data; precios de la calle de reportes de prensa")
    return (fig_menu,)


@app.cell
def _(mo, num, snap, timeline):
    _s14a, _s14b = snap("2014-03-15"), snap("2014-03-24")
    _d18, _lb18 = snap("2018-03-31", "dolartoday"), snap("2018-03-31", "localbitcoins")
    _sicad2 = timeline[timeline["name"].eq("SICAD II")].iloc[0]
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    mo.md(
        rf"""
    La tasa barata casi no se movió: Bs.F 2,15 en 2008, 4,30 desde 2011, 6,30 desde febrero de 2013 y 10 desde marzo de 2016. Las tasas de las subastas eran más altas, y la calle más alta todavía. En marzo de 2014, cuando el gobierno abrió SICAD II a unos Bs.F {num(_sicad2['official_rate'], 2)} ({_src(_sicad2)}), el precio en la calle fue de **{_s14b['street_text']}** según el reporte de NPR ({_src(_s14b)}) y de **{_s14a['street_text']}** según el de Fortune ({_src(_s14a)}), con fecha nueve días antes. Las fuentes de la calle suelen discrepar, y por eso esta historia muestra cada reporte como un punto aparte.

    Los rastreadores también medían cosas distintas. El 31 de marzo de 2018 DolarToday mostraba unos **{_d18['street_text']}**, mientras que las operaciones con bitcoin en LocalBitcoins implicaban más de **{_lb18['street_text']}**, cerca de {num(_lb18['street_rate'] / _d18['street_rate'] * 100 - 100)}% más ({_src(_d18)}). DolarToday, el rastreador más conocido, pudo haber subestimado el precio en la calle desde comienzos de 2018.
    """
    )


@app.cell
def _(mo, timeline):
    _ev = {n: timeline[timeline["name"].eq(n)].iloc[0] for n in ["DolarToday blocked", "DolarToday lawsuit", "DolarToday lawsuit dismissed", "Monitor Dolar arrests"]}
    _src = lambda n: f"[{_ev[n]['source_name']}]({_ev[n]['source_url']})"
    mo.md(
        rf"""
    ## 3. Culpar al termómetro

    El gobierno trató el precio de la calle como un ataque y no como una medición. En noviembre de 2013, los proveedores estatales de internet bloquearon DolarToday y otros sitios que publicaban el dólar paralelo ({_src('DolarToday blocked')}). En octubre de 2015, el banco central demandó a DolarToday ante un tribunal de EE. UU. por las tasas que publicaba ({_src('DolarToday lawsuit')}); un juez desestimó el caso en febrero de 2016 ({_src('DolarToday lawsuit dismissed')}). A finales de mayo y comienzos de junio de 2025, cuando el precio en la calle volvió a separarse del oficial, las autoridades encarcelaron a los administradores de Monitor Dólar, otro sitio que publica el dólar paralelo ({_src('Monitor Dolar arrests')}). El gobierno dijo que 20 personas fueron detenidas; reportes posteriores dan cifras mayores.

    Bloquear al mensajero no cambió el precio. La gente siguió pagando la tasa de la calle porque la tasa oficial era solo para quienes el gobierno decidía venderles dólares.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. La brecha se cierra y luego vuelve

    En agosto de 2018 la Asamblea Nacional Constituyente derogó la ley que castigaba como delito la compraventa de dólares fuera de los canales oficiales, y en mayo de 2019 permitió que los bancos operaran mesas de cambio. La tasa oficial dejó de ser un precio fijo y empezó a seguir al mercado. El gráfico muestra la brecha cambiaria desde 2019: cuánto más caro, en porcentaje, era un dólar en la calle que en el BCV (Banco Central de Venezuela).
    """)


@app.cell
def _(COLORS, PLOT, T, TOOLTIP, alt, frame, pd, show, snap, snaps, timeline):
    _recent = snaps[snaps["date"] >= "2019-01-01"][PLOT]
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8), scale=alt.Scale(domain=["2019-01-01", "2026-12-31"]))
    _y = alt.Y("gap_pct:Q", title="Brecha de la calle sobre la tasa del BCV, %", scale=alt.Scale(domain=[-10, 200]), axis=alt.Axis(values=[0, 50, 100, 150, 200]))
    _zero = alt.Chart(pd.DataFrame({"gap_pct": [0]})).mark_rule(color=T.axis).encode(y="gap_pct:Q")
    _events = timeline[timeline["name"].isin(["Bank currency desks", "Binance DNS block", "Monitor Dolar arrests"])][["date", "name"]].copy()
    _events["text"] = _events["name"].map({"Bank currency desks": "may 2019:\nbancos abren\nmesas de cambio",
                                          "Binance DNS block": "ago 2024:\nbloqueo de\nBinance",
                                          "Monitor Dolar arrests": "jun 2025:\narrestos de\nMonitor Dólar"})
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
        "La brecha de la calle bajó a pocos puntos porcentuales en 2023 y luego volvió",
        "Cuánto más caro era un dólar en la calle que a la tasa del BCV, 2019-2026, en porcentaje",
        height=340,
    )
    show(fig_gap, "precios de la calle transcritos de reportes de prensa; tasa oficial: FRED DEXVZUS vía venezuela-in-data")
    return (fig_gap,)


@app.cell
def _(mo, num, snap):
    _j26, _j19 = snap("2026-01-07"), snap("2026-01-19")
    _a26, _s21, _f23 = snap("2026-08-19"), snap("2021-09-20"), snap("2023-02-22")
    _src = lambda r: f"[{r['source_name']}]({r['source_url']})"
    mo.md(
        rf"""
    Desde finales de 2021 hasta comienzos de 2023, los dos precios fueron casi iguales. El {_s21['fecha']}, la tasa de la calle estaba incluso un poco por debajo de la oficial ({_src(_s21)}). En febrero de 2023 la brecha era de cerca de {num(_f23['gap_pct'])}%, después de las fuertes ventas de dólares del BCV para sostener la tasa oficial ({_src(_f23)}).

    Desde 2024 la brecha volvió. En los primeros días de enero de 2026, Binance P2P, el mercado entre particulares donde los venezolanos cambian bolívares por USDT (una criptomoneda atada al dólar), cotizó hasta **{_j26['street_text']}** por dólar frente a una tasa oficial de **{_j26['official_text']}**, una brecha de **{num(_j26['gap_pct'])}%** ({_src(_j26)}). Dos semanas después, la brecha bajó a **{num(_j19['gap_pct'])}%**. En agosto de 2026 era de **{num(_a26['gap_pct'])}%** ({_src(_a26)}).

    Binance P2P reemplazó a DolarToday y a los otros rastreadores como la referencia habitual del precio en la calle ({_src(_j19)}). Es un mercado de anuncios privados sin un promedio publicado, así que los precios recientes en la calle salen de reportes de prensa sobre lo que mostraban los anuncios en un día dado.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Cuánto costaban 100 \$

    Elija un reporte para ver cuánto costaba en bolívares una compra de 100 \$ a la tasa oficial y en la calle ese día.
    """)


@app.cell
def _(mo, snaps):
    _options = {f"{r['label']}: {r['market_text']} ({r['source_name']})": i for i, r in snaps.iterrows()}
    pick = mo.ui.dropdown(options=_options, value=list(_options)[list(_options.values()).index(snaps["times"].idxmax())], label="Reporte")
    pick
    return (pick,)


@app.cell
def _(bs, mo, pick, snaps, tiles):
    _r = snaps.loc[pick.value]
    mo.vstack(
        [
            tiles(
                [
                    (bs(100 * _r["official"], _r["currency"]), "por US$ 100 a la tasa oficial"),
                    (bs(100 * _r["street_rate"], _r["currency"]), f"por US$ 100 en la calle ({_r['market_text']})"),
                    (_r["times_text"], "calle frente a oficial"),
                ]
            ),
            mo.md(f"Fuente: [{_r['source_name']}]({_r['source_url']})."),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusiones: dos precios, un dólar

    Durante quince años el gobierno vendió dólares a un precio muy por debajo de lo que costaban en la calle, y solo a algunos compradores. La brecha llegó a decenas de miles de veces a comienzos de 2018, cuando la tasa barata seguía en 10 bolívares fuertes y la calle pagaba cientos de miles.

    Cuando el gobierno dejó de fijar el precio, las dos tasas se encontraron, con ayuda de las fuertes ventas de dólares del banco central. Desde 2024 el precio en la calle volvió a separarse, y en 2025 el gobierno encarceló a personas que lo publicaban.

    El precio en la calle nunca ha tenido un registro oficial. Cada cifra aquí viene de un reporte de prensa, y los rastreadores lo midieron de manera distinta. El patrón se repite en todos ellos.

    ## Señales a vigilar

    - La tasa del BCV frente a Binance P2P, el precio en la calle que hoy consultan la mayoría de los venezolanos.
    - Si el banco central sigue vendiendo dólares, y cuántos.
    - Cualquier norma nueva sobre el comercio de criptomonedas o sobre la publicación de tasas de cambio.
    """)


@app.cell
def _(mo, snaps):
    STATUS = {"VERIFIED": "verificado", "PARAPHRASE": "paráfrasis"}
    _rows = "\n".join(
        f"| {r['label']} | {r['market_text']} | {r['street_text']} | {r['official_text']} | {r['times_text']} | [{r['source_name']}]({r['source_url']}) | {STATUS[r['status']]} |"
        for _, r in snaps.iterrows()
    )
    mo.accordion(
        {
            "Todos los precios de la calle en esta historia": mo.md(
                "| Fecha | Mercado | Precio de 1 \\$ en la calle | Precio oficial de 1 \\$ | Calle frente a oficial | Fuente | Verificación |\n|---|---|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Fuentes y método": mo.md(
                r"""
    - **Tasa oficial:** serie DEXVZUS de FRED (Federal Reserve Economic Data), vía [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). Es la tasa principal a la que el gobierno vendía dólares: CADIVI, luego DIPRO y, desde febrero de 2018, DICOM y la tasa del BCV. Cuando un reporte indica la tasa oficial principal de su fecha, FRED coincide con ella dentro de un 5%, salvo el 11 de enero de 2010 (FRED aún mostraba la tasa previa a la devaluación) y el 24 de noviembre de 2020 (FRED 9% por debajo de la cifra del BCV en el mismo reporte). En esas dos fechas la historia usa la tasa que da el reporte. El cuaderno se detiene con un error si cualquier otro reporte discrepa.
    - **Precios en la calle:** transcritos a mano de reportes de prensa e investigaciones en `public/street_snapshots.csv`, con la URL, el pasaje citado y el estado de verificación de cada uno. "Verificado" significa que la cifra se encontró en la página de la fuente; "paráfrasis" significa que la página la da con otras palabras o que la fecha se dedujo. La verificación de datos está en las [notas de investigación](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes/Story%20fact%20check%20November%202026).
    - **Otras tasas oficiales:** fechas y tasas tomadas de decretos y reportes de prensa en `public/fx_timeline.csv`.
    - **Razón:** precio en la calle dividido entre el precio oficial del mismo día (o del último día hábil anterior), ambos en los bolívares de ese día.
    - **Lo que no está aquí:** no se encontró una serie diaria gratuita del dólar en la calle. El archivo de DolarToday ya no está en línea y Binance no publica historial de sus precios P2P. En esta historia no hay precio en la calle para 2005.
    - **Los rastreadores difieren:** DolarToday, Monitor Dólar, otros rastreadores del dólar paralelo y Binance P2P midieron el precio en la calle de maneras distintas, y dos reportes con casi la misma fecha pueden discrepar (marzo de 2014: Bs.F 58 u 88; marzo de 2018: unos 200.000 o más de 350.000). Se muestran ambos.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
