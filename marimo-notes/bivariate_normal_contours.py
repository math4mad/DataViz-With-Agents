import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Bivariate normal density contours

    A first static note for the publishing workflow. The contours show equal
    density regions for a correlated standard bivariate normal distribution.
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
    mean = np.array([0.0, 0.0])
    correlation = 0.65
    covariance = np.array([[1.0, correlation], [correlation, 1.0]])
    grid_axis = np.linspace(-3.5, 3.5, 240)
    x_grid, y_grid = np.meshgrid(grid_axis, grid_axis)

    positions = np.dstack((x_grid, y_grid))
    centered = positions - mean
    inverse_covariance = np.linalg.inv(covariance)
    normalizer = 1 / (2 * np.pi * np.sqrt(np.linalg.det(covariance)))
    density = normalizer * np.exp(
        -0.5 * np.einsum("...i,ij,...j->...", centered, inverse_covariance, centered)
    )
    return correlation, covariance, density, x_grid, y_grid


@app.cell
def _(density, plt, x_grid, y_grid):
    figure, plot_axis = plt.subplots(figsize=(8, 6))
    contours = plot_axis.contour(
        x_grid,
        y_grid,
        density,
        levels=8,
        cmap="viridis",
        linewidths=1.4,
    )
    plot_axis.clabel(contours, inline=True, fontsize=8, fmt="%.03f")
    plot_axis.set(
        title="Bivariate normal density, correlation = 0.65",
        xlabel="X",
        ylabel="Y",
        aspect="equal",
    )
    plot_axis.grid(alpha=0.2)
    figure
    return figure,


@app.cell
def _(GT, correlation, pl):
    parameter_table = (
        GT(
            pl.DataFrame(
                {
                    "Parameter": ["Mean of X", "Mean of Y", "Standard deviation", "Correlation"],
                    "Value": [0.0, 0.0, 1.0, correlation],
                }
            )
        )
        .tab_header(title="Distribution parameters")
        .fmt_number(columns="Value", decimals=2)
    )
    parameter_table
    return parameter_table,


@app.cell
def _(mo):
    mo.md("""
    ## Findings and limitations

    Positive correlation rotates the high-density ellipses toward the diagonal,
    showing that larger values of X tend to occur with larger values of Y.
    This note uses a fixed covariance matrix and a finite plotting range, so it
    is a visual example rather than an estimate from observed data.
    """)
    return


if __name__ == "__main__":
    app.run()