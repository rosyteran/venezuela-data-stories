# Prose review: oil-collapse.py

File: data-stories/oil-collapse/oil-collapse.py (`oil-collapse.py:N` below)
Scope: reader-facing text only. Facts not re-verified. I did not open the live page, so phone-layout findings rest on reading the chart code.

**Verdict: REVISE.** Two BLOCKERs (one date that the page itself says is unconfirmed; one overclaim about the fact check). The prose is plain and short-sentenced. The main gaps are an unexplained hook, three undefined terms at first use (PDVSA, Brent, "value of oil" as an upper bound), two headings that name a topic or ask a question, and a Conclusions section that repeats the story.

Severity: **BLOCKER** = cannot publish as is. **WARNING** = likely rework, fix but not blocking. **OBS** = worth noting.

Counts: 2 BLOCKER, 17 WARNING, 12 OBS.

---

## BLOCKER

**B1. `oil-collapse.py:232`. The text gives "August 2017" for the US financial sanctions, but the accordion (`:462`) says the exact date was not confirmed and only the Treasury releases for 2019 and 2022 are named as confirming dates.** The month traces to nothing on the page.
Replace "The 2013-2018 years include the August 2017 US financial sanctions." with:
"The 2013-2018 years include the 2017 US financial sanctions."
Confidence: high.

**B2. `oil-collapse.py:464`. "Every claim was checked" contradicts the same bullet's "Still open" list (Statista, IDB, EIA revision).** The bullet claims a verification state it does not have.
Replace the bullet text with:
"**Fact check.** Claims were checked against their sources on 29 November 2026 ([notes](https://github.com/rosyteran/venezuela-data-stories/blob/main/research_notes/Story%20fact%20check%20November%202026/oil_story.md)), except two pages that were blocked: the Statista export share and the IDB page. One check is open: whether EIA has revised its series. One EIA page gives 742,000 barrels a day for 2023, against 770,500 in the data used here."
Confidence: high.

---

## WARNING

**W1. `oil-collapse.py:19`. The subtitle names no outcome: "How the collapse of Venezuela's oil affected Venezuelans" does not say what collapsed or how.** The real thesis sits at `:134`, below the reserves paragraph.
Replace the subtitle with:
"*After 2013 the value of the oil Venezuela pumped fell by more than 90%, income per person fell by almost three quarters, and millions of Venezuelans left. Data, 1973-2026.*"
Then delete `:134`, which it duplicates. Confidence: high.

**W2. `oil-collapse.py:118-119, 134, 347-351`. The page shows oil value as a level and compares remittances to it, but the "upper bound, not revenue" caveat appears only in the collapsed accordion (`:458`).** A reader sees "$Xbn" with no warning. "Upper bound" is never explained in the body.
Add to the `:347` paragraph, after the first sentence:
"This value prices every barrel pumped at the Brent price, so it is an upper bound on revenue: Venezuela's heavy crude sells below Brent, part of the output is used at home, and joint-venture partners take a share. Use it for the size of the change, not the level."
(Text moved from `:458`, no new fact.) Tile label `:119`: "value of the oil pumped at the Brent price, 2013 → 2020". Confidence: high.

**W3. `oil-collapse.py:161, 194, 205, 293`. PDVSA is never defined.** First reader sees it in the chart label under section 1.
Add to `:145`, after the second sentence:
"The chart marks four events, including the January 2019 US sanctions on PDVSA, the state oil company."
(Gloss "state oil company" is mine: the author should confirm the wording.) Confidence: high.

**W4. `oil-collapse.py:244, 254, 284, 287`. Brent is never defined.** Replace the `:244` opening "The oil price and Venezuela's output are in different units" with:
"The Brent price, the world benchmark price for crude oil, and Venezuela's output are in different units"
(Gloss mine: author to confirm.) Confidence: high.

**W5. `oil-collapse.py:184`. Chart title "Fifty years of Venezuelan oil" names a topic, not the takeaway.** It also repeats the heading at `:143`.
Replace with: "Venezuela's oil output has fallen twice since 1973". Confidence: high.

**W6. `oil-collapse.py:295`. Heading "From oil to people" names a topic.** Replace with:
"## 4. Oil value and income fell, and people left"
Confidence: high.

**W7. `oil-collapse.py:359`. Heading "The way back: how long would a recovery take?" is a question heading (banned).** Replace with:
"## 5. At the current pace, output regains its 2013 level around 2033"
(2033 is hardcoded at `:429` too; see O3.) Confidence: high.

**W8. `oil-collapse.py:232`. "That was **x%**" has two possible referents: the fall just named or the percentage.** Replace "That was" with "That fall was". Confidence: high.

**W9. `oil-collapse.py:234`. "Debated" has no named source, and "this story marks the year without measuring it" is production residue.** Replace with:
"The effect of the 2017 US financial sanctions on output is debated **[source wanted: who disputes it]**. The chart marks the year and does not measure the effect."
Confidence: high.

