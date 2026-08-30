import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Bivariate normal density surface

    This note plots the standard independent bivariate normal density and its
    one-dimensional normal profiles projected onto the $x=4$ and $y=4$ planes.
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
    grid_axis = np.linspace(-4, 4, 100)
    x_grid, y_grid = np.meshgrid(grid_axis, grid_axis)
    density = (1 / (2 * np.pi)) * np.exp(-0.5 * (x_grid**2 + y_grid**2))
    marginal_density = (1 / np.sqrt(2 * np.pi)) * np.exp(-0.5 * grid_axis**2)
    projection_scale = 0.5
    return density, grid_axis, marginal_density, projection_scale, x_grid, y_grid


@app.cell
def _(density, grid_axis, marginal_density, plt, projection_scale, x_grid, y_grid):
    figure = plt.figure(figsize=(9, 7))
    plot_axis = figure.add_subplot(projection="3d")
    surface = plot_axis.plot_surface(
        x_grid,
        y_grid,
        density,
        cmap="viridis",
        linewidth=0,
        antialiased=True,
        alpha=0.9,
    )
    plot_axis.plot(
        np.full_like(grid_axis, -4.0),
        grid_axis,
        marginal_density * projection_scale,
        color="#e76f51",
        linewidth=2.5,
        label="Normal profile along y",
    )
    plot_axis.plot(
        grid_axis,
        np.full_like(grid_axis, 4.0),
        marginal_density * projection_scale,
        color="#264653",
        linewidth=2.5,
        label="Normal profile along x",
    )
    plot_axis.set(
        title="Standard bivariate normal density with marginal profiles",
        xlabel="X",
        ylabel="Y",
        zlabel="Density",
        xlim=(-4, 4),
        ylim=(-4, 4),
        zlim=(0, 0.18),
    )
    figure.colorbar(surface, ax=plot_axis, shrink=0.6, pad=0.1, label="Joint density")
    plot_axis.legend(loc="upper left")
    figure
    return figure,


@app.cell
def _(GT, pl, projection_scale):
    distribution_summary = pl.DataFrame(
        {
            "Parameter": ["Mean of X", "Mean of Y", "Standard deviation", "Correlation", "Profile scale"],
            "Value": [0.0, 0.0, 1.0, 0.0, projection_scale],
        }
    )
    summary_table = (
        GT(distribution_summary)
        .tab_header(title="Distribution and projection parameters")
        .fmt_number(columns="Value", decimals=2)
    )
    summary_table
    return distribution_summary, summary_table


@app.cell
def _(mo):
    mo.md(r"""
    ## Findings and limitations

    The surface peaks at $(0, 0)$ and is circularly symmetric because the two
    variables have unit variance and zero correlation. The two projected curves
    have the same shape because both marginal distributions are standard normal.
    The profiles are scaled by one half only to improve their visibility beside
    the surface.
    """)
    return


if __name__ == "__main__":
    app.run()