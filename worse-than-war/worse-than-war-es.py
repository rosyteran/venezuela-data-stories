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
    # Peor que una guerra

    *Entre 2013 y 2020 la economía de Venezuela se redujo cerca de tres cuartas partes. Es una caída más profunda que la de Estados Unidos en la Gran Depresión o la de Siria en su guerra civil. Venezuela no estaba en guerra. Esta historia recorre tres partes del colapso: su tamaño, el dinero y la red eléctrica que falló en marzo de 2019.*

    [Read in English](../)
    """)


@app.cell(hide_code=True)
def _(mo):
    # Fact check of the published page, 30 Nov 2026: 57 claims checked against the data files and their sources.
    _chips = [("49", "verificadas", "#1a7f37"), ("6", "corregidas", "#bf8700"), ("2", "sin respaldo, reescritas", "#cf222e")]
    _chip_html = "".join(
        f'<span style="display:inline-flex;gap:0.35rem;align-items:baseline;padding:0.2rem 0.6rem;border-radius:999px;'
        f'border:1px solid {c};color:{c};font-size:0.85rem"><b>{n}</b>{label}</span>'
        for n, label, c in _chips
    )
    _changes = [
        "Declaraciones de culpabilidad: el texto decía tres casos; el gráfico muestra cuatro. Se añade la Operación Money Flight (1.200 millones de dólares).",
        "Datos del Banco Central: no dejó simplemente de publicar en 2018. Los datos divulgados en 2019 llegaban hasta 2018, y en abril de 2026 publicó solo tasas de crecimiento.",
        "PDVSA-Cripto: la fiscalía dijo 21.000 millones de dólares y luego la Procuraduría lo elevó a 23.000 millones; ahora se dan ambas cifras. Ya no se nombra al regulador de criptoactivos, porque la fuente citada no lo nombra.",
        "Apagón de marzo de 2019: \"los 23 estados\" pasa a \"la mayoría de los 23 estados\", y la hora de las 4:56 p. m. ahora cita su fuente.",
        "Lecturas de internet: el 11 de marzo eran 76 horas de apagón, no \"el cuarto día\"; la lectura de 63% del 12 de marzo fue en la tarde en Venezuela, como ya decía esta versión.",
        "Redacción ajustada: EE. UU. \"volvió a\" (no \"superó\") su nivel de 1929 en 1936, por 0,3%; el 74% de la CEPAL es de 2020; las causas del apagón y la declaración de Alex Saab siguen las palabras de las fuentes.",
        "Puntajes de corrupción: los de 2012 a 2024, tomados de la copia de Our World in Data, se contrastaron con el archivo de datos de Transparencia Internacional y coinciden.",
    ]
    _items = "".join(f"<li>{c}</li>" for c in _changes)
    mo.Html(
        '<div style="display:flex;flex-wrap:wrap;gap:0.5rem;align-items:center;margin:0.25rem 0 0.5rem">'
        f'<span style="font-size:0.85rem;opacity:0.75">Verificación, 30 nov 2026:</span>{_chip_html}</div>'
        f'<details style="font-size:0.85rem;opacity:0.85"><summary>Qué cambió</summary><ul>{_items}</ul></details>'
    )


@app.cell
async def _(mo):
    # Setup: load vzdata's chart colors and the data. Hidden in the app.
    import sys

    if "pyodide" in sys.modules:  # in the browser app, install vzdata from the wheel published next to the notebook
        import micropip

        # shortcut: the wheel name is pinned to vzdata 0.1.0; update it if vzdata's version changes.
        await micropip.install(str(mo.notebook_location() / "public" / "vzdata-0.1.0-py3-none-any.whl"), deps=False)
        # Read from raw GitHub, not GitHub Pages: Pages gzips CSVs and pandas in the browser then fails to read them.
        HERE = "https://raw.githubusercontent.com/rosyteran/venezuela-data-stories/main/worse-than-war/public"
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
    MESES_CORTOS = ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sept", "oct", "nov", "dic"]


    def num(x, d=0):
        """Number in Spanish style: 1.234,5."""
        return f"{x:,.{d}f}".replace(",", "\x00").replace(".", ",").replace("\x00", ".")


    def corto(ts):
        """'mar 2019'."""
        return f"{MESES_CORTOS[ts.month - 1]} {ts.year}"


    def dia_hora(ts):
        """'7 mar, 20:56 UTC'."""
        return f"{ts.day} {MESES_CORTOS[ts.month - 1]}, {ts:%H:%M} UTC"

    # Saved from the IMF, World Bank and FRED APIs on 30 Nov 2026; every row has its series code and URL.
    gdp = pd.read_csv(f"{HERE}/real_gdp.csv")
    # Typed in by hand from court documents and press reports; every row has its source URL, the quoted passage and a check note.
    ledger = pd.read_csv(f"{HERE}/corruption_ledger.csv")
    # Transparency International's Corruption Perceptions Index (0 = highly corrupt, 100 = very clean), comparable from 2012.
    cpi = pd.read_csv(f"{HERE}/cpi.csv")
    # EIA's international bulk file, read 30 Nov 2026: yearly generation (billion kWh) and installed capacity (GW).
    power = pd.read_csv(f"{HERE}/electricity_eia.csv")
    # Monthly crude output: EIA (one vintage) and OPEC's secondary sources (from its monthly reports).
    oil = pd.read_csv(f"{HERE}/oil_monthly_2019.csv", parse_dates=["month"])
    # NetBlocks readings during the March 2019 blackouts, typed in from its two reports with the quoted passage.
    net = pd.read_csv(f"{HERE}/connectivity_march_2019.csv", parse_dates=["time_utc"])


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
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Fuente: {source}. Pase el cursor o toque una línea o barra para ver los valores exactos.</span>'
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

    return HERE, T, alt, corto, cpi, dia_hora, frame, gdp, ledger, mo, net, num, oil, pd, power, show, tiles


@app.cell
def _(gdp, pd):
    # Real GDP indexed to 100 in the last year before each collapse ("year 0").
    # IMF series are yearly growth rates, chained here; World Bank and FRED series are levels in constant dollars.
    CASES = [
        # (label, country, measure, year 0, group)
        ("Venezuela (IMF)", "VEN", "growth_pct", 2013, "Venezuela"),
        ("Venezuela (World Bank)", "VEN", "level_usd_2015", 2013, "Venezuela"),
        ("United States, Great Depression", "USA", "level_bn_chained_2017_usd", 1929, "Other"),
        ("Syria, civil war", "SYR", "level_usd_2015", 2010, "Other"),
        ("Libya, civil war", "LBY", "growth_pct", 2010, "Other"),
        ("Yemen, civil war", "YEM", "growth_pct", 2014, "Other"),
        ("Ukraine, Russian invasion", "UKR", "growth_pct", 2021, "Other"),
    ]
    LAST = 2025  # later IMF years are projections
    # Spanish names for display; the English labels stay as lookup keys.
    NOMBRES = {
        "Venezuela (IMF)": "Venezuela (FMI)",
        "Venezuela (World Bank)": "Venezuela (Banco Mundial)",
        "United States, Great Depression": "Estados Unidos, Gran Depresión",
        "Syria, civil war": "Siria, guerra civil",
        "Libya, civil war": "Libia, guerra civil",
        "Yemen, civil war": "Yemen, guerra civil",
        "Ukraine, Russian invasion": "Ucrania, invasión rusa",
    }


    def index(country, measure, base):
        s = gdp[(gdp["country"] == country) & (gdp["measure"] == measure)].set_index("year")["value"].sort_index()
        if measure == "growth_pct":
            s = (1 + s[s.index > base] / 100).cumprod() * 100
            s.loc[base] = 100.0
            return s.sort_index()
        return s / s.loc[base] * 100


    _parts = []
    for _label, _c, _m, _base, _group in CASES:
        _s = index(_c, _m, _base)
        # The US line stops in 1939, before spending for the Second World War lifted output.
        _s = _s[(_s.index >= _base) & (_s.index <= min(1939 if _c == "USA" else LAST, _base + 12))]
        _parts.append(pd.DataFrame({"case": _label, "caso": NOMBRES[_label], "group": _group, "year": _s.index, "since": _s.index - _base, "index": _s.round(1).values}))
    idx = pd.concat(_parts, ignore_index=True)
    idx["loss"] = (100 - idx["index"]).round(0)
    idx["text"] = [f"{y}: {i:.0f} ({100 - i:.0f}% por debajo del año 0)" if i < 100 else f"{y}: {i:.0f}" for y, i in zip(idx["year"], idx["index"])]


    def at(case, year):
        return idx[(idx["case"] == case) & (idx["year"] == year)]["index"].iloc[0]


    def low(case):
        _r = idx[idx["case"] == case]
        return _r.loc[_r["index"].idxmin()]


    # Check the method before telling the story: the chained IMF growth rates and the World Bank's level series must agree
    # on the size of Venezuela's fall to 2020 within 3 points, and Syria must be the deepest of the war cases.
    assert abs(at("Venezuela (IMF)", 2020) - at("Venezuela (World Bank)", 2020)) < 3
    assert low("Venezuela (IMF)")["index"] < min(low(c)["index"] for c, *_ in CASES[2:])
    return CASES, LAST, NOMBRES, at, idx, low


@app.cell
def _(at, low, tiles):
    _ven = at("Venezuela (IMF)", 2020)
    tiles(
        [
            (f"{100 - _ven:.0f}%", "cuánto más pequeña era la economía de Venezuela en 2020 que en 2013 (FMI)"),
            (f"{100 - at('United States, Great Depression', 1933):.0f}%", "la caída de la economía de EE. UU. entre 1929 y 1933, la Gran Depresión"),
            (f"{100 - low('Syria, civil war')['index']:.0f}%", f"la caída de Siria en el peor momento de su guerra civil, {low('Syria, civil war')['year']} (Banco Mundial)"),
        ]
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 1. Más profunda que una guerra

    Cada línea parte de 100 en el último año normal antes de un colapso ("año 0") y sigue el PIB real, es decir, la producción de la economía descontada la inflación. Venezuela parte en 2013. Las líneas grises son Estados Unidos desde 1929 y cuatro países en guerra.
    """)


