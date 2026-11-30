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
    # Catorce ceros

    *Cómo Venezuela le quitó ceros a su moneda tres veces, y por qué siempre volvieron. Una historia en datos, 2007-2026.*

    [Read in English](../)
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
    from vzdata.style import LIGHT as T
    from vzdata.transform import FRED_2008_REBASE, REDENOMINATIONS, detect_redenominations

    # The data comes from the public vzdata repo on GitHub, so the notebook runs the same locally and in a browser.
    # Locally refreshed data shows up here only after it is pushed to GitHub.
    VZ = "https://raw.githubusercontent.com/rosyteran/venezuela-in-data/main/data"
    fx = pd.read_csv(f"{VZ}/processed/bolivar_per_dollar_daily.csv", parse_dates=["date"])
    imf = pd.read_csv(f"{VZ}/processed/inflation_annual_imf.csv")
    retrieved = pd.read_csv(f"{VZ}/raw/RETRIEVED.txt", header=None).iloc[0, 0]

    CURRENCY = ["bolívares antiguos", "bolívares fuertes", "bolívares soberanos", "bolívares digitales"]
    NEW_NAME = ["bolívar fuerte", "bolívar soberano", "bolívar digital"]

    # Spanish number and date formats for the charts (decimal comma, dot thousands, Spanish month and day names).
    ES = alt.Locale(
        number=alt.NumberLocale(decimal=",", thousands=".", grouping=[3], currency=["$", ""]),
        time=alt.TimeLocale(dateTime="%A, %e de %B de %Y, %X", date="%d/%m/%Y", time="%H:%M:%S", periods=["AM", "PM"],
            days=["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"], shortDays=["dom", "lun", "mar", "mié", "jue", "vie", "sáb"],
            months=["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
            shortMonths=["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]),
    )
    MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
    MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]
    # Spanish uses the long scale: un billón is 10^12, mil millones is 10^9. vzdata's big_number is English, so this is its Spanish twin.
    PALABRAS = [(1e18, "trillón", "trillones"), (1e15, "mil billones", "mil billones"), (1e12, "billón", "billones"),
                (1e9, "mil millones", "mil millones"), (1e6, "millón", "millones"), (1e3, "mil", "mil")]


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")


    def fecha(ts, forma="largo"):
        """Date in Spanish: largo '7 de marzo de 2019', mes 'marzo de 2019', corto 'mar 2019', dia_corto '7 mar 2019'."""
        if forma == "largo":
            return f"{ts.day} de {MESES[ts.month - 1]} de {ts.year}"
        if forma == "mes":
            return f"{MESES[ts.month - 1]} de {ts.year}"
        if forma == "corto":
            return f"{MESES_CORTOS[ts.month - 1]} {ts.year}"
        return f"{ts.day} {MESES_CORTOS[ts.month - 1]} {ts.year}"


    def numero_grande(x):
        """A big number in words: 43 billones, 1,5 millones."""
        for size, uno, varios in PALABRAS:
            if x >= size:
                value = x / size
                texto = num(value) if value >= 10 else num(value, 1).removesuffix(",0")
                return f"{texto} {uno if texto == '1' else varios}"
        return num(x) if x >= 1 else f"{x:g}".replace(".", ",")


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
                              labelFontSize=12, symbolStrokeWidth=3)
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


    def money(x):
        """US dollars in words a reader can picture, down to fractions of a cent."""
        if x >= 1:
            return f"US$ {num(x)}" if x >= 10 else f"US$ {num(x, 2)}"
        cents = x * 100
        if cents >= 1:
            return f"{num(cents)} {'centavo' if round(cents) == 1 else 'centavos'}"
        return f"1/{num(1 / cents)} de centavo" if 1 / cents < 1e6 else f"1/{numero_grande(1 / cents)} de centavo"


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
        detect_redenominations,
        end_2007,
        fecha,
        frame,
        fx,
        hover_rule,
        imf,
        last,
        math,
        money,
        num,
        numero_grande,
        pd,
        retrieved,
        show,
        tiles,
    )


