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
    # Cuatro cifras de inflación para un mismo año

    *En 2018 la inflación de Venezuela fue de 80.000%, 130.060%, 833.997% o 929.790%, según a quién se le preguntara. Cada cifra responde una pregunta distinta. Así se leen.*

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

    # The CSV is shared with the English story. Translate its text columns here, once, for display;
    # the code looks rows up by figure_id, never by these texts.
    QUESTIONS = ["De diciembre a diciembre", "Promedio anual", "12 meses hasta octubre", "Proyección", "Sin especificar"]
    Q_AVG = QUESTIONS[1]
    figs["question"] = figs["question"].map(dict(zip(
        ["December to December", "Annual average", "12 months to October", "Forecast", "Not stated"], QUESTIONS)))
    figs["producer"] = figs["producer"].map({"Central bank (BCV)": "Banco Central (BCV)", "IMF": "FMI",
                                             "National Assembly": "Asamblea Nacional", "Steve Hanke": "Steve Hanke"})
    figs["period"] = figs["period"].map({
        "Dec 2017 to Dec 2018": "dic 2017 a dic 2018", "2018": "2018", "Oct 2017 to Oct 2018": "oct 2017 a oct 2018",
        "12 months to 31 Dec 2018": "12 meses hasta el 31 dic 2018", "2018 (projection)": "2018 (proyección)"})
    figs["confidence"] = figs["confidence"].map({"high": "alta", "medium": "media", "low": "baja"})
    assert figs[["question", "producer", "period", "confidence"]].notna().all().all(), "untranslated CSV value"
    fig_by_id = figs.set_index("figure_id")

    # The IMF's annual average for 2018 comes live from vzdata (WEO series PCPIPCH), so it follows IMF revisions.
    imf_2018_avg = imf.loc[imf["year"] == 2018, "inflation_pct"].item()

    # One color per question a figure answers. Forecasts and figures with no stated basis are grey.
    QCOLOR = alt.Scale(domain=QUESTIONS, range=[T.series[0], T.series[1], T.series[2], T.axis, T.text_secondary])


    ES = alt.Locale(
        number=alt.NumberLocale(decimal=",", thousands=".", grouping=[3], currency=["$", ""]),
        time=alt.TimeLocale(dateTime="%A, %e de %B de %Y, %X", date="%d/%m/%Y", time="%H:%M:%S", periods=["AM", "PM"],
            days=["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"], shortDays=["dom", "lun", "mar", "mié", "jue", "vie", "sáb"],
            months=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
            shortMonths=["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]),
    )
    MESES = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")


    def mes_anio(ts):
        """Short month and year in Spanish: mar 2019."""
        return f"{MESES[ts.month - 1]} {ts.year}"


    def pct(v):
        """A percentage as the sources print it: whole numbers without decimals, others with one."""
        return f"{num(v)}%" if float(v).is_integer() else f"{num(v, 1)}%"


    def times(a, b):
        r = a / b
        return num(r, 1) if r < 100 else num(r)


    def log_axis(title, values=(10_000, 100_000, 1_000_000)):
        """A log axis labelled only at powers of ten (10 mil %, 100 mil %, 1 M %), so minor ticks stay unlabelled."""
        return alt.Axis(title=title, values=list(values), labelExpr="datum.value >= 1e6 ? format(datum.value / 1e6, '~') + ' M %' : format(datum.value / 1e3, '~') + ' mil %'")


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
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Fuente: {source}. Pase el cursor o toque para ver los valores exactos.</span>'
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


    def dots(data, title_y="Inflación (escala logarítmica)", domain=(10_000, 3_000_000)):
        """One dot per figure on a log scale, colored by the question it answers, with its value printed beside it."""
        _d = data.assign(text=data["figure_pct"].map(pct))[["producer", "figure_pct", "question", "period", "confidence", "text"]]
        _x = alt.X("figure_pct:Q", scale=alt.Scale(type="log", domain=list(domain)), axis=log_axis(title_y))
        _y = alt.Y("producer:N", title=None, sort=alt.EncodingSortField("figure_pct", order="ascending"), axis=alt.Axis(labelLimit=160, labelFontSize=12, labelColor=T.text))
        _tip = [alt.Tooltip("producer:N", title="Quién"), alt.Tooltip("text:N", title="Cifra"), alt.Tooltip("question:N", title="Mide"),
                alt.Tooltip("period:N", title="Período"), alt.Tooltip("confidence:N", title="Confiabilidad de la fuente")]
        _points = alt.Chart(_d).mark_point(filled=True, size=260, opacity=1, stroke=T.surface, strokeWidth=1.5).encode(
            x=_x, y=_y, color=alt.Color("question:N", title=None, scale=QCOLOR), tooltip=_tip
        )
        _text = alt.Chart(_d).mark_text(dy=-16, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
        return _points + _text

    return (
        QCOLOR,
        QUESTIONS,
        Q_AVG,
        T,
        alt,
        dots,
        fig_by_id,
        figs,
        frame,
        hover_rule,
        imf,
        imf_2018_avg,
        mes_anio,
        monthly,
        num,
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
            (f"{pct(four['figure_pct'].min())} a {pct(four['figure_pct'].max())}", f"las cuatro cifras de 2018: la más alta es {times(four['figure_pct'].max(), four['figure_pct'].min())} veces la más baja"),
            (pct(fig_by_id.loc["bcv_2018", "figure_pct"]), "el banco central, de diciembre de 2017 a diciembre de 2018; la cifra del FMI a fin de período es la misma"),
            (pct(imf_2018_avg), "el promedio anual de 2018 del FMI, con los mismos precios"),
            (pct(fig_by_id.loc["assembly_2018", "figure_pct"]), f"la Asamblea Nacional, de diciembre a diciembre: {times(fig_by_id.loc['assembly_2018', 'figure_pct'], fig_by_id.loc['bcv_2018', 'figure_pct'])} veces la del banco central"),
        ]
    )
    return (four,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El Banco Central de Venezuela (BCV) no publicó cifras de inflación durante unos tres años, hasta mayo de 2019. En ese vacío, otros ocuparon su lugar: la Asamblea Nacional, de mayoría opositora, el FMI y economistas como Steve Hanke, de la Universidad Johns Hopkins. A fines de 2018 había cuatro cifras principales para el mismo año, y la mayor era más de diez veces la menor.

    Las cifras no son cuatro intentos de medir una misma cosa. Responden preguntas distintas: los precios de este diciembre frente a los del diciembre anterior, el precio promedio de este año frente al del año pasado, los 12 meses hasta octubre, o una proyección hecha antes de que terminara el año. Esta historia las ordena por pregunta y luego examina a quién creer cuando dos responden la misma.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Cuatro cifras, un año

    Cada punto es una de las cuatro cifras. El color indica qué pregunta responde. La escala es logarítmica: cada línea de la cuadrícula vale diez veces la anterior.
    """)


@app.cell
def _(dots, four, frame, show, times):
    fig_four = frame(
        dots(four),
        f"Cuatro cifras para 2018, con {times(four['figure_pct'].max(), four['figure_pct'].min())} veces de distancia",
        "Inflación de precios al consumidor de Venezuela en 2018, según cada fuente. Color: la pregunta que responde cada cifra",
        height=200,
    )
    show(fig_four, "BCV vía Central Banking; FMI vía The Wall Street Journal y Wikipedia; Asamblea Nacional vía Reuters; Steve Hanke, Cato Institute. Cifras transcritas a mano (ver Fuentes y salvedades, abajo)")
    return (fig_four,)


@app.cell
def _(fig_by_id, mo, pct):
    mo.md(
        rf"""
    Solo una de las cuatro indica los meses que abarca: el **{pct(fig_by_id.loc['assembly_oct', 'figure_pct'])}** de la Asamblea Nacional es el aumento de precios en los 12 meses hasta octubre de 2018. El **{pct(fig_by_id.loc['hanke_2018', 'figure_pct'])}** de Steve Hanke es la tasa anual al 31 de diciembre de 2018, calculada con el tipo de cambio del mercado paralelo y no con precios de tiendas. El **{pct(fig_by_id.loc['bcv_2018', 'figure_pct'])}** del banco central no indicó su base. El **{pct(fig_by_id.loc['imf_2019', 'figure_pct'])}** del FMI, reportado en mayo de 2019, no tiene respaldo en las publicaciones del FMI que esta historia pudo encontrar.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Los mismos precios, dos respuestas

    "La inflación de 2025" puede significar dos cosas. De diciembre a diciembre compara los precios a fin de año con los de fin del año anterior. El promedio anual compara el precio promedio de todo el año con el del año anterior. Cuando los precios se aceleran durante un año, la cifra de diciembre a diciembre es mayor, porque el promedio aún incluye los primeros meses, más baratos.

    El gráfico usa las cifras mensuales del propio banco central para 2024 y 2025, tomadas de vzdata, para mostrar la diferencia.
    """)


@app.cell
def _(T, alt, bcv_index, frame, hover_rule, mes_anio, num, pd, show, years):
    _d = bcv_index[(bcv_index["month"] >= "2023-12-01") & (bcv_index["month"] <= "2025-12-01")].copy()
    _d["label"] = _d["month"].map(mes_anio)
    _d["text"] = _d["index"].map(num)
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=6))
    _y = alt.Y("index:Q", title="Índice de precios, diciembre de 2023 = 100")
    _line = alt.Chart(_d).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _decembers = _d[_d["month"].dt.month == 12]
    _dec_dots = alt.Chart(_decembers[["month", "index", "label", "text"]]).mark_point(filled=True, size=90, color=T.series[0], opacity=1).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("label:N", title="Diciembre"), alt.Tooltip("text:N", title="Índice de precios")]
    )
    # Each year's average level, drawn across that year.
    _avg = pd.DataFrame(
        [{"start": pd.Timestamp(f"{y}-01-01"), "end": pd.Timestamp(f"{y}-12-01"), "index": _d[_d["month"].dt.year == y]["index"].mean(), "label": f"Promedio {y}"} for y in (2024, 2025)]
    )
    _avg["text"] = _avg["index"].map(num)
    _avg_rules = alt.Chart(_avg).mark_rule(color=T.series[1], strokeWidth=2.5, strokeDash=[6, 3]).encode(
        x="start:T", x2="end:T", y="index:Q", tooltip=[alt.Tooltip("label:N", title="Año"), alt.Tooltip("text:N", title="Índice de precios promedio")]
    )
    _avg_text = alt.Chart(_avg).mark_text(align="left", dy=-8, fontSize=11, color=T.series[1], fontWeight=600).encode(x="start:T", y="index:Q", text="label:N")
    _rule, _pick = hover_rule(_d[["month", "label", "text"]], _x, "month", [alt.Tooltip("label:N", title="Mes"), alt.Tooltip("text:N", title="Índice de precios")])
    _y25 = years.loc[2025]
    fig_average = frame(
        _avg_rules + _avg_text + _line + _dec_dots + _rule,
        f"Los mismos precios, dos respuestas para 2025: {num(_y25['dec_to_dec'])}% o {num(_y25['average'])}%",
        "Azul: índice de precios al consumidor del BCV por mes; los puntos marcan cada diciembre. Líneas naranjas: nivel promedio de cada año",
        height=300,
    )
    show(fig_average, "inflación mensual del BCV vía el Observatorio Venezolano de Finanzas, en venezuela-in-data; promedios anuales contrastados con la serie PCPIPCH del WEO del FMI")
    return (fig_average,)


@app.cell
def _(fig_by_id, imf_2018_avg, mo, num, pct, times, years):
    _y24, _y25 = years.loc[2024], years.loc[2025]
    mo.md(
        rf"""
    En 2025, los precios de diciembre fueron **{num(_y25['dec_to_dec'])}%** más altos que los de diciembre de 2024. El precio promedio de 2025 fue **{num(_y25['average'])}%** más alto que el promedio de 2024. La cifra del FMI para 2025 es **{num(_y25['imf_average'], 1)}%**, que coincide con el promedio anual calculado aquí a partir de los precios del banco central. En 2024, un año más tranquilo, las dos medidas casi coinciden ({num(_y24['dec_to_dec'], 1)}% y {num(_y24['average'], 1)}%).

    La misma división aparece en 2018. El FMI da ahora dos cifras para ese año, ambas basadas en los precios del banco central: **{pct(fig_by_id.loc['imf_now_eop', 'figure_pct'])}** de diciembre a diciembre, que es exactamente la cifra del propio banco central, y **{pct(imf_2018_avg)}** como promedio anual. Un año, un mismo conjunto de precios, y las respuestas están a {times(fig_by_id.loc['imf_now_eop', 'figure_pct'], imf_2018_avg)} veces de distancia.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Una proyección no es un resultado

    Las cifras más conocidas del FMI para 2018 se hicieron mientras el año estaba en curso, cuando el banco central no publicaba nada. Cada punto es una cifra para 2018, ubicada en la fecha en que se reportó.
    """)


@app.cell
def _(QCOLOR, Q_AVG, T, alt, figs, frame, imf_2018_avg, mes_anio, pct, pd, show):
    _now = figs.loc[figs["figure_id"] == "imf_now_eop", "reported"].item()
    _d = pd.concat(
        [
            figs[figs["producer"].eq("FMI")][["figure_id", "figure_pct", "question", "period", "reported"]],
            pd.DataFrame([{"figure_id": "imf_now_avg", "figure_pct": imf_2018_avg, "question": Q_AVG, "period": "promedio de 2018 sobre promedio de 2017", "reported": _now}]),
        ],
        ignore_index=True,
    ).sort_values("reported")
    _d["text"] = _d["figure_pct"].map(pct)
    _d["when"] = _d["reported"].map(mes_anio)
    # Labels go above each dot, except below the lower current figure and below July 2018's (it sits next to October's).
    _below = _d["figure_id"].isin(["imf_now_avg", "imf_2018_07"])
    # The dotted path joins only the figures made in 2018-2019; nothing was reported in between, so it stops there.
    _early = _d["reported"] < "2020-01-01"
    _d = _d[["reported", "figure_pct", "question", "period", "text", "when"]]
    _x = alt.X("reported:T", title="Fecha del reporte", scale=alt.Scale(domain=[pd.Timestamp("2017-07-01"), pd.Timestamp("2027-06-30")]), axis=alt.Axis(format="%Y", tickCount=8))
    _y = alt.Y("figure_pct:Q", scale=alt.Scale(type="log", domain=[5_000, 3_000_000]), axis=log_axis("Inflación en 2018 (escala logarítmica)"))
    _tip = [alt.Tooltip("when:N", title="Reportada"), alt.Tooltip("text:N", title="Cifra para 2018"), alt.Tooltip("question:N", title="Mide"), alt.Tooltip("period:N", title="Período")]
    _path = alt.Chart(_d[_early]).mark_line(color=T.axis, strokeWidth=1.5, strokeDash=[2, 3]).encode(x=_x, y=_y)
    _points = alt.Chart(_d).mark_point(filled=True, size=200, opacity=1, stroke=T.surface, strokeWidth=1.5).encode(
        x=_x, y=_y, color=alt.Color("question:N", title=None, scale=QCOLOR), tooltip=_tip
    )
    _above = alt.Chart(_d[~_below]).mark_text(dy=-15, fontSize=11, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    _under = alt.Chart(_d[_below]).mark_text(dy=17, fontSize=11, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    fig_imf = frame(
        _path + _points + _above + _under,
        f"La cifra del FMI para 2018 pasó de {pct(_d['figure_pct'].iloc[0])} a {pct(_d['figure_pct'].max())} y luego bajó a {pct(imf_2018_avg)}",
        "Cifras del FMI para la inflación de Venezuela en 2018, según la fecha de cada reporte. Escala logarítmica",
        height=320,
    )
    show(fig_imf, "Bloomberg, The Irish Times, The Wall Street Journal vía Wikipedia; Perspectivas de la economía mundial del FMI, series PCPIPCH y PCPIEPCH (ver Fuentes y salvedades, abajo)")
    return (fig_imf,)


@app.cell
def _(fig_by_id, mo, pct):
    mo.md(
        rf"""
    En enero de 2018 el FMI esperaba cerca de **{pct(fig_by_id.loc['imf_2018_01', 'figure_pct'])}** para el año. En julio habló de un millón por ciento, y en octubre de **{pct(fig_by_id.loc['imf_2018_10', 'figure_pct'])}**. Eran proyecciones, hechas cuando faltaban meses del año. El **{pct(fig_by_id.loc['imf_2019', 'figure_pct'])}** reportado en mayo de 2019 llegó después de terminado el año, pero antes de que el banco central publicara sus propias cifras. Las cifras actuales del FMI coinciden con las del banco central: su cifra de diciembre a diciembre para 2016, 2017 y 2018 es, hasta el decimal, la que publicó el banco central.

    Así, el "929.790%" del FMI y su "65.374%" no son dos opiniones de la misma institución. Son cifras de ediciones distintas, basadas en datos distintos.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. La misma pregunta, tres respuestas

    Al ordenar cada cifra por pregunta, aparecen los desacuerdos reales. Tres fuentes respondieron la misma pregunta para 2018: ¿cuánto más altos estaban los precios en diciembre de 2018 que en diciembre de 2017?
    """)


@app.cell
def _(dots, figs, frame, pct, show):
    _same = figs[figs["figure_id"].isin(["hanke_2018", "bcv_2018", "assembly_2018"])]
    fig_same = frame(
        dots(_same),
        f"La misma pregunta, tres respuestas: de {pct(_same['figure_pct'].min())} a {pct(_same['figure_pct'].max())}",
        "Inflación de precios al consumidor de diciembre de 2017 a diciembre de 2018, según cada fuente. Escala logarítmica",
        height=170,
    )
    show(fig_same, "Steve Hanke, Cato Institute; BCV vía Central Banking; Asamblea Nacional vía El Mostrador")
    return (fig_same,)


@app.cell
def _(fig_by_id, mo, pct, times):
    _b, _a, _h = (fig_by_id.loc[k, "figure_pct"] for k in ("bcv_2018", "assembly_2018", "hanke_2018"))
    mo.md(
        rf"""
    La cifra de la Asamblea Nacional para todo 2018, **{pct(_a)}**, es {times(_a, _b)} veces la del banco central, **{pct(_b)}**. El **{pct(_h)}** de Steve Hanke es la más baja de las tres.

    Cada fuente midió algo distinto para llegar a su respuesta:

    - **El banco central** midió los precios de los bienes en las tiendas, como hacen las oficinas de estadística. Es la única cifra oficial, pero salió en mayo de 2019, tras tres años sin ninguna, y el banco no publicó el detalle que la respalda.
    - **La Asamblea Nacional**, entonces de mayoría opositora, publicó cifras a través de su Comisión de Finanzas, pero nunca publicó su método.
    - **Steve Hanke** no midió precios de bienes. Usó el tipo de cambio del mercado paralelo y la idea de que los precios siguen al dólar (paridad del poder adquisitivo). Ese método no requiere un levantamiento de precios, pero mide lo que la moneda perdió frente al dólar, que no es lo mismo que lo ocurrido con los precios en las tiendas.

    Ninguna se puede verificar línea por línea con lo publicado. Lo que sí se verifica es que difieren en más de diez veces sobre la misma pregunta. Por eso la pregunta de a quién creer es real, y la sección siguiente muestra que sigue vigente.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### La brecha hoy: el banco central frente a un conteo independiente

    El banco central vuelve a publicar, y también lo hace un contador independiente, el Observatorio Venezolano de Finanzas (OVF). Ambos midieron los mismos 17 meses, de enero de 2024 a mayo de 2025.
    """)


@app.cell
def _(T, alt, frame, hover_rule, mes_anio, monthly, num, show):
    _both = monthly.dropna(subset=["ovf_pct"]).copy()
    _both["BCV (banco central)"] = ((1 + _both["bcv_pct"] / 100).cumprod() - 1) * 100
    _both["OVF (independiente)"] = ((1 + _both["ovf_pct"] / 100).cumprod() - 1) * 100
    _names = ["BCV (banco central)", "OVF (independiente)"]
    _long = _both.melt(id_vars=["month"], value_vars=_names, var_name="who", value_name="cum")
    _wide = _both[["month"]].assign(
        label=_both["month"].map(mes_anio),
        bcv_text=_both["BCV (banco central)"].map(lambda v: f"{num(v)}%"),
        ovf_text=_both["OVF (independiente)"].map(lambda v: f"{num(v)}%"),
    )
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=6))
    _y = alt.Y("cum:Q", title="Precios desde diciembre de 2023, % más altos")
    _lines = alt.Chart(_long).mark_line(strokeWidth=2.5).encode(
        x=_x, y=_y, color=alt.Color("who:N", title=None, scale=alt.Scale(domain=_names, range=[T.series[0], T.series[1]]))
    )
    _ends = _long[_long["month"] == _long["month"].max()].assign(text=lambda d: d["cum"].map(lambda v: f"{num(v)}%"))
    _end_text = alt.Chart(_ends).mark_text(align="right", dx=-6, dy=-10, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    _rule, _pick = hover_rule(_wide, _x, "month", [alt.Tooltip("label:N", title="Mes"), alt.Tooltip("bcv_text:N", title="BCV"), alt.Tooltip("ovf_text:N", title="OVF")])
    _higher = int((_both["ovf_pct"] > _both["bcv_pct"]).sum())
    fig_today = frame(
        _lines + _end_text + _rule,
        f"Los mismos 17 meses, dos conteos: {num(_both['OVF (independiente)'].iloc[-1])}% o {num(_both['BCV (banco central)'].iloc[-1])}%",
        f"Inflación acumulada desde enero de 2024, componiendo la estimación de cada mes. El OVF fue mayor en {_higher} de {len(_both)} meses",
        height=300,
    )
    show(fig_today, "Observatorio Venezolano de Finanzas (series mensuales del BCV y del OVF), vía venezuela-in-data")
    return (fig_today,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    La serie del OVF en vzdata termina en mayo de 2025. Las dos organizaciones miden los precios de maneras distintas, así que ninguna línea es la verdadera por defecto. En la mayoría de los meses, el conteo independiente fue el más alto.

    ## 5. Elija una pregunta

    Elija la pregunta que quiere ver respondida para 2018. La tabla enumera todas las cifras de esta historia que la responden, con su fuente.
    """)


@app.cell
def _(QUESTIONS, mo):
    pick_question = mo.ui.dropdown(options=QUESTIONS, value=QUESTIONS[0], label="Pregunta")
    pick_question
    return (pick_question,)


@app.cell
def _(Q_AVG, QUESTIONS, figs, imf_2018_avg, mes_anio, mo, pct, pd, pick_question):
    _all = pd.concat(
        [
            figs,
            pd.DataFrame([{"producer": "FMI", "figure_pct": imf_2018_avg, "question": Q_AVG, "period": "promedio de 2018 sobre promedio de 2017",
                           "reported": figs["reported"].max(), "confidence": "alta", "source_url": "https://www.imf.org/external/datamapper/PCPIPCH@WEO/VEN"}]),
        ],
        ignore_index=True,
    )
    _rows = _all[_all["question"] == pick_question.value].sort_values("figure_pct")
    _lines = [f"| {r.producer} | {pct(r.figure_pct)} | {r.period} | {mes_anio(r.reported)} | {r.confidence} | [fuente]({r.source_url}) |" for r in _rows.itertuples()]
    _table = "\n".join(["| Fuente de la cifra | Cifra | Período | Reportada | Confiabilidad de la fuente | Fuente |", "|---|---|---|---|---|---|", *_lines])
    _what = {
        QUESTIONS[0]: "Precios de diciembre de 2018 frente a diciembre de 2017. Las cifras que se pueden comparar directamente entre sí.",
        QUESTIONS[1]: "El nivel promedio de precios en 2018 frente a 2017. Es menor que la cifra de diciembre a diciembre cuando los precios se aceleran durante el año.",
        QUESTIONS[2]: "Precios de octubre de 2018 frente a octubre de 2017. Deja fuera noviembre y diciembre, cuando los precios subieron más rápido.",
        QUESTIONS[3]: "Hecha durante 2018, antes de conocer los precios del año. No es una medición.",
        QUESTIONS[4]: "Cifras cuya base no se pudo encontrar. No deben compararse con las demás.",
    }[pick_question.value]
    mo.md(f"**{pick_question.value}.** {_what}\n\n{_table}")


@app.cell
def _(fig_by_id, imf_2018_avg, mo, pct):
    _f = fig_by_id["figure_pct"]
    mo.md(
        rf"""
    ## Conclusiones: primero, la pregunta

    Las cuatro cifras de los titulares no son una misma respuesta mal medida por tres personas. Son respuestas a cuatro preguntas, con cuatro tipos de evidencia. Una tasa de 12 meses hasta octubre, una tasa de diciembre a diciembre, una estimación basada en el tipo de cambio y una cifra sin base indicada no se pueden ordenar entre sí.

    Ordenadas por pregunta, el panorama es más claro. De diciembre de 2017 a diciembre de 2018, el banco central dice **{pct(_f['bcv_2018'])}**, y el FMI da hoy la misma cifra. La Asamblea Nacional dijo **{pct(_f['assembly_2018'])}**, y Steve Hanke, que midió la moneda en lugar de los precios, **{pct(_f['hanke_2018'])}**. Para el promedio anual, el FMI dice **{pct(imf_2018_avg)}**. El {pct(_f['imf_2019'])} y el {pct(_f['imf_2018_10'])} salieron de cifras anteriores del FMI, hechas antes de que el banco central publicara.

    Entonces, ¿a quién creer? La cifra del banco central es la única construida sobre una recolección oficial de precios, y el FMI la adoptó. También llegó tras tres años sin ninguna cifra oficial, y el banco no publicó el detalle que la respalda. El conteo más alto del OVF para 2024 y 2025 muestra que la brecha entre las cifras oficiales y las independientes no terminó en 2018.

    ### Señales a vigilar

    - Si el banco central sigue publicando cada mes y si publica el detalle de su índice.
    - La serie del OVF después de mayo de 2025, para ver si la brecha con el banco central se cerró o se amplió.
    - Cada nueva edición de las Perspectivas de la economía mundial del FMI: sus cifras de años pasados pueden cambiar entre ediciones.
    """
    )


@app.cell
def _(mo):
    mo.accordion(
        {
            "Fuentes y salvedades": mo.md(
                r"""
    #### Fuentes

    - **La tabla de cifras de 2018.** Ninguna fuente única las reúne, así que la tabla (`public/inflation_2018_figures.csv`) se transcribió a mano a partir de reportes de prensa y del FMI. Cada fila tiene su URL de origen, un indicador de confiabilidad y una nota sobre lo que se verificó.
    - **Banco Central (BCV), 130.060,2%.** Publicada el 28 y 29 de mayo de 2019 junto con 274,4% para 2016 y 862,6% para 2017 ([Central Banking](https://www.centralbanking.com/node/4230871), [El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/)). El comunicado hallado en la prensa no indica su base.
    - **FMI, promedio anual y fin de período.** El promedio anual (serie `PCPIPCH` del WEO) viene de [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). La cifra de fin de período (`PCPIEPCH`) se leyó en el [DataMapper del FMI](https://www.imf.org/external/datamapper/PCPIEPCH@WEO/VEN) el 30 de noviembre de 2026 y se transcribió.
    - **FMI, 929.790%.** Solo se encontró una fuente: [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), que cita a The Wall Street Journal del 28 de mayo de 2019. No se encontró la edición del FMI de la que salió ni si es un promedio o una cifra de fin de período.
    - **Proyecciones del FMI.** Cerca de 13.000% en enero de 2018 ([titular de Bloomberg](https://www.bloomberg.com/news/articles/2018-01-25/imf-sees-venezuela-inflation-soaring-to-13-000-percent-in-2018)), un millón por ciento en julio de 2018 ([The Irish Times](https://www.irishtimes.com/business/economy/venezuela-s-inflation-skyrockets-to-1-million-per-cent-1.3574871)) y 1,37 millones por ciento en las Perspectivas de la economía mundial de octubre de 2018 ([titular de Bloomberg](https://www.bloomberg.com/news/articles/2018-10-09/venezuela-s-2018-inflation-to-hit-1-37-million-percent-imf-says)).
    - **Asamblea Nacional.** 833.997% en los 12 meses hasta octubre de 2018 ([NBC News, a partir de Reuters](https://www.nbcnews.com/news/world/venezuela-s-consumer-prices-rose-833-997-percent-past-12-n933836)); 1.698.844,2% para todo 2018, reportado en enero de 2019 ([El Mostrador](https://www.elmostrador.cl/dia/2019/05/29/en-2018-la-inflacion-en-venezuela-fue-del-130-060/)).
    - **Steve Hanke.** 80.000% anual al 31 de diciembre de 2018, del Proyecto de Monedas en Problemas de Johns Hopkins y Cato ([Cato Institute](https://www.cato.org/commentary/venezuelas-hyperinflation-hits-80000-year-2018), 1 de enero de 2019).
    - **Inflación mensual, BCV y OVF.** El [archivo de datos](https://www.observatoriodefinanzas.org/datos/inflacion-venezuela.csv) del Observatorio Venezolano de Finanzas, vía venezuela-in-data. Contiene las cifras mensuales del banco central y las del OVF.

    #### Método y verificaciones

    - **Qué pregunta responde cada cifra.** La cifra de octubre de la Asamblea y la de Hanke indican su período. La del BCV no; esta historia la lee como de diciembre a diciembre porque la serie de fin de período del FMI da la misma cifra, al decimal, para 2016, 2017 y 2018. El cuaderno verifica la coincidencia de 2018.
    - **De diciembre a diciembre y promedio anual** en la sección 2 se calculan a partir de las tasas mensuales del banco central: se encadenan en un índice de precios y luego se compara diciembre con diciembre, y el promedio del año con el del año anterior. El cuaderno verifica que sus promedios anuales de 2024 y 2025 coinciden con los del FMI con una diferencia de medio punto porcentual o menos.
    - **La comparación con el OVF** compone las tasas mensuales de cada organización a lo largo de los 17 meses que ambas cubren.

    #### Pendientes

    - **929.790%.** Encontrar la edición del FMI (probablemente las Perspectivas de la economía mundial de abril de 2019) y su serie. La descarga de la base de datos del FMI rechazó las solicitudes automáticas.
    - **El artículo de Hanke** no se pudo abrir; su cifra, fecha y método provienen de resultados de búsqueda.
    - **La base del BCV** se infiere de las cifras coincidentes del FMI, no del comunicado del BCV, que no se encontró.
    - **La cifra de año completo de la Asamblea** tiene una sola fuente; algunos medios publican 1.698.488,2%.
    - **La investigación de 2018** usó solo reportes de prensa, verificados el 30 de noviembre de 2026 mediante una búsqueda con varias fuentes y tres revisores independientes por afirmación ([notas](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Four%20inflation%20numbers%20November%202026/)).
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