**W10. `oil-collapse.py:349`. The last sentence runs about 45 words and chains three claims; "bolívar" is not explained.** Replace "But a country that earned ... (see the bolívar story, ...)" with:
"Venezuela earned almost all its dollars from oil, and it lost almost all of those dollars. The bolívar, the national currency, collapsed as inflation took off (see the bolívar story, [Fourteen zeros](../bolivar-14-zeros/))."
Confidence: high.

**W11. `oil-collapse.py:351`. "a major source of dollars for the families who receive it" is an unsourced claim with an inflated adjective, and "it" has no clear referent.** Replace with:
"That is about {remit_share:.0%} of the value of all the oil the country pumped that year."
Restore the clause only with a source. Confidence: high.

**W12. `oil-collapse.py:429`. "Growth from a very low base is the easy part; keeping it up for a decade would likely need large investment in fields and refineries" has no source.** It is a reframe plus an unsupported claim. Replace with:
"Keeping 13% growth for a decade would likely need large investment **[source wanted: what a decade of growth requires]**."
Or delete the sentence. Confidence: high.

**W13. `oil-collapse.py:435`. "What paid for food and medicine was oil pumped and sold" and "depended on one company for almost all its dollars" have no source, and the company is never named.** Replace both sentences with:
"The state depended on PDVSA for almost all its dollars **[source wanted: share of state dollars from PDVSA]**."
Confidence: medium.

**W14. `oil-collapse.py:433-441`. Conclusions restate the whole story in four paragraphs (about 190 words).** The reserves, the sanctions timing, the price and the income figures all appear earlier. Replace the section body with:
"Venezuela has the largest proven oil reserves on Earth, but the oil it pumps fell by more than four fifths from its 1997 peak to its 2020 low. The state depended on PDVSA for almost all its dollars **[source wanted]**.

The fall began before the 2019 PDVSA sanctions, and output kept falling while the oil price rose. The EIA names mismanagement and low prices as causes. How much the 2017 financial sanctions added is debated. The 2019 sanctions deepened a collapse that was already under way.

Income per person fell by almost three quarters, and millions left. In {remit_year}, the money they sent home was worth about 18% of the value of the country's oil. At today's growth rate, output would need until about 2033 to return to its 2013 level."
This drops "The cost fell on people." (a gloss) and "Whether the people who left come back is a separate question." (a closing meaning-sentence; the "Returns" indicator covers it). Confidence: medium (author may want a longer close).

**W15. `oil-collapse.py:119, 297, 304, 334-335, 347, 458`. The same quantity has four names: "value of the oil pumped", "oil money", "oil value", "value of Venezuela's oil".** Brent also appears as "oil price", "Brent oil price" and "Brent price"; income appears as "income per person" and "income of the average Venezuelan".
Use one term each:
- `:304` panel: "Oil value (US$ billions)".
- `:334` title: "Oil value and income fell from 2014; the number abroad rose from 2017".
- `:335` subtitle: "Oil value: output × Brent price."
- `:254` legend and `:293`: "Brent price".
- `:297` and `:347`: "income per person".
"Oil money" also suggests revenue, which W2 says it is not. Confidence: medium.

**W16. `oil-collapse.py:132, 188, 287, 335, 347`. EIA, FRED and UNHCR are used without expansion on first use.** EIA is spelled out only in the source note at `:188`, after the intro and the section 1 text. Proposed first uses:
- `:132`: "([US Energy Information Administration](https://www.eia.gov/international/analysis/country/VEN))", then "EIA" afterwards.
- `:347`: "UNHCR, the UN refugee agency, counted".
- `:287`: "Brent from FRED, the St. Louis Fed's data service (DCOILBRENTEU), yearly average".
(Glosses mine: author to confirm.) Confidence: medium.

**W17. `oil-collapse.py:81, 136, 297`. "Hover" does not work on phones and the instruction repeats three times.** `:136` and the note under every chart say it. Delete `:136`. Change `:81` to "Hover or tap for exact values." Change `:297` to "Hover or tap one panel to see the same year in all three." Confidence: medium (touch behavior not tested).

**W18. `oil-collapse.py:220, 284, 334-335, 418, 420`. Titles and subtitles of 60 to 120 characters will clip or force scrolling on a phone.** Vega-Lite does not wrap a plain string title. Pass each as a list of lines, for example for `:284`:
subtitle=["Each line as a share of its 2013 level (2013 = 100).", f"From 2016 to 2018 the price rose {price_rise:.0%}; output fell {output_fall:.0%}"]
Apply the same split to the titles at `:220`, `:334`, `:418` and the subtitles at `:335`, `:420`. Confidence: medium (live page not viewed).

**W19. `oil-collapse.py:460`. "about 7.9 million" has no link or named document.** It is flagged "not verified" in the same sentence, which is honest, but the number still traces to no source. Replace "(planning figure not verified)" with "**[source wanted: UNHCR 2026 appeal document]**". Confidence: high.

