# CLAUDE.md

Guidance for Claude Code in `venezuela-data-stories`. These are marimo notebooks that tell data stories about Venezuela's economy, in English and Spanish, published as browser apps on GitHub Pages: https://rosyteran.github.io/venezuela-data-stories/

## Layout

Each story lives in its own folder:

- `<story>/<story>.py`: the English story.
- `<story>/<story>-es.py`: the Spanish version, published at `<story>/es/`.
- `<story>/public/`: the story's data. Every CSV row carries its source URL, plus the quoted passage where the data was typed in by hand.
- `<story>/charts/`: PNGs for the README.

Shared files:

- `scripts/check_story.py`: runs a notebook and checks its charts.
- `pages/index.html` and `pages/es/index.html`: the home pages.
- `research_notes/` and `reports/`: sources and fact checks.

The data loader `vzdata` comes from the sibling repo `../ai-finance-projects/venezuela-in-data`.

## Development flow

1. Branch from an up-to-date `main`, in a worktree when the main checkout has uncommitted work. Never commit Rosy's own uncommitted edits, such as `bolivar-14-zeros.ipynb`.
2. Commit as Rosany Straub `<132640506+rosyteran@users.noreply.github.com>`. The repo config already sets this.
3. Run the checks below for every notebook you touched, English and Spanish.
4. If the README changed, run the README audit (see below).
5. Push the branch and open a PR with `gh pr create`. Rosy merges. Never push to `main`.
6. Pages deploys only from `main`, and the apps read their CSVs from raw `main`. Check the live page only after the merge.
7. After a PR is merged, push nothing more to its branch. Open a new PR instead. (Commits pushed after a merge get lost.)

## Checks

Run from the story folder, the same way CI does:

```bash
uvx --from 'marimo>=0.26' marimo check <story>.py <story>-es.py
uv run --project ../../ai-finance-projects/venezuela-in-data --with 'marimo>=0.26' --with altair python ../scripts/check_story.py <story>
uv run --project ../../ai-finance-projects/venezuela-in-data --with 'marimo>=0.26' --with altair python ../scripts/check_story.py <story>-es
```

From a worktree under `../.worktrees/`, the project path is `../../../ai-finance-projects/venezuela-in-data`.

## Writing rules

- Every number in the text comes from the data files or a cited source. Compute it in the cell, don't type it.
- In `mo.md` text, escape dollar signs as `\$`. Two unescaped `$` signs in one cell render as a math formula.
- The Spanish version uses Spanish number style (`1.271,5`) and the `ES` chart locale. It keeps the data, cells and asserts identical to the English version. A change to an English story needs the same change in its `-es.py`.
- A new story needs:
  - a README section and a table row
  - cards in both home pages
  - an entry in the `checks.yml` matrix and in both story loops in `pages.yml`
  - a sources-and-checks note in `research_notes/`

## README

- Use the `readme-optimization` skill. Run its audit before opening a PR that changes `README.md`:

  ```bash
  bash ~/.claude/skills/readme-optimization/scripts/readme-audit.sh README.md
  ```

  Fix what is real. Its link check does not decode `%20` or `%C3%AD`, so it reports existing files with spaces or accents in their paths as `MISSING`. Confirm those by hand.
- Keep the README's current structure: the story table, one section per story, the repository layout, how to run, and sources.
- Do not use `create-readme` or `readme-blueprint-generator` here. They write a README from scratch and would replace the hand-built one.