@app.cell
def _(LAST, NOMBRES, T, alt, frame, idx, pd, show):
    _x = alt.X("since:Q", title="Años después del año 0", scale=alt.Scale(domain=[0, 12]), axis=alt.Axis(values=list(range(0, 13, 2))))
    _y = alt.Y("index:Q", title="PIB real, año 0 = 100", scale=alt.Scale(domain=[0, 140]), axis=alt.Axis(values=[0, 25, 50, 75, 100, 125]))
    _tip = [alt.Tooltip("caso:N", title="Economía"), alt.Tooltip("text:N", title="PIB real")]
    _cols = ["case", "caso", "group", "year", "since", "index", "text"]
    _hundred = alt.Chart(pd.DataFrame({"index": [100]})).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(y="index:Q")
    _others = alt.Chart(idx[idx["group"] == "Other"][_cols]).mark_line(color=T.text_secondary, strokeWidth=1.5, opacity=0.7, point=alt.OverlayMarkDef(size=18, color=T.text_secondary)).encode(
        x=_x, y=_y, detail="case:N", tooltip=_tip
    )
    _imf = idx[idx["case"] == "Venezuela (IMF)"][_cols]
    _wb = idx[idx["case"] == "Venezuela (World Bank)"][_cols]
    _ven = alt.Chart(_imf).mark_line(color=T.series[0], strokeWidth=3.5, point=alt.OverlayMarkDef(size=40, color=T.series[0])).encode(x=_x, y=_y, tooltip=_tip)
    _ven_wb = alt.Chart(_wb).mark_line(color=T.series[0], strokeWidth=1.5, strokeDash=[4, 3]).encode(x=_x, y=_y, tooltip=_tip)
    # Direct labels at the end of each line, in text ink.
    _ends = idx.loc[idx.groupby("case")["since"].idxmax()]
    _ends = _ends[_ends["case"] != "Venezuela (World Bank)"]
    _ends = _ends.assign(label=_ends["case"].map(NOMBRES).str.replace(" (FMI)", f" ({LAST})", regex=False))[["since", "index", "label", "group"]]
    _labels = alt.layer(
        *[
            alt.Chart(_ends[_ends["group"] == g]).mark_text(align="left", dx=6, fontSize=11, fontWeight=w, color=T.text).encode(x=_x, y=_y, text="label:N")
            for g, w in [("Venezuela", 700), ("Other", 400)]
        ]
    )
    fig_index = frame(
        _hundred + _others + _ven_wb + _ven + _labels,
        "La economía de Venezuela cayó más que en la Gran Depresión o en cuatro guerras",
        "PIB real, 100 = último año antes de cada colapso. Línea gruesa: Venezuela, FMI (punteada: Banco Mundial).",
        height=360,
    )
    show(fig_index, "Perspectivas de la Economía Mundial del FMI (NGDP_RPCH), Banco Mundial (NY.GDP.MKTP.KD), BEA vía FRED (GDPCA), consultados el 30 de noviembre de 2026")
    return (fig_index,)


