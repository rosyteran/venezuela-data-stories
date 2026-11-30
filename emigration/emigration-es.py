import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(LAST, SHARE, SHARE_YEAR, d, mo, num, w):
    mo.md(rf"""
    # El país que se fue

    *En 2014 la agencia de la ONU para los refugiados contaba {num(d.loc[2014, 'total'])} venezolanos refugiados o solicitantes de asilo en el exterior. En {LAST} cuenta {num(d.loc[LAST, 'total'] / 1e6, 1)} millones de venezolanos desplazados fuera del país. En {SHARE_YEAR} eran cerca del {num(SHARE)}% de todos los venezolanos. Ese año enviaron a casa {num(w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9, 1)} mil millones de dólares. Esta historia sigue a quienes se fueron.*

    [Read in English](../)
    """)


@app.cell
def _(F, LAST, REMIT_X, SHARE, SHARE_YEAR, d, num, tiles):
    tiles([
        (f"{num(d.loc[LAST, 'total'] / 1e6, 1)} millones", f"de venezolanos desplazados en el exterior en {LAST}, según la agencia de la ONU para los refugiados"),
        (f"{num(SHARE)}%", f"de todos los venezolanos vivía fuera del país en {SHARE_YEAR}, contando a los desplazados"),
        (f"{num(REMIT_X)} veces", f"más dinero enviado a casa en {SHARE_YEAR} que en 2014"),
        (f"{num(F.loc['returns_share_2025', 'value'])}%", "de los cruces por las fronteras terrestres de Venezuela en 2025 fueron de gente que volvía"),
    ])


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/emigration/public"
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


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")

    # UNHCR Refugee Data Finder (api.unhcr.org): Venezuelans abroad by year, and by host country. Saved 30 Nov 2026.
    displaced = pd.read_csv(f"{HERE}/displaced_abroad.csv")
    hosts = pd.read_csv(f"{HERE}/host_countries.csv")
    # World Bank (remittances, population, GDP per head), V-Dem and Transparency International, one row per year and measure.
    indicators = pd.read_csv(f"{HERE}/indicators.csv")
    # Figures typed in by hand from Pew, IOM and surveys, each with its source URL and the quoted passage.
    facts = pd.read_csv(f"{HERE}/facts.csv")
    # Stated reasons for leaving, from surveys, typed in by hand with the source URL and the quoted passage.
    reasons = pd.read_csv(f"{HERE}/reasons.csv")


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

    return T, alt, displaced, facts, frame, hosts, indicators, num, pd, reasons, show, tiles


