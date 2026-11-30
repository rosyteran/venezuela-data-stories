# Prose review: bolivar-14-zeros.py

File: data-stories/bolivar-14-zeros/bolivar-14-zeros.py
Scope: reader-facing text only (mo.md, mo.stat, frame titles/subtitles, show() notes, tooltips, UI labels, accordions). Code and comments ignored. Facts not re-verified.

Severity key. **BLOCKER**: cannot publish as is (claim traces to nothing, or the page contradicts itself). **WARNING**: likely rework, fix but not blocking. **OBS**: worth noting.

## Verdict

REWORK BEFORE NEXT PUBLISH. The structure is strong: the title hook, the stat row, the "conclusion first" chapter openers and the dynamic chart titles in section 4 work well. Two defects need fixing now: the sources note contradicts the wage table, and several 2018 numbers in the first accordion have no named source. The main readability gaps are that the first screen never says what "removing zeros" means, key jargon is never defined, and the wage table and migration bullet are hard to read on a phone.

Counts: 2 BLOCKER, 16 WARNING, 14 OBS. No em dashes, en dashes, " -- ", or banned filler words found.

---

## BLOCKER

### B1. L664: "Every dollar value here uses the official rate" is contradicted by the page
Defect: L225 uses the street rate ($2.42), L551 uses the parallel rate (about $6), and L549 does not state the rate, so the claim is false as written.
Replace L664 with:
`**Official rate.** Dollar values in the charts and the savings calculator use the official rate. Until 2018 the government fixed it, and the street rate was much higher, so these figures understate how fast bolívares lost value before 2018. Other dollar figures state which rate they use.`
(Check L549 and add its rate; the table says "about Bs. 27,000 per dollar" without saying official or parallel.)
Confidence: high.

### B2. L221-225: numbers with no named source
Defect: these figures name no source: "2.15 Bs.F per dollar" (L221), "about 60 per dollar" and "1 Petro = 3,600 Bs.S" (L222), "about $0.52 at the official rate" in March 2021 and "By 2016 notes of Bs. 20 and below cost more to print than they were worth ... planeload" (L225). The only attribution is "secondary press", which names nothing.
Replace the last sentence of L225 ("These printing figures come from secondary press. See the research notes before you reuse them.") and add sources:
`[source wanted: official rate of 2.15 Bs.F per dollar, 2008] [source wanted: 60 per dollar and 3,600 Bs.S per Petro, 2018] [source wanted: $0.52 for the Bs.S 1,000,000 note, March 2021] [source wanted: 2016 printing costs and imported banknotes]`
Fallback if no source exists: cut the figure. "My calculation" at L221 is acceptable once its inputs (2.15) are sourced.
Confidence: high that the sources are missing from the page; medium that they exist in the research notes.

---

## WARNING

### W1. L19 and L163: the first screen never says what "removing zeros" means
Defect: the subtitle says Venezuela "erased its currency", which is wrong (it cut zeros), and nothing before the collapsed accordion (L215) says that removing three zeros turns 1,000 old bolívares into 1 new bolívar.
Replace L19:
`*How Venezuela cut zeros from its currency three times, and why they kept coming back. A data story, 2007-2026.*`
Replace the opening of L163:
`Venezuela's government removed zeros from the currency three times, in 2008, 2018 and 2021 (economists call this a redenomination). Removing three zeros turns 1,000 old bolívares into 1 new bolívar. In all, **14 zeros** came off.`
Then keep the existing second sentence (see W2 for its change).
Confidence: high.

### W2. L163, L338, L640, L642, L570: causal and inequality claims with no named source
Defect: "because the government kept paying its bills by printing money" is stated as fact in the hook and conclusions, but L631 itself calls it "this story's reading"; "the collapse also widened inequality" (L642) and "People with dollars ... got by" (L570) cite nothing.
Replace in L163: "...and each time inflation brought the zeros back. In this story's reading, the cause was a government paying its bills by printing money. **[source wanted: central bank financing of government spending]**"
Replace L642 last sentence: "People with access to dollars got by. **[source wanted: inequality claim]**"
Also use one actor throughout: L163 and L640 say "the government", L338 says "the central bank". Pick one, or say "the government and the central bank".
Confidence: high on missing source; medium on the exact fix (needs the author).

