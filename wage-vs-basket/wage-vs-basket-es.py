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
    # Un mes de trabajo, nueve minutos de comida

    *El salario mínimo de Venezuela corrió catorce años contra el precio de los alimentos. Así perdió la carrera, 2012-2026.*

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
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/wage-vs-basket/public"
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


    def fecha(ts):
        """7 de marzo de 2019."""
        return f"{ts.day} de {MESES[ts.month - 1]} de {ts.year}"


    def mes_largo(ts):
        """marzo de 2019."""
        return f"{MESES[ts.month - 1]} de {ts.year}"


    def mes_corto(ts):
        """mar 2019."""
        return f"{MESES_CORTOS[ts.month - 1]} {ts.year}"

    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data/processed"
    fx = pd.read_csv(f"{VZ}/bolivar_per_dollar_daily.csv", parse_dates=["date"])[["date", "rate_old_bolivares"]]
    # Typed in by hand from decrees and press reports; every row has its source URL and a confidence flag.
    wages = pd.read_csv(f"{HERE}/minimum_wage.csv", parse_dates=["effective_date"]).sort_values("effective_date")
    basket = pd.read_csv(f"{HERE}/food_basket_cendas.csv")

    # One unit for every bolívar amount: pre-2008 ("old") bolívares, as in vzdata. 1 VEF = 10^3, 1 VES = 10^8, 1 VED = 10^14.
    OLD = {"VEF": 1e3, "VES": 1e8, "VED": 1e14}


    def in_force(dates, data):
        """For each date, the wage decree in force and the official rate on that day (or the last day before it)."""
        _d = pd.DataFrame({"date": pd.to_datetime(dates)}).reset_index().sort_values("date")
        _d = pd.merge_asof(_d, wages, left_on="date", right_on="effective_date")
        _d = pd.merge_asof(_d, fx, on="date")
        _d = _d.sort_values("index").set_index("index")
        _d.index = data.index
        base = _d["base_wage"] * _d["currency"].map(OLD)
        is_usd = _d["food_bonus_currency"].eq("USD")
        food = (_d["food_bonus"] * _d["food_bonus_currency"].map(OLD)).where(~is_usd, _d["food_bonus"] * _d["rate_old_bolivares"])
        public = _d["public_sector_bonus_usd"].fillna(0) * _d["rate_old_bolivares"]
        return pd.DataFrame({"base_old": base, "food_old": base + food, "total_old": base + food + public, "rate_old": _d["rate_old_bolivares"]})


    # Each basket month against the decree in force on the last day of that month.
    basket["end"] = pd.to_datetime(basket["month"]) + pd.offsets.MonthEnd(0)
    basket = basket.join(in_force(basket["end"], basket))
    basket["basket_old"] = basket["basket_bs"] * basket["currency"].map(OLD)
    # When CENDAS gave only a dollar figure, compare in dollars at the official rate instead.
    _basket_old = basket["basket_old"].fillna(basket["basket_usd"] * basket["rate_old"])
    basket["wages_base"] = _basket_old / basket["base_old"]
    # Two bonus lines, because they describe different workers: the food bonus goes to every worker,
    # the economic war bonus (from May 2023) only to the public sector.
    basket["wages_food"] = _basket_old / basket["food_old"]
    basket["wages_public"] = (_basket_old / basket["total_old"]).where(basket["total_old"] > basket["food_old"])
    basket["label"] = pd.to_datetime(basket["month"]).map(mes_corto)
    latest = basket.iloc[-1]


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


    def dollars(x):
        return f"US$ {num(x)}" if x >= 10 else f"US$ {num(x, 2)}"

    return T, alt, basket, dollars, frame, fx, hover_rule, in_force, latest, mes_largo, num, pd, show, wages, fecha


@app.cell
def _(basket):
    # Check the method before telling the story: where CENDAS states how many base wages its basket costs,
    # the figure computed here from the bolívar amounts must match. Known exceptions: in Aug 2016, Feb 2018 and Apr 2018
    # CENDAS divided by a raise that took effect the next month; in Oct 2020 it kept the old Bs 400,000 wage
    # because the Bs 1,200,000 raise was paid without a published decree.
    _check = basket.dropna(subset=["basket_bs", "min_wages_stated"])
    _check = _check[~_check["month"].isin(["2016-08", "2018-02", "2018-04", "2020-10"])]
    _off = (_check["wages_base"] / _check["min_wages_stated"] - 1).abs()
    assert len(_check) >= 20 and _off.max() < 0.06, _check.loc[_off.idxmax(), ["month", "wages_base", "min_wages_stated"]]


