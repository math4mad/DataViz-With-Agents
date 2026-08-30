# DataViz-with-agents

Exploration of agent-assisted data visualization.

## Publishing workflow

1. Define the Quarto website in `website/`.
2. Author analysis notes in `marimo-notes/`.
3. On every push to `main`, GitHub Actions exports the selected Marimo note to
	Jupyter, renders the Quarto website, and publishes it to `gh-pages`.