**W20. `oil-collapse.py:457, 458, 459`. Three small accordion defects.**
- `:457`: the unit is missing. Replace "'about 2.5 million'" with "'about 2.5 million barrels a day'".
- `:458`: "saved in this repo" means nothing to a web reader. Replace with "saved in the project repository".
- `:459`: delete "; page could not be re-checked in the November 2026 fact check". The fact-check bullet already says the IDB page was blocked.
Confidence: high.

---

## OBS

**O1. `oil-collapse.py:17-19, 132`. The reserves fact repeats three times** (tile `:118`, paragraph `:132`, Conclusions `:435`). Keep the tile and the paragraph, and let Conclusions carry it in one clause as in W14.

**O2. `oil-collapse.py:194 and 220`. Heading and chart title are the same sentence.** Keep the heading. Shorten the chart title to "Production, 2010-2020" is a topic label, so keep the full title and shorten the heading instead: "## 2. Just over half the fall came before the sanctions". Confidence: low.

**O3. `oil-collapse.py:134, 194, 232, 293, 429, 437-441`. Numbers written by hand ("more than 90%", "about 60%", "about a third", "13%", "2033", "2035", "18%", "just over half") sit next to computed ones.** When `vzdata` refreshes (the page promises this at `:445`), the hand-typed figures go stale. Use f-strings for them, as `:232` and `:347` do.

**O4. `oil-collapse.py:161`. "Nov 2022: Chevron licence" is never explained.** Replace with "Nov 2022: US licence for Chevron". Confidence: medium.

**O5. `oil-collapse.py:205`. Legend "After" is bare.** Replace with "After the sanctions". Confidence: high.

**O6. `oil-collapse.py:258-259`. Tooltip "(87)" has no label.** Replace the parentheses with "({value:.0f} where 2013 = 100)". The index is explained three times (`:244`, `:284`, `:264`); once in the text and once on the axis is enough.

**O7. `oil-collapse.py:293`. "The 2014 price crash hit every oil exporter." has no source.** Add one or cut it. Confidence: medium.

**O8. `oil-collapse.py:349`. "In 2015 dollars" is not glossed.** Replace with "in 2015 dollars, which adjusts for inflation". Confidence: medium.

**O9. `oil-collapse.py:431`. The one-sentence paragraph on 2026 figures is orphaned.** Merge it into the end of `:429` after "not a forecast."

**O10. `oil-collapse.py:445-447`. The indicator "Returns:" is ambiguous, and "That would be the clearest sign that a recovery is real" is an unsourced judgment.** Replace the label with "People returning:" and cut the last sentence. Also drop the backticks around `vzdata` in a reader-facing sentence: "The charts update when the vzdata package refreshes its data."

**O11. `oil-collapse.py:338, 188, 224`. "Via vzdata" appears in every source note and is never explained, and the series code "NY.GDP.PCAP.KD" is noise to general readers.** Replace the code with "World Bank GDP per person" (the code stays in the accordion). Name vzdata once, with its link, in the accordion or intro.

**O12. `oil-collapse.py:304-331`. Three panels at `width=155` come to about 500 px with axes, which is wider than most phones.** Likely side-scrolls. Confidence: low (not viewed).

---

## Editor's assessment

- **Hook.** The title is strong: it states the paradox in nine words. The subtitle is vague (W1). The four stat tiles are a good first screen, but the oil-value tile hides its caveat (W2) and the intro paragraph delays the thesis behind reserves.
- **Section leads.** Headings 2 and 3 state the conclusion. Headings 1 and 4 are mostly topic labels (fine for 1; fix 4). Heading 5 is a question (W7). Section 4 opens with what the panels show, not with the finding. Move the finding sentence (`:347` first sentence) above the chart if the author agrees. Confidence: low.
- **Length and repetition.** Conclusions (W14), the hover instruction (W17), the index explanation (O6), and heading/title pairs (O2) repeat. The accordion is long but reference-grade, which is appropriate.
- **Jargon.** PDVSA, Brent, EIA, UNHCR, FRED, "upper bound" and bolívar are unexplained at first use (W2-W4, W10, W16). "Indexed to 2013" is handled well in the body with "share of its 2013 level" (`:244`); the accordion label "Indexed chart" (`:463`) explains itself.
- **Chart titles.** Chart 3 ("When prices recovered, Venezuela's oil did not"), chart 2 and chart 5 state takeaways. Chart 1 does not (W5). Chart 4 does (`:334`), but at 69 characters it is too long for phones (W18).
- **Dashes.** No em dashes, en dashes or " -- " found in reader text.

## What is good

- Short, active sentences throughout; the house style holds.
- Honest caveats: the 2017 sanctions effect is marked as debated, the projection is "arithmetic, not a forecast", and the accordion names open checks.
- "A chart cannot prove that one caused the next" (`:349`) is the right restraint.
- The chart 3 title and the section 2 heading lead with the finding.
- Section 3 explains the index in plain words ("A value of 50 means half the 2013 level").
- Slider, dynamic chart title, and the fallback title when the target is beyond the axis are well judged.
- Most numbers are linked to a named source at the point of use (EIA, Statista, World Bank, UNHCR, FRED).