@app.cell
def _(displaced, facts, hosts, indicators):
    d = displaced.set_index("year")
    w = indicators.pivot(index="year", columns="measure", values="value")
    F = facts.set_index("id")
    LAST = int(d.index.max())
    # The last year with both a population and a displacement figure.
    SHARE_YEAR = int(w["population"].dropna().index.max())
    # Venezuelans abroad as a share of all Venezuelans: the World Bank counts residents, so add those abroad back.
    SHARE = d.loc[SHARE_YEAR, "total"] / (w.loc[SHARE_YEAR, "population"] + d.loc[SHARE_YEAR, "total"]) * 100
    REMIT_X = w.loc[SHARE_YEAR, "remittances_usd"] / w.loc[2014, "remittances_usd"]
    # Checks: the parts add up to the total, and the host countries add up to UNHCR's total for the same year.
    assert (d[["refugees", "asylum_seekers", "other_in_need_of_protection"]].sum(axis=1) == d["total"]).all()
    assert hosts.loc[hosts["year"] == LAST, "total"].sum() == d.loc[LAST, "total"]
    return F, LAST, REMIT_X, SHARE, SHARE_YEAR, d, w


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Primero un goteo, después una avalancha
    """)


@app.cell
def _(LAST, T, alt, d, frame, num, show):
    _names = {"refugees": "Refugiados", "asylum_seekers": "Solicitantes de asilo", "other_in_need_of_protection": "Otros desplazados en el exterior"}
    _d = d[list(_names)].reset_index().melt("year", var_name="kind", value_name="people")
    _d["kind"] = _d["kind"].map(_names)
    _d["stack"] = _d["kind"].map({k: i for i, k in enumerate(_names.values())})
    _d["label"] = _d["people"].map(num)
    _jump = int(d[d["other_in_need_of_protection"] > 0].index.min())
    _rule = alt.Chart({"values": [{"year": _jump}]}).mark_rule(
        color=T.text_secondary, strokeDash=[3, 3]).encode(x="year:Q")
    _note = alt.Chart({"values": [{"year": _jump, "y": d["total"].max() * 0.95, "text": f"{_jump}: ACNUR empieza a contar\na otros venezolanos desplazados"}]}).mark_text(
        align="right", dx=-4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(x="year:Q", y="y:Q", text="text:N")
    fig_exodus = frame(
        alt.Chart(_d).mark_area().encode(
            x=alt.X("year:Q", title=None, axis=alt.Axis(format="d"), scale=alt.Scale(domain=[2000, LAST])),
            y=alt.Y("people:Q", title="Personas", stack=True, axis=alt.Axis(format="~s")),
            color=alt.Color("kind:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[1], T.series[2], T.series[0]])),
            order=alt.Order("stack:Q"),
            tooltip=[alt.Tooltip("year:Q", title="Año", format="d"), alt.Tooltip("kind:N", title="Grupo"), alt.Tooltip("label:N", title="Personas")],
        ) + _rule + _note,
        f"De {num(d.loc[2014, 'total'])} a {num(d.loc[LAST, 'total'] / 1e6, 1)} millones en {LAST - 2014} años",
        f"Venezolanos desplazados en el exterior, según la agencia de la ONU para los refugiados (ACNUR), de 2000 a {LAST}",
        height=300,
    )
    show(fig_exodus, "ACNUR, Refugee Data Finder (api.unhcr.org), país de origen Venezuela")
    return (fig_exodus,)


@app.cell
def _(LAST, d, mo, num):
    _jump = int(d[d["other_in_need_of_protection"] > 0].index.min())
    # Yearly growth after the change in counting.
    _add = d["total"].diff().loc[_jump + 1:]
    _boom = _add.loc[: _add.idxmax() + 4]
    mo.md(
        rf"""
    Durante casi toda la década de 2000, los venezolanos que buscaban protección en otros países se contaban por miles. En 2014 la agencia de la ONU para los refugiados (ACNUR) registró {num(d.loc[2014, 'total'])}. En 2017 eran {num(d.loc[2017, 'total'])}, casi todos solicitantes de asilo.

    Entonces la cifra dio un salto. Una parte del salto es real y otra es un cambio en la forma de contar. En {_jump} los datos de ACNUR empiezan a incluir un tercer grupo, "otras personas en necesidad de protección internacional", con {num(d.loc[_jump, 'other_in_need_of_protection'])} venezolanos ese año. El gráfico muestra ese grupo aparte. Aun sin él, los refugiados y solicitantes de asilo pasaron de {num(d.loc[2017, 'refugees'] + d.loc[2017, 'asylum_seekers'])} en 2017 a {num(d.loc[LAST, 'refugees'] + d.loc[LAST, 'asylum_seekers'])} en {LAST}.

    De {_boom.index.min()} a {_boom.index.max()} el total creció entre {num(_boom.min() / 1e6, 1)} y {num(_boom.max() / 1e6, 1)} millones de personas por año. Después el crecimiento se frenó: {num(_add.loc[2024])} más en 2024 y {num(_add.loc[2025])} más en 2025.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Por qué se fueron
    """)


@app.cell
def _(T, alt, frame, num, show, w):
    _names = {"gdp_per_capita_2015usd": "Ingreso por habitante", "liberal_democracy_vdem": "Democracia (V-Dem)", "corruption_perceptions_score": "Gobierno limpio (Transparencia Internacional)"}
    _w = w.loc[2013:, list(_names)].dropna()
    _i = (_w / _w.loc[2013] * 100).reset_index().melt("year", var_name="measure", value_name="index")
    _raw = _w.reset_index().melt("year", var_name="measure", value_name="raw")
    _d = _i.merge(_raw, on=["year", "measure"])
    _fmt = {"gdp_per_capita_2015usd": lambda v: f"{num(v)} dólares (de 2015)", "liberal_democracy_vdem": lambda v: f"{num(v, 3)} de 1", "corruption_perceptions_score": lambda v: f"{num(v)} de 100"}
    _d["value"] = [_fmt[m](v) for m, v in zip(_d["measure"], _d["raw"])]
    _d["measure"] = _d["measure"].map(_names)
    _last = int(_w.index.max())
    fig_decline = frame(
        alt.Chart(_d).mark_line(strokeWidth=2.5, point=True).encode(
            x=alt.X("year:Q", title=None, axis=alt.Axis(format="d")),
            y=alt.Y("index:Q", title="2013 = 100", scale=alt.Scale(domain=[0, 110])),
            color=alt.Color("measure:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[1], T.series[2]])),
            tooltip=[alt.Tooltip("year:Q", title="Año", format="d"), alt.Tooltip("measure:N", title="Medida"), alt.Tooltip("value:N", title="Valor"), alt.Tooltip("index:Q", title="2013 = 100", format=".0f")],
        ),
        "Ingreso, democracia y gobierno limpio cayeron después de 2013",
        f"Tres medidas para Venezuela, de 2013 a {_last}, cada una igual a 100 en 2013. Más bajo es peor.",
        height=300,
    )
    show(fig_decline, "Banco Mundial (PIB por habitante, dólares constantes de 2015, NY.GDP.PCAP.KD); índice de democracia liberal de V-Dem (vía Our World in Data); Transparencia Internacional, Índice de Percepción de la Corrupción")
    return (fig_decline,)


@app.cell
def _(mo, num, w):
    _g = w["gdp_per_capita_2015usd"]
    _low = int(_g.loc[2013:].idxmin())
    mo.md(
        rf"""
    La gente dejó un país que fallaba en más de un frente a la vez. El ingreso por habitante, descontada la inflación, cayó de {num(_g.loc[2013])} dólares en 2013 a {num(_g.loc[_low])} en {_low}, una pérdida de {num((1 - _g.loc[_low] / _g.loc[2013]) * 100)}% ([Banco Mundial](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=VE)). En esos mismos años, el índice de democracia liberal de V-Dem bajó de {num(w.loc[2013, 'liberal_democracy_vdem'], 3)} a {num(w.loc[2025, 'liberal_democracy_vdem'], 3)}, en una escala donde 1 es lo más democrático. El puntaje de corrupción de Transparencia Internacional bajó de {num(w.loc[2013, 'corruption_perceptions_score'])} a {num(w.loc[2025, 'corruption_perceptions_score'])} sobre 100, donde 100 es muy limpio.

    Estas líneas caen juntas, así que el gráfico no puede decir cuál empujó a la gente a irse. Además, las dos líneas de gobierno no son del todo independientes: el índice de Transparencia Internacional usa datos de V-Dem como una de sus fuentes. Las encuestas que preguntan por qué se fueron pueden decir más.
    """
    )


@app.cell
def _(T, alt, frame, num, reasons, show):
    _names = {"work": "Trabajo", "family_reunification": "Reunirse con la familia", "other": "Otras razones"}
    _d = reasons[reasons["table"] == "series"].copy()
    _d["reason"] = _d["reason"].map(_names)
    _d["stack"] = _d["reason"].map({k: i for i, k in enumerate(_names.values())})
    _d["label"] = _d["pct"].map(lambda v: f"{num(v)}%")
    _years = list(dict.fromkeys(_d["survey_year"]))
    # Checks: each survey year adds up to 100, give or take rounding.
    assert _d.groupby("survey_year")["pct"].sum().between(99, 101).all()
    fig_reasons = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("survey_year:N", title=None, sort=_years, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("pct:Q", title="% de los emigrantes recientes", stack="normalize", axis=alt.Axis(format="%")),
            color=alt.Color("reason:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[1], T.axis])),
            order=alt.Order("stack:Q"),
            tooltip=[alt.Tooltip("survey_year:N", title="Encuesta"), alt.Tooltip("reason:N", title="Razón principal"), alt.Tooltip("label:N", title="Porcentaje")],
        ),
        "La mayoría se fue a buscar trabajo",
        "Razón principal para irse de los emigrantes recientes, según los hogares que dejaron atrás, por año de la encuesta",
        height=280,
    )
    show(fig_reasons, "Encuesta Nacional sobre Condiciones de Vida, ENCOVI (UCAB), presentación de 2024, lámina 33. Esta serie no tiene cifra para 2022")
    return (fig_reasons,)


@app.cell
def _(F, mo, num, reasons):
    _s = reasons[reasons["table"] == "series"].pivot(index="survey_year", columns="reason", values="pct")
    _d21 = reasons[reasons["table"] == "detail"].set_index("reason")["pct"]
    _src21 = reasons.loc[reasons["table"] == "detail", "source_url"].iloc[0]
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    Cada año la ENCOVI, la encuesta nacional de hogares de la Universidad Católica Andrés Bello (UCAB), pregunta a las familias en Venezuela por los parientes que se fueron y por qué. La respuesta casi no cambia. El trabajo fue la razón principal de entre {num(_s['work'].min())}% y {num(_s['work'].max())}% de los emigrantes recientes en todas las encuestas desde 2017. En 2021, cuando la encuesta separó cada razón, {num(_d21['work'])}% se fue por trabajo, {num(_d21['political'])}% por razones políticas y {num(_d21['insecurity'])}% por la inseguridad ([ENCOVI 2021]({_src21})). En palabras de la propia encuesta: "{reasons['quote'].iloc[0]}"

    Las encuestas hechas en la frontera dicen lo mismo. En Brasil, a comienzos de 2018, la agencia de la ONU para las migraciones, la OIM, encontró que {num(F.loc['brazil_2018_economic', 'value'])}% de los venezolanos entrevistados se fueron "because of economic or labour reasons" (por razones económicas o laborales) y {num(F.loc['brazil_2018_food_health', 'value'])}% porque no conseguían comida ni atención médica ({_l('brazil_2018_economic', 'OIM')}).

    Es decir, la gente no dijo que huía del gobierno. Dijo que huía de una economía sin trabajo y con sueldos que no alcanzaban para nada. Esa economía es la que describen las historias anteriores de esta serie: el dinero del petróleo mal administrado y robado, la hiperinflación y un banco central cuyo oro salió de la bóveda. Las encuestas miden el último paso, no la causa que está detrás. Y tienen límites: la ENCOVI pregunta a los parientes que se quedaron, no a los emigrantes, y registra una sola razón principal por persona.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. A dónde fueron
    """)


