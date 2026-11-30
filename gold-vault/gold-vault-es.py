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
    # El oro que salió de la bóveda

    *En 2013, el Banco Central de Venezuela tenía más de 360 toneladas de oro. Cinco años después tenía menos de la mitad, y entonces dejó de informarlo. Esta historia sigue al oro fuera de la bóveda, fuera de las minas del sur y hasta un juicio en Londres.*

    [Read in English](../)
    """)


@app.cell
def _(events, gold_t, mes_anio, num, pd, tiles, trade):
    _y = gold_t[gold_t["frequency"] == "year-end"].set_index("period")["tonnes"]
    _peak_year = _y.idxmax()
    _last = gold_t.iloc[-1]
    _t18 = trade[trade["year"] == 2018]["tonnes"].sum()
    tiles([
        (f"{num(_y.max())} t", f"de oro en las reservas del Banco Central a fines de {_peak_year}"),
        (f"{num(_last['tonnes'])} t", f"quedaban en {mes_anio(pd.Timestamp(_last['period']))}, el último mes en que Venezuela lo informó al FMI"),
        (f"{num(_t18, 1)} t", "de oro de Venezuela registradas por las aduanas de los EAU y Turquía en 2018"),
        ("832", "muertes violentas en las zonas mineras del estado Bolívar, de 2014 a septiembre de 2022, registradas por una misión de la ONU"),
    ])
    return


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/gold-vault/public"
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
    MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")


    def mes_anio(ts):
        """'junio de 2018'."""
        return f"{MESES[ts.month - 1]} de {ts.year}"


    def fecha(ts):
        """'30 de noviembre de 2026'."""
        return f"{ts.day} de {MESES[ts.month - 1]} de {ts.year}"


    def corta(ts):
        """'28 ene 2019'."""
        return f"{ts.day} {MESES_CORTOS[ts.month - 1]} {ts.year}"

    # IMF International Liquidity, "gold reserves at 35 SDRs per ounce", turned into tonnes. Ends June 2018, when reporting stopped.
    gold_t = pd.read_csv(f"{HERE}/gold_tonnes_imf.csv", dtype={"period": str})
    # Central bank (BCV): reserve position by instrument, 1997-2018, US$ million (total, monetary gold, gold transactions).
    comp = pd.read_csv(f"{HERE}/bcv_reserves_gold_1997_2018.csv")
    # Central bank (BCV): total reserves on the last published day of each year, 2016-2026, US$ million.
    recent = pd.read_csv(f"{HERE}/bcv_reserves_daily_last_2015_2026.csv", parse_dates=["date"])
    # UN Comtrade: gold (HS 7108) imported from Venezuela, as reported by the importing country.
    trade = pd.read_csv(f"{HERE}/gold_imports_from_venezuela_comtrade.csv")
    # Dated events, typed in by hand with the source URL and the quoted passage.
    # event_es is the Spanish text; the quote stays in its original language.
    events = pd.read_csv(f"{HERE}/events.csv", parse_dates=["date"])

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
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Fuente: {source}. Pase el cursor o toque una barra o línea para ver los valores exactos.</span>'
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

    return T, alt, comp, corta, events, fecha, frame, gold_t, mes_anio, num, pd, recent, show, tiles, trade


@app.cell
def _(comp, gold_t, mes_anio, pd):
    # Tonnes by year-end, plus the last month reported (June 2018).
    tonnes = gold_t[gold_t["frequency"] == "year-end"].assign(label=lambda d: d["period"])[["label", "tonnes"]]
    _last = gold_t.iloc[-1]
    _lm = pd.Timestamp(_last["period"])
    tonnes = pd.concat([tonnes, pd.DataFrame({"label": [f"{['ene', 'feb', 'mar', 'abr', 'may', 'jun', 'jul', 'ago', 'sept', 'oct', 'nov', 'dic'][_lm.month - 1]} {_lm.year}"], "tonnes": [_last["tonnes"]]})], ignore_index=True)
    by_t = gold_t[gold_t["frequency"] == "year-end"].set_index("period")["tonnes"]
    PEAK_YEAR, PEAK_T = by_t.idxmax(), by_t.max()
    LAST_T, LAST_LABEL = _last["tonnes"], mes_anio(_lm)
    LOST_PCT = (1 - LAST_T / PEAK_T) * 100
    c = comp.set_index("year")
    c["other_usd_m"] = c["total_reserves_usd_m"] - c["gold_usd_m"]
    c["gold_share"] = c["gold_usd_m"] / c["total_reserves_usd_m"] * 100
    # Checks: the BCV's 2018 total matches its daily file to within US$5 million, and the tonnes fell, not rose.
    assert LAST_T < PEAK_T
    return LAST_LABEL, LAST_T, LOST_PCT, PEAK_T, PEAK_YEAR, c, tonnes


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. La bóveda se vacía
    """)


