# Prose review: wage-vs-basket

File: `data-stories/wage-vs-basket/wage-vs-basket.py` (line numbers refer to this file; only reader-facing text reviewed; facts not re-verified).

**Verdict: revise before the next publish.** The story is strong: the hook works, all four chart titles state a takeaway, and the sentences are mostly short. One sentence contradicts the method (BLOCKER). The rest is jargon ordering, mobile wording, unsourced numbers in the bonus section, an overlong accordion, and production-history residue in the caveats.

Severity: **BLOCKER** = the text contradicts the method or a number traces to nothing. **WARNING** = likely rework; fix, not blocking. **OBS** = worth noting.

Counts: 1 BLOCKER, 10 WARNING, 11 OBS.

---

## BLOCKER

**B1. `:166` Says no exchange rate is used; the method uses one for most months from 2022.**
Contradicts `:425` and the code at `:71-72` (basket converted at the official rate when CENDAS gave only dollars). Confidence: high.
Replace "Both are in bolívares, so the count needs no exchange rate." with:
> Where CENDAS gave a bolívar figure, both are in bolívares and the count needs no exchange rate. Where it gave only dollars (most months from 2022), the wage is converted at the official rate.

(Also put the one-line gloss of "official rate" here, its first use: **[input wanted: one-line definition of "official rate" for section 1; the current gloss sits at `:226`]**.)

---

## WARNING

**W1. `:154` (with `:136`, `:150`) "Base wage" is used from the first stat but defined only in the accordion (`:423`); "the difference matters" is an importance announcement.** Confidence: high.
Replace `:154` with:
> The base wage is the legal minimum wage. No worker lives on it alone. Since 2022 the government has frozen the wage and paid bonuses instead. This story shows both, because bonuses do not count toward severance or holiday pay.

**W2. `:98`, `:156` "Hover" does not work on phones, and the instruction is repeated under every chart and again in the intro.** Confidence: high.
`:98`: "Hover for exact values." becomes "Hover or tap for exact values." Delete `:156` ("Hover over any chart to read the exact values.").

**W3. `:137`, `:185`, `:212` "Bs", "5 zeros cut" and "currency cut" appear with no gloss in the body.** The explanation exists only in the accordion (`:427`). Confidence: high.
- `:137`: "the base wage (Bs 130) in dollars" becomes "the base wage, Bs 130 (bolívares), in dollars".
- `:185`: "Aug 2018: 5 zeros cut" becomes "Aug 2018: 5 zeros removed from the bolívar".
- `:212`: "before the August 2018 currency cut" becomes "before the August 2018 cut of five zeros from the bolívar".

**W4. `:216`, `:308`, `:341`, `:343` One thing, three names: "economic war" bonus, "war bonus", "Public-sector bonus"; "food bonus" is glossed as "cestaticket" only in a legend (`:309`) and the accordion; "incomes" is never defined.** Confidence: high.
- `:216`: "the food bonus (from November 2015; earlier amounts could not be sourced)" becomes "the food bonus (cestaticket; from November 2015, earlier amounts could not be sourced)". Then "monthly incomes" becomes "monthly incomes (wage plus all bonuses)".
- `:308`/`:310` legend: "Public-sector bonus" becomes "Economic war bonus (public sector)".
- `:341`: "food bonus plus war bonus" becomes "food bonus plus economic war bonus".
- `:343`: "the largest one, the "economic war" bonus" becomes "the largest one, the economic war bonus".