@app.cell
def _(
    FRED_2008_REBASE,
    REDENOMINATIONS,
    detect_redenominations,
    end_2007,
    fecha,
    fx,
    last,
    math,
    mo,
    money,
    num,
    numero_grande,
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
            (f"US$ {num(saved_2007)}", "1.000.000 de bolívares a fines de 2007"),
            (money(saved_now), f"los mismos ahorros, {fecha(last['date'], 'mes')}"),
            (f"{total_zeros} ceros", "eliminados de la moneda, 2008-2021"),
            (f"{numero_grande(rise)}×", "aumento del precio del dólar desde 2007"),
        ]
    )
    return detected, factor_today, rise, total_zeros


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    El gobierno de Venezuela le quitó ceros a la moneda tres veces, en 2008, 2018 y 2021 (los economistas lo llaman reconversión monetaria). Quitar tres ceros convierte 1.000 bolívares antiguos en 1 bolívar nuevo. En total salieron **14 ceros**. Cada recorte buscaba que los precios volvieran a ser legibles, y cada vez la inflación trajo los ceros de vuelta. A mi juicio, la causa fue un gobierno que pagaba sus cuentas imprimiendo dinero ([Georgetown Journal of International Affairs, 2020](https://gjia.georgetown.edu/2020/02/26/political-economy-of-venezuela-and-pdvsa/)).
    """)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Tres recortes en 13 años, cada uno mayor que el anterior

    El segundo recorte llegó diez años después del primero, y el tercero solo tres años después del segundo. El tercero fue el mayor.
    """)


@app.cell
def _(NEW_NAME, REDENOMINATIONS, T, alt, fecha, frame, last, num, pd, show):
    _steps = pd.DataFrame(
        {"date": [pd.Timestamp("2006-01-01")] + [d for d, _ in REDENOMINATIONS] + [last["date"]],
         "total": [0, 3, 8, 14, 14]}
    )
    _cuts = pd.DataFrame(
        [
            {"date": d, "zeros": z, "total": t, "label": f"{fecha(d, 'corto')}: −{z} ceros", "ratio": f"{num(10**z)} → 1", "name": n}
            for (d, z), t, n in zip(REDENOMINATIONS, (3, 8, 14), NEW_NAME)
        ]
    )
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=6))
    _y = alt.Y("total:Q", title="Ceros eliminados hasta la fecha", scale=alt.Scale(domain=[0, 16]), axis=alt.Axis(values=[0, 3, 8, 14]))
    _line = alt.Chart(_steps).mark_line(interpolate="step-after", color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _tips = [
        alt.Tooltip("date:T", title="Entró en vigor", format="%d de %B de %Y"),
        alt.Tooltip("zeros:Q", title="Ceros eliminados"),
        alt.Tooltip("ratio:N", title="Antiguo → nuevo"),
        alt.Tooltip("name:N", title="Nueva moneda"),
        alt.Tooltip("total:Q", title="Ceros eliminados hasta la fecha"),
    ]
    _dots = alt.Chart(_cuts).mark_point(filled=True, size=140, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(
        x=_x, y=_y, tooltip=_tips
    )
    _labels = alt.Chart(_cuts).mark_text(align="left", dx=10, dy=-14, fontSize=12, color=T.text).encode(x=_x, y=_y, text="label:N")
    fig_cuts = frame(_line + _dots + _labels, "Ceros eliminados: 3 en 2008, 5 en 2018, 6 en 2021", "Ceros eliminados del bolívar, acumulado", height=260)
    show(fig_cuts, "decretos de la moneda venezolana (fechas según vzdata, el paquete de Python de la autora, venezuela-in-data)")


@app.cell
def _(detected, factor_today, fecha, mo, total_zeros):
    mo.accordion(
        {
            "Cómo funcionó cada recorte: los decretos": mo.md(r"""
    | Recorte | Entró en vigor | Antiguo → nuevo | Nueva moneda |
    |---|---|---|---|
    | 1 | 1 de enero de 2008 | 1.000 → 1 | *bolívar fuerte* |
    | 2 | 20 de agosto de 2018 | 100.000 → 1 | *bolívar soberano* |
    | 3 | 1 de octubre de 2021 | 1.000.000 → 1 | *bolívar digital* |

    *Bolívar digital* es un nombre informal; el decreto la llama "nueva expresión monetaria" y mantiene el símbolo Bs. Bs.F significa bolívar fuerte y Bs.S, bolívar soberano.

    En cada caso el gobierno anunció el recorte con semanas o meses de anticipación, mediante decreto publicado en la *Gaceta Oficial*. Durante un tiempo los comercios debieron mostrar los precios en las dos monedas, y los billetes viejos y los nuevos circularon juntos.

    - **2008.** El presidente Chávez lo anunció por primera vez el 15 de febrero de 2007. El Decreto 5.229 se publicó el 6 de marzo de 2007. Los billetes nuevos iban de Bs.F 2 a Bs.F 100. A la tasa oficial de 2,15 Bs.F por dólar ([Expansión, 7 mar 2007](https://expansion.mx/economia/2007/3/7/quitan-3-ceros-al-bolivar-venezolano)), el billete de Bs.F 100 valía unos US\$ 46,50 al salir (cálculo propio).
    - **2018.** En marzo de 2018 el gobierno decretó un recorte de solo tres ceros (Decreto 3.332, Gaceta Oficial 41.366) y lo aplazó dos veces (del 4 de junio al 4 de agosto, y luego al 20 de agosto). El 25 de julio reemplazó el plan por un recorte de cinco ceros, que es el Decreto 3.548 (Gaceta Oficial 41.446). Por eso algunos medios hablan de "tres ceros" para 2018, y otros cuentan "ocho ceros" hasta 2021 (3 + 5). El fin de semana anterior a la entrada en vigor, el bolívar se devaluó (se redujo su valor oficial) entre 95% y 96%, a unos 60 por dólar ([Investing.com](https://www.investing.com/news/economy-news/venezuela-launchesone-of-greatest-fx-devaluations-in-history-1580080)), y se vinculó a la criptomoneda del gobierno, el Petro (1 Petro = 3.600 Bs.S; [Fortune](https://fortune.com/2018/08/22/venezuela-redenomination-sovereign-bolivar/)).
    - **2021.** Se anunció el 5 de agosto de 2021. El Decreto 4.553 se publicó al día siguiente, el 6 de agosto de 2021 (Gaceta Oficial 42.185). La exhibición de precios en las dos monedas comenzó el 1 de septiembre de 2021.

    El mayor billete antes del recorte de 2018, de Bs.F 100.000, valía unos US\$ 2,42 a la tasa paralela (también llamada tasa de la calle) cuando se anunció en noviembre de 2017 ([Bloomberg](https://www.bloomberg.com/news/articles/2017-11-02/new-100-000-bolivar-note-worth-2-42-now-coming-to-venezuela)). En marzo de 2021 el nuevo billete de Bs.S 1.000.000 valía unos US\$ 0,52 a la tasa oficial ([Reuters vía Oman Observer](https://www.omanobserver.om/ampArticle/2538)). Para 2016, los billetes de Bs. 20 o menos costaban más de imprimir que su valor, y Venezuela importaba billetes en aviones cargados, casi todos impresos en el exterior ([Latin Post, feb 2016](https://www.latinpost.com/articles/113330/20160204/venezuela-up-for-more-inflation-country-orders-banknotes-by-the-planeload.htm); prensa secundaria).
    """),
            "Cómo los datos confirman los 14 ceros": mo.md(
                rf"""
    La serie del tipo de cambio (FRED `DEXVZUS`) ya expresa las tasas anteriores a 2008 en la moneda de 2008, así que `vzdata` las multiplica por 1.000: ese es el recorte de 2008, 3 ceros. Los recortes de 2018 y 2021 aparecen en los datos como caídas de la tasa en un solo día, halladas el **{fecha(detected[0][0])}** ({detected[0][1]} ceros) y el **{fecha(detected[1][0])}** ({detected[1][1]} ceros). La fecha de 2021 es el primer día de operaciones después de que el recorte entrara en vigor el viernes 1 de octubre.

    3 + {detected[0][1]} + {detected[1][1]} = **{total_zeros} ceros**, y un bolívar de hoy equivale a 100 billones de bolívares de 2007. El cuaderno se detiene con un error si alguna de estas comprobaciones falla.
    """
            ),
        }
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. El dólar se volvió 43 billones de veces más caro

    Los recortes ocultan el aumento: después de cada uno, el precio del dólar vuelve a empezar desde un número pequeño. Este gráfico devuelve los ceros. Muestra el precio oficial de un dólar estadounidense, contado en bolívares de 2007. Cada escalón de la escala vale 1.000 veces el de abajo.
    """)


@app.cell
def _(
    REDENOMINATIONS,
    T,
    alt,
    end_2007,
    fecha,
    frame,
    fx,
    hover_rule,
    last,
    num,
    numero_grande,
    pd,
    rise,
    show,
):
    _weekly = fx.set_index("date").resample("W").last().dropna().reset_index()
    _weekly = pd.concat([_weekly, fx.tail(1)]).drop_duplicates("date")
    _weekly["old_text"] = _weekly["rate_old_bolivares"].map(numero_grande)
    _weekly["day_text"] = [f"{num(r, 2) if r < 100 else num(r)} {c}" for r, c in zip(_weekly["day_rate"], _weekly["currency"])]

    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=10))
    _y = alt.Y(
        "rate_old_bolivares:Q",
        title=None,
        scale=alt.Scale(type="log", domain=[100, 1e19]),
        axis=alt.Axis(
            values=[1e3, 1e6, 1e9, 1e12, 1e15, 1e18],
            labelExpr="{'1000': 'mil', '1000000': '1 millón', '1000000000': 'mil millones', '1000000000000': '1 billón', '1000000000000000': 'mil billones', '1000000000000000000': '1 trillón'}[datum.value]",
        ),
    )
    _line = alt.Chart(_weekly).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _rule, _pick = hover_rule(
        _weekly, _x, "date",
        [
            alt.Tooltip("date:T", title="Semana del", format="%d %b %Y"),
            alt.Tooltip("old_text:N", title="US$ 1 en bolívares de 2007"),
            alt.Tooltip("day_text:N", title="US$ 1 en la moneda de ese día"),
        ],
    )
    _dot = alt.Chart(_weekly).mark_point(filled=True, size=70, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    _cuts = pd.DataFrame([{"date": d, "label": f"{fecha(d, 'corto')}: −{z} ceros"} for d, z in REDENOMINATIONS])
    _cut_rules = alt.Chart(_cuts).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="date:T")
    # The 2018 label sits on a second row so it cannot run into the 2008 label on a narrow screen.
    _cut_text = alt.Chart(_cuts.iloc[[0, 2]]).mark_text(align="left", dx=4, y=8, fontSize=11, color=T.text_secondary).encode(
        x="date:T", text="label:N"
    ) + alt.Chart(_cuts.iloc[[1]]).mark_text(align="right", dx=-4, y=24, fontSize=11, color=T.text_secondary).encode(x="date:T", text="label:N")

    # In February 2018 the official series stops quoting a fixed rate and starts quoting an auction rate (DICOM).
    _jump = fx.loc[[(fx["rate_reported"] / fx["rate_reported"].shift()).idxmax()]]
    _jump = _jump.assign(label=f"feb 2018: la tasa oficial salta\nde {num(fx.loc[_jump.index[0] - 1, 'rate_reported'])} a {num(_jump['rate_reported'].iloc[0])} bolívares fuertes por dólar")
    _jump_dot = alt.Chart(_jump).mark_point(size=90, color=T.text_secondary, strokeWidth=1.5).encode(x="date:T", y=_y)
    _jump_text = alt.Chart(_jump).mark_text(align="right", dx=-10, lineBreak="\n", fontSize=11, color=T.text_secondary).encode(x="date:T", y=_y, text="label:N")

    _ends = pd.DataFrame(
        [
            {"date": end_2007["date"], "rate_old_bolivares": end_2007["rate_old_bolivares"], "label": f"2007: {num(end_2007['rate_old_bolivares'])}"},
            {"date": last["date"], "rate_old_bolivares": last["rate_old_bolivares"], "label": f"{fecha(last['date'], 'corto')}: {numero_grande(last['rate_old_bolivares'])}"},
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
        f"Un dólar costaba {numero_grande(rise)} de veces más bolívares de 2007 en {last['date']:%Y}",
        "Tasa de cambio oficial, con los ceros eliminados devueltos (escala logarítmica)",
        height=340,
    )
    show(fig_dollar, "serie FRED DEXVZUS (Banco de la Reserva Federal de St. Louis) vía vzdata; fechas de las reconversiones según la ley venezolana")


@app.cell
def _(end_2007, fecha, last, mo, num, numero_grande):
    mo.md(
        rf"""
    A fines de 2007 un dólar costaba unos **{num(end_2007['rate_old_bolivares'])}** bolívares, a una tasa que fijaba el gobierno. En {fecha(last['date'], 'mes')} costaba unos **{numero_grande(last['rate_old_bolivares'])}** de bolívares de 2007. En el bolívar digital, la moneda de hoy, eso equivale a unos {num(last['rate_reported'])} bolívares.

    La tasa oficial subestima el colapso. Hasta febrero de 2018 el gobierno fijaba la tasa oficial, y esa tasa fija ocultó la mayor parte de la caída. En febrero de 2018 la serie oficial pasó a la tasa de un sistema de subastas del gobierno (DICOM), y por eso la línea salta. El dólar paralelo (también llamado precio en la calle) era mucho más alto, así que el colapso real empezó años antes de lo que muestra esta línea.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Los ceros volvieron

    Quitar ceros cambia las unidades en que se escriben los precios. Si el gobierno sigue imprimiendo dinero, los precios y el dólar siguen subiendo, y la moneda nueva se vuelve a llenar de ceros.

    Este gráfico lo mide de forma directa. El día de cada recorte, la línea parte de cero. Luego cuenta cuántos ceros ha vuelto a sumar el precio del dólar desde ese día. Cuando una línea llega a su línea punteada, ese recorte quedó deshecho.

    El recorte de 2008 no aparece: el gobierno fijó la tasa oficial de 2008 a 2018, así que no dice nada sobre los precios del mercado.
    """)


@app.cell
def _(T, alt, detected, fecha, frame, fx, hover_rule, math, num, pd, show):
    _rate = fx.set_index("date")["rate_reported"]
    _cut_dates = [d for d, _ in detected] + [None]
    _frames, undone = [], {}
    for (_cut, _zeros), _next in zip(detected, _cut_dates[1:]):
        _after = _rate.loc[_cut : _next - pd.Timedelta(days=1)] if _next else _rate.loc[_cut:]  # stop the day before the next cut
        _s = pd.DataFrame({"day": (_after.index - _cut).days, "date": _after.index, "back": (_after / _after.iloc[0]).map(math.log10)})
        _s["cut"], _s["removed"] = f"recorte de {_cut:%Y}", _zeros
        _full = _s[_s["back"] >= _zeros]
        undone[_cut.year] = _full.iloc[0] if len(_full) else None
        _frames.append(_s)
    comeback = pd.concat(_frames)
    back_2021 = comeback[comeback["cut"] == "recorte de 2021"].iloc[-1]
    _s18 = comeback[comeback["cut"] == "recorte de 2018"]
    back_2018_2weeks = _s18[_s18["day"] <= 14]["back"].iloc[-1]

    _weekly = comeback[comeback["day"] % 7 == 0]
    _wide = _weekly.pivot(index="day", columns="cut", values="back").reset_index()
    _wide["text_2018"] = _wide["recorte de 2018"].map(lambda v: "" if pd.isna(v) else f"{num(v, 1)} de 5 ceros de vuelta")
    _wide["text_2021"] = _wide["recorte de 2021"].map(lambda v: "" if pd.isna(v) else f"{num(v, 1)} de 6 ceros de vuelta")

    _color = alt.Color("cut:N", title=None, scale=alt.Scale(domain=["recorte de 2018", "recorte de 2021"], range=[T.series[0], T.series[1]]))
    _x = alt.X("day:Q", title="Días desde el recorte", axis=alt.Axis(tickCount=8))
    _y = alt.Y("back:Q", title="Ceros que han vuelto", scale=alt.Scale(domain=[0, 6.5]), axis=alt.Axis(values=[0, 1, 2, 3, 4, 5, 6]))
    _lines = alt.Chart(_weekly).mark_line(strokeWidth=2.5).encode(x=_x, y=_y, color=_color)
    _targets = pd.DataFrame([{"cut": "recorte de 2018", "removed": 5, "label": "El recorte de 2018 quitó 5 ceros"},
                             {"cut": "recorte de 2021", "removed": 6, "label": "El recorte de 2021 quitó 6 ceros"}])
    _target_rules = alt.Chart(_targets).mark_rule(strokeDash=[4, 4], strokeWidth=1.5).encode(y="removed:Q", color=_color)
    _target_text = alt.Chart(_targets).mark_text(align="left", x=4, dy=-8, fontSize=11, color=T.text_secondary).encode(y="removed:Q", text="label:N")
    _u = undone[2018]
    _undone = pd.DataFrame([{"day": _u["day"], "back": 5, "label": f"Deshecho tras {num(_u['day'])} días ({fecha(_u['date'], 'corto')})"}])
    _undone_dot = alt.Chart(_undone).mark_point(filled=True, size=120, color=T.series[0], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _undone_text = alt.Chart(_undone).mark_text(align="left", dx=10, dy=14, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    # The day after the 2018 cut the official rate went from 2.48 to 59.85: a devaluation, not inflation.
    _dev = _s18[_s18["day"] >= 1].iloc[0]
    _deval = pd.DataFrame([{"day": _dev["day"], "back": _dev["back"], "label": f"{fecha(_dev['date'], 'dia_corto')}: devaluación, +{num(_dev['back'], 1)} ceros en un día"}])
    _deval_dot = alt.Chart(_deval).mark_point(filled=True, size=90, color=T.text_secondary, stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _deval_text = alt.Chart(_deval).mark_text(align="left", dx=10, dy=4, fontSize=11, color=T.text_secondary).encode(x=_x, y=_y, text="label:N")
    _now = pd.DataFrame([{"day": back_2021["day"], "back": back_2021["back"], "label": f"{num(back_2021['back'], 1)} de 6 han vuelto hasta ahora"}])
    _now_dot = alt.Chart(_now).mark_point(filled=True, size=120, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    _now_text = alt.Chart(_now).mark_text(align="right", dx=-8, dy=-14, fontSize=12, fontWeight=600, color=T.text).encode(x=_x, y=_y, text="label:N")
    _rule, _pick = hover_rule(
        _wide, _x, "day",
        [alt.Tooltip("day:Q", title="Días desde el recorte"), alt.Tooltip("text_2018:N", title="Recorte de 2018"), alt.Tooltip("text_2021:N", title="Recorte de 2021")],
    )
    _dots = alt.Chart(_weekly).mark_point(filled=True, size=60, stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, color=_color, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_comeback = frame(
        _target_rules + _target_text + _lines + _deval_dot + _deval_text + _undone_dot + _undone_text + _now_dot + _now_text + _rule + _dots,
        f"El recorte de 2018 se deshizo en {num(undone[2018]['day'])} días",
        ["Ceros que el precio del dólar ha vuelto a sumar desde cada recorte.",
         f"La línea de 2018 incluye la devaluación del día siguiente al recorte ({num(_dev['back'], 1)} ceros)"],
        height=320,
    )
    show(fig_comeback, "serie FRED DEXVZUS vía vzdata; fechas de los recortes halladas en los datos")
    return back_2018_2weeks, back_2021, undone


@app.cell
def _(back_2018_2weeks, back_2021, fecha, fx, mo, num, undone):
    mo.md(
        rf"""
    El recorte de 2018 se deshizo en dos etapas. El día del recorte, la tasa anterior de 248.210 bolívares por dólar pasó a **2,48** bolívares soberanos. Al día siguiente el gobierno devaluó la nueva moneda, y redujo su valor oficial en cerca de 95%, a **59,85** por dólar. Solo esa devaluación recuperó {num(back_2018_2weeks, 1)} ceros en dos semanas ([Bloomberg, 18 ago 2018](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)).

    La inflación hizo el resto. Contados desde la tasa del día del recorte, los cinco ceros habían vuelto en **{num(undone[2018]['day'])} días**. El {fecha(undone[2018]['date'])} un dólar costaba {num(fx.set_index('date').loc[undone[2018]['date'], 'rate_reported'])} bolívares soberanos, más que los 248.210 bolívares fuertes del día anterior al recorte. Contados desde la tasa devaluada de 59,85, habían vuelto unos 3,7 ceros después de dos años y unos 4,8 en septiembre de 2021, justo antes del siguiente recorte (datos de FRED, gráfico anterior).

    El recorte de 2021 se está deshaciendo más despacio. Unos cinco años después, han vuelto {num(back_2021['back'], 1)} de sus seis ceros. La inflación bajó de hiperinflación a decenas o cientos por ciento al año, así que los ceros regresan más lento, pero regresan.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### La inflación en cada recorte
    """)


@app.cell
def _(REDENOMINATIONS, T, alt, frame, hover_rule, imf, num, pd, show):
    _inf = imf[imf["year"] >= 1999].copy()
    _inf["kind"] = _inf["is_projection"].map({False: "Dato observado", True: "Proyección del FMI"})
    _inf["text"] = _inf["inflation_pct"].map(lambda v: f"{num(v)}% al año")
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
    _cut_years["label"] = [f"Recorte de {y} (−{z} ceros): {num(v)}%" for y, z, v in zip(_cut_years["year"], _cut_years["zeros"], _cut_years["inflation_pct"])]
    _cut_dots = alt.Chart(_cut_years).mark_point(filled=True, size=130, color=T.series[1], stroke=T.surface, strokeWidth=2, opacity=1).encode(x=_x, y=_y)
    # The 2021 label goes below the line (the line falls to the right of that point); the older labels sit above it.
    _cut_text = alt.Chart(_cut_years.iloc[:2]).mark_text(align="right", dx=-10, dy=-10, fontSize=12, color=T.text).encode(
        x=_x, y=_y, text="label:N"
    ) + alt.Chart(_cut_years.iloc[2:].assign(label=lambda d: d["label"].str.replace(": ", ":\n"))).mark_text(
        align="left", dx=10, dy=-20, lineBreak="\n", fontSize=12, color=T.text
    ).encode(x=_x, y=_y, text="label:N")  # two lines, so the label fits right of the point on a phone
    _rule, _pick = hover_rule(_inf, _x, "year", [alt.Tooltip("year:Q", title="Año", format="d"), alt.Tooltip("text:N", title="Inflación"), alt.Tooltip("kind:N", title="Serie")])
    _dot = alt.Chart(_inf).mark_point(filled=True, size=60, color=T.series[0], stroke=T.surface, strokeWidth=2).encode(
        x=_x, y=_y, opacity=alt.condition(_pick, alt.value(1), alt.value(0))
    )
    fig_inflation = frame(
        _actual + _future + _cut_dots + _cut_text + _rule + _dot,
        "Cada recorte llegó con inflación alta",
        ["Inflación promedio de precios al consumidor, % anual", "(escala logarítmica: cada escalón vale 10 veces el de abajo).", "Línea punteada: proyección del Fondo Monetario Internacional (FMI)"],
        height=320,
    )
    show(fig_inflation, "FMI, Perspectivas de la Economía Mundial (serie PCPIPCH) vía vzdata")


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. La gente: ahorros, salarios, pensiones y efectivo

    Quitar ceros solo cambia los números impresos en los billetes. La inflación detrás de cada recorte arrasó con el valor de lo que la gente tenía en bolívares.

    ### Calculadora de ahorros

    Elija un año y un monto. La calculadora convierte esos dólares en bolívares a fines de ese año, los guarda como efectivo sin intereses y los vuelve a convertir a la tasa oficial de cada día desde entonces.

    Antes de 2018 pocas personas podían comprar o vender dólares a la tasa oficial; la mayoría pagaba el dólar paralelo, mucho más alto. El resultado muestra la pérdida a la tasa del propio gobierno, no lo que realmente obtuvo quien ahorraba.
    """)


@app.cell
def _(last, mo):
    save_year = mo.ui.dropdown(options=[str(y) for y in range(2007, int(last["date"].year))], value="2007", label="Año del ahorro")
    save_amount = mo.ui.number(start=1, stop=10_000_000, step=1, value=1000, label="Dólares cambiados a bolívares")
    mo.hstack([save_year, save_amount], justify="start", gap=2)
    return save_amount, save_year


@app.cell
def _(
    T,
    alt,
    fecha,
    frame,
    fx,
    hover_rule,
    last,
    mo,
    money,
    num,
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
    _lost = f"{num(_lost * 100, 1)}%" if _lost < 0.999 else "más de 99,9%"

    _ticks = [10.0**k for k in range(7, -15, -3)]
    _lo, _hi = max(worth_now / 10, 1e-14), save_amount.value * 10
    _x = alt.X("date:T", title=None, axis=alt.Axis(format="%Y", tickCount=8))
    _y = alt.Y(
        "usd:Q", title=None, scale=alt.Scale(type="log", domain=[_lo, _hi]),
        axis=alt.Axis(
            values=[v for v in _ticks if _lo <= v <= _hi],
            labelExpr="datum.value >= 1 ? 'US$ ' + format(datum.value, ',') : datum.value >= 0.01 ? (datum.value * 100 == 1 ? '1 centavo' : format(datum.value * 100, ',') + ' centavos') : '1/' + format(1 / (datum.value * 100), ',.0f') + ' de centavo'",
        ),
    )
    _line = alt.Chart(_path).mark_area(color=T.series[0], opacity=0.12, line={"color": T.series[0], "strokeWidth": 2.5}).encode(
        x=_x, y=_y, y2=alt.datum(_lo)
    )
    _rule, _pick = hover_rule(_path, _x, "date", [alt.Tooltip("date:T", title="Semana del", format="%d %b %Y"), alt.Tooltip("text:N", title="Ahorro, en dólares")])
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
        f"US$ {num(save_amount.value)} ahorrados en bolívares en {save_year.value} valen hoy {money(worth_now)}",
        "Valor en dólares a la tasa oficial, sin intereses (escala logarítmica: cada escalón es 1.000 veces menor)",
        height=300,
    )
    mo.vstack(
        [
            tiles(
                [
                    (f"US$ {num(save_amount.value)}", f"cambiados a bolívares, fines de {save_year.value}"),
                    (money(worth_now), f"valen al {fecha(last['date'], 'dia_corto')}"),
                    (_lost, "del valor perdido"),
                ]
            ),
            show(fig_savings, "serie FRED DEXVZUS vía vzdata; sin intereses"),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### Salarios y pensiones

    - Sep 2017: Bs. 150.000 al mes, el pago de un mensajero en moto (no el salario mínimo), unos US\$ 5,55, a unos Bs. 27.000 por dólar ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - Sep 2018, tras el recorte de 2018: Bs.S 1.800 al mes, unos US\$ 28-30 (tasa oficial) ([Bloomberg](https://www.bloomberg.com/news/articles/2018-08-18/venezuela-hikes-salaries-in-95-devaluation-amid-hyperinflation)).
    - Ene 2019: salario mínimo de Bs.S 18.000, unos US\$ 6 (dólar paralelo) ([UPI](https://www.upi.com/Top_News/World-News/2019/01/15/Maduro-raises-minimum-wage-in-Venezuela-to-6-per-month/9171547575404/)).
    - Jun 2021, antes del recorte de 2021: ingreso mínimo "integral" de Bs.S 10.000.000 (7.000.000 de salario más 3.000.000 de bono de alimentación), unos US\$ 3,30-3,54 según la tasa ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/); [EFE vía Chilevisión](https://www.chilevision.cl/noticias/internacional/venezuela-aumenta-el-salario-minimo-integral-en-17778-y-lo-ubica-en-10-millones-de-bolivares-equivalen-a-us-354/)).
    - Mar 2022 hasta hoy: salario base de Bs. 130, congelado, unos US\$ 30 entonces y menos de US\$ 0,50 en abr 2026 ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).
    - Desde el 30 abr 2026: ingreso mínimo "integral", pagado en bonos (el salario base sigue en Bs. 130), US\$ 240, frente a unos US\$ 190 ([El Diario](https://eldiario.com/2026/04/30/gobierno-aumento-salario-minimo/); [Infobae](https://www.infobae.com/venezuela/2026/05/05/venezuela-aplaza-de-nuevo-la-reforma-salarial-el-aumento-a-240-dolares-ira-en-bonos-no-en-salario/)).

    El salario base sigue existiendo. El ingreso llega ahora en bonos fijados en dólares, y esos bonos **no cuentan para las pensiones, las prestaciones sociales ni el pago de vacaciones** ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    Las pensiones están atadas al salario base. En abril de 2026 la pensión del Estado era de **130 bolívares, unos US\$ 0,30 al mes**, más un bono de unos US\$ 58 ([Latin Times](https://www.latintimes.com/inflation-devastates-venezuelas-elderly-monthly-pensions-become-worthless-596519)). La organización benéfica Convite AC estima que un jubilado necesita entre US\$ 450 y 500 al mes solo para comer (misma fuente). Una canasta alimentaria básica para una familia de cinco cuesta unos US\$ 570 al mes ([Rio Times](https://www.riotimesonline.com/venezuela-minimum-wage-increase-may-2026)).

    ### El efectivo se redujo a 2-3% de la liquidez monetaria

    - En septiembre de 2017 el límite de retiro en cajeros era de Bs. 20.000, menos de un dólar estadounidense, y la gente hacía largas filas frente a los cajeros ([Caracas Chronicles](https://www.caracaschronicles.com/2017/09/30/explainer-the-cash-drought/)).
    - Justo antes del recorte de 2021, un pan costaba siete billetes de 1.000.000 de bolívares ([Al Jazeera, oct 2021](https://www.aljazeera.com/economy/2021/10/1/venezuela-introduces-new-currency-drops-six-zeros)).
    - Para 2021 el efectivo físico era solo cerca de **2-3% de la liquidez monetaria**. Al Jazeera lo situó en 2% en marzo de 2021, citando al banco central, frente a 7% unos años antes. La consultora Ecoanalítica lo situó en poco menos de 3% en febrero de 2021 ([Al Jazeera, mar 2021](https://www.aljazeera.com/economy/2021/3/15/cashless-venezuela-maduro-pushes-for-digital-money-amid-shortage); [El Diario, feb 2021](https://eldiario.com/2021/02/13/no-hay-bolivar-venezuela-operaciones/)).

    ### La moneda extranjera ganó una gran parte de los pagos

    En 2012, cerca de **5%** de las transacciones comerciales en Venezuela se hacían en moneda extranjera. En 2021 eran cerca de **66%**, según la consultora Ecoanalítica ([Caracas Chronicles](http://www.caracaschronicles.com/2021/06/11/live-die-repeat-a-new-currency-redenomination-is-coming-to-venezuela/)). Sus encuestas posteriores hallaron 53% en mayo de 2023 ([Bloomberg Línea](https://www.bloomberglinea.com/2023/06/09/en-venezuela-circulan-us4825-millones-en-efectivo-mientras-aumentan-transacciones-en-divisas/)) y 45% en febrero de 2024 ([La Patilla](https://lapatilla.com/2024/03/20/dolarizacion-en-venezuela-el-45-de-las-transacciones-en-el-pais-son-en-divisas-segun-estudio/)). En mayo de 2023 Ecoanalítica estimó unos **US\$ 4.800 millones en billetes de dólares** circulando en Venezuela, frente al equivalente de US\$ 1.300 millones en billetes de bolívares (Bloomberg Línea, mismo artículo).

    Quienes cobraban solo en bolívares, como los pensionados y los empleados públicos, cargaron con la pérdida.

    ## 5. Los 14 ceros de Venezuela están entre los más altos registrados

    Zimbabue eliminó 25 ceros en tres recortes. Hungría, en 1946, terminó con una razón de cerca de 4 × 10<sup>29</sup> (un 4 seguido de 29 ceros) de pengő viejos por forinto, la mayor razón del gráfico. Venezuela eliminó más ceros que Alemania en 1923 y que Brasil en 1986-94. Yugoslavia probablemente eliminó más que Venezuela (más de 20 ceros en 1990-94), pero ese total es aritmética propia y ninguna fuente lo confirma, así que no aparece en el gráfico.
    """)


@app.cell
def _(T, alt, frame, num, pd, show, total_zeros):
    # Hand-entered from the research notes. Source: Wikipedia "Redenomination" (secondary), Zimbabwe
    # confirmed by Wikipedia "Hyperinflation in Zimbabwe". Hungary's 4e29 is a theoretical ratio.
    # Brazil: 1,000 x 1,000 x 1,000 x 2,750 (1986, 1989, 1993, 1994), from the central bank (BCB) via the first fact check.
    zeros_by_country = pd.DataFrame(
        [
            ("Hungría (1946)", 29.6, "1 recorte, razón teórica"),
            ("Zimbabue (2006-09)", 25, "3 recortes"),
            ("Venezuela (2008-21)", 14, "3 recortes"),
            ("Brasil (1986-94)", 12.4, "4 recortes"),
            ("Alemania (1923)", 12, "1 recorte"),
            ("Argentina (1983-92)", 11, "3 recortes"),
            ("Perú (1985-91)", 9, "2 recortes"),
            ("Turquía (2005)", 6, "1 recorte"),
            ("Bolivia (1987)", 6, "1 recorte"),
            ("Ghana (2007)", 4, "1 recorte"),
        ],
        columns=["country", "zeros", "note"],
    )
    assert zeros_by_country.loc[zeros_by_country["country"].str.startswith("Venezuela"), "zeros"].item() == total_zeros
    zeros_by_country["is_venezuela"] = zeros_by_country["country"].str.startswith("Venezuela")
    zeros_by_country["label"] = [f"{num(z, 1 if z % 1 else 0)}  ({n})" for z, n in zip(zeros_by_country["zeros"], zeros_by_country["note"])]

    _y = alt.Y("country:N", title=None, sort=None, axis=alt.Axis(labelColor=T.text, labelFontSize=12, ticks=False, domain=False))
    _x = alt.X("zeros:Q", title="Ceros eliminados", scale=alt.Scale(domain=[0, 38]))
    _bars = alt.Chart(zeros_by_country).mark_bar(cornerRadiusEnd=4, height=18).encode(
        x=_x, y=_y,
        color=alt.condition(alt.datum.is_venezuela, alt.value(T.series[1]), alt.value(T.series[0])),
        tooltip=[alt.Tooltip("country:N", title="Episodio"), alt.Tooltip("zeros:Q", title="Ceros eliminados"), alt.Tooltip("note:N", title="Recortes")],
    )
    _text = alt.Chart(zeros_by_country).mark_text(align="left", dx=6, fontSize=11, color=T.text).encode(x=_x, y=_y, text="label:N")
    fig_world = frame(
        _bars + _text,
        "Los 14 ceros de Venezuela: entre los más altos registrados",
        "Ceros eliminados de la moneda, casos seleccionados. No aparece Yugoslavia (más de 20, 1990-94, aritmética propia sin confirmar)",
        height=330,
    )
    show(fig_world, 'Wikipedia, "Redenomination" y "Hyperinflation in Zimbabwe" (fuentes secundarias); Brasil, según su banco central (BCB)')


@app.cell(hide_code=True)
def _(back_2021, fecha, last, mo, num):
    mo.md(rf"""
    La cantidad de ceros refleja cuánto duró la inflación. Por inflación mensual máxima, una medida de su intensidad, Venezuela estuvo lejos de los extremos.

    En su punto máximo, en septiembre de 2018, los precios en Venezuela se duplicaban cada 17 días (inflación mensual de 233% en el índice de la Asamblea Nacional, vía [Wikipedia](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela); el tiempo de duplicación es cálculo propio, y la fórmula está en las [notas de investigación](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes)). En la tabla de hiperinflaciones mundiales de Hanke y Krus, los precios se duplicaban cada 3,7 días en Alemania en octubre de 1923 ([Hanke-Krus, 2012, PDF](https://www.bcci.bg/resources/files/hanke-krus-hyperinflation-table.pdf)). En Zimbabue, en noviembre de 2008, se duplicaban cada 24,7 horas. En Hungría, en julio de 1946, cada 15 horas.

    ### Turquía y Brasil: recortes junto a un plan contra la inflación

    Turquía y Brasil eliminaron ceros junto con un plan para controlar la inflación, o después de él:

    - **Turquía, 2005.** Turquía eliminó seis ceros después de que un programa respaldado por el FMI, firmado en 2002, redujera la inflación de tasas que en los años noventa superaban a menudo 60% a cerca de 9% a fines de 2004 ([NPR, mayo 2005](https://www.npr.org/2005/05/05/4632069/turkey-to-drop-currency-zeros-to-battle-inflation)).
    - **Brasil, 1994.** El *Plano Real* introdujo primero una unidad temporal atada al dólar, la URV, junto con un saneamiento fiscal, y solo después lanzó la moneda nueva. La inflación mensual bajó de 48% en junio de 1994 a 1,9% en agosto ([Wikipedia, Hyperinflation in Brazil](https://en.wikipedia.org/wiki/Hyperinflation_in_Brazil); contexto en [Wikipedia, Plano Real](https://en.wikipedia.org/wiki/Plano_Real)).

    A mi juicio, ninguno de los recortes de Venezuela vino con un plan de estabilización como los de Turquía o Brasil, y la impresión de dinero siguió financiando el gasto del gobierno. El economista José Manuel Puente dijo a Reuters en 2021 que los ceros que se eliminaban entonces volverían pronto ([Reuters vía Yahoo](https://www.yahoo.com/news/venezuela-subtract-six-zeros-currency-110646118.html)). La sección 3 muestra que así fue.

    ## 6. Efectos en los países vecinos

    - La de Venezuela es la mayor crisis de desplazamiento de las Américas. Unos **7,9 millones** de venezolanos viven en el exterior ([ACNUR, Global Appeal 2026, PDF](https://www.unhcr.org/sites/default/files/2025-12/Venezuela%20situation%20overview%20-%20Global%20Appeal%202026.pdf)). Más de 6,9 millones de ellos están en 17 países de América Latina y el Caribe. La serie de ACNUR en `vzdata` cuenta 7,73 millones para 2026.
    - Solo Colombia acogía a unos 2,9 millones en 2023 y dio un estatus de protección por diez años a más de 1,9 millones ([resumen de ACNUR 2024, PDF](https://www.unhcr.org/sites/default/files/2025-06/Venezuela%20GR2024%20Situation%20Summary%20FINAL%20v3.pdf)). El Banco Mundial aportó US\$ 1.600 millones a la respuesta de Colombia ([Banco Mundial](https://www.worldbank.org/en/results/2021/10/31/supporting-colombian-host-communities-and-venezuelan-migrants-during-the-covid-19-pandemic)).
    - En Cúcuta, la ciudad colombiana por donde cruza la mayoría de las personas, los migrantes hacían carteras, correas y bolsos de papel con unos 800 a 1.000 billetes viejos de bolívar cada uno, y los vendían en la calle ([AP vía Fox News](https://www.foxnews.com/us/venezuelans-recycle-worthless-bolivar-bills-into-crafts)).

    ## Conclusiones

    El costo recayó sobre quienes tenían bolívares. Los ahorros, las pensiones y los salarios pagados en bolívares quedaron arrasados.

    En {fecha(last['date'], 'mes')} el bolívar de 2021 ha perdido {num(back_2021['back'], 1)} de sus seis ceros. El FMI proyecta una inflación de cerca de 470% para 2026, como promedio anual (cerca de 337% medida de diciembre a diciembre; línea punteada en el gráfico de inflación). Si eso no cambia, mi opinión es que un cuarto recorte es probable.

    ### Indicadores a vigilar

    - La tasa del dólar: cuando `vzdata` actualiza sus datos, la sección 3 se actualiza sola y muestra cuántos ceros han vuelto.
    - La inflación mensual del banco central (BCV): los vacíos en los datos han precedido a cada crisis.
    - Cualquier plan para una nueva moneda: que venga o no con un plan fiscal decidió el resultado en Turquía y Brasil.
    """)


@app.cell
def _(mo, retrieved):
    mo.accordion(
        {
            "Fuentes y advertencias": mo.md(
                rf"""
    **Datos:** serie `DEXVZUS` de FRED (Banco de la Reserva Federal de St. Louis), la tasa oficial de bolívares por dólar, y serie `PCPIPCH` de las Perspectivas de la Economía Mundial del FMI, la inflación anual. Ambas las descarga y limpia [venezuela-in-data](https://github.com/rosyteran/venezuela-in-data), el paquete de Python de la autora, también llamado `vzdata` (datos obtenidos {retrieved}).

    - **Tasa oficial.** Los valores en dólares de los gráficos y de la calculadora de ahorros usan la tasa oficial. Hasta 2018 el gobierno la fijaba, y el dólar paralelo era mucho más alto, así que estas cifras subestiman la rapidez con que los bolívares perdieron valor antes de 2018. Las demás cifras en dólares indican qué tasa usan.
    - **Las fuentes de inflación no coinciden.** Para 2018, la serie actual del FMI da cerca de 65.000%. El banco central (BCV) reportó 130.060%, la Asamblea Nacional, controlada por la oposición, cerca de 1,7 millones por ciento, y una estimación temprana del FMI 929.790% ([Wikipedia, Hyperinflation in Venezuela](https://en.wikipedia.org/wiki/Hyperinflation_in_Venezuela), una fuente secundaria que reúne todas). Sea cual sea la fuente en que se confíe, los precios subieron decenas de miles por ciento en un año.
    - **Vacío en los datos del BCV.** El BCV dejó de publicar datos de inflación durante varios años (las fuentes sitúan el vacío desde 2015 o 2016) y los retomó solo en mayo de 2019.
    - **Serie usada.** El gráfico usa la serie WEO del FMI tal como la descarga `vzdata` (65.374% para 2018, promedio anual). Las ediciones anteriores del FMI difieren mucho: la edición WEO de octubre de 2018 proyectaba 1,37 millones por ciento. Las cifras del BCV y de la Asamblea Nacional son de diciembre a diciembre.
    - **Fuentes secundarias y no consultadas.** Varias cifras provienen de artículos de prensa o de Wikipedia y no de documentos primarios. No se pudieron consultar las páginas originales de estas cifras: el artículo de Bloomberg de agosto de 2018, las cifras de ACNUR y de migración en Colombia, y el artículo de NPR sobre Turquía.
    - **Comparaciones ingresadas a mano.** El gráfico de ceros por país usa razones de la página "Redenomination" de Wikipedia. El total de Alemania cuenta el único recorte de 1923. Argentina, Perú y Brasil son sumas de sus recortes. Las razones de Brasil provienen de su banco central ([BCB](https://bcb.gov.br/ingles/museu-espacos/refmone-i.asp?frame=1)).
    - **Notas de investigación y verificación de datos.** Las notas con todas las URL están en [research_notes](https://github.com/rosyteran/venezuela-data-stories/tree/main/research_notes). Las verificaciones están en la [primera verificación](https://github.com/rosyteran/venezuela-data-stories/blob/main/reports/Bol%C3%ADvar%20story%20fact%20check.md) y en la segunda, [parte 1](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part1.md) y [parte 2](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/bolivar_part2.md).
    """
            )
        }
    )


if __name__ == "__main__":
    app.run()