@app.cell
def _(at, gdp, low, mo):
    _ven, _wb = at("Venezuela (IMF)", 2020), at("Venezuela (World Bank)", 2020)
    _syr = low("Syria, civil war")
    _g = gdp[(gdp["country"] == "VEN") & (gdp["measure"] == "growth_pct")].set_index("year")["value"]
    _shrinking = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete"][int((_g.loc[2014:2020] < 0).sum())]
    _us_back = int(next(y for y in range(1930, 1940) if at("United States, Great Depression", y) >= 100))
    mo.md(
        rf"""
    Las guerras rompen las economías rápido. Libia perdió la mitad de su producción en 2011, el primer año de su guerra civil. Yemen perdió {100 - at('Yemen, civil war', 2015):.0f}% en 2015 y Ucrania {100 - at('Ukraine, Russian invasion', 2022):.0f}% en 2022.

    La caída de Venezuela empezó más lenta y no se detuvo. La producción se contrajo durante {_shrinking} años seguidos, {-_g.loc[2019]:.0f}% solo en 2019 y {-_g.loc[2020]:.0f}% solo en 2020. En 2020 la economía era **{100 - _ven:.0f}%** más pequeña que en 2013 según las cifras del FMI y {100 - _wb:.0f}% según las del Banco Mundial. La CEPAL, la comisión económica de la ONU para América Latina, también estimó 74% en 2020 ([CEPAL](https://repositorio.cepal.org/bitstream/handle/11362/46504/79/PO2020_Venezuela_en.pdf)).

    La Gran Depresión es la referencia habitual de un desastre económico. La producción de EE. UU. cayó {100 - at('United States, Great Depression', 1933):.0f}% entre 1929 y 1933 y volvió a su nivel de 1929 en {_us_back}. Siete años después de 2013, la economía de Venezuela era una cuarta parte de lo que fue. Siria, en su punto más bajo en {_syr['year']}, estaba en {_syr['index']:.0f}% de su tamaño de antes de la guerra.

    El Banco Central de Venezuela pasó años sin publicar cuentas nacionales. Los datos que divulgó en 2019 llegaban hasta 2018, y en abril de 2026 publicó solo tasas de crecimiento para los años siguientes ([Caracas Chronicles](https://www.caracaschronicles.com/2026/04/08/the-hidden-figures-in-venezuelas-latest-gdp-report/)), así que las cifras de esos años son estimaciones. Informes de prensa citan a menudo una caída de 80% o 88% y la atribuyen al FMI. Ninguna serie del FMI da esas cifras, así que esta historia no las usa.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. El dinero

    Nadie sabe cuánto dinero público se robó durante el colapso. Los casos judiciales ponen cifras a una parte. El gráfico enumera los mayores casos con un monto en dólares en un documento judicial o en una declaración oficial, coloreados según hasta dónde ha avanzado cada uno. Los montos miden cosas distintas, desde sobornos hasta fondos lavados o daños que alega la fiscalía, por eso no se suman.
    """)