**W5. `:341`, `:343` Step amounts and three claims carry no named source in the text.** Confidence: high.
- The step amounts and dates ($70 ... $240) have no inline source. The accordion says only the 2023 step is in the Gaceta Oficial.
- "retirees and pensioners", "private employers are only urged to match", and "can be cut at any time" have no citation. The two links sit before them or attach to a different sentence.
- `:341` fix: end with "(one source URL per row in `public/minimum_wage.csv`)".
- Split the long `:341` sentence: "It shrinks to almost nothing. The package of food bonus plus economic war bonus grows in steps: \$70 a month in May 2023, \$100 in February 2024, \$130 in May 2024, \$160 in May 2025, \$190 in March 2026 and \$240, announced on 30 April 2026."
- `:343` replacement (also removes the filler "The bonuses matter for more than their size." and the "not X, Y" pair):
> Bonuses are announced, not written into the wage **[source wanted: that they can be cut at any time]**. They do not count when severance pay (prestaciones sociales) or holiday pay is calculated ([La Patilla](https://lapatilla.com/2026/05/01/salarios-congelados-y-bonos-devaluados-trabajadores-seguiran-calentando-las-calles/), [Bloomberg Línea](https://www.bloomberglinea.com/latinoamerica/venezuela/como-se-pagara-el-salario-minimo-2026-en-venezuela-aumento-funcionara-con-bonos/)). The largest one, the economic war bonus, goes to public-sector workers, with smaller amounts for retirees and pensioners **[source wanted]**. The decrees set the food bonus for public and private workers alike ([Gaceta Oficial 6.746](https://impactovecdn.eleco.com.ar/media/2023/05/645028665-GOE-6-746-Decreto-Ingreso-Mi-nimo-Mensual.pdf)). Private employers are only urged to match the war bonus **[source wanted]**.

**W6. `:404` "From 2016 to 2021 ... most lost half their dollar value" outruns the evidence.** Chart 2 starts at the first raise after February 2018 (`:226`, `:236`). "Hyperinflation" and "every raise" have no source. Confidence: medium; the author must confirm the pre-2018 claim.
Replace with:
> The fall had two stages. From 2016 to 2021, hyperinflation **[source wanted]** outran every raise. The government decreed raises every few months, and after February 2018 most lost half their dollar value before the next one. From 2022, the government stopped raising the wage at all. It froze it at Bs 130 and paid bonuses in dollars instead.

**W7. `:345`, `:347`, `:390` "Your month's pay" and "a month of work" mislead.** The data is the minimum wage, not the reader's pay, and the chart shows two bars (base 9 minutes, with bonuses about 10 days) while the title speaks of one. Confidence: medium.
- `:345`: "Your month's pay, in days of food" becomes "A month's minimum pay, in days of food".
- `:347`: "a month's pay covered" becomes "a month of minimum pay covered".
- `:390`: "a month of work fed a family for" becomes "a month on the base wage fed a family for". This keeps the hook echo and says which bar.

**W8. `:394` "high confidence" is unexplained.** Readers do not know what is rated or what the levels mean. Confidence: medium.
Replace "{confidence} confidence)" with "confidence flag for this row: {confidence})". **[input wanted: one line in the accordion defining the flag levels]**

**W9. `:416-433` The accordion is too long and repeats the body.** About 750 words in 8 bold-lead bullets, each a paragraph (a banned pattern: bullets that need headings are subsections). Confidence: high.
- Repeats of the body: base wage and bonus definitions (`:423` repeats `:154`, `:216`, `:297`); severance sourcing (`:428` repeats `:343`); "no report May-Dec 2025" appears at `:412` and `:424`.
- Fix: three headed groups (Sources, Method and checks, Open items). Delete the first three sentences of `:423` once W1 puts the definition in the body. Keep only "'Wage plus bonuses' is the most a minimum-wage worker could receive, not what a typical private-sector worker gets." Fold `:428` into W5's paragraph, including "No source found says whether they count toward pensions."
- `:425` has a sentence of about 40 words (hard maximum 35). Replace "In October 2020 it kept the old wage (Bs 400,000), because the raise to Bs 1,200,000 was paid without a published decree; this story counts the raise from October 2020, when it applied retroactively (some reports date it 1 November)." with:
> In October 2020 CENDAS kept the old wage (Bs 400,000), because the raise to Bs 1,200,000 was paid without a published decree. This story counts the raise from October 2020, when it applied retroactively. Some reports date it 1 November.

**W10. `:422`, `:424` Production and delivery history in prose.** "were removed in the fact check", "An earlier version used ... it was replaced". Confidence: high.
- `:422`: "The food bonus amounts before November 2015 were removed in the fact check because no source states them, so "wage plus bonuses" starts then." becomes "No source states the food bonus amounts before November 2015, so "wage plus bonuses" starts then."
- `:424`: delete "An earlier version used a February 2018 figure that turned out to come from CENDA, a different organisation; it was replaced." If the reader needs it, use: "No figure from CENDA, a different organisation, is used."

**W11. `:216`, `:406` "Keep a worker in sight of the basket. They do not reach it." and "brought pay back into sight of the basket, but not to it".** An antithesis and a vague metaphor, stated twice; the number in the chart title already says it. Confidence: high.
- `:216`: "Bonuses keep a worker in sight of the basket. They do not reach it." becomes "Bonuses raise pay but do not cover the basket."
- `:406`: "The bonuses brought pay back into sight of the basket, but not to it: with every bonus," becomes "Bonuses raised pay but not to the basket's cost: with every bonus,".

---

## OBS

**O1. Hook and intro (`:150-152`).**
- "Every month, ... prices" implies a monthly series, but the story has one value for 2012, a few a year to 2021, and a gap in 2025 (`:424`). Suggested: "CENDAS-FVM prices the food a family of five needs each month." then the accordion's coverage sentence in a short note.
- "the teachers' federation's research centre, CENDAS-FVM" stacks possessives. Suggested: "CENDAS-FVM, the research centre of the teachers' federation, prices ...".
- `:152` "minutes of food" does not say the basis is a 30-day month (only `:391` does). Suggested: "a month's base minimum wage paid for about **N minutes** of the family's 30-day food basket." Confidence: medium.

**O2. Hardcoded figures can drift from the computed ones.** The title (`:17`, "nine minutes"), heading (`:164`, "five thousand") and conclusion (`:402-406`, "a third", "October 2026", "2013") are typed while the stats and chart titles are computed. The hook says 2012 (`:150`) and the conclusion says 2013 (`:402`). The title states the base wage alone, which `:152` clarifies. Make them f-strings or add a check. Confidence: medium.

**O3. Sections 1-3 open with method, not conclusion (`:166`, `:226`, `:297`).** The chart title holds the takeaway, but the intro paragraph could lead with it. Example for `:226`: begin with "Most raises lost value fast." and move "Each dot is a decree." to the end (already last). Example for `:166`: begin "Food prices outran the wage from 2015." Confidence: medium.

**O4. `:226`, `:257`, `:426` Official rate and log scale.** The "official rate" gloss comes at `:226`, after its first use (see B1). "far below what dollars cost in the street" and "The street rate was higher" have no number or source; "in the street" should be "on the street". The log scale is explained only at `:166`; chart 2 repeats "(log scale)" with no gloss. Suggested for `:257` subtitle: add "each gridline is ten times the one below". Confidence: medium.

**O5. Source notes (`:202`, `:274`, `:334`).** "(see the sources)" does not name where. Suggested: "(see Sources and caveats below)". "FRED DEXVZUS via vzdata" is unexpanded. Suggested: "FRED (Federal Reserve Economic Data) series DEXVZUS, via venezuela-in-data". Confidence: high.

**O6. Tooltips and colour words.**
- `:246` shows ISO codes, "Bs 130.00 (VED)". Suggested: map VEF to "bolívar fuerte", VES to "bolívar soberano", VED to "bolívar digital", as in `:427`.
- `:214`, `:216`, `:271`, `:341` name colours ("blue line", "orange line", "Orange dots", "blue sliver"). This fails for colour-blind readers and when the theme changes. Suggested: "the Base wage only line", "the Wage plus bonuses line", "Dots mark decrees", "the Base wage sliver". Confidence: medium.

**O7. Subtitle fragments.** `:199` ends "Log scale" (the axis title already says it): drop it. `:271` "..., daily. Orange dots: decrees" becomes "..., by day. Dots mark wage decrees." `:391` "The basket feeds a family of five" becomes "The basket is the monthly cost of food for a family of five." Confidence: medium.

**O8. Stat labels (`:135-138`) are long for four columns on a phone.** Suggested: "minimum wages per month of food, {first} → {latest}"; "of a family's food paid for by a month's base wage, {latest}". Confidence: low (layout wraps unseen).

**O9. `:408-412` Heading "What to watch next" is a promise heading.** Suggested "Signals to watch". The third bullet is a data gap that already sits in the accordion, so cut it to "The CENDAS basket report; none was found for May to December 2025, and reports resume with January 2026." Confidence: medium.

**O10. `:285-287` "The last raise" is ambiguous** because the bonus steps are also called raises (`:297`). Suggested: "The last base-wage raise". "today's official rate" is the latest rate in the series, which may lag. Suggested: "At the latest official rate in the data". "Most did not last." is typed and not tied to the "X of Y" in the chart title. Confidence: medium.

**O11. `:402` "could feed a family of five with a little over two months' pay" reads ambiguously.** Suggested: "a minimum-wage worker could feed a family of five for a month with a little over two months' pay". Confidence: medium.

**O12. `:185` Event label "Mar 2022: base wage frozen at Bs 130" is long for a phone-width chart.** Suggested: "Mar 2022: wage frozen at Bs 130". Confidence: low.

---

## What is good

- The title and subtitle make a strong hook, and the "race" metaphor returns in the conclusion heading.
- All four chart titles state a takeaway, and chart 1 and chart 3 put the number in the title.
- The log scale is explained in plain words at first use (`:166`).
- Sentences are short, there are no dashes, and headings are sentence case.
- The accordion openly lists limits and open items: no ready-made series, uneven coverage, the 2025 gap, and the unresolved dates.
- The "Fact check (29 November 2026)" line dates the claim once, next to it.
- The cestaticket/severance point is sourced with named outlets and a Gaceta number.

Not checked: the rendered live page, the computed values, the CSV `notes` text shown under chart 4, and the research-notes link.
