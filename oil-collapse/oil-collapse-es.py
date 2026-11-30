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
    # Las mayores reservas de petróleo del mundo, y casi nada se extrae

    *Después de 2013, el valor del petróleo que Venezuela extraía cayó más de 90%, el PIB por habitante cayó casi tres cuartas partes y millones de venezolanos se fueron. Datos, 1973-2026.*

    [Read in English](../)
    """)


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import math
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)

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


    def mm(billions, d=0):
        """US$ billions shown as millions, Spanish style: 87.3 -> 87.000 (a billion is 'mil millones')."""
        return num(round(billions, d) * 1000)


    RAW = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    oil = pd.read_csv(f"{RAW}/oil_production.csv")                     # EIA, crude, thousand barrels a day
    gdp = pd.read_csv(f"{RAW}/gdp_per_capita.csv")                     # World Bank NY.GDP.PCAP.KD, 2015 US$
    abroad = pd.read_csv(f"{RAW}/displaced_abroad_unhcr.csv")          # UNHCR, Venezuelans abroad
    remit = pd.read_csv(f"{RAW}/remittances.csv")                      # World Bank BX.TRF.PWKR.CD.DT, US$
    # Yearly average of FRED DCOILBRENTEU, saved in this repo: FRED blocks browser downloads (no CORS).
    # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
    brent = pd.read_csv(
        "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/oil-collapse/public/brent_annual.csv",
        index_col="year",
    )["brent_usd"]

    kbd = oil.set_index("year")["crude_oil_kbd"]
    gdp_pc = gdp.set_index("year")["gdp_per_capita_2015usd"]
    people = abroad.set_index("year")["total"]
    remittances = remit.set_index("year")["remittances_usd"]
    # Value of a year's output at the Brent price, in US$ billions. An upper bound: see the caveats.
    oil_value = (kbd * 1_000 * brent * 365 / 1e9).dropna()
    last_year = int(kbd.index[-1])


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
            .configure_header(labelColor=T.text, labelFontSize=13, labelFontWeight=600, labelAnchor="start", labelAlign="left", title=None)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Fuente: {source}. Pase el cursor o toque el gráfico para ver los valores exactos.</span>'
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

    return (
        T,
        alt,
        brent,
        frame,
        gdp_pc,
        hover_rule,
        kbd,
        last_year,
        math,
        mm,
        num,
        oil_value,
        pd,
        people,
        remittances,
        show,
        tiles,
    )


@app.cell
def _(gdp_pc, mm, mo, num, oil_value, people, tiles):
    low_gdp = int(gdp_pc.loc[2013:].idxmin())
    oil_drop = 1 - oil_value[2020] / oil_value[2013]
    gdp_drop = 1 - gdp_pc[low_gdp] / gdp_pc[2013]
    tiles(
        [
            ("303.000 millones de barriles", "reservas probadas en 2023, las mayores del mundo"),
            (f"US$ {mm(oil_value[2013])} → {mm(oil_value[2020])} millones", "valor del petróleo, 2013 → 2020"),
            (f"−{gdp_drop:.0%}", f"PIB por habitante, 2013 → {low_gdp}"),
            (f"{num(people.iloc[-1] / 1e6, 1)} millones", f"venezolanos en el exterior, {int(people.index[-1])}"),
        ]
    )
    return gdp_drop, low_gdp, oil_drop


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Venezuela tiene unos **303.000 millones de barriles** de reservas probadas de petróleo (2023), las mayores del mundo y cerca de 17% del total mundial ([Administración de Información Energética de EE. UU., EIA](https://www.eia.gov/international/analysis/country/VEN)). El petróleo era casi todo lo que el país vendía al exterior: cerca de 96% de sus exportaciones en 2013 ([Statista](https://www.statista.com/statistics/1241042/venezuela-petroleum-industry-share-exports/)).

    El «PIB por habitante» es el producto interno bruto del Banco Mundial dividido entre la población, en dólares de 2015. Es la medida más usada del ingreso promedio.

    El «valor del petróleo», en el segundo recuadro de arriba, es el petróleo que Venezuela extrajo, valorado al precio del Brent, el precio de referencia mundial del crudo. La sección 4 explica por qué es un límite máximo de los ingresos.
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Cincuenta años de petróleo y dos caídas

    La primera caída, de los años setenta a mediados de los ochenta, fue seguida por una recuperación en los noventa. La segunda, después de 2013, es más profunda y no se ha recuperado. El gráfico marca cuatro hechos, entre ellos las sanciones de EE. UU. a PDVSA, la petrolera estatal, en enero de 2019.
    """)