@app.cell
def _(LAST_LABEL, LOST_PCT, PEAK_YEAR, T, alt, frame, num, show, tonnes):
    _d = tonnes.assign(kind=lambda d: d["label"].map(lambda s: "Último mes informado" if not s.isdigit() else "Cierre de año"))
    fig_vault = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("label:N", title=None, sort=None, axis=alt.Axis(labelAngle=-45)),
            y=alt.Y("tonnes:Q", title="Toneladas de oro"),
            color=alt.Color("kind:N", title=None, sort=["Cierre de año"], scale=alt.Scale(range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("label:N", title="Período"), alt.Tooltip("tonnes:Q", title="Toneladas", format=",.1f")],
        ),
        f"El Banco Central perdió {num(LOST_PCT)}% de su oro entre {PEAK_YEAR} y {LAST_LABEL[-4:]}",
        f"Oro en las reservas del Banco Central de Venezuela, toneladas, de 2000 a {LAST_LABEL}",
        height=300,
    )
    show(fig_vault, "FMI, datos de Liquidez Internacional, reservas de oro a 35 DEG por onza (GOLD35P_REVS), convertidas a toneladas")
    return (fig_vault,)


@app.cell
def _(LAST_LABEL, LAST_T, PEAK_T, PEAK_YEAR, c, events, mo, num):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _out = -c.loc[2014:2016, "gold_transactions_usd_m"].sum()
    mo.md(
        rf"""
    A fines de {PEAK_YEAR}, el Banco Central de Venezuela tenía **{num(PEAK_T)} toneladas** de oro. En {LAST_LABEL}, el último mes en que informó la cifra al FMI, tenía **{num(LAST_T)} toneladas**. Las cuentas del propio banco muestran dónde empezó la caída: de 2014 a 2016 registró **{num(_out)} millones de dólares** en operaciones de oro que salieron de las reservas: {num(-c.loc[2015, 'gold_transactions_usd_m'])} millones en 2015 y {num(-c.loc[2016, 'gold_transactions_usd_m'])} millones en 2016.

    Parte de ese oro fue a parar a bancos. En 2015 el Banco Central hizo un canje de oro con Citibank: entregó oro en garantía a cambio de efectivo ({_l('2015-01-01', 'Reuters vía Fortune')}). En 2019, tras las sanciones de EE. UU., Reuters informó que Citibank y Deutsche Bank "{_e.loc['2019-06-06', 'quote'].replace('$', chr(92) + '$')}" (es decir, habían tomado el control de unos 1.400 millones de dólares en oro del gobierno venezolano) ({_l('2019-06-06', 'Reuters vía Investing.com')}).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. El oro pasó a ser casi todo lo que quedaba
    """)


@app.cell
def _(T, alt, c, frame, num, pd, show):
    _d = pd.concat([
        pd.DataFrame({"year": c.index, "kind": "Oro", "usd_bn": c["gold_usd_m"] / 1000}),
        pd.DataFrame({"year": c.index, "kind": "Todo lo demás", "usd_bn": c["other_usd_m"] / 1000}),
    ])
    _share18 = c.loc[2018, "gold_share"]
    fig_share = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, values=list(range(1998, 2019, 4)))),
            y=alt.Y("usd_bn:Q", title="Miles de millones de US$", stack="zero"),
            color=alt.Color("kind:N", title=None, sort=["Oro", "Todo lo demás"], scale=alt.Scale(domain=["Oro", "Todo lo demás"], range=[T.series[1], T.series[0]])),
            order=alt.Order("kind:N", sort="descending"),
            tooltip=[alt.Tooltip("year:O", title="Año"), alt.Tooltip("kind:N", title="Parte"), alt.Tooltip("usd_bn:Q", title="Miles de millones de US$", format=",.1f")],
        ),
        f"En 2018 el oro era {num(_share18)}% de las reservas que quedaban",
        "Reservas del Banco Central al cierre de año, oro y todo lo demás, miles de millones de US$, 1997-2018",
        height=300,
    )
    show(fig_share, "Banco Central de Venezuela, posición de reservas por instrumento (serie 1997-2018)")
    return (fig_share,)


