import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Three sine functions near the origin

    The functions $\sin(x)$, $\sin(2x)$, and $\sin(3x)$ are shown only on
    $[-\pi/2, \pi/2]$. This narrow range makes their shared zero and their
    increasingly steep behavior near $x=0$ easy to compare.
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
    x_values = np.linspace(-np.pi / 2, np.pi / 2, 500)
    sample_x_values = np.array([-np.pi / 2, -np.pi / 4, 0.0, np.pi / 4, np.pi / 2])
    return sample_x_values, x_values


@app.cell
def _(plt, x_values):
    figure, plot_axis = plt.subplots(figsize=(8, 5))
    plot_axis.plot(x_values, np.sin(x_values), color="#264653", linewidth=2.4, label=r"$\sin(x)$")
    plot_axis.plot(x_values, np.sin(2 * x_values), color="#e76f51", linewidth=2.4, label=r"$\sin(2x)$")
    plot_axis.plot(x_values, np.sin(3 * x_values), color="#2a9d8f", linewidth=2.4, label=r"$\sin(3x)$")
    plot_axis.axhline(0, color="#6c757d", linewidth=0.8)
    plot_axis.axvline(0, color="#6c757d", linewidth=0.8)
    plot_axis.set(
        title="Sine functions on a narrow interval",
        xlabel="x (radians)",
        ylabel="Function value",
        xlim=(-np.pi / 2, np.pi / 2),
        ylim=(-1.1, 1.1),
        xticks=[-np.pi / 2, -np.pi / 4, 0, np.pi / 4, np.pi / 2],
        xticklabels=[r"$-\pi/2$", r"$-\pi/4$", "0", r"$\pi/4$", r"$\pi/2$"],
    )
    plot_axis.grid(alpha=0.25)
    plot_axis.legend(frameon=False, ncol=3, loc="upper center")
    figure
    return figure,


@app.cell
def _(GT, np, pl, sample_x_values):
    sine_summary = pl.DataFrame(
        {
            "x (radians)": sample_x_values,
            "sin(x)": np.sin(sample_x_values),
            "sin(2x)": np.sin(2 * sample_x_values),
            "sin(3x)": np.sin(3 * sample_x_values),
        }
    ).with_columns(
        pl.max_horizontal("sin(x)", "sin(2x)", "sin(3x)").alias("Maximum value"),
        pl.min_horizontal("sin(x)", "sin(2x)", "sin(3x)").alias("Minimum value"),
    ).with_columns((pl.col("Maximum value") - pl.col("Minimum value")).alias("Curve spread"))
    summary_table = (
        GT(sine_summary)
        .tab_header(title="Sample values across three sine functions")
        .fmt_number(columns=sine_summary.columns, decimals=3)
        .data_color(
            columns="Curve spread",
            palette=["#d9f0d3", "#f6bd60", "#d62828"],
            domain=[0, float(sine_summary["Curve spread"].max())],
            autocolor_text=True,
        )
    )
    summary_table
    return sine_summary, summary_table


@app.cell
def _(mo):
    mo.md(r"""
    ## Findings and limitations

    All three functions equal zero at the origin, but their slopes there are
    $1$, $2$, and $3$. Away from the origin, higher-frequency curves separate
    faster, which is highlighted by the table's curve-spread heatmap. This
    narrow view emphasizes local behavior and does not show the full periodic
    pattern of the functions.
    """)
    return


if __name__ == "__main__":
    app.run()