@app.cell
def _(LAST, T, alt, frame, hosts, num, show):
    _top = hosts[hosts["year"] == LAST].nlargest(10, "total").copy()
    _es = {"Colombia": "Colombia", "Peru": "Perú", "Brazil": "Brasil", "Chile": "Chile", "Ecuador": "Ecuador",
           "United States of America": "Estados Unidos", "Spain": "España", "Argentina": "Argentina", "Mexico": "México",
           "Dominican Rep.": "República Dominicana", "Panama": "Panamá", "Costa Rica": "Costa Rica"}
    _top["country"] = _top["country"].map(lambda c: _es.get(c, c))
    _top["label"] = _top["total"].map(num)
    _top["asylum"] = (_top["refugees"] + _top["asylum_seekers"]).map(num)
    _top["other"] = _top["other_in_need_of_protection"].map(num)
    fig_hosts = frame(
        alt.Chart(_top).mark_bar(color=T.series[0]).encode(
            y=alt.Y("country:N", title=None, sort="-x"),
            x=alt.X("total:Q", title="Venezolanos desplazados en el país", axis=alt.Axis(format="~s")),
            tooltip=[alt.Tooltip("country:N", title="País"), alt.Tooltip("label:N", title="Total"),
                     alt.Tooltip("asylum:N", title="Refugiados y solicitantes de asilo"), alt.Tooltip("other:N", title="Otros desplazados")],
        ),
        f"Solo {_top.iloc[0]['country']} acoge a {num(_top.iloc[0]['total'] / 1e6, 1)} millones de venezolanos",
        f"Los diez países con más venezolanos desplazados, {LAST}",
        height=300,
    )
    show(fig_hosts, "ACNUR, Refugee Data Finder (api.unhcr.org). En EE. UU. y España, ACNUR cuenta solo refugiados y solicitantes de asilo")
    return (fig_hosts,)