@app.cell
def _(T, alt, frame, ledger, num, show):
    # Spanish names for display; the English values stay as keys in the CSV.
    _casos = {
        "Odebrecht bribes in Venezuela": "Sobornos de Odebrecht en Venezuela",
        "Alex Saab, CLAP food contracts": "Alex Saab, contratos de alimentos CLAP",
        "Alejandro Andrade, national treasurer": "Alejandro Andrade, tesorero nacional",
        "Operation Money Flight (PDVSA funds)": "Operación Money Flight (fondos PDVSA)",
        "Banca Privada d'Andorra (PDVSA funds)": "Banca Privada d'Andorra (fondos PDVSA)",
        "Rafael Ramírez, former PDVSA head": "Rafael Ramírez, expresidente de PDVSA",
        "PDVSA-Cripto": "PDVSA-Cripto",
    }
    _estados = {"Guilty plea": "Declaración de culpabilidad", "Charged, no verdict": "Imputado, sin sentencia", "Government claim": "Acusación del gobierno"}
    _status = alt.Scale(domain=list(_estados.values()), range=[T.series[0], T.series[1], T.text_secondary])
    _cols = ["case", "amount_usd_bn", "measures_es", "status", "status_detail_es", "source_name"]
    _data = ledger[_cols].assign(amount_text=[f"US$ {num(v * 1000)} millones" for v in ledger["amount_usd_bn"]])
    _data["case"] = _data["case"].map(_casos)
    _data["status"] = _data["status"].map(_estados)
    # An explicit order: a sort by field is dropped when bars and labels are layered.
    _y = alt.Y("case:N", title=None, sort=[_casos[c] for c in ledger.sort_values("amount_usd_bn", ascending=False)["case"]], axis=alt.Axis(labelLimit=220))
    _x = alt.X("amount_usd_bn:Q", title="Miles de millones de US$", scale=alt.Scale(domain=[0, 25]), axis=alt.Axis(values=[0, 5, 10, 15, 20, 25]))
    _tip = [alt.Tooltip("case:N", title="Caso"), alt.Tooltip("amount_text:N", title="Monto"), alt.Tooltip("measures_es:N", title="Qué mide"),
            alt.Tooltip("status_detail_es:N", title="Situación"), alt.Tooltip("source_name:N", title="Fuente")]
    _bars = alt.Chart(_data).mark_bar(height=18).encode(x=_x, y=_y, color=alt.Color("status:N", title=None, scale=_status), tooltip=_tip)
    _text = alt.Chart(_data).mark_text(align="left", dx=4, fontSize=11, color=T.text).encode(x=_x, y=_y, text="amount_text:N")
    fig_ledger = frame(
        _bars + _text,
        "Los montos más grandes no tienen sentencia",
        "Mayores casos de corrupción venezolanos con una cifra en dólares en un documento judicial o declaración oficial, según su situación legal en noviembre de 2026",
        height=260,
    )
    show(fig_ledger, "Departamento de Justicia de EE. UU., FinCEN, OCCRP, ICE de EE. UU., CriptoNoticias, Venezuelanalysis; una fuente por fila en corruption_ledger.csv")
    return (fig_ledger,)


@app.cell
def _(cpi, ledger, mo, num):
    _r = ledger.set_index("case")
    _cr = _r.loc["PDVSA-Cripto"]
    _s = cpi.set_index("year")["score"]
    _rk = cpi.set_index("year")["rank"]
    _src = lambda case, name: f"[{name}]({_r.loc[case, 'source_url']})"
    mo.md(
        rf"""
    Cuatro casos del gráfico incluyen declaraciones de culpabilidad, todos en tribunales de EE. UU., y ninguno supera los 1.200 millones de dólares. En la Operación Money Flight, un esquema de 1.200 millones de dólares para lavar dinero sacado de PDVSA, un exdirector ejecutivo de PDVSA y un banquero suizo estuvieron entre quienes se declararon culpables; el banquero fue condenado a 10 años ([Departamento de Justicia de EE. UU.](https://www.justice.gov/opa/pr/former-swiss-bank-executive-sentenced-prison-role-billion-dollar-international-money)). Alejandro Andrade, extesorero nacional, admitió haber recibido más de **1.000 millones de dólares** en sobornos y fue condenado a 10 años de prisión ({_src('Alejandro Andrade, national treasurer', 'OCCRP')}). Odebrecht, la constructora brasileña, admitió haber pagado unos 98 millones de dólares en sobornos en Venezuela ({_src('Odebrecht bribes in Venezuela', 'acuerdo de culpabilidad')}). Alex Saab, aliado del gobierno de Nicolás Maduro, se declaró culpable en septiembre de 2026 de lavar sobornos vinculados a los CLAP, el programa estatal de distribución de alimentos, y aceptó entregar 195 millones de dólares ({_src('Alex Saab, CLAP food contracts', 'OCCRP')}).

    El monto más grande no tiene sentencia. En el caso PDVSA-Cripto se acusa a funcionarios de la petrolera estatal y a otros de despachar petróleo cuyo pago nunca llegó al Tesoro. Al abrirse el juicio en Caracas en abril de 2026, la fiscalía calculó el daño en **{num(_cr['amount_usd_bn'] * 1000)} millones de dólares**, y luego la Procuraduría lo elevó a 23.000 millones ([CriptoNoticias]({_cr['source_url']})). Transparencia Venezuela y Ecoanalítica calcularon en 16.960 millones de dólares el ingreso petrolero que debió llegar al Estado entre 2020 y comienzos de 2023 y no llegó ([informe](https://transparenciave.org/wp-content/uploads/2023/10/informePDVSCRIPTO_OCT2023.pdf)).

    Transparencia Internacional califica a los países de 0, muy corrupto, a 100, muy limpio. La puntuación de Venezuela fue bajando durante el colapso: {_s[2012]} en 2012, {_s[2016]} en 2016, {_s[2020]} en 2020 y {_s[2025]} en 2025. Su puesto bajó del {_rk[2012]} en 2012 al {_rk[2025]} de 182 países en 2025 ([Transparencia Internacional]({cpi['source_url'].iloc[-1]})).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. La red eléctrica

    La capacidad instalada es lo que podrían producir a la vez todas las plantas eléctricas de Venezuela si cada una funcionara. La potencia media es lo que la red entregó en realidad a lo largo del año.
    """)


