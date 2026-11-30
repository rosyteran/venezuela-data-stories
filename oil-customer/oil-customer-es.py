import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(LAST_HIGHER, TOP, mes_anio, mo):
    mo.md(rf"""
    # El cliente que volvió

    *Durante medio siglo, Estados Unidos fue el principal cliente del petróleo de Venezuela. Las sanciones a PDVSA detuvieron ese comercio en 2019. En {mes_anio(TOP)}, las refinerías estadounidenses compraron más crudo venezolano que en cualquier mes desde {mes_anio(LAST_HIGHER)}. Esta historia sigue a los barriles.*

    [Read in English](../)
    """)


@app.cell
def _(m, mes_anio, mo, num, pd, peak, tiles):
    # The highest month this year, and the last month before it that was higher still.
    TOP = m.loc["2026-01-01":, "venezuela_kbd"].idxmax()
    _before = m.loc[: TOP - pd.DateOffset(months=1), "venezuela_kbd"]
    LAST_HIGHER = _before[_before > m.loc[TOP, "venezuela_kbd"]].index.max()
    tiles([
        (num(m.loc[TOP, 'venezuela_kbd']), f"miles de barriles diarios de crudo venezolano comprados por refinerías de EE. UU. en {mes_anio(TOP)}"),
        (mes_anio(LAST_HIGHER), "el último mes en que EE. UU. compró más, antes de las sanciones a PDVSA"),
        (num(peak['venezuela_kbd']), f"miles de barriles diarios en el máximo, en {int(peak['year'])}"),
        ("Nada", "del crudo de Venezuela fue a China en 2026, según la EIA. En 2025 la mayor parte sí iba"),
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


    def mes(ts):
        """'julio'."""
        return MESES[ts.month - 1]


    def mes_anio(ts):
        """'julio de 2026'."""
        return f"{MESES[ts.month - 1]} de {ts.year}"


    def corta(ts):
        """'28 ene 2019'."""
        return f"{ts.day} {MESES_CORTOS[ts.month - 1]} {ts.year}"

    RAW = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    # EIA, US crude oil imports from Venezuela and from the world, thousand barrels a day. Saved 30 Nov 2026.
    # EIA has no figure for June 2019 to December 2022; those months are zero here and flagged in blank_in_eia.
    yearly = pd.read_csv(f"{HERE}/us_crude_imports_annual.csv")
    monthly = pd.read_csv(f"{HERE}/us_crude_imports_monthly.csv", parse_dates=["month"])
    # Dated US sanctions, licences and policy steps, typed in by hand with the source URL and the quoted passage.
    # event_es and short_label_es are the Spanish texts; the quote stays in its original language.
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

    return T, alt, corta, events, frame, mes, mes_anio, monthly, num, output, pd, show, tiles, yearly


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
    ## 1. Medio siglo como cliente principal
    """)


@app.cell
def _(THIS, T, alt, frame, mes, num, pd, show, so_far, years):
    _bars = years[["year", "venezuela_kbd"]].assign(kind="Año completo")
    _now = so_far.assign(kind=f"{THIS}, enero a {mes(so_far['last'].iloc[0])}")[["year", "venezuela_kbd", "kind"]]
    _d = pd.concat([_bars, _now])
    _d["label"] = _d["venezuela_kbd"].round(0).astype(int).map(num)
    fig_long = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(values=list(range(1975, THIS + 1, 5)), labelAngle=0)),
            y=alt.Y("venezuela_kbd:Q", title="Miles de barriles diarios"),
            color=alt.Color("kind:N", title=None, sort=["Año completo"], scale=alt.Scale(domain=["Año completo", _now["kind"].iloc[0]], range=[T.series[0], T.series[1]])),
            tooltip=[alt.Tooltip("year:O", title="Año"), alt.Tooltip("label:N", title="Miles de barriles diarios"), alt.Tooltip("kind:N", title="Período")],
        ),
        "Cincuenta años de petróleo venezolano en refinerías de EE. UU.",
        f"Importaciones de crudo de EE. UU. desde Venezuela, de 1973 a {THIS}, miles de barriles diarios",
        height=300,
    )
    show(fig_long, "Administración de Información Energética de EE. UU. (EIA), series MCRIMUSVE2 y MCRIMUSVE1")
    return (fig_long,)


@app.cell
def _(by, events, mo, num, peak):
    _p = int(peak["year"])
    mo.md(
        rf"""
    Venezuela vendió petróleo a Estados Unidos durante décadas, mucho antes de los hechos de esta historia. En {_p}, las refinerías de EE. UU. compraron **{num(peak['venezuela_kbd'])} miles de barriles diarios** de crudo venezolano, el {num(by.loc[_p, 'share_of_us'], 1)}% de todo el crudo que el país importó ese año. En 2017 el flujo había bajado a {num(by.loc[2017, 'venezuela_kbd'])} miles de barriles diarios, porque Venezuela producía menos: su producción cayó de {num(by.loc[_p, 'output_kbd'])} a {num(by.loc[2017, 'output_kbd'])} miles de barriles diarios en esos mismos años.

    El comercio convenía a ambos lados. La Administración de Información Energética de EE. UU. escribió en noviembre de 2026: "Many refineries on the U.S. Gulf Coast (PADD 3) are configured to process heavy sour crude oil grades, such as those from Venezuela" (muchas refinerías de la costa del Golfo están configuradas para procesar crudos pesados y agrios, como los de Venezuela) ([EIA]({events.set_index('date').loc['2026-11-06', 'source_url']})). Para Venezuela, EE. UU. estaba cerca y pagaba en dólares.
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
            y=alt.Y("share_of_output:Q", title="% de la producción de crudo de Venezuela"),
            tooltip=[alt.Tooltip("year:Q", title="Año", format="d"), alt.Tooltip("label:N", title="Vendido a EE. UU.")],
        ),
        f"De {_run['min']} a {_run['max']}, EE. UU. se llevó más de 40% del petróleo de Venezuela",
        "Importaciones de EE. UU. desde Venezuela como parte de la producción de crudo de Venezuela, por año",
        height=260,
    )
    show(fig_share, "EIA: importaciones de EE. UU. desde Venezuela (MCRIMUSVE2) y producción de crudo de Venezuela (datos internacionales, vía venezuela-in-data)")
    return (fig_share,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. La escalera de sanciones
    """)


@app.cell
def _(events, mo):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    mo.md(
        rf"""
    EE. UU. no cortó el petróleo de Venezuela de una sola vez. Subió una escalera de órdenes ejecutivas. En 2015 declaró a Venezuela una amenaza para su seguridad nacional y sancionó a funcionarios ({_l('2015-03-08', 'Orden Ejecutiva 13692')}). En agosto de 2017 cerró sus mercados financieros a nuevos préstamos a largo plazo para el gobierno y para PDVSA, la petrolera estatal ({_l('2017-08-24', 'Orden Ejecutiva 13808')}). En 2018 prohibió la moneda digital del gobierno, el Petro, y la compra de su deuda, y abrió el sector del oro a las sanciones. El petróleo seguía fluyendo.

    Entonces, el 28 de enero de 2019, el Departamento del Tesoro sancionó a la propia PDVSA. Su secretario, Steven Mnuchin, dijo que la medida ayudaría a impedir que Maduro siga desviando los activos de Venezuela y a preservarlos para el pueblo venezolano ({_l('2019-01-28', 'Departamento del Tesoro')}).
    """
    )


@app.cell
def _(T, alt, events, frame, monthly, num, show):
    _d = monthly[monthly["month"] >= "2015-01-01"].copy()
    _d["label"] = _d["venezuela_kbd"].round(0).astype(int).map(num)
    _line = alt.Chart(_d).mark_line(strokeWidth=2.5, color=T.series[0], interpolate="step-after").encode(
        x=alt.X("month:T", title=None),
        y=alt.Y("venezuela_kbd:Q", title="Miles de barriles diarios"),
        tooltip=[alt.Tooltip("month:T", title="Mes", format="%B %Y"), alt.Tooltip("label:N", title="Miles de barriles diarios")],
    )
    _e = events[events["on_chart"]].copy().sort_values("date")
    _e["short_label"] = _e["short_label_es"].str.replace("\\n", "\n", regex=False)
    _top = float(_d["venezuela_kbd"].max())
    _e["label_y"] = [_top * h for h in [1.1, 0.95, 0.8] * len(_e)][: len(_e)]
    # Labels near the right edge go to the left of their line so they are not cut off.
    _e["right"] = _e["date"] >= "2025-01-01"
    _rules = alt.Chart(_e).mark_rule(color=T.text_secondary, strokeDash=[3, 3]).encode(
        x="date:T", tooltip=[alt.Tooltip("date:T", title="Fecha", format="%-d de %B de %Y"), alt.Tooltip("event_es:N", title="Hecho")]
    )
    _text = alt.Chart(_e[~_e["right"]]).mark_text(align="left", dx=4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(
        x="date:T", y=alt.Y("label_y:Q"), text="short_label:N"
    ) + alt.Chart(_e[_e["right"]]).mark_text(align="right", dx=-4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(
        x="date:T", y=alt.Y("label_y:Q"), text="short_label:N"
    )
    fig_ladder = frame(
        _line + _rules + _text,
        "Las sanciones cortaron el flujo; las licencias lo devolvieron",
        "Importaciones mensuales de crudo de EE. UU. desde Venezuela, de 2015 a 2026, miles de barriles diarios. Las líneas punteadas marcan decisiones de EE. UU.",
        height=340,
    )
    show(fig_ladder, "EIA (MCRIMUSVE1), sin cifra de junio de 2019 a diciembre de 2022 (se muestra como cero); hechos del Departamento del Tesoro de EE. UU., el Registro Federal y la prensa, listados abajo")
    return (fig_ladder,)


@app.cell
def _(by, events, m, mes_anio, mo, num):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _jan = m.loc["2019-01-01", "venezuela_kbd"]
    _zero = m[(m.index >= "2019-01-01") & (m["venezuela_kbd"] == 0)].index
    _trough = m.loc["2025-01-01":"2025-12-01", "venezuela_kbd"].idxmin()
    mo.md(
        rf"""
    El efecto se vio en pocos meses. En enero de 2019, EE. UU. importó {num(_jan)} miles de barriles diarios desde Venezuela. De {mes_anio(_zero.min())} a {mes_anio(_zero.max())}, la EIA no registra nada: {len(_zero)} meses sin crudo venezolano en las refinerías de EE. UU. Venezuela vendió a Asia en su lugar. En 2023, China recibió 69% de las exportaciones de crudo de Venezuela, según el [análisis por país de la EIA](https://www.eia.gov/international/analysis/country/VEN).

    El flujo volvió con licencias, no porque terminaran las sanciones. En noviembre de 2022, el Departamento del Tesoro autorizó a Chevron a reanudar operaciones limitadas de extracción de recursos naturales en Venezuela ({_l('2022-11-26', 'Departamento del Tesoro')}), y los cargamentos de Chevron volvieron a llegar a la costa del Golfo desde enero de 2023. En octubre de 2023, una licencia de seis meses abrió la venta de petróleo de forma más amplia ({_l('2023-10-18', 'Licencia General 44')}); no se renovó en abril de 2024. En marzo de 2025, la licencia de Chevron se convirtió en un cierre gradual ({_l('2025-03-04', 'Registro Federal')}), y en {mes_anio(_trough)} las importaciones cayeron a {num(m.loc[_trough, 'venezuela_kbd'])} miles de barriles diarios. A fines de julio, AP informó que Chevron tenía una nueva licencia de seis meses ({_l('2025-07-26', 'AP vía WLRN')}). En todo 2025, EE. UU. compró {num(by.loc[2025, 'venezuela_kbd'])} miles de barriles diarios.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. El cliente volvió
    """)


@app.cell
def _(LAST_HIGHER, TOP, events, m, mes, mes_anio, mo, num):
    _e = events.set_index("date")
    _l = lambda d, t: f"[{t}]({_e.loc[d, 'source_url']})"
    _last = m.index.max()
    mo.md(
        rf"""
    El 3 de enero de 2026, fuerzas de EE. UU. capturaron al presidente Nicolás Maduro en Caracas ({_l('2026-01-03', 'PBS NewsHour')}). En pocas semanas, Washington pasó de bloquear el petróleo de Venezuela a venderlo. Una orden ejecutiva del 9 de enero creó cuentas en el Departamento del Tesoro de EE. UU. para custodiar el dinero del petróleo ({_l('2026-01-09', 'Orden Ejecutiva 14373')}). El 29 de enero, una licencia permitió a empresas estadounidenses establecidas comprar, transportar y refinar petróleo venezolano ({_l('2026-01-29', 'Licencia General 46')}). El Departamento del Tesoro reeditó esa licencia cinco veces. La versión del 28 de septiembre sigue exigiendo que los pagos a personas bloqueadas vayan a las cuentas del Departamento del Tesoro ({_l('2026-09-28', 'Licencia General 46E')}).

    Las importaciones de EE. UU. desde Venezuela subieron de {num(m.loc['2026-01-01', 'venezuela_kbd'])} miles de barriles diarios en enero a **{num(m.loc[TOP, 'venezuela_kbd'])}** en {mes(TOP)}, más que en cualquier mes desde {mes_anio(LAST_HIGHER)}. En {mes(_last)} fueron {num(m.loc[_last, 'venezuela_kbd'])}. La EIA da dos razones: la alta demanda de crudo de las refinerías de EE. UU., por los altos márgenes de refinación en el mundo, y la flexibilización de las restricciones del gobierno de EE. UU. a las compras al país. También señala el giro: "{_e.loc['2026-11-06', 'quote']}" (en 2026 Venezuela no ha exportado crudo a China, y EE. UU. ha sido el mayor destino individual por volumen) ({_l('2026-11-06', 'EIA')})

    Los barriles volvieron. A dónde va el dinero es otra pregunta. Según la orden de enero, los pagos son "{_e.loc['2026-01-09', 'quote']}" (fondos pagados o mantenidos por el gobierno de EE. UU. en cuentas designadas del Departamento del Tesoro). Ninguna fuente usada en esta historia informa cuánto de ese dinero llega al presupuesto de Venezuela, a sus hospitales o a los sueldos del sector público.
    """
    )


@app.cell(hide_code=True)
def _(LAST_HIGHER, TOP, by, m, mes_anio, mo, num, peak):
    mo.md(
        rf"""
    ## Resumen

    - Durante décadas, EE. UU. fue el principal cliente petrolero de Venezuela: {num(peak['venezuela_kbd'])} miles de barriles diarios en el máximo de {int(peak['year'])}, y {num(by.loc[2017, 'venezuela_kbd'])} miles en 2017.
    - Las sanciones a PDVSA en enero de 2019 detuvieron el comercio. Durante tres años y medio, la EIA no registra crudo venezolano en las refinerías de EE. UU.
    - Las licencias a Chevron devolvieron una parte desde 2023, y la política de EE. UU. lo encendió y lo apagó de nuevo en 2024 y 2025.
    - Tras la captura de Maduro en enero de 2026, EE. UU. autorizó las compras de forma amplia. En {mes_anio(TOP)} las importaciones llegaron a {num(m.loc[TOP, 'venezuela_kbd'])} miles de barriles diarios, la cifra más alta desde {mes_anio(LAST_HIGHER)}.

    ## Señales a vigilar

    - Las cifras mensuales de importación de la EIA, y si la producción de Venezuela sube para abastecerlas.
    - Licencias nuevas o renovadas del Departamento del Tesoro para el petróleo venezolano.
    - Informes sobre cuánto del dinero de las cuentas del Departamento del Tesoro se paga a Venezuela, y para qué.
    """
    )


@app.cell
def _(corta, events, mo):
    _TIPO = {"primary": "primaria", "press": "prensa"}
    _rows = "\n".join(
        f"| {corta(r['date'])} | {r['event_es']} | [{r['source_name']}]({r['source_url']}) | \"{r['quote']}\" | {_TIPO[r['confidence']]} |"
        for _, r in events.iterrows()
    )
    mo.accordion(
        {
            "Cronología de las decisiones de EE. UU.": mo.md(
                "| Fecha | Decisión o hecho | Fuente | Pasaje citado (en el idioma original) | Tipo de fuente |\n|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Fuentes y método": mo.md(
                r"""
    - **Importaciones de EE. UU.:** EIA, importaciones de crudo de EE. UU. desde Venezuela (MCRIMUSVE1, mensual; MCRIMUSVE2, anual) y desde todos los países (MCRIMUS1, MCRIMUS2), descargadas el 30 de noviembre de 2026. Las cifras mensuales son miles de barriles por mes, divididas aquí entre los días del mes. El último mes es la publicación más reciente de la EIA y puede ser revisado.
    - **Meses sin cifra:** las tablas de la EIA no tienen cifra para Venezuela de junio de 2019 a diciembre de 2022 (y la tabla anual no tiene para 2020-2022). La historia los cuenta como importaciones cero, marcados en la columna `blank_in_eia`.
    - **Producción de Venezuela:** datos internacionales de la EIA, crudo, de [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). La parte vendida a EE. UU. divide las importaciones de EE. UU. entre esa producción. Ambas son cifras de la EIA, pero salen de tablas distintas.
    - **Cronología:** escrita a mano en `public/events.csv`, una fila por decisión, con la URL de la fuente y el pasaje citado. Las órdenes ejecutivas y las licencias se citan del Departamento del Tesoro de EE. UU. o del Registro Federal. La licencia de Chevron de 2025 y la captura de Maduro se citan de la prensa.
    - **No usado:** cifras anuales de exportaciones a China y el total de exportaciones de octubre de 2026 que reportan sitios secundarios, que no se pudieron contrastar con una fuente primaria.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