@app.cell
def _(F, LAST, d, hosts, mo, num):
    _h = hosts[hosts["year"] == LAST].set_index("country")
    _top5 = _h.nlargest(5, "total")
    _es = {"Peru": "Perú", "Brazil": "Brasil"}
    _n = [_es.get(c, c) for c in _top5.index]
    mo.md(
        rf"""
    La mayoría de los venezolanos no se fue lejos. {', '.join(_n[:-1])} y {_n[-1]} acogen juntos a {num(_top5['total'].sum() / 1e6, 1)} millones, el {num(_top5['total'].sum() / d.loc[LAST, 'total'] * 100)}% de todos los venezolanos desplazados. Para América Latina, estas son las cifras que los gobiernos de acogida reportan a la plataforma regional coordinada por la ONU, R4V, que contó {num(F.loc['r4v_lac_total', 'value'] / 1e6, 2)} millones de venezolanos en la región en agosto de 2026 ([R4V]({F.loc['r4v_lac_total', 'source_url']})).

    Estados Unidos y España aparecen más abajo en este gráfico de lo que están en realidad. Allí ACNUR cuenta solo refugiados y solicitantes de asilo: {num(_h.loc['United States of America', 'total'])} en EE. UU. y {num(_h.loc['Spain', 'total'])} en España. Los venezolanos que viven allí con otras visas, o con Estatus de Protección Temporal (TPS) en EE. UU., no están en estas cifras.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. El dinero que vuelve
    """)