@app.cell
def _(basket, dollars, latest, mo, num, tiles):
    first = basket.iloc[0]
    minutes = 30 * 24 * 60 / latest["wages_base"]
    tiles(
        [
            (f"{num(first['wages_base'], 1)} → {num(latest['wages_base'])}", f"salarios mínimos al mes para la comida de una familia, {first['label']} → {latest['label']}"),
            (f"{num(minutes)} minutos", f"de comida de una familia que paga el salario base de un mes, {latest['label']}"),
            (dollars(latest["base_old"] / latest["rate_old"]), f"el salario base, Bs 130 (bolívares), en dólares, {latest['label']}"),
            (f"{dollars(latest['total_old'] / latest['rate_old'])} vs {dollars(latest['basket_usd'])}", f"ingreso del sector público con todos los bonos vs la canasta alimentaria, {latest['label']}"),
        ]
    )
    return first, minutes


@app.cell
def _(first, latest, minutes, mo, num):
    mo.md(
        rf"""
    CENDAS-FVM, el centro de investigación de la federación de maestros, calcula cada mes el costo de los alimentos que necesita una familia de cinco personas: unos 60 productos, desde la harina de maíz hasta el queso. La cobertura es desigual (véase Fuentes y salvedades, más abajo). En {first['label']}, esa canasta costaba **{num(first['wages_base'], 1)}** salarios mínimos mensuales. En {latest['label']} costaba **{num(latest['wages_base'])}**.

    Dicho de otro modo: en {latest['label']}, el salario mínimo base de un mes pagaba unos **{num(minutes)} minutos** de la canasta alimentaria de 30 días de la familia.

    El salario base es el salario mínimo legal. Nadie vive solo de él. Desde 2022 el gobierno congeló el salario y pagó bonos en su lugar. Esta historia muestra ambos, porque los bonos no cuentan para las prestaciones sociales ni para el pago de vacaciones.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Dos sueldos, luego cinco mil

    Desde 2015 los precios de los alimentos superaron al salario. El gráfico cuenta cuántos salarios mínimos mensuales costaba la canasta alimentaria de CENDAS. Donde CENDAS dio una cifra en bolívares, ambas están en bolívares y el cálculo no necesita tasa de cambio. Donde dio solo dólares (la mayoría de los meses desde 2022), el salario se convierte a la tasa oficial (la tasa de cambio del gobierno). La escala es logarítmica: cada línea de la cuadrícula vale diez veces la anterior.
    """)