### W3. L231: the page will print "1e+14"
Defect: `{factor_today:.0e}` renders as `1e+14`, which non-economists cannot read.
Replace the sentence:
`one bolívar today equals 100 trillion (10<sup>14</sup>) bolívares of 2007.`
(Remove the `{factor_today:.0e}` and parenthetical "(100 trillion)".) Also L231: "if any of these checks fails" should be "fail".
Confidence: high.

### W4. L294-296, L328: the February 2018 jump is unexplained, and "DICOM" is never explained for readers
Defect: DICOM appears only in a code comment (L294). The chart labels a jump, and the text never says why it happens.
Replace L328 (the second paragraph):
`The official rate understates the collapse. Until February 2018 the government fixed the official rate, and the fixed rate hid most of the fall. In February 2018 the official series switched to the rate of a government auction system (DICOM), which is why the line jumps. The parallel (street) rate was much higher, so the real collapse started years before this line shows it.`
Also L296 label has no unit and uses a different unit from the axis. Add "bolívares fuertes per dollar".
Confidence: high (the author's own comment is the source).

### W5. Jargon undefined at first use
Defect: these terms reach the reader without a gloss. Proposed fixes, in order of appearance:
- L205 "redenomination decrees": replace with `Venezuelan currency decrees (dates as used by vzdata)`. Same at L319 ("dates from Venezuelan law") and L611 ("Zeros removed through redenominations" -> "Zeros removed from the currency"). The term is defined once in W1.
- L222, L404 "devalued": L404 -> "The next day the government devalued the new currency, cutting its official value by about 95%, to **59.85** per dollar."
- L444 "IMF": `Dashed: projection by the International Monetary Fund (IMF)`.
- L651 "BCV": `Monthly inflation from the central bank (BCV)`. L665 then keeps "BCV" without re-defining.
- L215-225 "Bs.F", "Bs.S", "Bs.": add under the table `Bs.F is the bolívar fuerte and Bs.S the bolívar soberano. **[input wanted: what "Bs." alone means in 2017 and 2021 entries]**`
- L219 "Gaceta Oficial": `Gaceta Oficial (the official gazette)`.
- L444 "log scale": `Average consumer price inflation, % a year (log scale: each step is 10 times the one above). Dashed: projection by the International Monetary Fund (IMF)`. L317 uses "(log scale)" under a heading that already explains 1,000 times steps (L243), which is fine.
- "street rate" (L225, L664), "parallel rate" (L551), "street (parallel)" (L328): pick "parallel rate" and say "(also called the street rate)" once at L328.
- "vzdata" (L205, L319, L396, L447, L537): never explained to readers. At L662 write "venezuela-in-data" and `vzdata` as the same thing once, or spell out in the first source note: `vzdata (the author's Python package, venezuela-in-data)`.
Confidence: high for redenomination, devalued, IMF, BCV; medium for the rest.

### W6. L404: the 2018 paragraph is too dense and uses two measuring bases
Defect: 8 sentences, three bases ("from the rate on the day of the cut", "from the devalued rate"), and the numbers 248,210, 2.48, 59.85, 3.7 and 4.8 have no source in the paragraph (only the Bloomberg link for the devaluation).
Replace with, keeping all content:
`The 2018 cut was undone in two stages. On the day of the cut, the old rate of 248,210 bolívares per dollar became **2.48** sovereign bolívares. The next day the government devalued the new currency, cutting its official value by about 95%, to **59.85** per dollar. That devaluation alone brought back {back_2018_2weeks:.1f} zeros within two weeks ([Bloomberg, 18 Aug 2018](...)).

Inflation did the rest. Counted from the rate on the day of the cut, all five zeros were back in **{undone[2018]['day']} days**. On {undone[2018]['date']:%d %B %Y} a dollar cost {...:,.0f} sovereign bolívares, more than the 248,210 bolívares fuertes of the day before the cut. Counted from the devalued rate of 59.85, about 3.7 zeros were back after two years and about 4.8 by September 2021, just before the next cut (FRED data, chart above).`
Confidence: high on the density; medium on naming FRED (the chart note names it).

### W7. L626, L644: "after inflation was brought under control" contradicts the Brazil bullet
Defect: L629 says Brazil introduced the URV "alongside a fiscal clean-up" and that monthly inflation fell "from 48% in June 1994 to 1.9% in August", which straddles the July launch of the new currency, so Brazil did not cut zeros after inflation was under control. L644 repeats the claim, and L644 adds "their new currencies held their value" with no source for Brazil (L628 says only Turkey's lira "kept its value for years", also unsourced).
Replace L626: `Turkey and Brazil removed zeros together with, or after, a plan to bring inflation under control:`
Replace L644: `Turkey and Brazil paired the cut with a plan to bring inflation under control. **[source wanted: that both new currencies held their value]**`
Confidence: medium (depends on dates the author knows).

### W8. L566: heading is contradicted by the numbers beneath it
Defect: "People stopped using the bolívar" while the paragraph shows foreign-currency share falling from 66% (2021) to 53% (2023) to 45% (2024).
Replace: `### Foreign currency took a large share of payments`
Confidence: high.

### W9. L547-554: the wage table is a phone-width problem
Defect: 4 columns and cells over 40 words (L552) force sideways scrolling or letter-stacked columns on a phone.
Replace the table with a list, one entry per row, keeping all content and links:
`- Sep 2017: Bs. 150,000 a month, one motorcycle messenger's pay (not the minimum wage), about $5.55, at about Bs. 27,000 per dollar ([Caracas Chronicles](...)).`
`- Sep 2018, after the 2018 cut: Bs.S 1,800 a month, about $28-30 (official rate) ([Bloomberg](...)).`
`- Jan 2019: Bs.S 18,000 minimum wage, about $6 (parallel rate) ([UPI](...)).`
`- Jun 2021, before the 2021 cut: Bs.S 10,000,000 "integral" minimum income (7,000,000 wage + 3,000,000 food bonus), about $3.30-3.54 depending on the rate ([Caracas Chronicles](...); [EFE via Chilevisión](...)).`
`- Mar 2022 to today: Bs. 130 base wage, frozen, about $30 then and under $0.50 in Apr 2026 ([Rio Times](...)).`
`- From 30 Apr 2026: "integral" minimum income, paid as bonuses (base wage still Bs. 130), $240, up from about $190 ([El Diario](...); [Infobae](...)).`
Same issue on a smaller scale: the L215-217 decree table's third cell is 30 words; move its parenthetical under the table.
Confidence: high.

### W10. L635: first migration bullet is 110 words with two competing totals
Defect: 5 sentences, a 7.9 million and a 7.73 million figure in the same sentence, "US\$" while the rest of the page uses "$".
Replace:
`- Venezuela's is the largest displacement crisis in the Americas. About **7.9 million** Venezuelans live abroad ([UNHCR Global Appeal 2026, PDF](...)). More than 6.9 million of them are in 17 Latin American and Caribbean countries. The UNHCR series in `vzdata` counts 7.73 million for 2026.`
`- Colombia alone hosted about 2.9 million in 2023 and gave ten-year protection status to more than 1.9 million ([UNHCR 2024 summary, PDF](...)). The World Bank put $1.6 billion into Colombia's response ([World Bank](...)).`
Confidence: high.

### W11. L225, L666, L668: production residue on a published page
Defect: "See the research notes before you reuse them", "Check them against the original before republishing", "The items above remain open", and "rest on earlier research or search snippets" are notes to the author, and "fact-checked twice, the second time on 29 November 2026" is delivery history.
Replace L666:
`**Secondary and unfetched sources.** Several numbers come from news articles or Wikipedia rather than primary documents. The original pages could not be fetched for these figures: the Bloomberg August 2018 article, the UNHCR and Colombia migration figures and the NPR article on Turkey.`
Replace L668:
`**Research notes and fact check.** The notes with every URL are in [research_notes](...). The fact checks are in [first check](...) and the second check, [part 1](...) and [part 2](...).`
Confidence: high.

### W12. Section 5 (L572-636): heading is not a conclusion, and the section holds three topics
Defect: the heading names a comparison, not its finding; the section covers zero counts, peak inflation, Turkey and Brazil, and neighbouring-country migration, and the last topic does not fit "compared with other countries". The comparison chart (L610) repeats the heading.
Replace L572: `## 5. Venezuela's 14 zeros rank third among the nine cases shown`
Replace L574 opening: `Zimbabwe removed 25 zeros in three cuts. Hungary in 1946 ended with a ratio of about 4 × 10<sup>29</sup> old pengő per forint, the largest ratio shown. Venezuela removed more zeros than Germany in 1923.`
Move L633-636 under its own `## 6. Effects on neighbouring countries`, or into section 4 beside the human costs. Add a plain-words line for "4 × 10<sup>29</sup>" (it is a 1 with 29 zeros: `[input wanted: confirm wording]`).
Confidence: medium (structure is the author's call).

### W13. L165 vs L72: hover instructions repeat, and "hover" fails on phones
Defect: L165 says "Hover over any chart to read the exact values." and every chart note repeats "Hover for exact values."
Delete L165. Change L72 to `Source: {source}. Tap or hover for exact values.`
Confidence: high.

### W14. Chart titles: three of seven do not state the takeaway
Defect: L204 "Each cut was bigger, and came sooner" repeats the section heading (L172) and L174; L315 "What one US dollar cost, in the bolívares of 2007" names the measure, not the finding; L392 "The zeros came back" repeats the heading at L336; L610 repeats heading 5.
Replace:
- L204: `Zeros removed: 3 in 2008, 5 in 2018, 6 in 2021`
- L315: f"A dollar cost {big_number(rise)} times more bolívares of 2007 by {last['date']:%Y}" (needs `rise` passed into the cell).
- L392: f"The 2018 cut was undone in {undone[2018]['day']} days"
- L610: `Venezuela's 14 zeros rank third among nine cases` (matches W12).
Keep L443 ("Every cut came during high inflation"), L522 and L204's subtitle: they already work.
Confidence: high for L204, L392; medium for L315, L610.

### W15. L622: a formula in running prose
Defect: "calculated as 30 × ln 2 ÷ ln(1 + 2.33)" is unreadable to a general reader and the 2.33 is unexplained.
Replace: `At its peak, in September 2018, prices in Venezuela doubled about every 17 days (monthly inflation of 233% in the National Assembly index, via [Wikipedia](...); the doubling time is my calculation, and the formula is in the research notes).`
Also split the second sentence of L622 (about 50 words) into three, one country each.
Confidence: medium (adds "233%" as the reading of 2.33).

### W16. L149-150: stat tiles read oddly at a glance
Defect: the first tile shows "$465"-style value over a label that does not say "worth"; the second tile's hard-coded "1 billionth of a cent" will go stale when data refreshes (L650 promises it updates).
Replace labels:
- L149: `what 1,000,000 bolívares were worth at the end of 2007`
- L150: f"what the same bolívares are worth in {last['date']:%B %Y}"
- L152: `rise in the official price of a dollar since 2007`
Also consider `value=money(saved_now)`; `money` is not passed to this cell.
Confidence: high on labels; medium on the code change.

---

## OBS

- **O1. L174**: "The first cut waited ten years for the second" gives a cut agency. Replace: `The second cut came ten years after the first, and the third only three years after the second. The third was the biggest.`
- **O2. L455**: "The inflation that caused the zeros wiped out everything people held" is imprecise (inflation caused the cuts) and overstates "everything". Replace: `The inflation behind each cut wiped out the value of what people held in bolívares.`
- **O3. L560**: heading "Cash: from too many notes to no notes" is figurative and the first bullet is about shortages. Replace: `### Cash shrank to 2-3% of the money supply` (matches L564). "Money supply" is unglossed.
- **O4. L328, L342, L664**: the "fixed official rate understates the fall" point appears three times, and L342 says "froze" while L328 says "fixed". Say it once at L328, keep "fixed" everywhere, and let L664 point back.
- **O5. L222**: "On the same weekend" has no antecedent date; the 2018 bullet is about 140 words and lists three decree numbers. Replace "On the same weekend," with `**[input wanted: date of the devaluation]**`. Consider leading with `The final cut was five zeros, not the three first decreed.`
- **O6. L640-644**: Conclusions repeat L163 (cause), L455 (cost) and L626-631 (Turkey, Brazil). Keep the fourth-cut paragraph (L646) and the indicators; cut or shorten the rest. Recap sentences are a banned construction.
- **O7. L646**: "By November 2026 ... a bit more than two of its six zeros" is hard-coded while L406 is computed from data. Use `{back_2021['back']:.1f}` there too. "December to December" needs a gloss: `(about 337% measured from December to December)`. "this story's view" (L631, L646) versus "my calculation" (L221): pick one voice. The strongest forward-looking line (a fourth cut is likely) is absent from the hook.
- **O8. L556, L558**: "almost nobody lives on it" is a quantifier with no number; "A charity for the elderly" is unnamed (vague attribution). Name it or drop the line.
- **O9. L611**: the subtitle ends on "Yugoslavia" with no figure or fix. Replace: `Not shown: Brazil (about 12, 1986-94) and Yugoslavia **[input wanted: Yugoslavia zeros]**`.
- **O10. L665**: 170-word bullet with six figures. Split into three bullets: sources and figures, the BCV gap, the story's chosen series. Typography: "1.37 million %" vs "1.7 million%"; use one style.
- **O11. L296**: label lacks a unit (see W4) and the chart axis is in bolívares of 2007, but the label quotes the raw rate. Long labels at L296 and L377 may clip on phones.
- **O12. Spelling**: "stabilisation" (L631) and "neighbouring" (L633) are British; "program" (L628), "US dollars" are American. Pick one.
- **O13. L147-156**: four equal-width stat tiles squeeze on a phone, and "1 billionth of a cent" is long for a quarter-width tile. Consider `wrap=True`. Code change, so reported only.
- **O14. L217 and L225**: the "bolívar digital" cell and the 2018 cut are the only places the three currency names appear before section 2 uses "bolívares digitales" (L326). Add the name at L326: `In today's money, the bolívar digital, that is about N bolívares.`

---

## Editor's assessment (hook, structure, length)

- **Hook:** the title is strong. The subtitle and lede are abstract; the stat row is the real hook ($465 to a billionth of a cent) but sits below text that does not say what a zero cut is. Lead with the savings example (L149-150) in one sentence before the lede, e.g. `In 2007, 1,000,000 bolívares were worth about $465. Today they are worth about a billionth of a cent.` (values should be f-string-driven).
- **Conclusion first:** sections 1, 2, 3, 4 open with the conclusion. Section 5 does not (W12). Sections 3 and 4 chapter headings are findings or clear topics.
- **Headings:** informative overall. Fix L566 (W8), L560 (O3), L572 (W12). "Effects on neighbouring countries" has two bullets and L633-636 are the only content; under the 3-paragraph rule it is a bullet list, not a subsection.
- **Length and repetition:** the story is long for phone reading. Repeated: the official-rate caveat (3x), "bigger/sooner" (3x), "zeros came back" (heading, chart title), money-printing cause (4x), hover note (2x). Candidates to cut: the migration subsection and the long accordion text on printing figures.
- **Chart titles:** see W14. Chart 4 and the savings chart are the model.

## What is good

- Title and stat row are concrete: a person can see a million bolívares turn into a billionth of a cent.
- Section 2 and 3 openers state their finding, and L243 explains the log scale in plain words ("Each step up the scale is 1,000 times the one below").
- The savings calculator title (L522) is a dynamic sentence that states the takeaway, and its UI labels are plain.
- The data-check accordion (L227-233) is honest and short, and the notebook asserts the 14-zero headline in code.
- Sources are linked inline for nearly every wage, cash and migration figure; secondary sources are labelled as such.
- Sentences are short and mostly active; no banned dashes, filler or promotional words.