@app.cell
def _(SHARE_YEAR, T, alt, frame, num, show, w):
    _d = w.loc[2005:SHARE_YEAR, ["remittances_usd"]].dropna().reset_index()
    _d["millions"] = _d["remittances_usd"] / 1e6
    _d["label"] = _d["millions"].map(lambda v: f"{num(v)} millones de dólares")
    fig_money = frame(
        alt.Chart(_d).mark_bar(color=T.series[1]).encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, values=list(range(2005, SHARE_YEAR + 1, 5)))),
            y=alt.Y("millions:Q", title="Millones de dólares"),
            tooltip=[alt.Tooltip("year:O", title="Año"), alt.Tooltip("label:N", title="Enviado a casa")],
        ),
        f"Las remesas pasaron de {num(w.loc[2014, 'remittances_usd'] / 1e6)} millones a {num(w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9, 1)} mil millones de dólares",
        f"Remesas personales recibidas por Venezuela, de 2005 a {SHARE_YEAR}, millones de dólares",
        height=280,
    )
    show(fig_money, "Banco Mundial, remesas personales recibidas (BX.TRF.PWKR.CD.DT)")
    return (fig_money,)


@app.cell
def _(REMIT_X, SHARE_YEAR, indicators, mo, num, w):
    _r = w["remittances_usd"]
    _oil_src = indicators.loc[(indicators["measure"] == "oil_exports_usd") & (indicators["year"] == 2024), "source_url"].iloc[0]
    _first_bn = int(_r[_r >= 1e9].index.min())
    mo.md(
        rf"""
    Los que se fueron siguieron pagando por los que se quedaron. En 2014 Venezuela recibió {num(_r.loc[2014] / 1e6)} millones de dólares en remesas personales, según el Banco Mundial. La cifra pasó de mil millones en {_first_bn} y llegó a {num(_r.loc[SHARE_YEAR] / 1e9, 1)} mil millones en {SHARE_YEAR}, {num(REMIT_X)} veces lo de 2014. Repartido entre los {num(w.loc[SHARE_YEAR, 'population'] / 1e6, 1)} millones de personas que viven en Venezuela, son unos {num(_r.loc[SHARE_YEAR] / w.loc[SHARE_YEAR, 'population'])} dólares por persona al año, en un país donde el ingreso por habitante era de {num(w.loc[SHARE_YEAR, 'gdp_per_capita_2015usd'])} dólares (de 2015).

    Frente al petróleo, la principal exportación del país, el cambio es enorme. En 2014 las remesas equivalían al {num(_r.loc[2014] / w.loc[2014, 'oil_exports_usd'] * 100, 1)}% del valor de las exportaciones petroleras de Venezuela. En 2020, cuando esas exportaciones cayeron a {num(w.loc[2020, 'oil_exports_usd'] / 1e9, 1)} mil millones de dólares, equivalían al {num(_r.loc[2020] / w.loc[2020, 'oil_exports_usd'] * 100)}%. En 2024, al {num(_r.loc[2024] / w.loc[2024, 'oil_exports_usd'] * 100)}% ([OPEP]({_oil_src})). Estos porcentajes usan las cifras más recientes de la OPEP. La OPEP corrige años pasados, a veces mucho, así que son aproximados.

    El Banco Mundial cuenta solo el dinero que sus fuentes pueden ver. El efectivo traído en mano y las transferencias por canales informales no están incluidos.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. Lo que construyeron afuera
    """)