@app.cell
def _(T, alt, frame, pd, power, show):
    _hours = pd.Series([8784 if (y % 4 == 0 and y % 100 != 0) or y % 400 == 0 else 8760 for y in power["year"]])
    # billion kWh / hours = TW; x1000 for GW.
    pw = power.assign(average_gw=(power["net_generation_bn_kwh"] / _hours * 1000).round(2))
    pw["used_pct"] = (pw["average_gw"] / pw["installed_capacity_gw"] * 100).round(0)
    _long = pd.concat(
        [
            pw[["year", "installed_capacity_gw"]].rename(columns={"installed_capacity_gw": "gw"}).assign(what="Capacidad instalada"),
            pw[["year", "average_gw"]].rename(columns={"average_gw": "gw"}).assign(what="Potencia media producida"),
        ]
    )
    _long["gw"] = _long["gw"].round(1)
    _x = alt.X("year:Q", title=None, axis=alt.Axis(format="d", values=list(range(2005, 2026, 5))), scale=alt.Scale(domain=[2005, 2025]))
    _y = alt.Y("gw:Q", title="Gigavatios (miles de megavatios)", scale=alt.Scale(domain=[0, 40]))
    _color = alt.Scale(domain=["Capacidad instalada", "Potencia media producida"], range=[T.text_secondary, T.series[0]])
    _lines = alt.Chart(_long).mark_line(strokeWidth=3, point=alt.OverlayMarkDef(size=30)).encode(
        x=_x, y=_y, color=alt.Color("what:N", title=None, scale=_color),
        tooltip=[alt.Tooltip("what:N", title="Serie"), alt.Tooltip("year:Q", title="Año"), alt.Tooltip("gw:Q", title="Gigavatios", format=".1f")],
    )
    # March 2019: 5,500-6,000 MW generated, said the head of the electrical engineers' association (AFP).
    _claim = alt.Chart(pd.DataFrame({"year": [2019], "lo": [5.5], "hi": [6.0]})).mark_rule(color=T.series[1], strokeWidth=8).encode(x=_x, y="lo:Q", y2="hi:Q")
    _claim_text = alt.Chart(pd.DataFrame({"year": [2019], "gw": [5.75], "t": ["Marzo de 2019: 5,5 a 6 GW\n(estimación de los ingenieros)"]})).mark_text(
        align="left", dx=8, fontSize=11, lineBreak="\n", color=T.text
    ).encode(x=_x, y=_y, text="t:N")
    fig_power = frame(
        _lines + _claim + _claim_text,
        "Más plantas, menos electricidad",
        "Capacidad instalada de generación y potencia media producida, Venezuela, 2005-2025, gigavatios",
        height=320,
    )
    show(fig_power, "EIA, datos internacionales (archivo INTL.zip), consultados el 30 de noviembre de 2026; estimación de marzo de 2019: Winton Cabas (AVIEM) a AFP, vía La Patilla")
    return fig_power, pw


@app.cell
def _(mo, num, pw):
    _p = pw.set_index("year")
    _y13, _y19, _yl = _p.loc[2013], _p.loc[2019], _p.iloc[-1]
    mo.md(
        rf"""
    Entre 2013 y 2019 la capacidad instalada creció de {num(_y13['installed_capacity_gw'], 1)} a {num(_y19['installed_capacity_gw'], 1)} GW. La potencia media cayó de **{num(_y13['average_gw'], 1)} GW** a **{num(_y19['average_gw'], 1)} GW**, de {_y13['used_pct']:.0f}% de lo instalado a {_y19['used_pct']:.0f}%. En {_p.index[-1]} fue de {num(_yl['average_gw'], 1)} GW de {num(_yl['installed_capacity_gw'], 1)} ([EIA](https://www.eia.gov/opendata/bulk/INTL.zip)).

    Parte de esa caída se debe a la menor demanda de una economía que se encogía. También hubo plantas que dejaron de operar. En marzo de 2019 Guillermo Ovalles, expresidente de la empresa eléctrica estatal Corpoelec, dijo que las plantas termoeléctricas, con más de 10.000 MW instalados, producían menos de la cuarta parte ([EFE vía eju.tv](https://eju.tv/?p=1317795)).

    Con las termoeléctricas paradas, el país dependió de sus represas. La hidroelectricidad aportó {_y19['hydro_generation_bn_kwh'] / _y19['net_generation_bn_kwh'] * 100:.0f}% de la electricidad de Venezuela en 2019, casi toda de la represa de Guri, en el sureste. En marzo de 2019 Winton Cabas, presidente de la asociación de ingenieros eléctricos AVIEM, calculó la producción de todo el sistema en 5.500 a 6.000 MW frente a 34.000 MW instalados ([AFP vía La Patilla](https://lapatilla.com/2019/04/01/apagones-indefinidos-el-desolador-escenario-que-se-vislumbra-para-venezuela/)). La marca naranja del gráfico es su estimación para ese mes, no un promedio anual.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. Marzo de 2019

    A las 4:56 p. m. del 7 de marzo de 2019 se fue la luz en la mayoría de los 23 estados del país ([Wikipedia](https://en.wikipedia.org/wiki/2019_Venezuelan_blackouts)). El primer apagón duró hasta el 14 de marzo ([EIA](https://www.eia.gov/international/content/analysis/countries_long/venezuela)). Ingenieros y fuentes de Corpoelec, la empresa eléctrica estatal, culparon a un incendio de vegetación bajo las líneas de 765 kV que llevan la electricidad desde Guri, tras años de poca inversión y mal mantenimiento. El gobierno culpó a un sabotaje de EE. UU. y no presentó pruebas (informes de prensa resumidos por Wikipedia). Hubo más apagones el 25, 29, 30 y 31 de marzo.

    NetBlocks, un grupo que mide la conectividad a internet, publicó lecturas durante el mes. Sin electricidad se caen las antenas de telefonía y los módems de los hogares, así que sus lecturas siguen el apagón.
    """)