@app.cell
def _(c, fecha, mo, num, recent):
    _top = c["total_reserves_usd_m"].idxmax()
    _r = recent.set_index("date")["total_reserves_usd_m"]
    _now = _r.index.max()
    mo.md(
        rf"""
    El resto de las reservas se fue más rápido que el oro. Las reservas totales llegaron a su máximo, {num(c.loc[_top, 'total_reserves_usd_m'])} millones de dólares, a fines de {_top}. A fines de 2018 eran {num(c.loc[2018, 'total_reserves_usd_m'])} millones, y el oro, con {num(c.loc[2018, 'gold_usd_m'])} millones, era {num(c.loc[2018, 'gold_share'])}% de ellas. En 2008 el oro había sido {num(c.loc[2008, 'gold_share'])}%.

    Después de junio de 2018, Venezuela dejó de informar su oro al FMI, y el desglose del Banco Central por instrumento termina en 2018. El banco sí sigue publicando su total todos los días: **{num(_r.loc[_now])} millones de dólares** el {fecha(_now)}. No dice cuánto de eso es oro, ni cuánto es el oro que está en Londres.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. El oro que sale de las minas
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    mo.md(
        rf"""
    En febrero de 2016, con las reservas en caída, el gobierno abrió el sur del país a la minería. El Decreto 2.248 creó el Arco Minero del Orinoco: {_l('2016-02-24', 'Transparencia Venezuela')} describe el área como "{_e.loc['2016-02-24', 'quote']}" (111.843 kilómetros cuadrados en el estado Bolívar, equivalentes al 12% del territorio nacional). Transparencia Venezuela, una organización anticorrupción, estima que al menos hasta fines de 2019 cerca del 70% del oro extraído en Venezuela no llegó a las cuentas del Tesoro, sino que salió del país de contrabando. Es una estimación: no se ha publicado ninguna serie oficial de producción.

    El oro también salió abiertamente, y los países que lo recibieron lo registraron. Venezuela no publica sus exportaciones de oro, así que el gráfico siguiente usa las cifras de aduanas de los países importadores.
    """
    )


@app.cell
def _(T, alt, frame, num, show, trade):
    _d = trade[trade["tonnes"] >= 1].copy()
    _d["pais"] = _d["reporter"].map({"UAE": "EAU", "Turkey": "Turquía"})
    fig_exports = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("tonnes:Q", title="Toneladas"),
            color=alt.Color("pais:N", title=None, scale=alt.Scale(domain=["EAU", "Turquía"], range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("year:O", title="Año"), alt.Tooltip("pais:N", title="Registrado por"),
                     alt.Tooltip("tonnes:Q", title="Toneladas", format=",.1f"), alt.Tooltip("usd_m:Q", title="Millones de US$", format=",.0f")],
        ),
        f"Los EAU y Turquía registraron {num(_d[_d['year'] == 2018]['tonnes'].sum())} toneladas de oro venezolano en 2018",
        "Oro (SA 7108) importado de Venezuela, según el registro del país importador, toneladas",
        height=280,
    )
    show(fig_exports, "UN Comtrade, importaciones de la partida SA 7108 desde Venezuela informadas por los Emiratos Árabes Unidos y Turquía; se omiten los años con menos de 1 tonelada")
    return (fig_exports,)


@app.cell
def _(events, mo, num, trade):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _t = trade.set_index(["reporter", "year"])
    _y18 = trade[trade["year"] == 2018]
    mo.md(
        rf"""
    En 2018, los Emiratos Árabes Unidos (EAU) registraron {num(_t.loc[('UAE', 2018), 'tonnes'], 1)} toneladas de oro de Venezuela y Turquía {num(_t.loc[('Turkey', 2018), 'tonnes'], 1)} toneladas, que juntas valían unos {num(_y18['usd_m'].sum())} millones de dólares. Luego llegaron las sanciones de EE. UU. En noviembre de 2018, una orden ejecutiva abrió el sector del oro de Venezuela a las sanciones ({_l('2018-11-01', 'Registro Federal')}). En marzo de 2019, el Departamento del Tesoro sancionó a Minerven, la empresa estatal del oro: "{_e.loc['2019-03-19', 'quote']}" (Minerven es la única procesadora estatal de oro: compra el oro a los mineros y lo funde en barras) ({_l('2019-03-19', 'Departamento del Tesoro de EE. UU.')}). En abril sancionó al propio Banco Central ({_l('2019-04-17', 'Departamento del Tesoro de EE. UU.')}). Los EAU registraron {num(_t.loc[('UAE', 2019), 'tonnes'], 1)} toneladas en 2019. En los años siguientes, Comtrade no muestra más de una tonelada de ninguno de los dos países.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Quién pagó por el oro
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _un = _e.loc["2022-09-20", "source_url"]
    mo.md(
        rf"""
    En septiembre de 2022, una misión de determinación de los hechos de la ONU publicó un informe sobre la región minera. "Desde 2014 hasta la actualidad, la Misión registró 832 muertes violentas de personas, de las que 237 fueron presuntas privaciones arbitrarias de la vida por parte de agentes estatales." ([Consejo de Derechos Humanos de la ONU, A/HRC/51/CRP.2, párrafo 24]({_un}))

    El informe describe cómo funcionan las minas. Los mineros "están obligados a pagar un porcentaje del oro que extraen al “sindicato” o grupo armado que controla la explotación" (párrafo 141). "El trabajo infantil, con la participación de menores de hasta 10 años, es al parecer habitual en las minas" (párrafo 142). El paludismo, oficialmente controlado en los años sesenta, volvió: "los casos de paludismo se dispararon con el establecimiento del Arco Minero hasta alcanzar niveles epidémicos" (párrafo 154).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. El oro en Londres
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _q = _e.loc['2021-12-20', 'quote'].replace('$', chr(92) + '$')
    mo.md(
        rf"""
    Parte del oro nunca salió del Banco de Inglaterra. En noviembre de 2018, Reuters informó que Venezuela intentaba traer de vuelta 14 toneladas desde Londres, y que el traslado se había estancado ({_l('2018-11-05', 'Reuters vía Investing.com')}). En febrero de 2019, el Reino Unido reconoció al líder opositor Juan Guaidó como presidente interino ({_l('2019-02-04', 'Tribunal Supremo del Reino Unido')}), y dos juntas rivales del Banco Central fueron a los tribunales para saber quién podía darle instrucciones al Banco de Inglaterra.

    En diciembre de 2021, el Tribunal Supremo del Reino Unido resumió lo que estaba en juego: "{_q}" (el Banco de Inglaterra guarda reservas de oro por unos 1.950 millones de dólares para el Banco Central de Venezuela) ({_l('2021-12-20', '[2021] UKSC 57')}). El Tribunal Superior (High Court) había fallado a favor de la junta de Guaidó en 2020; el Tribunal de Apelación revocó esa decisión; el Tribunal Supremo declaró concluyente el reconocimiento de Guaidó por parte del Reino Unido. Fallos posteriores también fueron contrarios a la junta nombrada por Maduro, y en noviembre de 2023 el Tribunal Supremo le negó el permiso para apelar ({_l('2023-11-20', 'Tribunal Supremo del Reino Unido')}). En agosto de 2026, tras la captura de Maduro, un plan mediado por EE. UU. propuso llevar el oro a una cuenta del Departamento del Tesoro de EE. UU. bajo auditoría ({_l('2026-08-17', 'Venezuelanalysis')}). En noviembre de 2026, un portavoz del Ministerio de Asuntos Exteriores británico dijo que el gobierno era "{_e.loc['2026-11-28', 'quote']}" (no es parte del juicio que decidirá quién controla el oro venezolano del Banco de Inglaterra) ({_l('2026-11-28', 'Latin Times')}). El juicio seguía abierto, y esta historia no encontró ningún informe de que se haya liberado el oro.
    """
    )


@app.cell(hide_code=True)
def _(LAST_LABEL, LAST_T, LOST_PCT, PEAK_T, PEAK_YEAR, c, mo, num, trade):
    mo.md(
        rf"""
    ## Resumen

    - El oro del Banco Central cayó de {num(PEAK_T)} toneladas a fines de {PEAK_YEAR} a {num(LAST_T)} toneladas en {LAST_LABEL}, una pérdida de {num(LOST_PCT)}%. Luego Venezuela dejó de informarlo.
    - En 2018 el oro era {num(c.loc[2018, 'gold_share'])}% de las reservas del Banco Central, porque todo lo demás se había ido más rápido.
    - El Arco Minero del Orinoco se abrió en 2016. Transparencia Venezuela estima que cerca del 70% del oro extraído hasta 2019 salió de contrabando. Los EAU y Turquía registraron {num(trade[trade['year'] == 2018]['tonnes'].sum())} toneladas de Venezuela en 2018, antes de que las sanciones de EE. UU. cerraran esa ruta.
    - Una misión de la ONU registró 832 muertes violentas en las zonas mineras del estado Bolívar de 2014 a septiembre de 2022, 237 de ellas presuntas privaciones arbitrarias de la vida por parte de agentes estatales.
    - El oro en el Banco de Inglaterra, unos 1.950 millones de dólares en 2021, no ha sido liberado. En noviembre de 2026 el juicio sobre quién lo controla seguía abierto.

    ## Señales a vigilar

    - Si el Banco Central vuelve a publicar sus tenencias de oro, o a informarlas al FMI.
    - Cualquier liberación del oro que está en Londres, y a dónde va.
    - Cifras oficiales de producción de oro y del oro que compra el Banco Central.
    """
    )


@app.cell
def _(corta, events, mo):
    _TIPO = {"primary": "primaria", "press": "prensa", "NGO report": "informe de ONG"}
    _rows = "\n".join(
        f"| {corta(r['date'])} | {r['event_es']} | [{r['source_name']}]({r['source_url']}) | \"{r['quote']}\" | {_TIPO[r['confidence']]} |"
        for _, r in events.iterrows()
    )
    mo.accordion(
        {
            "Cronología": mo.md(
                "| Fecha | Hecho | Fuente | Pasaje citado (en el idioma original) | Tipo de fuente |\n|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Fuentes y método": mo.md(
                r"""
    - **Oro en toneladas:** datos de Liquidez Internacional del FMI (conjunto IL), reservas de oro a 35 DEG por onza para Venezuela, leídos de la API de datos del FMI el 30 de noviembre de 2026. Al dividir entre 35 se obtienen onzas troy; 32.150,7 onzas hacen una tonelada. La serie termina en junio de 2018.
    - **Reservas en dólares:** Banco Central de Venezuela, "Posición de activos y pasivos de reservas del BCV por instrumentos", 1997-2018 (archivo 2_4_13a), y el archivo diario de reservas totales (2_1_1), descargados el 30 de noviembre de 2026. El oro está a valor de mercado, así que su valor en dólares se mueve con el precio del oro además de con las toneladas. "Operaciones de oro" es la línea del propio banco para el oro que sale o entra en las reservas.
    - **Exportaciones de oro:** UN Comtrade, oro (partida SA 7108) importado de Venezuela según lo informado por los Emiratos Árabes Unidos y Turquía, leído el 30 de noviembre de 2026. Son cifras de los importadores; Venezuela no publica ninguna. Los años con menos de una tonelada se omiten del gráfico.
    - **Cronología:** escrita a mano en `public/events.csv`, con la URL de la fuente y el pasaje citado. Las sentencias se citan de los fallos publicados. Los canjes con bancos, el informe de Reuters de 2018, el plan de 2026 y la declaración del Ministerio de Asuntos Exteriores británico de noviembre de 2026 se citan de la prensa.
    - **Citas de la ONU:** las cuatro citas de la misión de la ONU (párrafos 24, 141, 142 y 154) vienen de la versión en español del documento A/HRC/51/CRP.2. El enlace de la cronología lleva a la versión en inglés. Los demás pasajes citados (sentencias, Departamento del Tesoro, Reuters, informe de Transparencia Venezuela) se dejan en su idioma original, con una explicación breve en español entre paréntesis.
    - **No usado:** la cifra de 31 toneladas en Londres que se repite en la prensa (solo prensa; las sentencias dan valores en dólares), la cifra de 73 toneladas vendidas en 2018 que da la oposición (sin pruebas), el caso de la refinería de Uganda y la historia del avión ruso (sin confirmar), y las estimaciones de ONG sobre la producción de 2023 y 2024.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
