# Prose review: three reader-facing documents

Severity: **BLOCKER** = hard-rule violation or untraceable claim. **WARNING** = banned construction, structural defect, loosely supported claim; fix, not blocking. **OBS** = worth noting.
Paths: R1 = data-stories/README.md; H = .../data-stories/pages/index.html; R3 = .../ai-finance-projects/venezuela-in-data/README.md. No file edited.

Checked by following: all relative links and images in R1 (charts, ipynb, reports, research_notes, public CSVs, wage_story_evidence/, pages.yml) exist on disk. R3 links (data/processed, data/raw, charts/*, LICENSE) exist. Commands match: `vzdata fetch|build|all` in cli.py, Python >=3.12, `uv run pytest` with testpaths=tests, workflow builds all three stories. Story titles match across R1, H and the pages.yml loop. No "two stories" or "not yet fact-checked" text anywhere.

## Verdicts
- R1: ship after fixes. Accurate and current; 3 BLOCKER (dashes), 4 WARNING, 5 OBS.
- H: ship after one CSS fix (dark-mode links). 0 BLOCKER, 2 WARNING, 2 OBS.
- R3: ship after fixes. 0 BLOCKER, 5 WARNING, 5 OBS. Proposals only; author applies.

---

## R1 data-stories/README.md

### BLOCKER
1. R1:9. Em dash used as empty-cell marker (hard rule: no em dashes). Replace `| — |` with `| none |` (or leave the cell empty). Confidence high.
2. R1:25. En dash in a range. Replace `2–3%` with `2-3%`. Confidence high.
3. R1:49. En dash in a range. Replace `2013–2020` with `2013-2020`. Confidence high.

### WARNING
4. R1:3. Truth: "cites every number to a source" is stronger than the document itself (R1:8, 9, 34, 64 list open and unverifiable items). Replace with: "and cites its numbers to sources." Confidence medium.
5. R1:3. Conclusion not first: a stranger learns the topic but no result until line 15. Proposed opener, content from lines 15 and 43 only: "Three data stories on how economic mismanagement changed daily life in Venezuela: the bolívar lost 14 zeros in three cuts, the oil money vanished, and a month of minimum wage now buys about 9 minutes of food. Each story is a notebook that draws its charts from public data collected by [venezuela-in-data](...) and cites its numbers to sources. **[Read them in your browser →](...)**" Confidence medium (author may prefer the current framing).
6. R1:92. Heading "What is in this repo" is the "What X is" heading form. Replace with "Repository layout". Confidence high.
7. R1:41. Stray `**` at end of line renders literally. Replace the line ending `...oil-collapse.ipynb)**` with `...oil-collapse.ipynb)`. Confidence high.

### OBS
8. R1:72 vs R1:70 and food_basket_cendas.csv row 2013-01 (2.3). Alt text says "2.2 minimum wages", text says 2.3. The alt text is the chart title, built in wage-vs-basket.py:198 from `basket['wages_base'].iloc[0]`. Check which value is right and make the two agree. Proposed if 2.3: `![Feeding a family took 2.3 minimum wages. Now it takes 5,040](...)`. Confidence medium (could not run the story).
9. R1:114. Heading "Run the notebooks" but the section runs marimo apps, and the wage story has no local or Colab instructions. Rename "Run the stories". If wage is browser-only, say so: "**Wage story:** browser only." Fact owner is the author. Confidence medium.
10. R1:50 "The fall was not just about price." Negative parallelism. Replace with "Output fell much further than price rose." Confidence medium. R1:15 "None of them stopped the government from printing it." is a factual contrast; leave.
11. R1:7 vs R1:34. Bolívar status says "Done, fact-checked" while R1:34 says the fact check "lists the few figures that could not be verified"; oil and wage rows say "(a few open items)". Make the three rows parallel: `Done, [fact-checked](...) (a few open items)`. Confidence medium.
12. R1:15, 22 use "cut"/"removed zeros"; R3 uses "redenomination". Pick one term for readers across both repos; define it at first use in R1 ("a cut, or redenomination, removes zeros from the currency"). R1:25 is a 48-word sentence; split after "Ecoanalítica." Confidence medium.

## H pages/index.html

### WARNING
1. H:7-19 CSS. No `color-scheme` and no dark link color: the link in `.note` (H:38) is default blue `#0000ee` on `#121212` in dark mode, about 2.3:1 contrast. Add inside the dark media query `a { color: #7aa7ff; }` (or `:root { color-scheme: light dark; }` before it). Confidence high. Light mode is fine: `#555` on white 7.5:1, `#2a6fdb` on white 4.9:1.
2. H:23. Opening gives topic and access but no finding; a stranger sees no reason to click. Proposed, content from R1 only: "How economic mismanagement changed daily life in Venezuela, told with public data: a currency that lost 14 zeros, oil money that vanished, and wages that lost a race with the price of food. Each story runs in your browser: no install, no login." Confidence medium.

### OBS
3. H:25-36. Card text repeats R1:7-9 word for word (good consistency), but "two minimum wages" (H:35) is "2.3" in R1:9/70 and the dataset. Keep "two" only if rounding is intended; otherwise "about two". Confidence low.
4. H:21 no `<main>` landmark; H:8 `max-width: 42rem` gives about 70 characters per line, fine; viewport meta and 1rem gutter present, so mobile is fine. Confidence low.

## R3 venezuela-in-data/README.md

### WARNING
1. R3:3. First sentence is 60 words and lists eight topics before saying what the repo is. Proposed split: "Venezuela's economy in nine charts, told in order. They cover oil production, the fall in income, hyperinflation, the bolívar, whose inflation numbers to trust, the people who left, the money they send home, and violent crime. All the data is public and downloaded by one command. All the charts are rebuilt from that data." Confidence high.
2. R3 (whole file). The repo never says it feeds the stories, so a reader of the stories cannot find the way back. Add after R3:5: "The [Venezuela data stories](https://github.com/rosyteran/venezuela-data-stories) use these tables and charts." Confidence medium (relationship given by the caller, not stated in the file).
3. R3:60. Question-form heading. Replace `## 5. Two answers to one question: how fast are prices rising?` with `## 5. Monthly inflation: central bank against independent estimate`. Confidence high.
4. R3:58. Sentence 5 is about 50 words, and "bolívares fuertes" is undefined. Split: "The largest one-day rise came in February 2018: from 9.98 to 24,938 bolívares fuertes per dollar over three trading days. It is the series switching from the fixed DIPRO rate to the DICOM auction rate, not a single day of trading, and the chart labels it." Confidence high.
5. R3:56 vs R3:53 and R1:21. Text says "the bolívares of 2000"; chart alt and the stories say "pre-2008 bolívares". Use one term: "Put the whole history back into pre-2008 bolívares, and one US dollar went from 650 bolívares in January 2000 to about 92 quadrillion (9.2 × 10¹⁶) in November 2026." Confidence medium (check that 650 is a pre-2008 figure).

### OBS
6. R3:18, 124. "Every chart has a matching table" and "every chart has a data table": there are 9 charts and 8 tables; charts 5 and 6 share `inflation_monthly_bcv_vs_ovf.csv`. Replace R3:18 start with "Each chart is drawn from a table in [`data/processed/`](data/processed/); charts 5 and 6 share one." Confidence high.
7. R3:124. "The palette was checked for color-blind readers" has no named check. Name the method or tool, or write "[source wanted: how the palette was checked]". Also "built with help from Claude Code" sits against the workspace rule that Rosy writes the code: author should confirm the sentence is the statement she wants. Confidence medium.
8. R3:14. The CLI also has `uv run vzdata fetch` (cli.py choices fetch|build|all); the block omits it. Add `uv run vzdata fetch   # download the data only`. Confidence medium.
9. R3:92 "rising as emigration rose" implies cause; sources show only both rising. Replace with "rising over the same years as emigration." Confidence medium. R3:47 "revised its estimates ... several times" has no named source; add one or soften.
10. R3:18. "They are unchanged" then "only Venezuela's crude oil series is kept" contradict each other for the EIA file. Replace with "They are unchanged, except the EIA file: only Venezuela's crude oil series is kept from it, as it appears in the bulk file (retrieved 2026-11-28)." Confidence medium.

## What is good
- Titles, questions and numbers match across R1, H and the workflow; the third story is consistently "A month of work, nine minutes of food".
- R1 is current: three stories, the wage story marked fact-checked with open items, every link and path exists.
- R1 notes (the NOTE blocks) state limits and data gaps plainly, with dates.
- R3 starts with a runnable block whose commands match cli.py and pyproject.toml, gives status and a data date that match `RETRIEVED.txt`, and its chart alt texts carry the finding.
- R3's Method and Notes paragraphs say what the code does and does not do (never fills gaps, never hard-codes redenominations).
- H is small, has viewport meta, readable line length and sufficient light-mode contrast.