@app.cell
def _(T, alt, dia_hora, frame, net, show):
    _x = alt.X("time_utc:T", title=None, axis=alt.Axis(format="%-d %b", tickCount=8), scale=alt.Scale(domain=["2019-03-07", "2019-04-01"]))
    _y = alt.Y("connectivity_pct:Q", title="Conectividad a internet, % de lo normal", scale=alt.Scale(domain=[0, 100]))
    _data = net[["time_utc", "connectivity_pct", "timing", "quote"]].assign(when=net["time_utc"].map(dia_hora))
    _data["timing"] = _data["timing"].replace({"approximate": "aproximada", "exact": "exacta"})
    _tip = [alt.Tooltip("when:N", title="Hora"), alt.Tooltip("connectivity_pct:Q", title="Conectividad, %"), alt.Tooltip("timing:N", title="La hora es"),
            alt.Tooltip("quote:N", title="NetBlocks (cita)")]
    _first = _data[_data["time_utc"] < "2019-03-20"]
    _second = _data[_data["time_utc"] >= "2019-03-20"]
    _l1 = alt.Chart(_first).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _l2 = alt.Chart(_second).mark_line(color=T.series[0], strokeWidth=2.5).encode(x=_x, y=_y)
    _pts = alt.Chart(_data).mark_point(filled=True, size=60, color=T.series[0]).encode(x=_x, y=_y, tooltip=_tip)
    _note = alt.Chart(_data[_data["connectivity_pct"] == 2]).mark_text(align="left", dx=8, dy=4, fontSize=11, fontWeight=600, color=T.text).encode(
        x=_x, y=_y, text=alt.value("2% conectado")
    )
    _gap = alt.Chart(_data[_data["connectivity_pct"] == 63]).mark_text(align="left", dx=8, fontSize=11, color=T.text_secondary).encode(
        x=_x, y=_y, text=alt.value("sin lecturas publicadas hasta el 29 de marzo")
    )
    fig_net = frame(
        _l1 + _l2 + _pts + _note + _gap,
        "Venezuela quedó a oscuras y sin conexión",
        "Conectividad a internet como proporción de lo normal durante los apagones de marzo de 2019, según las lecturas publicadas por NetBlocks",
        height=300,
    )
    show(fig_net, "informes de NetBlocks del 10 al 12 y del 29 al 31 de marzo de 2019 (connectivity_march_2019.csv); algunas horas son aproximadas")
    return (fig_net,)


@app.cell
def _(mo, net):
    _n = net.set_index("time_utc")["connectivity_pct"]
    mo.md(
        rf"""
    La primera noche solo **{_n.min():.0f}%** del país estaba en línea. El 11 de marzo, 76 horas después de iniciado el apagón, la conectividad había subido a {_n.loc['2019-03-11 12:50']:.0f}%. El 12 de marzo, tras 119 horas, llegó a {_n.loc['2019-03-12 19:55']:.0f}%. El apagón del 29 de marzo la devolvió a {_n.loc['2019-03-29 23:10']:.0f}%.
    """
    )


