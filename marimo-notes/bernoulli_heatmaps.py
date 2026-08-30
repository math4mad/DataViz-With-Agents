import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Bernoulli event heatmaps

    Each panel simulates 900 independent customer calls, photon arrivals, or
    other binary events. A cell is `1` when an event occurs and `0` otherwise.
    The event probability varies across panels.
    """)
    return mo,


@app.cell
def _():
    import matplotlib.pyplot as plt
    import numpy as np
    import polars as pl
    from great_tables import GT

    return GT, np, pl, plt


@app.cell
def _(np):
    event_probabilities = np.array([0.01, 0.02, 0.05, 0.10, 0.20, 0.50, 0.70, 0.90, 0.99])
    random_generator = np.random.default_rng(4545)
    event_grids = [
        random_generator.binomial(n=1, p=probability, size=(30, 30))
        for probability in event_probabilities
    ]
    return event_grids, event_probabilities


@app.cell
def _(event_grids, event_probabilities, plt):
    figure, plot_axes = plt.subplots(3, 3, figsize=(9, 9), constrained_layout=True)
    image = None

    for plot_axis, probability, event_grid in zip(
        plot_axes.flat, event_probabilities, event_grids, strict=True
    ):
        image = plot_axis.imshow(event_grid, cmap="viridis", vmin=0, vmax=1, interpolation="nearest")
        plot_axis.set_title(f"p = {probability:g}")
        plot_axis.set_xticks([])
        plot_axis.set_yticks([])

    figure.colorbar(image, ax=plot_axes, label="Event observed (0 = no, 1 = yes)", shrink=0.8)
    figure.suptitle("Bernoulli simulations across event probabilities", fontsize=15)
    figure
    return figure,


@app.cell
def _(GT, event_grids, event_probabilities, np, pl):
    event_summary = pl.DataFrame(
        {
            "Event probability": event_probabilities,
            "Observed events": [int(event_grid.sum()) for event_grid in event_grids],
            "Observed proportion": [float(event_grid.mean()) for event_grid in event_grids],
        }
    )
    summary_table = (
        GT(event_summary)
        .tab_header(title="Simulation summary", subtitle="900 Bernoulli trials per panel")
        .fmt_number(columns="Event probability", decimals=2)
        .fmt_number(columns="Observed events", decimals=0)
        .fmt_percent(columns="Observed proportion", decimals=1)
    )
    summary_table
    return event_summary, summary_table


@app.cell
def _(mo):
    mo.md("""
    ## Findings and limitations

    Low-probability panels contain sparse isolated events, while high-probability
    panels are nearly filled. The observed proportion varies around each target
    probability because every panel contains a finite random sample. These are
    independent Bernoulli trials; a Poisson model instead summarizes counts of
    events across a population or interval.
    """)
    return


if __name__ == "__main__":
    app.run()