@app.cell
def _(T, alt, frame, hover_rule, kbd, last_year, num, pd, show):
    _df = kbd.reset_index().rename(columns={"crude_oil_kbd": "kbd"})
    _df["text"] = _df["kbd"].map(lambda v: f"{num(v)} miles de barriles diarios")
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=alt.Scale(domain=[1972, last_year + 1]))
    _y = alt.Y("kbd:Q", title="Miles de barriles diarios", scale=alt.Scale(domain=[0, 3900]), axis=alt.Axis(format=",.0f"))
    _area = alt.Chart(_df).mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}).encode(x=_x, y=_y)
    _events = pd.DataFrame(
        [  # see the sources section
            {"year": 2014, "label": "2014: caída del precio del petróleo", "y": 8},
            {"year": 2017, "label": "2017: sanciones financieras de EE. UU.", "y": 26},
            {"year": 2019, "label": "ene 2019: sanciones a PDVSA", "y": 44},
            {"year": 2022, "label": "nov 2022: licencia de EE. UU. para Chevron", "y": 62},
        ]
    )
    _event_rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="year:Q")
    _event_text = alt.Chart(_events).mark_text(align="right", dx=-4, fontSize=11, color=T.text_secondary).encode(
        x="year:Q", y=alt.Y("y:Q", scale=None), text="label:N"
    )
    _peak = int(kbd.loc[1990:].idxmax())
    _marks = pd.DataFrame(
        [{"year": _peak, "kbd": kbd[_peak], "label": f"Pico de {_peak}: {num(kbd[_peak])}"},
         {"year": 2020, "kbd": kbd[2020], "label": f"2020: {num(kbd[2020])}"},
         {"year": last_year, "kbd": kbd.iloc[-1], "label": f"{last_year}: {num(kbd.iloc[-1])}"}]
    )
    _mark_dots = alt.Chart(_marks).mark_point(filled=True, size=90, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _mark_text = alt.Chart(_marks.iloc[[0]]).mark_text(align="right", dx=-8, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text="label:N"
    ) + alt.Chart(_marks.iloc[[1, 2]]).mark_text(align="center", dy=18, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    _rule, _pick = hover_rule(_df, _x, "year", [alt.Tooltip("year:Q", title="Año"), alt.Tooltip("text:N", title="Producción de crudo")])
    _dot = alt.Chart(_df).mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_long = frame(
        _area + _event_rules + _event_text + _mark_dots + _mark_text + _rule + _dot,
        "La producción de petróleo de Venezuela ha caído dos veces desde 1973",
        "Producción de crudo, miles de barriles diarios",
        height=330,
    )
    show(fig_long, "Administración de Información Energética de EE. UU. (EIA), vía vzdata")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. La caída empezó antes de las sanciones a PDVSA
    """)


@app.cell
def _(T, alt, frame, kbd, num, show):
    before = kbd[2013] - kbd[2018]
    after = kbd[2018] - kbd[2020]
    share_before = before / (before + after)

    _df = kbd.loc[2010:].reset_index().rename(columns={"crude_oil_kbd": "kbd"})
    _df["period"] = ["Antes de las sanciones a PDVSA de ene 2019" if y <= 2018 else "Después de las sanciones" for y in _df["year"]]
    _df["change"] = (kbd / kbd.shift() - 1).loc[2010:].map(lambda v: f"{v:+.0%} frente al año anterior").values
    _df["text"] = _df["kbd"].map(lambda v: f"{num(v)} miles de barriles diarios")
    _x = alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, labelExpr="datum.value % 2 == 0 ? datum.value : ''"))
    _y = alt.Y("kbd:Q", title="Miles de barriles diarios", scale=alt.Scale(domain=[0, 3000]), axis=alt.Axis(format=",.0f"))
    _bars = alt.Chart(_df).mark_bar(cornerRadiusEnd=4).encode(
        x=_x, y=_y,
        color=alt.Color("period:N", title=None, scale=alt.Scale(domain=["Antes de las sanciones a PDVSA de ene 2019", "Después de las sanciones"], range=[T.series[0], T.series[1]])),
        tooltip=[alt.Tooltip("year:O", title="Año"), alt.Tooltip("text:N", title="Producción"), alt.Tooltip("change:N", title="Variación")],
    )
    _labels = alt.Chart(_df[_df["year"].isin([2013, 2018, 2020])]).mark_text(dy=-8, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("kbd:Q", format=",.0f")
    )
    fig_sanctions = frame(
        _bars + _labels,
        [f"{share_before:.0%} de la caída de 2013-2020 ocurrió", "antes de las sanciones a PDVSA"],
        "Producción anual de crudo, miles de barriles diarios",
        height=300,
    )
    show(fig_sanctions, "EIA, vía vzdata")
    return before, share_before


@app.cell
def _(before, brent, kbd, mo, num, share_before):
    mo.md(
        rf"""
    De 2013 a 2018, antes de las sanciones a PDVSA de enero de 2019, la producción bajó de {num(kbd[2013])} a {num(kbd[2018])} miles de barriles diarios, una caída de **{before / kbd[2013]:.0%}** (la cifra de 2013 es una estimación de la EIA; véase Fuentes y salvedades). Esa caída fue **{share_before:.0%}**, algo más de la mitad, de todo lo perdido entre 2013 y 2020. Los años 2013-2018 incluyen las sanciones financieras de EE. UU. de 2017. Después de las sanciones a PDVSA la producción cayó más rápido: {1 - kbd[2019] / kbd[2018]:.0%} en 2019 y {1 - kbd[2020] / kbd[2019]:.0%} en 2020. Esos años tuvieron además otros golpes. En 2020 la pandemia de COVID-19 redujo la demanda mundial de petróleo y el Brent promedió US\$ {num(brent[2020])} por barril, frente a US\$ {num(brent[2018])} en 2018. Con estos datos no se puede separar el efecto de las sanciones del de esos otros golpes.

    El gráfico de la sección 1 marca las sanciones financieras de EE. UU. de 2017, pero no mide su efecto sobre la producción.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. La producción cayó mientras el precio subía

    El precio del Brent y la producción de Venezuela tienen unidades distintas. Por eso este gráfico muestra cada línea como proporción de su nivel de 2013, el último año antes de la caída del precio. Un valor de 50 significa la mitad del nivel de 2013.
    """)


@app.cell
def _(T, alt, brent, frame, hover_rule, kbd, last_year, num, pd, show):
    price_rise = brent[2018] / brent[2016] - 1
    output_fall = 1 - kbd[2018] / kbd[2016]
    _years = range(2000, last_year + 1)
    _df = pd.DataFrame(
        {"year": list(_years), "Precio del Brent": [brent[y] / brent[2013] * 100 for y in _years],
         "Producción de Venezuela": [kbd[y] / kbd[2013] * 100 for y in _years]}
    ).melt("year", var_name="series", value_name="index")
    _wide = pd.DataFrame({"year": list(_years)})
    _wide["price_text"] = [f"US$ {num(brent[y])} el barril ({num(brent[y] / brent[2013] * 100)} con 2013 = 100)" for y in _years]
    _wide["output_text"] = [f"{num(kbd[y])} miles de barriles diarios ({num(kbd[y] / kbd[2013] * 100)} con 2013 = 100)" for y in _years]

    _color = alt.Color("series:N", title=None, scale=alt.Scale(domain=["Producción de Venezuela", "Precio del Brent"], range=[T.series[0], T.series[1]]))
    _scale = alt.Scale(domain=[2000, last_year + 3], zero=False)
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=_scale)
    _y = alt.Y("index:Q", title="2013 = 100", scale=alt.Scale(domain=[0, 140]))
    _band = alt.Chart(pd.DataFrame({"start": [2016], "end": [2018]})).mark_rect(color=T.grid, opacity=0.8).encode(
        x=alt.X("start:Q", scale=_scale, title=None), x2="end:Q"
    )
    _band_text = alt.Chart(pd.DataFrame({"x": [2017], "label": ["2016-2018"]})).mark_text(y=8, fontSize=11, color=T.text_secondary).encode(
        x=alt.X("x:Q", scale=_scale, title=None), text="label:N"
    )
    _base = alt.Chart(pd.DataFrame({"y": [100]})).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="y:Q")
    _lines = alt.Chart(_df).mark_line(strokeWidth=2.5).encode(x=_x, y=_y, color=_color)
    _ends = _df[_df["year"] == last_year]
    _end_text = alt.Chart(_ends).mark_text(align="left", dx=8, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("index:Q", format=".0f")
    )
    _rule, _pick = hover_rule(_wide, _x, "year", [alt.Tooltip("year:Q", title="Año"), alt.Tooltip("output_text:N", title="Producción de Venezuela"), alt.Tooltip("price_text:N", title="Precio del Brent")])
    _dots = alt.Chart(_df).mark_point(filled=True, size=60, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, color=_color, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_price = frame(
        _band + _band_text + _base + _lines + _end_text + _rule + _dots,
        "Cuando los precios se recuperaron, el petróleo de Venezuela no",
        ["Cada línea como proporción de su nivel de 2013 (2013 = 100).", f"De 2016 a 2018 el precio subió {price_rise:.0%}; la producción cayó {output_fall:.0%}"],
        height=320,
    )
    show(fig_price, "EIA, vía vzdata; Brent de FRED, el servicio de datos de la Reserva Federal de St. Louis (DCOILBRENTEU), promedio anual")
    return output_fall, price_rise


@app.cell(hide_code=True)
def _(mo, output_fall, price_rise):
    mo.md(rf"""
    En los años sombreados, de 2016 a 2018, el precio del Brent subió cerca de {price_rise:.0%} mientras la producción de Venezuela cayó cerca de {output_fall:.0%}. El precio, entonces, no explica toda la caída. La EIA señala la mala gestión de PDVSA, además de los precios bajos ([EIA, 2018](https://www.eia.gov/todayinenergy/detail.php?id=35312)).

    ## 4. El valor del petróleo y el PIB cayeron, y la gente se fue

    Los tres paneles muestran el valor del petróleo, el PIB por habitante y el número de venezolanos que viven en el exterior, según el conteo de ACNUR, la agencia de la ONU para los refugiados. Pase el cursor o toque un panel para ver el mismo año en los tres.
    """)


@app.cell
def _(T, alt, frame, gdp_pc, last_year, low_gdp, mm, num, oil_value, pd, people, show):
    # (panel title, series, tooltip text, short label, years to label)
    _panels = [
        ("Valor del petróleo (miles de millones de US$)", oil_value.loc[2005:], lambda v: f"US$ {mm(v)} millones", lambda v: f"US$ {mm(v)} M", (2013, 2020, last_year)),
        ("PIB por habitante (US$ de 2015)", gdp_pc.loc[2005:], lambda v: f"US$ {num(v)} al año", lambda v: f"US$ {num(v)}", (2013, low_gdp, int(gdp_pc.index[-1]))),
        ("Personas en el exterior (millones)", people.loc[2018:] / 1e6, lambda v: f"{num(v, 1)} millones", lambda v: f"{num(v, 1)} M", (2018, int(people.index[-1]))),
    ]
    _rows = []
    for _title, _s, _fmt, _short, _keys in _panels:
        for _year, _v in _s.items():
            _rows.append({"panel": _title, "year": int(_year), "value": _v, "text": _fmt(_v),
                          "label": f"{_short(_v)} ({int(_year)})" if _year in _keys else "",
                          "align": "right" if _year == _keys[-1] else "center"})
    chain = pd.DataFrame(_rows)

    _pick = alt.selection_point(fields=["year"], nearest=True, on="pointerover", empty=False, clear="pointerout")
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=4), scale=alt.Scale(domain=[2004, 2027]))
    _y = alt.Y("value:Q", title=None, scale=alt.Scale(zero=True), axis=alt.Axis(format=",.0f", tickCount=5))
    _base = alt.Chart().encode(x=_x, y=_y)
    _layers = alt.layer(
        _base.mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}),
        _base.mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).transform_filter("datum.label != ''"),
        _base.mark_text(dy=-12, fontSize=11, fontWeight=600, color=T.text, align=alt.expr("datum.align")).encode(text="label:N").transform_filter("datum.label != ''"),
        alt.Chart().mark_rule(color=T.axis).encode(
            x=_x, opacity=alt.condition(_pick, alt.value(1), alt.value(0)),
            tooltip=[alt.Tooltip("year:Q", title="Año"), alt.Tooltip("text:N", title="Valor")],
        ).add_params(_pick),
        _base.mark_point(filled=True, size=70, color=T.series[1], stroke=T.surface, strokeWidth=2).encode(
            opacity=alt.condition(_pick, alt.value(1), alt.value(0))
        ),
        data=chain,
    ).properties(width=155, height=220)
    fig_chain = frame(
        _layers.facet(column=alt.Column("panel:N", sort=[p[0] for p in _panels], title=None)).resolve_scale(y="independent"),
        ["El petróleo y el PIB cayeron desde 2014;", f"{num(people[2018] / 1e6, 1)} millones de personas vivían en el exterior en 2018"],
        ["Venezuela, 2005-2026. Valor del petróleo: producción × precio del Brent.", "Personas en el exterior: ACNUR, desde 2018"],
        height=None,
    )
    show(fig_chain, "EIA y FRED (valor del petróleo al precio del Brent); PIB por habitante del Banco Mundial; ACNUR. Vía vzdata")


@app.cell
def _(gdp_drop, gdp_pc, low_gdp, mm, mo, num, oil_drop, oil_value, people, remittances):
    remit_year = int(remittances.index[-1])
    remit_share = remittances.iloc[-1] / 1e9 / oil_value[remit_year]
    _drops = oil_value.loc[2013:].diff()
    _drop_year = int(_drops.idxmin())
    mo.md(
        rf"""
    Entre 2013 y 2020 el valor del petróleo cayó cerca de **{oil_drop:.0%}**. Este valor asigna a cada barril extraído el precio del Brent, así que es un límite máximo de los ingresos: el crudo pesado de Venezuela se vende por debajo del Brent, parte de la producción se usa dentro del país y los socios de las empresas mixtas se quedan con una parte. Sirve para medir el tamaño del cambio, no el nivel.

    En esos mismos años, el PIB por habitante cayó cerca de **{gdp_drop:.0%}**, hasta unos US\$ {num(gdp_pc[low_gdp])} al año, el nivel más bajo de la serie del Banco Mundial, que empieza en 1960. Las cifras están en dólares de 2015, lo que descuenta la inflación. Y la gente se fue: en {int(people.index[-1])}, ACNUR contaba cerca de **{num(people.iloc[-1] / 1e6, 1)} millones** de venezolanos en el exterior.

    Los tiempos coinciden: el valor del petróleo y el PIB por habitante empezaron a caer en 2014, y la mayor caída anual del valor del petróleo en dólares fue en {_drop_year} (−US\$ {mm(-_drops[_drop_year])} millones). El conteo actual de ACNUR empieza en 2018, cuando ya incluía cerca de {num(people[2018] / 1e6, 1)} millones de venezolanos en el exterior, así que no muestra el año en que comenzó la salida. Un gráfico no puede probar que una cosa causó la siguiente. El petróleo representaba casi 96% de las exportaciones de Venezuela en 2013 y, en 2020, casi todo ese valor había desaparecido. El bolívar, la moneda nacional, se desplomó cuando despegó la inflación (véase la historia del bolívar, [Catorce ceros](../../bolivar-14-zeros/es/)).

    En {remit_year}, los venezolanos en el exterior enviaron al país unos **US\$ {mm(remittances.iloc[-1] / 1e9, 1)} millones** en remesas (Banco Mundial). Eso equivale a cerca de {remit_share:.0%} del valor de todo el petróleo que el país extrajo ese año. Como ese valor es un límite máximo de los ingresos, la proporción de lo que el petróleo realmente generó sería mayor.
    """
    )
    return remit_share, remit_year


@app.cell(hide_code=True)
def _(growth, mo, now_2013):
    mo.md(f"""
    ## 5. A {growth:.0%} anual, la producción recuperaría su nivel de 2013 hacia {now_2013:.0f}
    """)


@app.cell
def _(kbd, last_year, math, mo, num):
    growth = (kbd.iloc[-1] / kbd[2020]) ** (1 / (last_year - 2020)) - 1
    now_2013 = last_year + math.log(kbd[2013] / kbd.iloc[-1]) / math.log(1 + growth)
    now_peak = last_year + math.log(kbd[1997] / kbd.iloc[-1]) / math.log(1 + growth)
    # A second, slower scenario: the same barrels added every year instead of the same percentage.
    gain = (kbd.iloc[-1] - kbd[2020]) / (last_year - 2020)
    linear_2013 = last_year + (kbd[2013] - kbd.iloc[-1]) / gain
    pace = mo.ui.slider(1, 30, value=round(growth * 100), label="Crecimiento anual desde ahora (%)", show_value=True, full_width=True)
    mo.vstack(
        [
            mo.md(
                f"La producción ha crecido cerca de **{growth:.0%} al año** desde su mínimo de 2020, de {num(kbd[2020])} a {num(kbd.iloc[-1])} miles de barriles diarios en {last_year}. "
                "Mueva el control deslizante para probar otro ritmo."
            ),
            pace,
        ]
    )
    return gain, growth, linear_2013, now_2013, now_peak, pace


@app.cell
def _(T, alt, frame, gain, hover_rule, kbd, last_year, math, num, pace, pd, show):
    def year_at(target, rate):
        return last_year + math.log(target / kbd.iloc[-1]) / math.log(1 + rate)


    _rate = pace.value / 100
    reach_2013, reach_peak = year_at(kbd[2013], _rate), year_at(kbd[1997], _rate)
    _end = min(max(2045, math.ceil(reach_peak) + 2), 2080)  # slow rates would stretch the axis for a century
    _hist = kbd.loc[1990:].reset_index().rename(columns={"crude_oil_kbd": "kbd"}).assign(kind="observado")
    _proj = pd.DataFrame({"year": range(last_year, _end + 1)})
    _proj["kbd"] = kbd.iloc[-1] * (1 + _rate) ** (_proj["year"] - last_year)
    _proj["kind"] = f"a {pace.value}% anual"
    _all = pd.concat([_hist, _proj])
    _all["text"] = [f"{num(v)} miles de barriles diarios ({k})" for v, k in zip(_all["kbd"], _all["kind"])]
    _all = _all.drop_duplicates("year", keep="first")
    _all = _all[_all["kbd"] <= 3700]  # no hover beyond the top of the chart

    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", tickCount=10), scale=alt.Scale(domain=[1990, _end]))
    _y = alt.Y("kbd:Q", title="Miles de barriles diarios", scale=alt.Scale(domain=[0, 3700]), axis=alt.Axis(format=",.0f"))
    _actual = alt.Chart(_hist).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _future = alt.Chart(_proj).mark_line(color=T.series[1], strokeWidth=2.5, strokeDash=[5, 4], clip=True).encode(x=_x, y=_y)
    _lin = pd.DataFrame({"year": range(last_year, _end + 1)})
    _lin["kbd"] = kbd.iloc[-1] + gain * (_lin["year"] - last_year)
    _linear = alt.Chart(_lin).mark_line(color=T.text_secondary, strokeWidth=2, strokeDash=[1, 3], clip=True).encode(x=_x, y=_y)
    _targets = pd.DataFrame(
        [{"kbd": kbd[2013], "label": f"Nivel de 2013: {num(kbd[2013])}", "year": reach_2013, "when": f"hacia {reach_2013:.0f}"},
         {"kbd": kbd[1997], "label": f"Pico de 1997: {num(kbd[1997])}", "year": reach_peak, "when": f"hacia {reach_peak:.0f}"}]
    )
    _target_rules = alt.Chart(_targets).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="kbd:Q")
    _target_text = alt.Chart(_targets.assign(edge=_end)).mark_text(align="right", dx=-4, dy=-8, fontSize=11, color=T.text_secondary).encode(
        x=alt.X("edge:Q", scale=alt.Scale(domain=[1990, _end])), y="kbd:Q", text="label:N"
    )
    _reach = _targets[_targets["year"] <= _end]
    _reach_dots = alt.Chart(_reach).mark_point(filled=True, size=110, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _reach_text = alt.Chart(_reach).mark_text(align="right", dx=-10, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="when:N")
    _rule, _pick = hover_rule(_all, _x, "year", [alt.Tooltip("year:Q", title="Año"), alt.Tooltip("text:N", title="Producción")])
    _dot = alt.Chart(_all).mark_point(filled=True, size=60, color=T.text_secondary, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_recovery = frame(
        _target_rules + _target_text + _actual + _linear + _future + _reach_dots + _reach_text + _rule + _dot,
        [f"A {pace.value}% anual, la producción recuperaría", f"su nivel de 2013 hacia {reach_2013:.0f}"]
        if reach_2013 <= _end else [f"A {pace.value}% anual, la producción no recuperaría", f"su nivel de 2013 antes de {_end}"],
        ["Producción de crudo, miles de barriles diarios.", "Línea continua: datos reales. Discontinua: si el crecimiento se mantuviera en el ritmo elegido.",
         f"Punteada: si la producción siguiera sumando {num(gain)} miles de barriles diarios cada año"],
        height=320,
    )
    show(fig_recovery, "EIA, vía vzdata; la proyección es aritmética, no un pronóstico")


@app.cell(hide_code=True)
def _(gain, growth, linear_2013, mo, now_2013, now_peak, num, remit_share, remit_year):
    mo.md(rf"""
    Al ritmo actual, de cerca de {growth:.0%} al año, la producción volvería a su nivel de 2013 hacia **{now_2013:.0f}** y a su pico de 1997 hacia **{now_peak:.0f}**. El crecimiento medido desde el mínimo de 2020 se ve inflado por ese punto de partida tan bajo. Si en cambio la producción siguiera sumando los mismos {num(gain)} miles de barriles diarios cada año, su promedio desde 2020, llegaría al nivel de 2013 solo hacia **{linear_2013:.0f}** (línea punteada). Estos años son aritmética a partir de una tasa de crecimiento constante, no un pronóstico. Las primeras cifras de 2026 apuntan a cerca de 1 millón de barriles diarios ([OilPrice](https://oilprice.com/Energy/Crude-Oil/Venezuelas-Oil-Production-Grows-at-a-Crucial-Time-Despite-Challenges.html)).

    ## Conclusiones

    Venezuela tiene las mayores reservas probadas de petróleo del planeta, pero lo que extrae cayó más de cuatro quintas partes entre su pico de 1997 y su mínimo de 2020. PDVSA, la petrolera estatal, es la mayor fuente de ingresos del gobierno ([EIA](https://www.eia.gov/international/analysis/country/VEN)).

    La caída empezó antes de las sanciones a PDVSA de 2019, y la producción siguió cayendo mientras subía el precio del Brent. La EIA señala como causas la mala gestión y los precios bajos. Esta historia no mide cuánto sumaron las sanciones financieras de 2017. La producción cayó más rápido después de las sanciones de 2019, en años que también trajeron el COVID-19 y una caída de precios.

    El PIB por habitante cayó casi tres cuartas partes y millones de personas se fueron. En {remit_year}, el dinero que enviaron a casa equivalía a cerca de {remit_share:.0%} del valor del petróleo, que es un límite máximo de los ingresos. Con el ritmo de crecimiento actual, la producción necesitaría hasta {now_2013:.0f} para volver a su nivel de 2013, o hasta {linear_2013:.0f} si solo siguiera sumando los mismos barriles cada año.

    ### Indicadores a seguir

    - La producción en 2026: si la cifra anual de crudo de la EIA confirma el millón de barriles diarios que se reporta hasta ahora. Los gráficos se actualizan cuando el paquete [vzdata](https://github.com/rosyteran/venezuela-in-data) actualiza sus datos.
    - Adónde van los dólares del petróleo: una mayor producción solo ayuda a la gente si los dólares llegan a la economía.
    - El regreso de las personas: si el conteo de ACNUR de venezolanos en el exterior empieza a bajar.
    """)


@app.cell
def _(mo):
    mo.accordion(
        {
            "Fuentes y salvedades": mo.md(
                r"""
    - **Producción:** EIA International, producción de crudo, miles de barriles diarios, descargada y depurada por [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data). Los valores de 2008 a 2014 son cifras redondas (2.500, 2.510, 2.410) que parecen estimaciones, así que ese tramo plano debe leerse como «cerca de 2,5 millones de barriles diarios».
    - **Valor del petróleo:** producción × 365 × el precio promedio anual del Brent (FRED `DCOILBRENTEU`, guardado en el repositorio del proyecto el 29 de noviembre de 2026; el dato de 2026 es el promedio hasta el 24 de noviembre). Es un **límite máximo**, no los ingresos (véase la sección 4).
    - **PIB por habitante:** PIB por habitante del Banco Mundial, en dólares constantes de 2015 (`NY.GDP.PCAP.KD`). Los años recientes son estimaciones, porque las cuentas nacionales oficiales de Venezuela tienen grandes vacíos ([BID](https://publications.iadb.org/en/venezuela-still-upper-middle-income-country-estimating-gni-capita-2015-2021)).
    - **Personas en el exterior:** refugiados, solicitantes de asilo y «otras personas que necesitan protección internacional» según ACNUR. Esa última categoría empieza en 2018 y concentra la mayor parte del total, por eso la serie se grafica solo desde 2018. El salto de cerca de 0,16 millones en 2017 a 3,1 millones en 2018 se debe a ese cambio de categoría, no a un éxodo de un solo año. El llamamiento mundial de ACNUR para 2026 ([Global Appeal 2026](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)) usa una cifra de planificación de cerca de 7,9 millones, una medida distinta de los 7,7 millones de población total que se grafican aquí (cifra de planificación no verificada).
    - **Remesas:** remesas personales recibidas, Banco Mundial (`BX.TRF.PWKR.CD.DT`).
    - **Hechos:** las sanciones financieras de EE. UU. de 2017 y las sanciones a PDVSA de enero de 2019 se fechan a partir de las [notas de investigación](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Venezuela%20data%20story%20ideas/oil_gdp_corruption.md). Allí no se confirmó la fecha exacta de la orden de 2017. Las sanciones a PDVSA (28 de enero de 2019, [Tesoro de EE. UU.](https://home.treasury.gov/news/press-releases/sm594)) y la licencia de Chevron (26 de noviembre de 2022, [Tesoro de EE. UU.](https://home.treasury.gov/news/press-releases/jy1127)) están confirmadas por comunicados del Tesoro. Las cifras de producción de 2026 provienen de prensa secundaria.
    - **Gráfico indexado (sección 3):** ambas líneas se dividen entre su valor de 2013, de modo que comparten una sola escala en lugar de dos ejes.
    - **Verificación de datos.** Las afirmaciones se contrastaron con sus fuentes el 29 de noviembre de 2026 ([notas](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/oil_story.md)), salvo dos páginas que estaban bloqueadas: la cifra de Statista sobre la proporción de exportaciones y la página del BID. Queda una verificación abierta: si la EIA ha revisado su serie. Una página de la EIA da 742.000 barriles diarios para 2023, frente a 770.500 en los datos usados aquí.
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