@app.cell
def _(T, alt, basket, frame, hover_rule, num, pd, show):
    # Leave the line open where no CENDAS report was found for more than six months, so it does not draw a path the data lacks.
    _seg = (basket["end"].diff() > pd.Timedelta(days=200)).cumsum()
    _long = basket.assign(seg=_seg).melt(
        id_vars=["end", "label", "seg"], value_vars=["wages_base", "wages_food", "wages_public"], var_name="kind", value_name="wages"
    ).dropna()
    _names = {"wages_base": "Solo salario base", "wages_food": "Más bono de alimentación (todos los trabajadores)", "wages_public": "Más bono del sector público"}
    _long["kind"] = _long["kind"].map(_names)


    def _count(v, unit):
        return "sin pago" if pd.isna(v) else (num(v, 1) if v < 10 else num(v)) + unit


    _wide = basket[["end", "label"]].assign(
        base_text=basket["wages_base"].map(lambda v: _count(v, " salarios")),
        food_text=basket["wages_food"].map(lambda v: "sin dato" if pd.isna(v) else _count(v, " ingresos")),
        public_text=basket["wages_public"].map(lambda v: _count(v, " ingresos")),
    )
    _color = alt.Color("kind:N", title=None, scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[2], T.series[1]]))
    _x = alt.X("end:T", title=None, axis=alt.Axis(format="%Y", tickCount=10))
    _y = alt.Y("wages:Q", title="Salarios mínimos necesarios (escala logarítmica)", scale=alt.Scale(type="log", domain=[1, 10000]), axis=alt.Axis(format=",.0f"))
    _lines = alt.Chart(_long).mark_line(strokeWidth=2.5, point=alt.OverlayMarkDef(size=18, filled=True)).encode(x=_x, y=_y, color=_color, detail="seg:N")
    _events = pd.DataFrame(
        [{"end": pd.Timestamp("2018-08-20"), "label": "ago 2018:\nse quitan 5 ceros\nal bolívar", "y": 8},
         {"end": pd.Timestamp("2022-03-15"), "label": "mar 2022:\nsalario congelado\nen Bs 130", "y": 58}]
    )
    _event_rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="end:T")
    _event_text = alt.Chart(_events).mark_text(align="right", dx=-4, baseline="top", lineBreak="\n", fontSize=11, color=T.text_secondary).encode(
        x="end:T", y=alt.Y("y:Q", scale=None), text="label:N"
    )
    _ends = _long[(_long["kind"] == _names["wages_base"]) & _long["end"].isin([basket["end"].iloc[0], basket["end"].iloc[-1]])]
    _end_text = alt.Chart(_ends).mark_text(align="left", dx=6, dy=-10, fontSize=12, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.Text("wages:Q", format=",.1~f")
    )
    _rule, _pick = hover_rule(
        _wide, _x, "end",
        [alt.Tooltip("label:N", title="Mes"), alt.Tooltip("base_text:N", title=_names["wages_base"]),
         alt.Tooltip("food_text:N", title=_names["wages_food"]), alt.Tooltip("public_text:N", title=_names["wages_public"])],
    )
    fig_wages = frame(
        _event_rules + _event_text + _lines + _end_text + _rule,
        f"Alimentar a una familia costaba {num(basket['wages_base'].iloc[0], 1)} salarios mínimos. Ahora cuesta {num(basket['wages_base'].iloc[-1])}",
        ["Salarios mínimos mensuales necesarios para comprar la canasta alimentaria familiar de CENDAS.", "Huecos: no se encontró informe de CENDAS por más de seis meses"],
        height=340,
    )
    show(fig_wages, "canasta alimentaria de CENDAS-FVM y decretos de salario mínimo, transcritos de reportes de prensa (véase Fuentes y salvedades, más abajo)")
    return (fig_wages,)


@app.cell
def _(basket, mo, num):
    _y = basket.assign(year=basket["end"].dt.year).groupby("year")
    _bonus = basket[basket["end"] >= "2023-05-01"]
    mo.md(
        rf"""
    Hasta 2014 la canasta costaba de dos a cuatro salarios mínimos. Desde 2015 los precios de los alimentos se dispararon frente al salario, y los aumentos nunca los alcanzaron. En julio de 2018, el último informe antes de que en agosto de 2018 se quitaran cinco ceros al bolívar, la canasta costaba **{num(basket.loc[basket['month'] == '2018-07', 'wages_base'].item())}** salarios.

    Desde marzo de 2022 el salario base se mantiene en Bs 130, mientras los precios siguieron subiendo. En bolívares, esa es toda la historia de la línea Solo salario base después de 2022: un número fijo dividido entre uno que sube.

    Las dos líneas de bonos describen a trabajadores distintos, por eso van separadas. El bono de alimentación (cestaticket) lo recibe todo trabajador con empleo formal; la línea empieza en noviembre de 2015 porque no se pudieron documentar los montos anteriores. Desde mayo de 2023 una tercera línea suma el bono de guerra económica, que solo reciben los trabajadores del sector público. Ambas líneas de bonos bajan en mayo de 2023, cuando el bono de alimentación subió a US\$ 40 y se fijó en dólares.

    Entre mayo de 2023 y {basket['label'].iloc[-1]}, la canasta costó **de {num(_bonus['wages_food'].min(), 1)} a {num(_bonus['wages_food'].max(), 1)}** ingresos mensuales para un trabajador con salario y bono de alimentación, y **de {num(_bonus['wages_public'].min(), 1)} a {num(_bonus['wages_public'].max(), 1)}** para un trabajador del sector público con todos los bonos. Los bonos mejoran el ingreso, pero no cubren la canasta.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Aumentos con vida media

    La mayoría de los aumentos perdió valor rápido. Aquí el salario base está en dólares estadounidenses, a la tasa oficial de cada día. El gráfico empieza con el primer aumento posterior a febrero de 2018, cuando la tasa oficial dejó de ser un precio casi fijo decidido por el gobierno. Antes, la tasa oficial estaba muy por debajo de lo que costaban los dólares en la calle, así que los salarios convertidos a esa tasa se ven mucho más altos de lo que eran. Cada punto es un decreto.
    """)