@app.cell
def _(F, T, alt, frame, num, pd, show):
    _groups = ["Origen venezolano", "Todos los residentes de EE. UU.", "Otros hispanos"]
    _deg = ["Licenciatura o más", "Posgrado"]
    _d = pd.DataFrame([
        {"degree": _deg[0], "group": g, "pct": F.loc[k, "value"]}
        for g, k in zip(_groups, ["bachelor_venezuelan", "bachelor_us_all", "bachelor_other_hispanic"])
    ] + [
        {"degree": _deg[1], "group": g, "pct": F.loc[k, "value"]}
        for g, k in zip(_groups, ["graduate_venezuelan", "graduate_us_all", "graduate_other_hispanic"])
    ])
    _d["label"] = _d["pct"].map(lambda v: f"{num(v)}%")
    fig_degrees = frame(
        alt.Chart(_d).mark_bar().encode(
            y=alt.Y("group:N", title=None, sort=_groups),
            x=alt.X("pct:Q", title="% de los adultos", scale=alt.Scale(domain=[0, 60])),
            color=alt.Color("group:N", title=None, sort=_groups, scale=alt.Scale(domain=_groups, range=[T.series[0], T.series[2], T.axis]), legend=None),
            row=alt.Row("degree:N", title=None, sort=_deg, header=alt.Header(labelAngle=0, labelOrient="top", labelAnchor="start", labelAlign="left", labelFontSize=12, labelColor=T.text)),
            tooltip=[alt.Tooltip("degree:N", title="Título"), alt.Tooltip("group:N", title="Grupo"), alt.Tooltip("label:N", title="Porcentaje")],
        ).properties(width="container", height=90),
        "Cerca de la mitad de los venezolanos en EE. UU. tiene título universitario",
        "Porcentaje con licenciatura o más, y con posgrado, 2024",
        height=None,
    )
    show(fig_degrees, "Pew Research Center, análisis de la American Community Survey 2024 de la Oficina del Censo de EE. UU. El origen venezolano incluye a nacidos en EE. UU.")
    return (fig_degrees,)


