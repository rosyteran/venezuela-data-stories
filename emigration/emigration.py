import marimo

__generated_with = "0.26.0"
app = marimo.App()


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(LAST, SHARE, SHARE_YEAR, d, mo, w):
    mo.md(rf"""
    # The country that left

    *In 2014 the UN refugee agency counted {d.loc[2014, 'total']:,.0f} Venezuelans as refugees or asylum seekers abroad. In {LAST} it counts {d.loc[LAST, 'total'] / 1e6:.1f} million Venezuelans displaced abroad. In {SHARE_YEAR} they were about {SHARE:.0f}% of all Venezuelans. That year they sent home \${w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9:.1f} billion that year. This story follows the people who left.*

    [Leer en español](es/)
    """)


@app.cell
def _(F, LAST, REMIT_X, SHARE, SHARE_YEAR, d, tiles):
    tiles([
        (f"{d.loc[LAST, 'total'] / 1e6:.1f} million", f"Venezuelans displaced abroad in {LAST}, says the UN refugee agency"),
        (f"{SHARE:.0f}%", f"of all Venezuelans lived abroad in {SHARE_YEAR}, counting those displaced abroad"),
        (f"{REMIT_X:.0f} times", f"more money sent home in {SHARE_YEAR} than in 2014"),
        (f"{F.loc['returns_share_2025', 'value']:.0f}%", "of crossings at Venezuela's land borders in 2025 were people coming back"),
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
            .configure(background=T.surface, font="Helvetica Neue, Helvetica, Arial, sans-serif")
            .configure_view(stroke=None)
            .configure_axis(gridColor=T.grid, domainColor=T.axis, tickColor=T.axis, labelColor=T.text_secondary,
                            titleColor=T.text_secondary, labelFontSize=11, titleFontSize=11, titleFontWeight="normal")
            .configure_legend(orient="top", direction="horizontal", labelColor=T.text, titleColor=T.text_secondary,
                              labelFontSize=12, symbolStrokeWidth=3, labelLimit=0)
        )


    def show(chart, source):
        note = f'<span style="font-size:0.8em;color:{T.text_secondary}">Source: {source}. Hover or tap a bar or line for exact values.</span>'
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

    return T, alt, displaced, facts, frame, hosts, indicators, pd, reasons, show, tiles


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
    ## 1. A trickle, then a flood
    """)


@app.cell
def _(LAST, T, alt, d, frame, show):
    _names = {"refugees": "Refugees", "asylum_seekers": "Asylum seekers", "other_in_need_of_protection": "Other displaced abroad"}
    _d = d[list(_names)].reset_index().melt("year", var_name="kind", value_name="people")
    _d["kind"] = _d["kind"].map(_names)
    _d["stack"] = _d["kind"].map({k: i for i, k in enumerate(_names.values())})
    _d["label"] = _d["people"].map("{:,.0f}".format)
    _jump = int(d[d["other_in_need_of_protection"] > 0].index.min())
    _rule = alt.Chart({"values": [{"year": _jump, "text": f"{_jump}: UNHCR starts counting\nother displaced Venezuelans"}]}).mark_rule(
        color=T.text_secondary, strokeDash=[3, 3]).encode(x="year:Q")
    _note = alt.Chart({"values": [{"year": _jump, "y": d["total"].max() * 0.95, "text": f"{_jump}: UNHCR starts counting\nother displaced Venezuelans"}]}).mark_text(
        align="right", dx=-4, fontSize=11, color=T.text_secondary, lineBreak="\n").encode(x="year:Q", y="y:Q", text="text:N")
    fig_exodus = frame(
        alt.Chart(_d).mark_area().encode(
            x=alt.X("year:Q", title=None, axis=alt.Axis(format="d"), scale=alt.Scale(domain=[2000, LAST])),
            y=alt.Y("people:Q", title="People", stack=True, axis=alt.Axis(format="~s")),
            color=alt.Color("kind:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[1], T.series[2], T.series[0]])),
            order=alt.Order("stack:Q"),
            tooltip=[alt.Tooltip("year:Q", title="Year", format="d"), alt.Tooltip("kind:N", title="Group"), alt.Tooltip("label:N", title="People")],
        ) + _rule + _note,
        f"From {d.loc[2014, 'total']:,.0f} to {d.loc[LAST, 'total'] / 1e6:.1f} million in {LAST - 2014} years",
        f"Venezuelans displaced abroad, counted by the UN refugee agency (UNHCR), 2000 to {LAST}",
        height=300,
    )
    show(fig_exodus, "UNHCR Refugee Data Finder (api.unhcr.org), country of origin Venezuela")
    return (fig_exodus,)


@app.cell
def _(LAST, d, mo):
    _jump = int(d[d["other_in_need_of_protection"] > 0].index.min())
    # Yearly growth after the change in counting.
    _add = d["total"].diff().loc[_jump + 1:]
    _boom = _add.loc[: _add.idxmax() + 4]
    mo.md(
        rf"""
    For most of the 2000s, Venezuelans who sought protection abroad numbered in the thousands. In 2014 the UN refugee agency (UNHCR) counted {d.loc[2014, 'total']:,.0f}. By 2017 the number was {d.loc[2017, 'total']:,.0f}, almost all of them asylum seekers.

    Then the count jumped. Part of the jump is real and part is a change in counting. In {_jump} UNHCR's data start to include a third group, "other people in need of international protection", with {d.loc[_jump, 'other_in_need_of_protection']:,.0f} Venezuelans that year. The chart shows that group separately. Even without it, refugees and asylum seekers grew from {d.loc[2017, 'refugees'] + d.loc[2017, 'asylum_seekers']:,.0f} in 2017 to {d.loc[LAST, 'refugees'] + d.loc[LAST, 'asylum_seekers']:,.0f} in {LAST}.

    From {_boom.index.min()} to {_boom.index.max()} the total grew by {_boom.min() / 1e6:.1f} to {_boom.max() / 1e6:.1f} million people a year. Then growth slowed: {_add.loc[2024]:,.0f} more in 2024 and {_add.loc[2025]:,.0f} more in 2025.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 2. Why they left
    """)


@app.cell
def _(T, alt, frame, show, w):
    _names = {"gdp_per_capita_2015usd": "Income per person", "liberal_democracy_vdem": "Democracy (V-Dem)", "corruption_perceptions_score": "Clean government (Transparency International)"}
    _w = w.loc[2013:, list(_names)].dropna()
    _i = (_w / _w.loc[2013] * 100).reset_index().melt("year", var_name="measure", value_name="index")
    _raw = _w.reset_index().melt("year", var_name="measure", value_name="raw")
    _d = _i.merge(_raw, on=["year", "measure"])
    _fmt = {"gdp_per_capita_2015usd": "${:,.0f} (2015 dollars)", "liberal_democracy_vdem": "{:.3f} of 1", "corruption_perceptions_score": "{:.0f} of 100"}
    _d["value"] = [_fmt[m].format(v) for m, v in zip(_d["measure"], _d["raw"])]
    _d["measure"] = _d["measure"].map(_names)
    _last = int(_w.index.max())
    fig_decline = frame(
        alt.Chart(_d).mark_line(strokeWidth=2.5, point=True).encode(
            x=alt.X("year:Q", title=None, axis=alt.Axis(format="d")),
            y=alt.Y("index:Q", title="2013 = 100", scale=alt.Scale(domain=[0, 110])),
            color=alt.Color("measure:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[1], T.series[2]])),
            tooltip=[alt.Tooltip("year:Q", title="Year", format="d"), alt.Tooltip("measure:N", title="Measure"), alt.Tooltip("value:N", title="Value"), alt.Tooltip("index:Q", title="2013 = 100", format=".0f")],
        ),
        f"Income, democracy and clean government all fell after 2013",
        f"Three measures for Venezuela, 2013 to {_last}, each set to 100 in 2013. Lower is worse.",
        height=300,
    )
    show(fig_decline, "World Bank (GDP per person, constant 2015 dollars, NY.GDP.PCAP.KD); V-Dem liberal democracy index (via Our World in Data); Transparency International, Corruption Perceptions Index")
    return (fig_decline,)


@app.cell
def _(mo, w):
    _g = w["gdp_per_capita_2015usd"]
    _low = int(_g.loc[2013:].idxmin())
    mo.md(
        rf"""
    The people left a country that was failing in more than one way at once. Income per person, adjusted for inflation, fell from \${_g.loc[2013]:,.0f} in 2013 to \${_g.loc[_low]:,.0f} in {_low}, a loss of {(1 - _g.loc[_low] / _g.loc[2013]) * 100:.0f}% ([World Bank](https://data.worldbank.org/indicator/NY.GDP.PCAP.KD?locations=VE)). Over the same years V-Dem's index of liberal democracy fell from {w.loc[2013, 'liberal_democracy_vdem']:.3f} to {w.loc[2025, 'liberal_democracy_vdem']:.3f}, on a scale where 1 is the most democratic. Transparency International's corruption score fell from {w.loc[2013, 'corruption_perceptions_score']:.0f} to {w.loc[2025, 'corruption_perceptions_score']:.0f} out of 100, where 100 is very clean.

    These lines fall together, so the chart cannot say which one pushed people out. The two governance lines are also not fully independent: Transparency International's index uses V-Dem's data as one of its sources. Surveys that ask people why they left can say more.
    """
    )


@app.cell
def _(T, alt, frame, reasons, show):
    _names = {"work": "Work", "family_reunification": "Joining family", "other": "Other reasons"}
    _d = reasons[reasons["table"] == "series"].copy()
    _d["reason"] = _d["reason"].map(_names)
    _d["stack"] = _d["reason"].map({k: i for i, k in enumerate(_names.values())})
    _d["label"] = _d["pct"].map("{:.0f}%".format)
    _years = list(dict.fromkeys(_d["survey_year"]))
    # Checks: each survey year adds up to 100, give or take rounding.
    assert _d.groupby("survey_year")["pct"].sum().between(99, 101).all()
    fig_reasons = frame(
        alt.Chart(_d).mark_bar().encode(
            x=alt.X("survey_year:N", title=None, sort=_years, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("pct:Q", title="% of recent emigrants", stack="normalize", axis=alt.Axis(format="%")),
            color=alt.Color("reason:N", title=None, sort=list(_names.values()), scale=alt.Scale(domain=list(_names.values()), range=[T.series[0], T.series[1], T.axis])),
            order=alt.Order("stack:Q"),
            tooltip=[alt.Tooltip("survey_year:N", title="Survey"), alt.Tooltip("reason:N", title="Main reason"), alt.Tooltip("label:N", title="Share")],
        ),
        "Most left to find work",
        "Main reason for leaving of recent emigrants, as reported by the households they left behind, by survey year",
        height=280,
    )
    show(fig_reasons, "ENCOVI national household survey (UCAB), 2024 presentation, slide 33. No figure for 2022 in this series")
    return (fig_reasons,)


@app.cell
def _(F, mo, reasons):
    _s = reasons[reasons["table"] == "series"].pivot(index="survey_year", columns="reason", values="pct")
    _d21 = reasons[reasons["table"] == "detail"].set_index("reason")["pct"]
    _src21 = reasons.loc[reasons["table"] == "detail", "source_url"].iloc[0]
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    Every year ENCOVI, the national household survey run by the Universidad Católica Andrés Bello (UCAB), asks families in Venezuela about relatives who left and why. The answer barely changes. Work was the main reason for {_s['work'].min():.0f}% to {_s['work'].max():.0f}% of recent emigrants in every survey since 2017. In 2021, when the survey listed every reason separately, {_d21['work']:.0f}% left for work, {_d21['political']:.0f}% for political reasons and {_d21['insecurity']:.0f}% because of crime ([ENCOVI 2021]({_src21})). In the survey's own words: "{reasons['quote'].iloc[0]}" (job seeking was the main reason, even for people who had a job).

    Surveys of people at the border say the same. In Brazil in early 2018, the UN migration agency, IOM, found that {F.loc['brazil_2018_economic', 'value']:.0f}% of the Venezuelans it interviewed left "because of economic or labour reasons" and {F.loc['brazil_2018_food_health', 'value']:.0f}% because they could not get food or medical care ({_l('brazil_2018_economic', 'IOM')}).

    So the people did not say they fled the government. They said they fled an economy with no work and wages that bought nothing. That economy is the one the earlier stories in this series describe: oil money that was mismanaged and stolen, hyperinflation, and a central bank whose gold left the vault. The surveys measure the last step, not the cause behind it. They also have limits: ENCOVI asks the relatives who stayed, not the emigrants themselves, and it records one main reason per person.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 3. Where they went
    """)


@app.cell
def _(LAST, T, alt, frame, hosts, show):
    _top = hosts[hosts["year"] == LAST].nlargest(10, "total").copy()
    _top["country"] = _top["country"].replace({"United States of America": "United States", "Dominican Rep.": "Dominican Republic"})
    _top["label"] = _top["total"].map("{:,.0f}".format)
    _top["asylum"] = (_top["refugees"] + _top["asylum_seekers"]).map("{:,.0f}".format)
    _top["other"] = _top["other_in_need_of_protection"].map("{:,.0f}".format)
    fig_hosts = frame(
        alt.Chart(_top).mark_bar(color=T.series[0]).encode(
            y=alt.Y("country:N", title=None, sort="-x"),
            x=alt.X("total:Q", title="Venezuelans displaced in the country", axis=alt.Axis(format="~s")),
            tooltip=[alt.Tooltip("country:N", title="Country"), alt.Tooltip("label:N", title="Total"),
                     alt.Tooltip("asylum:N", title="Refugees and asylum seekers"), alt.Tooltip("other:N", title="Other displaced")],
        ),
        f"{_top.iloc[0]['country']} alone hosts {_top.iloc[0]['total'] / 1e6:.1f} million Venezuelans",
        f"The ten countries with the most displaced Venezuelans, {LAST}",
        height=300,
    )
    show(fig_hosts, "UNHCR Refugee Data Finder (api.unhcr.org). For the US and Spain UNHCR counts only refugees and asylum seekers")
    return (fig_hosts,)


@app.cell
def _(F, LAST, d, hosts, mo):
    _h = hosts[hosts["year"] == LAST].set_index("country")
    _top5 = _h.nlargest(5, "total")
    mo.md(
        rf"""
    Most Venezuelans did not go far. {', '.join(_top5.index[:-1])} and {_top5.index[-1]} together host {_top5['total'].sum() / 1e6:.1f} million, or {_top5['total'].sum() / d.loc[LAST, 'total'] * 100:.0f}% of all displaced Venezuelans. For Latin America these are the figures that host governments report to the UN-led regional platform, R4V, which counted {F.loc['r4v_lac_total', 'value'] / 1e6:.2f} million Venezuelans in the region in August 2026 ([R4V]({F.loc['r4v_lac_total', 'source_url']})).

    The United States and Spain are lower on this chart than they are in reality. UNHCR counts only refugees and asylum seekers there: {_h.loc['United States of America', 'total']:,.0f} in the US and {_h.loc['Spain', 'total']:,.0f} in Spain. Venezuelans living there on other visas, or with Temporary Protected Status in the US, are not in these numbers.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 4. The money that comes home
    """)


@app.cell
def _(SHARE_YEAR, T, alt, frame, show, w):
    _d = w.loc[2005:SHARE_YEAR, ["remittances_usd"]].dropna().reset_index()
    _d["millions"] = _d["remittances_usd"] / 1e6
    _d["label"] = _d["millions"].map("${:,.0f} million".format)
    fig_money = frame(
        alt.Chart(_d).mark_bar(color=T.series[1]).encode(
            x=alt.X("year:O", title=None, axis=alt.Axis(labelAngle=0, values=list(range(2005, SHARE_YEAR + 1, 5)))),
            y=alt.Y("millions:Q", title="Millions of US dollars"),
            tooltip=[alt.Tooltip("year:O", title="Year"), alt.Tooltip("label:N", title="Sent home")],
        ),
        f"Money sent home grew from ${w.loc[2014, 'remittances_usd'] / 1e6:,.0f} million to ${w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9:.1f} billion",
        f"Personal remittances received by Venezuela, 2005 to {SHARE_YEAR}, millions of US dollars",
        height=280,
    )
    show(fig_money, "World Bank, personal remittances received (BX.TRF.PWKR.CD.DT)")
    return (fig_money,)


@app.cell
def _(REMIT_X, SHARE_YEAR, indicators, mo, w):
    _r = w["remittances_usd"]
    _oil_src = indicators.loc[(indicators["measure"] == "oil_exports_usd") & (indicators["year"] == 2024), "source_url"].iloc[0]
    _first_bn = int(_r[_r >= 1e9].index.min())
    mo.md(
        rf"""
    The people who left kept paying for the people who stayed. In 2014 Venezuela received \${_r.loc[2014] / 1e6:,.0f} million in personal remittances, according to the World Bank. The figure passed \$1 billion in {_first_bn} and reached \${_r.loc[SHARE_YEAR] / 1e9:.1f} billion in {SHARE_YEAR}, {REMIT_X:.0f} times the 2014 amount. Spread over the {w.loc[SHARE_YEAR, 'population'] / 1e6:.1f} million people living in Venezuela, that is about \${_r.loc[SHARE_YEAR] / w.loc[SHARE_YEAR, 'population']:,.0f} a person a year, in a country where income per person was \${w.loc[SHARE_YEAR, 'gdp_per_capita_2015usd']:,.0f} (in 2015 dollars).

    Set against oil, the country's main export, the shift is stark. In 2014 money sent home was worth {_r.loc[2014] / w.loc[2014, 'oil_exports_usd'] * 100:.1f}% of the value of Venezuela's oil exports. In 2020, when oil exports fell to \${w.loc[2020, 'oil_exports_usd'] / 1e9:.1f} billion, it was {_r.loc[2020] / w.loc[2020, 'oil_exports_usd'] * 100:.0f}%. In 2024 it was {_r.loc[2024] / w.loc[2024, 'oil_exports_usd'] * 100:.0f}% ([OPEC]({_oil_src})). These shares use OPEC's latest figures. OPEC revises past years, sometimes by a lot, so they are approximate.

    The World Bank counts only money that its sources can see. Cash carried by hand and transfers through informal channels are not in it.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 5. What they built abroad
    """)


@app.cell
def _(F, T, alt, frame, pd, show):
    _groups = ["Venezuelan origin", "All US residents", "Other Hispanics"]
    _d = pd.DataFrame([
        {"degree": "Bachelor's degree or more", "group": g, "pct": F.loc[k, "value"]}
        for g, k in zip(_groups, ["bachelor_venezuelan", "bachelor_us_all", "bachelor_other_hispanic"])
    ] + [
        {"degree": "Graduate degree", "group": g, "pct": F.loc[k, "value"]}
        for g, k in zip(_groups, ["graduate_venezuelan", "graduate_us_all", "graduate_other_hispanic"])
    ])
    _d["label"] = _d["pct"].map("{:.0f}%".format)
    fig_degrees = frame(
        alt.Chart(_d).mark_bar().encode(
            y=alt.Y("group:N", title=None, sort=_groups),
            x=alt.X("pct:Q", title="% of adults", scale=alt.Scale(domain=[0, 60])),
            color=alt.Color("group:N", title=None, sort=_groups, scale=alt.Scale(domain=_groups, range=[T.series[0], T.series[2], T.axis]), legend=None),
            row=alt.Row("degree:N", title=None, sort=["Bachelor's degree or more", "Graduate degree"], header=alt.Header(labelAngle=0, labelOrient="top", labelAnchor="start", labelAlign="left", labelFontSize=12, labelColor=T.text)),
            tooltip=[alt.Tooltip("degree:N", title="Degree"), alt.Tooltip("group:N", title="Group"), alt.Tooltip("label:N", title="Share")],
        ).properties(width="container", height=90),
        "Roughly half of Venezuelans in the US have a college degree",
        "Share with a bachelor's degree or more, and with a graduate degree, 2024",
        height=None,
    )
    show(fig_degrees, "Pew Research Center, analysis of the US Census Bureau's 2024 American Community Survey. Venezuelan origin includes people born in the US")
    return (fig_degrees,)


@app.cell
def _(F, mo):
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    In the United States, Venezuelans are the fastest-growing Hispanic group in percentage terms. An estimated {F.loc['us_venezuelan_origin', 'value'] / 1e6:.1f} million people of Venezuelan origin lived there in 2024, {F.loc['us_growth_since_2019_pct', 'value']:.0f}% more than in 2019 ({_l('us_venezuelan_origin', 'Pew Research Center')}). Eight in ten were born outside the US, and {F.loc['us_florida', 'value']:,.0f} lived in Florida. Pew's figures include people born in the US with Venezuelan roots.

    They are among the best-educated groups in the country. {F.loc['bachelor_venezuelan', 'value']:.0f}% have at least a bachelor's degree, against {F.loc['bachelor_us_all', 'value']:.0f}% of all Americans and {F.loc['bachelor_other_hispanic', 'value']:.0f}% of other Hispanics.

    In Latin America the UN's migration agency, IOM, has tried to put a number on what the migrants add. It estimates that Venezuelan households spend more than \${F.loc['region_spending_usd', 'value'] / 1e9:.1f} billion every year on housing, food, education and health in the eight countries and territories it studied, from Colombia to Aruba, and that their tax payments come to about {F.loc['region_tax_share_pct', 'value']:.1f}% of all tax revenue in those countries ({_l('region_spending_usd', 'IOM')}). In Colombia, IOM put their "economic impact" at \${F.loc['colombia_impact_usd', 'value'] / 1e6:,.1f} million in 2022, almost {F.loc['colombia_tax_share_pct', 'value']:.0f}% of the country's tax revenue ({_l('colombia_impact_usd', 'IOM')}). Spending is not the same as a net gain: these figures do not subtract what host countries spend on services for migrants.
    """
    )


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 6. The turn
    """)


@app.cell
def _(F, T, alt, frame, pd, show):
    _d = pd.DataFrame([
        {"period": "End of 2024", "direction": "Leaving", "pct": F.loc["departures_share_2024", "value"]},
        {"period": "End of 2024", "direction": "Coming back", "pct": F.loc["returns_share_2024", "value"]},
        {"period": "2025", "direction": "Leaving", "pct": F.loc["departures_share_2025", "value"]},
        {"period": "2025", "direction": "Coming back", "pct": F.loc["returns_share_2025", "value"]},
    ])
    assert (_d.groupby("period")["pct"].sum() == 100).all()
    _d["label"] = _d["pct"].map("{:.0f}%".format)
    _bars = alt.Chart(_d).mark_bar().encode(
        y=alt.Y("period:N", title=None, sort=["End of 2024", "2025"]),
        x=alt.X("pct:Q", title="% of crossings at Venezuela's land borders", stack="zero", scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("direction:N", title=None, sort=["Leaving", "Coming back"], scale=alt.Scale(domain=["Leaving", "Coming back"], range=[T.series[0], T.series[1]])),
        order=alt.Order("direction:N", sort="descending"),
        tooltip=[alt.Tooltip("period:N", title="Period"), alt.Tooltip("direction:N", title="Direction"), alt.Tooltip("label:N", title="Share")],
    )
    _text = alt.Chart(_d).mark_text(align="right", dx=-6, color="white", fontWeight=600).encode(
        y=alt.Y("period:N", sort=["End of 2024", "2025"]), x=alt.X("pct:Q", stack="zero"), text="label:N", order=alt.Order("direction:N", sort="descending"),
    )
    fig_turn = frame(
        _bars + _text,
        "In 2025 more crossed back in than out",
        "Direction of people crossing Venezuela's land borders, as counted by IOM",
        height=140,
    )
    show(fig_turn, "IOM, Displacement Tracking Matrix, quoted in IOM's Venezuela Crisis Response Plan 2026")
    return (fig_turn,)


@app.cell
def _(F, LAST, d, mo):
    _l = lambda k, t: f"[{t}]({F.loc[k, 'source_url']})"
    mo.md(
        rf"""
    For a decade the border was mostly a way out. That changed in 2025. At the end of 2024, {F.loc['departures_share_2024', 'value']:.0f}% of the people IOM counted crossing Venezuela's land borders were leaving. In 2025, {F.loc['returns_share_2025', 'value']:.0f}% were coming back ({_l('returns_share_2025', 'IOM')}). IOM links the shift to US policy, above all the end of the 2023 Temporary Protected Status designation for Venezuelans, which took effect in April 2025, and to deportations from the US. "{F.loc['us_tps_ended', 'quote']}," Pew notes ({_l('us_tps_ended', 'Pew Research Center')}).

    The count of Venezuelans abroad has almost stopped growing. UNHCR's total rose by {d['total'].diff().loc[2025]:,.0f} in 2025, after rising by an average of {d['total'].diff().loc[2019:2023].mean() / 1e6:.1f} million a year from 2019 to 2023. R4V warns that its own figures "may be revised downward in light of indications that spontaneous returns are" taking place ({_l('r4v_revision_warning', 'R4V')}).

    These numbers count crossings, not people. A Venezuelan who crosses into Colombia to shop and comes back the same week is counted twice. They show the direction of the flow, not how many have come home to stay. No source used here measures returns after the capture of Nicolás Maduro in January 2026.
    """
    )


@app.cell(hide_code=True)
def _(F, LAST, REMIT_X, SHARE, SHARE_YEAR, d, hosts, mo, reasons, w):
    _s = reasons[reasons["table"] == "series"].pivot(index="survey_year", columns="reason", values="pct")
    _d21 = reasons[reasons["table"] == "detail"].set_index("reason")["pct"]
    _col = hosts[(hosts["year"] == LAST) & (hosts["country"] == "Colombia")]["total"].iloc[0]
    mo.md(
        rf"""
    ## Summary

    - The UN refugee agency counted {d.loc[2014, 'total']:,.0f} Venezuelans displaced abroad in 2014 and {d.loc[LAST, 'total'] / 1e6:.1f} million in {LAST}. In {SHARE_YEAR} they were about {SHARE:.0f}% of all Venezuelans. Part of the jump in 2018 is a change in how UNHCR counts.
    - Income per person, democracy and clean government all fell over the same years. Asked for one main reason, families say {_s['work'].min():.0f}% to {_s['work'].max():.0f}% of emigrants left to find work. In the 2021 survey, political reasons were {_d21['political']:.0f}% and crime {_d21['insecurity']:.0f}%.
    - Most went to neighbouring countries. Colombia alone hosts {_col / 1e6:.2f} million Venezuelans, and R4V counts {F.loc['r4v_lac_total', 'value'] / 1e6:.2f} million in Latin America and the Caribbean.
    - Money sent home grew {REMIT_X:.0f} times between 2014 and {SHARE_YEAR}, to \${w.loc[SHARE_YEAR, 'remittances_usd'] / 1e9:.1f} billion.
    - In the US, {F.loc['bachelor_venezuelan', 'value']:.0f}% of people of Venezuelan origin have a bachelor's degree or more. In eight countries and territories of Latin America and the Caribbean, IOM estimates their households spend \${F.loc['region_spending_usd', 'value'] / 1e9:.1f} billion a year.
    - In 2025, {F.loc['returns_share_2025', 'value']:.0f}% of land border crossings were people coming back.

    ## Signals to watch

    - R4V's next population updates, and whether the figures are revised down for returns.
    - IOM's border counts for 2026, after Maduro's capture.
    - The World Bank's remittance figure for 2026.
    - Court rulings and US policy on Venezuelans who had Temporary Protected Status.
    """
    )


@app.cell
def _(facts, mo, reasons):
    _rows = "\n".join(
        f"| {r['id']} | {r['value']:,.10g} {r['unit']} ({r['year']}) | [{r['source_name']}]({r['source_url']}) | \"{r['quote']}\" |"
        for _, r in facts.iterrows()
    )
    _rrows = "\n".join(
        f"| {r['survey_year']} | {r['reason']} | {r['pct']:.0f}% | [{r['source_name']}]({r['source_url']}) |"
        for _, r in reasons.iterrows()
    )
    mo.accordion(
        {
            "Figures typed in by hand, with their sources": mo.md(
                "| Figure | Value | Source | Quoted passage |\n|---|---|---|---|\n" + _rows.replace("$", "\\$")
            ),
            "Survey answers: main reason for leaving": mo.md(
                "| Survey | Reason | Share | Source |\n|---|---|---|---|\n" + _rrows
            ),
            "Sources and method": mo.md(
                r"""
    - **Venezuelans displaced abroad:** UNHCR Refugee Data Finder (api.unhcr.org), country of origin Venezuela, downloaded on 30 November 2026: refugees, asylum seekers and "other people in need of international protection", a group that appears in UNHCR's data for Venezuela from 2018. The total does not include Venezuelans who moved abroad with ordinary visas or other status. The figure for the latest year is UNHCR's latest release.
    - **Host countries:** the same UNHCR data by country of asylum. For Latin American countries these match the figures host governments report to R4V. For the US and Spain UNHCR counts only refugees and asylum seekers.
    - **Share of Venezuelans abroad:** those displaced abroad divided by the World Bank population (people living in Venezuela, SP.POP.TOTL) plus those displaced abroad.
    - **Remittances, population and income per person:** World Bank, BX.TRF.PWKR.CD.DT, SP.POP.TOTL and NY.GDP.PCAP.KD (constant 2015 US dollars).
    - **Democracy and corruption:** V-Dem liberal democracy index (V-Dem 2026, downloaded via Our World in Data) and Transparency International's Corruption Perceptions Index. The CPI uses V-Dem's data as one of its sources, so the two are not independent measures.
    - **Oil exports:** OPEC Annual Statistical Bulletin, Table 2.5, value of petroleum exports. OPEC revises past years; the story uses the latest edition that covers each year (2019, 2023 or 2025).
    - **Reasons for leaving:** ENCOVI (UCAB) presentations, read from the published slides. The numbers come from chart labels, and the three groups add up to 100 (give or take rounding) in every year. IOM's Brazil survey (January-March 2018) interviewed more than 3,500 people.
    - **Not used:** reports of 2026 border counts from secondary press, and estimates of 8-9 million Venezuelans abroad, which no primary source in this story supports.
    """
            ),
        }
    )


if __name__ == "__main__":
    app.run()
