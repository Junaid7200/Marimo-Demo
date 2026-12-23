# Marimo Demo

A single marimo notebook I wrote to learn marimo, the reactive Python notebook that is stored as a plain `.py` file. It works as a basic to advanced tutorial: each section explains a feature in Markdown and then shows it running.

## What the notebook covers

| Section | What it shows |
| --- | --- |
| Reactive | Cells run in dependency order, so a cell can use variables defined further down without errors. |
| UI slider | A slider whose value updates dependent cells live. |
| Executable Markdown | Markdown built in Python cells with f-strings, plus marimo's extended Markdown such as dropdowns. |
| More interactive UI | Arrays of inputs, forms with submit and reset buttons, a Markdown template batched into a form, buttons, checkboxes, a code editor, run buttons, and wigglystuff widgets (2D slider, paint canvas). |
| DataFrames and visualizations | An editable data table, the data explorer, a DataFrame transformer, selectable tables, an interactive Altair chart, and SQL over a DataFrame with DuckDB through `mo.sql`. |

## Tech

Python 3.13, marimo, Pandas, Altair, DuckDB, Matplotlib, wigglystuff, uv.

## How to run

```bash
uv sync
uv run marimo edit marimo.py     # edit mode
uv run marimo run marimo.py      # app mode
```