@app.cell
def _(T, alt, corto, frame, oil, pd, show):
    _x = alt.X("month:T", title=None, axis=alt.Axis(format="%b %Y", tickCount=8))
    _y = alt.Y("kb_per_day:Q", title="Producción de petróleo crudo, miles de barriles por día", scale=alt.Scale(domain=[0, 1500]))
    _data = oil[["month", "source", "kb_per_day", "note_es"]].assign(label=oil["month"].map(corto))
    _data["source"] = _data["source"].replace({"OPEC secondary sources": "Fuentes secundarias de la OPEP"})
    _tip = [alt.Tooltip("label:N", title="Mes"), alt.Tooltip("source:N", title="Fuente"), alt.Tooltip("kb_per_day:Q", title="Miles de b/d", format=","),
            alt.Tooltip("note_es:N", title="Nota")]
    _color = alt.Scale(domain=["EIA", "Fuentes secundarias de la OPEP"], range=[T.series[0], T.series[1]])
    _eia = alt.Chart(_data[_data["source"] == "EIA"]).mark_line(strokeWidth=3, point=alt.OverlayMarkDef(size=35)).encode(
        x=_x, y=_y, color=alt.Color("source:N", title=None, scale=_color), tooltip=_tip
    )
    _opec = alt.Chart(_data[_data["source"] != "EIA"]).mark_point(filled=True, size=70, shape="diamond").encode(
        x=_x, y=_y, color=alt.Color("source:N", title=None, scale=_color), tooltip=_tip
    )
    _events = pd.DataFrame({"month": pd.to_datetime(["2019-01-28", "2019-03-07"]), "t": ["Sanciones de EE. UU.\na PDVSA", "Apagones"]})
    _rules = alt.Chart(_events).mark_rule(color=T.axis, strokeDash=[3, 3]).encode(x="month:T")
    # The two rules are five weeks apart: the sanctions label goes left of its rule, the blackout label right.
    _rule_text = alt.layer(
        *[
            alt.Chart(_events.iloc[[i]]).mark_text(align=a, baseline="top", dx=d, y=6, lineBreak="\n", fontSize=11, color=T.text_secondary).encode(
                x="month:T", text="t:N"
            )
            for i, a, d in [(0, "right", -4), (1, "left", 4)]
        ]
    )
    fig_oil = frame(
        _rules + _rule_text + _eia + _opec,
        "La producción de petróleo cayó más de una cuarta parte en dos meses",
        "Producción de petróleo crudo de Venezuela, de octubre de 2018 a diciembre de 2019, miles de barriles por día",
        height=300,
    )
    show(fig_oil, "EIA, datos internacionales (serie INTL.57-1-VEN-TBPD.M); Informes mensuales del mercado petrolero de la OPEP, abril a julio de 2019, cuadro 5-9")
    return (fig_oil,)


@app.cell
def _(mo, num, oil):
    _e = oil[oil["source"] == "EIA"].set_index("month")["kb_per_day"]
    _o = oil[oil["source"] != "EIA"].set_index("month")["kb_per_day"]
    _jan, _feb, _mar = (_e.loc[f"2019-0{m}-01"] for m in (1, 2, 3))
    _rest = _e.loc["2019-04-01":"2019-12-01"].max()
    mo.md(
        rf"""
    La producción petrolera ya venía cayendo antes del apagón. El 28 de enero de 2019 EE. UU. impuso sanciones a PDVSA, la petrolera estatal, y la producción bajó de {num(_jan)} miles de barriles por día en enero a {num(_feb)} en febrero (EIA). En marzo, el mes de los apagones, cayó a **{num(_mar)}**, {(1 - _mar / _feb) * 100:.0f}% menos que en febrero. El cálculo de la OPEP, elaborado con analistas y seguimiento de buques, muestra una caída más fuerte, de {num(_o.loc['2019-02-01'])} a {num(_o.loc['2019-03-01'])}, es decir, {(1 - _o.loc['2019-03-01'] / _o.loc['2019-02-01']) * 100:.0f}%.

    Bloomberg, con fuentes que no identificó, informó que la producción cayó por debajo de 600.000 barriles por día mientras duró el apagón y que fue de 890.000 en el mes completo ([MercoPress, que republicó a Bloomberg](https://en.mercopress.com/2019/04/06/blackouts-hit-venezuela-oil-output-and-clog-orinoco-basin-tar-oil-pipelines)). Durante el resto de 2019 la producción nunca superó {num(_rest)} miles de barriles por día (EIA), muy por debajo de enero.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. El camino de regreso
    """)


@app.cell
def _(LAST, at, gdp, mo):
    import math

    _now = at("Venezuela (IMF)", LAST)
    _g = gdp[(gdp["country"] == "VEN") & (gdp["measure"] == "growth_pct") & (gdp["year"] > LAST)].set_index("year")["value"]
    _proj = _now
    for _v in _g:
        _proj *= 1 + _v / 100
    _last_year, _last_rate = int(_g.index.max()), _g.iloc[-1]
    _years = math.log(100 / _proj) / math.log(1 + _last_rate / 100)
    _back = _last_year + math.ceil(_years)
    mo.md(
        rf"""
    La economía crece todos los años desde 2021. En {LAST} estaba en **{_now:.0f}%** de su tamaño de 2013 según las cifras del FMI. El FMI proyecta un crecimiento de {' y '.join(f"{f'{v:g}'.replace('.', ',')}% en {y}" for y, v in _g.items())}. Si el crecimiento se mantuviera en {f'{_last_rate:g}'.replace('.', ',')}% anual después de eso, la economía recuperaría su tamaño de 2013 hacia **{_back}**.

    Los cortes de luz no terminaron en 2019. El Comité de Afectados por los Apagones, un grupo ciudadano, contó 192.310 fallas eléctricas de enero a noviembre de 2022 ([El Diario](https://eldiario.com/2022/12/14/casi-200-000-fallas-electricas-se-han-registrado-en-venezuela-durante-el-ano-2022/)). En la encuesta de hogares ENCOVI 2025 de la Universidad Católica Andrés Bello, 39% de los hogares dijo tener apagones todos los días, de varias horas ([presentación de ENCOVI 2025](https://morfema.press/wp-content/uploads/2026/05/ENCOVI-2025_presentacion_UCAB-07-05-2026.pdf)).
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Resumen

    - Entre 2013 y 2020 la economía de Venezuela se redujo cerca de tres cuartas partes. EE. UU. perdió 26% en la Gran Depresión. Siria perdió 55% en el peor momento de su guerra civil.
    - Los casos de corrupción vinculados al Estado suman miles de millones de dólares. Los cuatro casos con declaraciones de culpabilidad son de 1.200 millones de dólares o menos. El mayor, PDVSA-Cripto, con un daño de 21.000 a 23.000 millones de dólares según la fiscalía, sigue en juicio.
    - La capacidad eléctrica instalada creció mientras la electricidad producida cayó más de un tercio. En marzo de 2019 la red falló durante una semana, la conectividad a internet cayó a 2% y la producción de petróleo bajó entre 21% y 28% en un mes.
    - Al ritmo que proyecta el FMI, la economía recupera su tamaño de 2013 hacia 2041.

    ## Qué vigilar

    - Las cifras de crecimiento del FMI y del Banco Central de Venezuela, y si el BCV publica cuentas nacionales completas, no solo tasas de crecimiento.
    - La sentencia del caso PDVSA-Cripto y la condena de Alex Saab en Miami.
    - Las fallas eléctricas que cuenta el Comité de Afectados por los Apagones y la inversión en las plantas termoeléctricas.
    """)