@app.cell
def _(F, mo, num):
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    En Estados Unidos, los venezolanos son el grupo hispano que más crece en términos porcentuales. Unas {num(F.loc['us_venezuelan_origin', 'value'] / 1e6, 1)} millones de personas de origen venezolano vivían allí en 2024, {num(F.loc['us_growth_since_2019_pct', 'value'])}% más que en 2019 ({_l('us_venezuelan_origin', 'Pew Research Center')}). Ocho de cada diez nacieron fuera de EE. UU., y {num(F.loc['us_florida', 'value'])} vivían en Florida. Las cifras de Pew incluyen a personas nacidas en EE. UU. con raíces venezolanas.

    Están entre los grupos con más estudios del país. El {num(F.loc['bachelor_venezuelan', 'value'])}% tiene al menos una licenciatura, frente al {num(F.loc['bachelor_us_all', 'value'])}% de todos los estadounidenses y el {num(F.loc['bachelor_other_hispanic', 'value'])}% de los demás hispanos.

    En América Latina, la agencia de la ONU para las migraciones, la OIM, ha intentado ponerle cifra a lo que aportan los migrantes. Calcula que los hogares venezolanos gastan más de {num(F.loc['region_spending_usd', 'value'] / 1e9, 1)} mil millones de dólares al año en vivienda, comida, educación y salud en los ocho países y territorios que estudió, de Colombia a Aruba, y que sus impuestos equivalen a cerca del {num(F.loc['region_tax_share_pct', 'value'], 1)}% de toda la recaudación de esos países ({_l('region_spending_usd', 'OIM')}). En Colombia, la OIM calculó su "impacto económico" en {num(F.loc['colombia_impact_usd', 'value'] / 1e6, 1)} millones de dólares en 2022, casi el {num(F.loc['colombia_tax_share_pct', 'value'])}% de la recaudación tributaria del país ({_l('colombia_impact_usd', 'OIM')}). Gasto no es lo mismo que ganancia neta: estas cifras no restan lo que los países de acogida gastan en servicios para los migrantes.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6. El giro
    """)


@app.cell
def _(F, T, alt, frame, num, pd, show):
    _p = ["Fines de 2024", "2025"]
    _dir = ["Salen", "Vuelven"]
    _d = pd.DataFrame([
        {"period": _p[0], "direction": _dir[0], "pct": F.loc["departures_share_2024", "value"]},
        {"period": _p[0], "direction": _dir[1], "pct": F.loc["returns_share_2024", "value"]},
        {"period": _p[1], "direction": _dir[0], "pct": F.loc["departures_share_2025", "value"]},
        {"period": _p[1], "direction": _dir[1], "pct": F.loc["returns_share_2025", "value"]},
    ])
    assert (_d.groupby("period")["pct"].sum() == 100).all()
    _d["label"] = _d["pct"].map(lambda v: f"{num(v)}%")
    _bars = alt.Chart(_d).mark_bar().encode(
        y=alt.Y("period:N", title=None, sort=_p),
        x=alt.X("pct:Q", title="% de los cruces por las fronteras terrestres de Venezuela", stack="zero", scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("direction:N", title=None, sort=_dir, scale=alt.Scale(domain=_dir, range=[T.series[0], T.series[1]])),
        order=alt.Order("direction:N", sort="descending"),
        tooltip=[alt.Tooltip("period:N", title="Período"), alt.Tooltip("direction:N", title="Dirección"), alt.Tooltip("label:N", title="Porcentaje")],
    )
    _text = alt.Chart(_d).mark_text(align="right", dx=-6, color="white", fontWeight=600).encode(
        y=alt.Y("period:N", sort=_p), x=alt.X("pct:Q", stack="zero"), text="label:N", order=alt.Order("direction:N", sort="descending"),
    )
    fig_turn = frame(
        _bars + _text,
        "En 2025 entraron más de los que salieron",
        "Dirección de las personas que cruzan las fronteras terrestres de Venezuela, según la OIM",
        height=140,
    )
    show(fig_turn, "OIM, Matriz de Seguimiento de Desplazamientos (DTM), citada en el Plan de Respuesta a Crisis de la OIM para Venezuela 2026")
    return (fig_turn,)


@app.cell
def _(F, d, mo, num):
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    Durante una década la frontera fue sobre todo una salida. Eso cambió en 2025. A fines de 2024, el {num(F.loc['departures_share_2024', 'value'])}% de las personas que la OIM contó cruzando las fronteras terrestres de Venezuela salían. En 2025, el {num(F.loc['returns_share_2025', 'value'])}% volvía ({_l('returns_share_2025', 'OIM')}). La OIM relaciona el giro con la política de EE. UU., sobre todo el fin de la designación de 2023 del Estatus de Protección Temporal (TPS) para los venezolanos, vigente desde abril de 2025, y con las deportaciones desde EE. UU. "{F.loc['us_tps_ended', 'quote']}", señala Pew ({_l('us_tps_ended', 'Pew Research Center')}).

    El número de venezolanos en el exterior casi dejó de crecer. El total de ACNUR aumentó en {num(d['total'].diff().loc[2025])} en 2025, después de subir en promedio {num(d['total'].diff().loc[2019:2023].mean() / 1e6, 1)} millones por año entre 2019 y 2023. R4V advierte que sus propias cifras "may be revised downward in light of indications that spontaneous returns are" taking place (podrían corregirse a la baja porque hay indicios de retornos espontáneos) ({_l('r4v_revision_warning', 'R4V')}).

    Estas cifras cuentan cruces, no personas. Un venezolano que pasa a Colombia a hacer compras y vuelve la misma semana se cuenta dos veces. Muestran la dirección del flujo, no cuántos volvieron para quedarse. Ninguna fuente usada aquí mide los retornos después de la captura de Nicolás Maduro en enero de 2026.
    """
    )


@app.cell(hide_code=True)
def _(F, LAST, REMIT_X, SHARE, SHARE_YEAR, d, hosts, mo, num, reasons, w):
    _s = reasons[reasons["table"] == "series"].pivot(index="survey_year", columns="reason", values="pct")
    _d21 = reasons[reasons["table"] == "detail"].set_index("reason")["pct"]
    _col = hosts[(hosts["year"] == LAST) & (hosts["country"] == "Colombia")]["total"].iloc[0]
    mo.md(
        rf"""
    ## Resumen

    - La agencia de la ONU para los refugiados contó {num(d.loc[2014, 'total'])} venezolanos desplazados en el exterior en 2014 y {num(d.loc[LAST, 'total'] / 1e6, 1)} millones en {LAST}. En {SHARE_YEAR} eran cerca del {num(SHARE)}% de todos los venezolanos. Parte del salto de 2018 es un cambio en la forma de contar de ACNUR.
    - El ingreso por habitante, la democracia y la limpieza del gobierno cayeron en esos mismos años. Al preguntarles por una razón principal, las familias dicen que entre {num(_s['work'].min())}% y {num(_s['work'].max())}% de los emigrantes se fueron a buscar trabajo. En la encuesta de 2021, las razones políticas fueron {num(_d21['political'])}% y la inseguridad {num(_d21['insecurity'])}%.
    - La mayoría se fue a países vecinos. Solo Colombia acoge a {num(_col / 1e6, 2)} millones de venezolanos, y R4V cuenta {num(F.loc['r4v_lac_total', 'value'] / 1e6, 2)} millones en América Latina y el Caribe.
    - Las remesas se multiplicaron por {num(REMIT_X)} entre 2014 y {SHARE_YEAR}, hasta {num(w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9, 1)} mil millones de dólares.
    - En EE. UU., el {num(F.loc['bachelor_venezuelan', 'value'])}% de las personas de origen venezolano tiene licenciatura o más. En ocho países y territorios de América Latina y el Caribe, la OIM calcula que sus hogares gastan {num(F.loc['region_spending_usd', 'value'] / 1e9, 1)} mil millones de dólares al año.
    - En 2025, el {num(F.loc['returns_share_2025', 'value'])}% de los cruces por las fronteras terrestres fue de gente que volvía.

    ## Señales a vigilar

    - Las próximas actualizaciones de población de R4V, y si las cifras se corrigen a la baja por los retornos.
    - Los conteos fronterizos de la OIM para 2026, después de la captura de Maduro.
    - La cifra de remesas del Banco Mundial para 2026.
    - Los fallos judiciales y la política de EE. UU. sobre los venezolanos que tenían Estatus de Protección Temporal.
    """
    )


