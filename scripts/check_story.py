"""Run one story notebook and check every chart the way the browser will.

Usage, from the story's folder:
    uv run --project <venezuela-in-data> --with 'marimo>=0.26' --with altair python ../scripts/check_story.py <story>

In the browser app (Pyodide), a chart whose table has an empty (NaN) cell in a
text column fails to serialize, even when the chart never plots that column,
while the same chart renders fine locally. Gaps in number columns are fine
there (they break a line on purpose). So this check fails on any NaN in a text
column of a table passed to a chart, and on any chart that the strict JSON
encoder rejects.
"""

import importlib.util
import json
import sys

import altair as alt
import pandas as pd


def tables(chart):
    """Every DataFrame given to a chart, including inside layers and concatenations."""
    if isinstance(chart.data, pd.DataFrame):
        yield chart.data
    for key in ("layer", "hconcat", "vconcat", "concat"):
        for part in getattr(chart, key, None) or []:
            yield from tables(part)
    spec = getattr(chart, "spec", None)
    if isinstance(spec, alt.TopLevelMixin | alt.Chart):
        yield from tables(spec)


story = sys.argv[1]
spec = importlib.util.spec_from_file_location("story", f"{story}.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

_, defs = module.app.run()  # raises if any cell fails, including the stories' own assertions
charts = {name: chart for name, chart in defs.items() if isinstance(chart, alt.TopLevelMixin)}
assert charts, f"{story}: no charts found"
for name, chart in charts.items():
    for table in tables(chart):
        text = table.select_dtypes(exclude=["number", "datetime", "bool"])
        empty = [column for column in text.columns if text[column].isna().any()]
        if empty:
            sys.exit(f"{story}: chart {name} gets empty (NaN) text cells in {empty}; pass only the columns it plots")
    try:
        json.dumps(chart.to_dict(), allow_nan=False)
    except ValueError as err:
        sys.exit(f"{story}: chart {name} would fail in the browser: {err}")
print(f"{story}: all cells ran; {len(charts)} charts have no empty text cells and pass strict JSON")