@app.cell
def _(ledger, mo):
    _casos = {
        "Odebrecht bribes in Venezuela": "Sobornos de Odebrecht en Venezuela",
        "Alex Saab, CLAP food contracts": "Alex Saab, contratos de alimentos CLAP",
        "Alejandro Andrade, national treasurer": "Alejandro Andrade, tesorero nacional",
        "Operation Money Flight (PDVSA funds)": "Operación Money Flight (fondos PDVSA)",
        "Banca Privada d'Andorra (PDVSA funds)": "Banca Privada d'Andorra (fondos PDVSA)",
        "Rafael Ramírez, former PDVSA head": "Rafael Ramírez, expresidente de PDVSA",
        "PDVSA-Cripto": "PDVSA-Cripto",
    }
    _estados = {"Guilty plea": "Declaración de culpabilidad", "Charged, no verdict": "Imputado, sin sentencia", "Government claim": "Acusación del gobierno"}
    _rows = "\n".join(
        f"| {_casos[r['case']]} | {str(r['amount_usd_bn']).replace('.', ',')} | {r['measures_es']} | {_estados[r['status']]}: {r['status_detail_es']} | [{r['source_name']}]({r['source_url']}) | {r['check_es']} |"
        for _, r in ledger.iterrows()
    )
    mo.accordion(
        {
            "Todos los casos de corrupción de esta historia": mo.md(
                "| Caso | Miles de millones de US\\$ | Qué mide | Situación | Fuente | Verificación |\n|---|---|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Fuentes y método": mo.md(
                r"""
    - **PIB:** Perspectivas de la Economía Mundial del FMI, crecimiento del PIB real (NGDP_RPCH), consultado en la API DataMapper del FMI el 30 de noviembre de 2026 y encadenado en un índice. Las cifras del FMI posteriores a 2025 son proyecciones. PIB real del Banco Mundial en dólares constantes de 2015 (NY.GDP.MKTP.KD) para Venezuela y Siria. PIB real de EE. UU. de la Oficina de Análisis Económico (BEA) vía FRED (GDPCA). Cada economía se fija en 100 en el último año antes de su colapso: Venezuela 2013, Estados Unidos 1929, Siria y Libia 2010, Yemen 2014, Ucrania 2021. El cuaderno se detiene con un error si el FMI y el Banco Mundial difieren en más de 3 puntos sobre Venezuela en 2020.
    - **No se usó:** las afirmaciones de una caída de 80% o 88% atribuidas al FMI (no se encontró ninguna serie del FMI que las dé) y una comparación por habitante en dólares corrientes (mezcla la inflación y los tipos de cambio con la caída).
    - **Casos de corrupción:** escritos a mano en `public/corruption_ledger.csv`, una fila por caso con la URL de la fuente, el pasaje citado y una nota de verificación. Los montos miden cosas distintas y no se suman. Las situaciones legales son las de noviembre de 2026. Se omitieron los casos sin un monto en dólares en una fuente primaria (Derwick Associates, el fraude del control de cambios).
    - **Puntuación de corrupción:** Índice de Percepción de la Corrupción de Transparencia Internacional, 2012-2024 de la copia de Our World in Data y 2025 de la página de Venezuela de Transparencia Internacional.
    - **Electricidad:** datos internacionales de la EIA: generación neta, generación hidroeléctrica y capacidad instalada. La potencia media es la generación anual dividida entre las horas del año. Es un promedio; la demanda máxima es mayor.
    - **Internet:** lecturas de NetBlocks tomadas de dos informes. Cuando un informe da solo un día o un número de horas después del inicio del 7 de marzo, la hora es aproximada, como se marca en `public/connectivity_march_2019.csv`.
    - **Petróleo:** producción mensual de crudo de la EIA, incluido el condensado de arrendamiento (una publicación, actualizada el 9 de noviembre de 2026), y las cifras de fuentes secundarias de la OPEP de sus informes mensuales de abril a julio de 2019, leídas en Internet Archive. La OPEP revisa los meses posteriores (marzo de 2019 pasó de 732 a 745), por eso cada valor indica de qué informe viene.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