@app.cell
def _(facts, mo, num, reasons):
    _rows = "\n".join(
        f"| {r['id']} | {num(r['value'], 0 if float(r['value']).is_integer() else 1)} {r['unit']} ({r['year']}) | [{r['source_name']}]({r['source_url']}) | \"{r['quote']}\" |"
        for _, r in facts.iterrows()
    )
    _rrows = "\n".join(
        f"| {r['survey_year']} | {r['reason']} | {num(r['pct'])}% | [{r['source_name']}]({r['source_url']}) |"
        for _, r in reasons.iterrows()
    )
    mo.accordion(
        {
            "Cifras escritas a mano, con sus fuentes": mo.md(
                "| Cifra | Valor | Fuente | Pasaje citado (en el idioma original) |\n|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Respuestas de las encuestas: razón principal para irse": mo.md(
                "| Encuesta | Razón | Porcentaje | Fuente |\n|---|---|---|---|\n" + _rrows
            ),
            "Fuentes y método": mo.md(
                r"""
    - **Venezolanos desplazados en el exterior:** ACNUR, Refugee Data Finder (api.unhcr.org), país de origen Venezuela, descargado el 30 de noviembre de 2026: refugiados, solicitantes de asilo y "otras personas en necesidad de protección internacional", un grupo que aparece en los datos de ACNUR sobre Venezuela desde 2018. El total no incluye a venezolanos que se mudaron con visas comunes u otro estatus. La cifra del último año es la publicación más reciente de ACNUR.
    - **Países de acogida:** los mismos datos de ACNUR por país de asilo. Para los países de América Latina coinciden con las cifras que los gobiernos reportan a R4V. En EE. UU. y España, ACNUR cuenta solo refugiados y solicitantes de asilo.
    - **Porcentaje de venezolanos en el exterior:** los desplazados en el exterior divididos entre la población del Banco Mundial (personas que viven en Venezuela, SP.POP.TOTL) más los desplazados en el exterior.
    - **Remesas, población e ingreso por habitante:** Banco Mundial, BX.TRF.PWKR.CD.DT, SP.POP.TOTL y NY.GDP.PCAP.KD (dólares constantes de 2015).
    - **Democracia y corrupción:** índice de democracia liberal de V-Dem (V-Dem 2026, descargado vía Our World in Data) e Índice de Percepción de la Corrupción de Transparencia Internacional. El IPC usa datos de V-Dem como una de sus fuentes, así que no son medidas independientes.
    - **Exportaciones petroleras:** Boletín Estadístico Anual de la OPEP, cuadro 2.5, valor de las exportaciones petroleras. La OPEP corrige años pasados; la historia usa la edición más reciente que cubre cada año (2019, 2023 o 2025).
    - **Razones para irse:** presentaciones de la ENCOVI (UCAB), leídas de las láminas publicadas. Las cifras salen de las etiquetas de los gráficos, y los tres grupos suman 100 (con redondeo) en todos los años. La encuesta de la OIM en Brasil (enero a marzo de 2018) entrevistó a más de 3.500 personas.
    - **No usado:** conteos fronterizos de 2026 publicados por la prensa secundaria, y estimaciones de 8 a 9 millones de venezolanos en el exterior, que ninguna fuente primaria de esta historia respalda.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