@app.cell
def _(T, alt, dollars, frame, fecha, fx, hover_rule, in_force, num, pd, show, wages):
    # The fixed official rate ends where the series jumps most in one day (February 2018: DIPRO to DICOM, as in vzdata).
    _jump = fx.set_index("date")["rate_old_bolivares"]
    floating_from = (_jump / _jump.shift()).idxmax()
    # Start at the first raise after the switch: the switch itself took several days and would show as a spike.
    _decrees = wages[wages["effective_date"] > floating_from].copy()
    _decrees["base_old"] = _decrees["base_wage"] * _decrees["currency"].map({"VEF": 1e3, "VES": 1e8, "VED": 1e14})
    _decrees = _decrees.drop_duplicates("base_old")  # bonus-only changes are not wage raises
    _days = fx[fx["date"] >= _decrees["effective_date"].iloc[0]].reset_index(drop=True)
    _days = _days.join(in_force(_days["date"], _days)[["base_old", "rate_old"]])
    _days["usd"] = _days["base_old"] / _days["rate_old"]
    _days["text"] = _days["usd"].map(dollars) + " al mes"
    _days["fecha"] = _days["date"].map(fecha)

    # Put each decree on the first day the rate series has after it (decrees often start on a weekend).
    _decrees = pd.merge_asof(_decrees, _days[["date", "usd"]], left_on="effective_date", right_on="date", direction="forward")
    _decrees["text"] = [f"Bs {num(w, 2)} ({ {'VEF': 'bolívar fuerte', 'VES': 'bolívar soberano', 'VED': 'bolívar digital'}[c]}) = {dollars(u)}" for w, c, u in zip(_decrees["base_wage"], _decrees["currency"], _decrees["usd"])]
    _decrees["fecha"] = _decrees["effective_date"].map(fecha)

    # How long each raise kept half its dollar value, until the next raise.
    _halves = []
    for _start, _end, _usd in zip(_decrees["date"], list(_decrees["date"].iloc[1:]) + [_days["date"].iloc[-1]], _decrees["usd"]):
        _span = _days[(_days["date"] >= _start) & (_days["date"] < _end)]
        _below = _span[_span["usd"] < _usd / 2]
        _halves.append((_below["date"].iloc[0] - _start).days if len(_below) else None)
    halving = pd.Series(_halves, index=_decrees["effective_date"].values)

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=9))
    _y = alt.Y("usd:Q", title="US$ al mes (escala logarítmica)", scale=alt.Scale(type="log", domain=[0.05, 100]), axis=alt.Axis(format="$,.2~f"))
    _line = alt.Chart(_days).mark_line(color=T.series[0], strokeWidth=2, interpolate="step-after").encode(x=_x, y=_y)
    _dots = alt.Chart(_decrees[["date", "effective_date", "usd", "text", "fecha"]]).mark_point(filled=True, size=70, color=T.series[1], stroke=T.surface, strokeWidth=1.5, opacity=1).encode(
        x=_x, y=_y, tooltip=[alt.Tooltip("fecha:N", title="Aumento"), alt.Tooltip("text:N", title="Nuevo salario")]
    )
    _rule, _pick = hover_rule(_days, _x, "date", [alt.Tooltip("fecha:N", title="Día"), alt.Tooltip("text:N", title="Salario base")])
    _dot = alt.Chart(_days).mark_point(filled=True, size=60, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    _last = _days.iloc[[-1]]
    _last_text = alt.Chart(_last).mark_text(align="right", dx=-4, dy=-12, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="text:N")
    fig_melt = frame(
        _line + _rule + _dot + _dots + _last_text,
        f"{halving.notna().sum()} de {len(halving)} aumentos perdieron la mitad de su valor en dólares antes del siguiente; tardaron una mediana de {num(halving.median())} días",
        "Salario mínimo base mensual en dólares estadounidenses a la tasa oficial, por día. Los puntos marcan decretos de salario. Escala logarítmica: cada línea de la cuadrícula vale diez veces la anterior",
        height=330,
    )
    show(fig_melt, "decretos de salario transcritos de reportes de prensa; tasa oficial de la serie DEXVZUS de FRED (Federal Reserve Economic Data), vía venezuela-in-data")
    return fig_melt, floating_from, halving


@app.cell
def _(dollars, floating_from, halving, in_force, mes_largo, mo, num, pd, wages):
    _frozen = wages[wages["effective_date"] == "2022-03-15"]
    _then = in_force(_frozen["effective_date"], _frozen).iloc[0]
    _now = in_force([pd.Timestamp.today()], pd.DataFrame(index=[0])).iloc[0]
    # "$" starts math in markdown, so escape it.
    _then_usd = dollars(_then["base_old"] / _then["rate_old"]).replace("$", "\\$")
    _now_usd = dollars(_now["base_old"] / _now["rate_old"]).replace("$", "\\$")
    mo.md(
        rf"""
    Los aumentos llegaron rápido: {len(halving)} desde {mes_largo(floating_from)}. De ellos, {halving.notna().sum()} perdieron la mitad de su valor en dólares antes del siguiente. Un aumento que perdió la mitad de su valor tardó una mediana de **{num(halving.median())} días**. Los otros {halving.isna().sum()} fueron reemplazados por un nuevo aumento antes de perder la mitad, así que esta mediana describe solo los aumentos que se redujeron a la mitad.

    El último aumento del salario base, el 15 de marzo de 2022, lo fijó en Bs 130, que ese día valían unos **{_then_usd}**. A la última tasa oficial de los datos, esos mismos Bs 130 valen **{_now_usd}**.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Un salario solo de nombre

    Desde 2022, los aumentos llegan como bonos fijados en dólares y pagados en bolívares a la tasa oficial. Las barras dividen el ingreso de un mes en sus partes, para un trabajador del sector público que recibe todos los bonos. La línea es la canasta alimentaria.
    """)


@app.cell
def _(T, alt, basket, dollars, frame, fx, in_force, pd, show, wages):
    _months = pd.date_range("2022-03-31", basket["end"].iloc[-1], freq="ME")
    _m = pd.DataFrame({"end": _months})
    _m = _m.join(in_force(_m["end"], _m))
    _m = pd.merge_asof(_m, wages[["effective_date", "food_bonus", "food_bonus_currency", "public_sector_bonus_usd"]], left_on="end", right_on="effective_date")
    _m["Salario base"] = _m["base_old"] / _m["rate_old"]
    _m["Bono de guerra económica (sector público)"] = _m["public_sector_bonus_usd"].fillna(0)
    _m["Bono de alimentación (cestaticket)"] = _m["total_old"] / _m["rate_old"] - _m["Salario base"] - _m["Bono de guerra económica (sector público)"]
    _parts = ["Salario base", "Bono de alimentación (cestaticket)", "Bono de guerra económica (sector público)"]
    _long = _m.melt(id_vars=["end"], value_vars=_parts, var_name="part", value_name="usd")
    _long["text"] = _long["usd"].map(dollars)
    _x = alt.X("yearmonth(end):T", title=None, axis=alt.Axis(format="%Y", tickCount=5))
    _y = alt.Y("usd:Q", title="US$ al mes", scale=alt.Scale(domain=[0, 800]), axis=alt.Axis(format="$,.0f"))
    _bars = alt.Chart(_long).mark_bar().encode(
        x=_x, y=alt.Y("sum(usd):Q", title="US$ al mes", scale=alt.Scale(domain=[0, 800]), axis=alt.Axis(format="$,.0f")),
        color=alt.Color("part:N", title=None, sort=_parts, scale=alt.Scale(domain=_parts + ["Canasta alimentaria de CENDAS"], range=[T.series[0], T.series[2], T.series[1], T.text])),
        order=alt.Order("part_order:Q"),
        tooltip=[alt.Tooltip("yearmonth(end):T", title="Mes", format="%b %Y"), alt.Tooltip("part:N", title="Parte"), alt.Tooltip("text:N", title="Monto")],
    ).transform_calculate(part_order=f"indexof({_parts}, datum.part)")
    _b = basket[basket["end"] >= "2022-03-01"].dropna(subset=["basket_usd"]).assign(part="Canasta alimentaria de CENDAS")
    _b["text"] = _b["basket_usd"].map(dollars)
    _line = alt.Chart(_b[["end", "basket_usd", "part", "text", "label"]]).mark_line(color=T.text, strokeWidth=2, point=alt.OverlayMarkDef(size=30, filled=True, color=T.text)).encode(
        x=alt.X("yearmonth(end):T"), y=alt.Y("basket_usd:Q"), color=alt.Color("part:N"),
        tooltip=[alt.Tooltip("label:N", title="Mes"), alt.Tooltip("text:N", title="Canasta alimentaria")],
    )
    _gap = _b.iloc[-1]
    fig_bonus = frame(
        _bars + _line,
        f"Incluso con todos los bonos, el ingreso de un mes compra el {num(_gap['total_old'] / _gap['rate_old'] / _gap['basket_usd'] * 100)}% de la comida de una familia ({_gap['label']})",
        "Ingreso mínimo mensual en dólares estadounidenses a la tasa oficial, por parte, frente a la canasta alimentaria familiar de CENDAS",
        height=320,
    )
    show(fig_bonus, "decretos y anuncios transcritos de reportes de prensa; CENDAS-FVM; tasa oficial de la serie DEXVZUS de FRED (Federal Reserve Economic Data), vía venezuela-in-data")
    return (fig_bonus,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    La franja de Salario base en la parte baja de cada barra es el salario mismo. Se reduce a casi nada. El conjunto de bono de alimentación más bono de guerra económica crece por escalones: US\$ 70 al mes en mayo de 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/05/13/claves-del-decreto-que-establece-aumento-del-ingreso-minimo-mensual-en-venezuela/)), US\$ 100 en febrero de 2024 ([Expansión](https://expansion.mx/mundo/2024/01/15/maduro-eleva-a-100-dolares-de-bonificaciones-mensuales-a-trabajadores)), US\$ 130 en mayo de 2024 ([El Diario](https://eldiario.com/2024/05/13/cuando-comenzaran-pagar-bono-guerra-economica-mayo/)), US\$ 160 en mayo de 2025 ([El Diario](https://eldiario.com/2025/04/30/maduro-aumento-salario-indexado/)), US\$ 190 en marzo de 2026 ([Finanzas Digital](https://finanzasdigital.com/bono-guerra-marzo-aumento/)) y US\$ 240, anunciado el 30 de abril de 2026 ([El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/)). La fuente de cada escalón está en la fila correspondiente de `public/minimum_wage.csv`.

    Los bonos se anuncian, no se incorporan al salario. No cuentan para calcular las prestaciones sociales ni el pago de vacaciones ([La Patilla](https://lapatilla.com/2026/05/01/salarios-congelados-y-bonos-devaluados-trabajadores-seguiran-calentando-las-calles/), [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/venezuela/como-se-pagara-el-salario-minimo-2026-en-venezuela-aumento-funcionara-con-bonos/); ambos informan sobre el mismo anuncio del 30 de abril, mayo de 2026). Ninguna fuente encontrada dice si cuentan para las pensiones. El mayor de ellos, el bono de guerra económica, va a los trabajadores del sector público, con montos menores para jubilados y pensionados ([El Diario](https://eldiario.com/2026/05/01/aumento-ingreso-minimo-integral-claves/)). El decreto de 2023 fija el bono de alimentación por igual para trabajadores públicos y privados ([Gaceta Oficial 6.746](https://impactovecdn.eleco.com.ar/media/2023/05/645028665-GOE-6-746-Decreto-Ingreso-Mi-nimo-Mensual.pdf)).

    ## 4. El ingreso mínimo de un mes, en días de comida

    Elija un mes para ver cuántos días de comida de la familia cubría un mes de ingreso mínimo.
    """)


@app.cell
def _(basket, mo):
    _options = {row["label"]: row["month"] for _, row in basket.iloc[::-1].iterrows()}
    pick_month = mo.ui.dropdown(options=_options, value=basket["label"].iloc[-1], label="Mes")
    pick_month
    return (pick_month,)


@app.cell
def _(T, alt, basket, frame, mo, num, pd, pick_month, show):
    _row = basket[basket["month"] == pick_month.value].iloc[0]
    _pays = ["Solo salario base", "Más bono de alimentación", "Más bono del sector público"]
    _days = pd.DataFrame(
        {"pay": _pays, "days": [30 / _row[c] for c in ("wages_base", "wages_food", "wages_public")]}
    ).dropna()


    def _say(days):
        if days >= 1:
            return f"{num(days, 1)} días"
        if days * 24 >= 1:
            return f"{num(days * 24, 1)} horas"
        return f"{num(days * 24 * 60)} minutos"


    _days["text"] = _days["days"].map(_say)
    _x = alt.X("days:Q", title="Días de comida para una familia de cinco", scale=alt.Scale(domain=[0, 30], clamp=True))
    _y = alt.Y("pay:N", title=None, sort=_pays)
    _month = alt.Chart(pd.DataFrame({"days": [30]})).mark_bar(color=T.grid, height=18).encode(x=_x)
    _bars = alt.Chart(_days).mark_bar(height=18, cornerRadiusEnd=3).encode(
        x=_x, y=_y, color=alt.Color("pay:N", legend=None, scale=alt.Scale(domain=_pays, range=[T.series[0], T.series[2], T.series[1]])),
        tooltip=[alt.Tooltip("pay:N", title="Ingreso"), alt.Tooltip("text:N", title="Cubre")],
    )
    _text = alt.Chart(_days).mark_text(align="left", dx=6, fontSize=12, fontWeight=600, color=T.text).encode(
        x=alt.X("days:Q", scale=alt.Scale(domain=[0, 30], clamp=True)), y=_y, text="text:N"
    )
    _grey = alt.Chart(_days).mark_bar(color=T.grid, height=18).encode(x=alt.datum(30), x2=alt.datum(0), y=_y)
    _fig = frame(
        _grey + _bars + _text,
        f"{_row['label']}: un mes con el salario base alimentaba a una familia durante {_say(30 / _row['wages_base'])}",
        "Barra gris: un mes de 30 días. La canasta es el costo mensual de la comida de una familia de cinco",
        height=55 * len(_days),
    )
    mo.vstack([show(_fig, "CENDAS-FVM; decretos de salario mínimo"), mo.md(f"Cifra de CENDAS para {_row['label']}: [fuente]({_row['source_url']}).")])


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Conclusiones: una carrera perdida dos veces

    En 2013 un trabajador con salario mínimo podía alimentar a una familia de cinco durante un mes con poco más de dos meses de sueldo. A fines de 2026 el salario base compraba minutos de esa comida.

    La caída tuvo dos etapas. De 2016 a 2021, los precios de los alimentos superaron al salario. El gobierno decretó aumentos cada pocos meses, y después de febrero de 2018 la mayoría perdió la mitad de su valor en dólares antes del siguiente. Desde 2022, el gobierno dejó de aumentar el salario. Lo congeló en Bs 130 y pagó bonos en dólares en su lugar.

    Los bonos subieron el ingreso, pero no hasta el costo de la canasta: con todos los bonos, un trabajador del sector público ganaba cerca de un tercio de lo que costaba la canasta en octubre de 2026. Y como los bonos no son salario, las prestaciones sociales y el pago de vacaciones siguen atados a Bs 130.

    ### Señales a seguir

    - El salario base: cualquier decreto que lo mueva de Bs 130, o que incorpore los bonos a él.
    - Los bonos: el próximo escalón después de US\$ 240, y si los trabajadores del sector privado reciben más que el bono de alimentación.
    - El informe de la canasta de CENDAS; no se encontró ninguno de mayo a diciembre de 2025, y los informes se retoman en enero de 2026.
    """)


@app.cell
def _(mo):
    mo.accordion(
        {
            "Fuentes y salvedades": mo.md(
                r"""
    #### Fuentes

    - **Tabla de salario mínimo.** No existe una serie de salarios ya armada. La tabla (`public/minimum_wage.csv`) se transcribió a mano de decretos de la Gaceta Oficial, tal como los reportaron la prensa, firmas de abogados (KPMG, Forvis Mazars, Littler) y Wikipedia. Cada fila tiene su URL de fuente y una marca de confianza. Ninguna fuente indica los montos del bono de alimentación antes de noviembre de 2015, por eso "salario más bonos" empieza ahí. Los escalones de bonos de 2023 a 2026 son anuncios; solo el de 2023 se encontró en la Gaceta Oficial. El escalón de US\$ 190 se fecha por su primer pago, el 13 de marzo de 2026. El de US\$ 240 se fecha por su anuncio, el 30 de abril de 2026, así que abril de 2026 lo incluye; no se encontró la fecha de su primer pago.
    - **Canasta alimentaria.** La Canasta Alimentaria Familiar de CENDAS-FVM, el costo mensual de unos 60 alimentos para una familia de cinco (57 en 2013, 58 en 2016). Es solo comida; la canasta más amplia de CENDAS (Canasta Básica Familiar) añade servicios y otros bienes, y los titulares suelen mezclar las dos. La tabla (`public/food_basket_cendas.csv`) se transcribió de reportes de prensa sobre los informes de CENDAS, porque no se pudo abrir el sitio web de CENDAS. Dos valores (diciembre de 2014 y junio de 2015) son la parte de alimentos de la canasta más amplia, vinculada a la canasta alimentaria mediante cifras posteriores de CENDAS. No se usa ninguna cifra de CENDA, una organización distinta. En marzo de 2022 el titular y el cuerpo de la fuente no coinciden (US\$ 417,16 vs 471,16); se usa 471,16.
    - **Valores en dólares.** La tasa oficial (serie `DEXVZUS` de FRED, vía [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data)). La tasa de la calle fue más alta durante casi todos estos años, así que los valores en dólares de aquí son, en todo caso, demasiado generosos. Antes de febrero de 2018 la tasa oficial casi no se movió: unos Bs 4,29 por dólar hasta febrero de 2013, 6,28 hasta marzo de 2016 y unos 10 hasta febrero de 2018 (se ve en la propia serie de FRED). La sección 2 empieza después de eso.

    #### Método y verificaciones

    - **Salarios necesarios.** El costo de la canasta dividido entre el decreto de salario vigente el último día de ese mes. Donde CENDAS dio una cifra en bolívares, ambos están en bolívares y no se usa tasa de cambio. Donde dio solo una cifra en dólares (la mayoría de los meses desde 2022), el salario se convierte a la tasa oficial del último día del mes, así que el resultado puede diferir del de CENDAS en unos pocos puntos porcentuales. El cuaderno compara sus cálculos con los que publica CENDAS, y todos menos cuatro coinciden con un margen de 6%. En agosto de 2016, febrero de 2018 y abril de 2018 CENDAS dividió entre el aumento del mes siguiente. En octubre de 2020 CENDAS mantuvo el salario anterior (Bs 400.000), porque el aumento a Bs 1.200.000 se pagó sin un decreto publicado. Esta historia cuenta el aumento desde octubre de 2020, cuando se aplicó con carácter retroactivo. Algunos reportes lo fechan el 1 de noviembre.
    - **Un trabajador, una familia.** "Salarios necesarios" compara el ingreso de un solo trabajador con la comida de una familia de cinco, como hace CENDAS. Muchos hogares tienen más de una persona que trabaja, así que la situación de un hogar puede ser mejor de lo que indica el cálculo.
    - **Las líneas de bonos.** "Más bono de alimentación" es lo que debería recibir todo trabajador con empleo formal y salario mínimo. "Más bono del sector público" es lo máximo que podría recibir un trabajador con salario mínimo, no lo que recibe un trabajador típico del sector privado.
    - **Monedas.** Los montos están en el bolívar de cada época: bolívar fuerte (hasta agosto de 2018), bolívar soberano (hasta septiembre de 2021), bolívar digital (desde entonces). El cuaderno convierte todos a bolívares anteriores a 2008 antes de dividir, como en la historia [Catorce ceros](../../bolivar-14-zeros/es/).

    #### Pendientes

    - **La cobertura es desigual:** un valor para 2012, unos pocos al año hasta 2021, mensual desde 2022, y **ningún informe encontrado de mayo a diciembre de 2025**.
    - **Verificación de datos (29 de noviembre de 2026).** Se volvió a abrir la fuente de cada fila ([informe](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/wage_story.md)). La columna `fact_check` de cada fila indica qué se verificó y qué sigue pendiente. Siguen pendientes: las fechas exactas de los aumentos de enero y mayo de 2014, la fecha del aumento de marzo de 2018 (1 de marzo o 15 de febrero), si los valores de la canasta de mayo y septiembre de 2026 excluyen el nuevo complemento de agua potable, y los números de decreto de 2020 y 2022.
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
