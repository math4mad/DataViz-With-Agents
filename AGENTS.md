# Data Visualization Agent Guide

## Environment

- Use the project Python environment for all commands and dependencies.
- Prefer reproducible workflows: record required packages and pin versions when appropriate.
- Keep source data separate from generated charts and other build artifacts.

## Marimo notebooks

- Create interactive analyses as Marimo notebooks (`.py`), not Jupyter notebooks.
- Use `marimo.App()` and organize work into small, reactive `@app.cell` cells.
- Include a runnable entry point:

	```python
	if __name__ == "__main__":
			app.run()
	```

- Use `mo.md()` for titles, explanations, assumptions, and chart interpretation.
- Expose meaningful parameters with Marimo UI controls where interactivity improves exploration.
- Ensure cells run from a clean session with explicit imports and no hidden state.

## Visualization standards

- Use clear titles, axis labels, units, legends, and accessible color palettes.
- Prefer chart types that accurately communicate the data; avoid misleading axes or truncated scales unless clearly justified.
- Handle missing values, invalid records, and empty datasets explicitly.
- Keep charts readable in both notebook and exported views.
- End each notebook with a concise findings and limitations section.

## GitHub Pages publishing

- Start with the Quarto website project in `website/`; its `_quarto.yml` defines the site and its output directory.
- Author analyses as Marimo notes in `marimo-notes/`, keeping them separate from the Quarto site's generated files.
- Convert the selected Marimo note to `website/index.ipynb` before rendering for publication.
- Render and publish the `website/` project to the `gh-pages` branch with Quarto's GitHub Pages publish action.
- Before publishing, verify that the rendered page displays both its plot and its data table.
- Build data tables with the `great_tables` package and ensure the rendered Great Tables output is visible in the published page.
