import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Product rule as an area decomposition

    Increasing both factors in $f(x)g(x)$ creates a larger rectangle. Its new
    area separates into the original area, two rectangular strips, and the
    small corner rectangle:

    $$
    [f(x)+\Delta f][g(x)+\Delta g]
    = f(x)g(x) + g(x)\Delta f + f(x)\Delta g + \Delta f\Delta g.
    $$
    """)
    return mo,


@app.cell
def _():
    import matplotlib.pyplot as plt
    import numpy as np
    import polars as pl
    from great_tables import GT
    from matplotlib.patches import Rectangle

    return GT, Rectangle, np, pl, plt


@app.cell
def _():
    f_value = 3.0
    g_value = 5.0
    delta_f = 1.2
    delta_g = 1.5
    return delta_f, delta_g, f_value, g_value


@app.cell
def _(Rectangle, delta_f, delta_g, f_value, g_value, plt):
    figure, plot_axis = plt.subplots(figsize=(10, 6.5))
    total_width = g_value + delta_g
    total_height = f_value + delta_f

    regions = [
        (0, 0, g_value, f_value, "#ffffff", r"$f(x)g(x)$"),
        (0, f_value, g_value, delta_f, "#dce8ff", r"$g(x)\Delta f$"),
        (g_value, 0, delta_g, f_value, "#e6f4ea", r"$f(x)\Delta g$"),
        (g_value, f_value, delta_g, delta_f, "#f6bd60", r"$\Delta f\Delta g$"),
    ]
    for left, bottom, width, height, color, label in regions:
        plot_axis.add_patch(
            Rectangle((left, bottom), width, height, facecolor=color, edgecolor="#155eef", linewidth=1.7)
        )
        plot_axis.text(left + width / 2, bottom + height / 2, label, ha="center", va="center", fontsize=17)

    plot_axis.add_patch(
        Rectangle((0, 0), total_width, total_height, fill=False, edgecolor="#111827", linewidth=2.2)
    )
    plot_axis.annotate(r"$g(x)$", (g_value / 2, -0.42), ha="center", fontsize=16, color="#155eef")
    plot_axis.annotate(r"$\Delta g$", (g_value + delta_g / 2, -0.42), ha="center", fontsize=16, color="#155eef")
    plot_axis.annotate(r"$f(x)$", (-0.48, f_value / 2), ha="center", va="center", fontsize=16, color="#155eef")
    plot_axis.annotate(r"$\Delta f$", (-0.48, f_value + delta_f / 2), ha="center", va="center", fontsize=16, color="#155eef")
    plot_axis.annotate(
        r"$[f(x)+\Delta f][g(x)+\Delta g]$",
        (total_width / 2, total_height + 0.35),
        ha="center",
        fontsize=17,
    )
    plot_axis.set_xlim(-0.8, total_width + 0.25)
    plot_axis.set_ylim(-0.7, total_height + 0.8)
    plot_axis.set_aspect("equal")
    plot_axis.axis("off")
    figure
    return figure,


@app.cell
def _(GT, delta_f, delta_g, f_value, g_value, pl):
    area_terms = pl.DataFrame(
        {
            "Region": ["Original rectangle", "Height increment", "Width increment", "Corner increment"],
            "Area expression": [r"f(x) g(x)", r"g(x) Delta f", r"f(x) Delta g", r"Delta f Delta g"],
            "Area": [
                f_value * g_value,
                g_value * delta_f,
                f_value * delta_g,
                delta_f * delta_g,
            ],
        }
    )
    total_area = (f_value + delta_f) * (g_value + delta_g)
    summary_table = (
        GT(area_terms)
        .tab_header(title="Rectangle area split", subtitle=f"Total new area = {total_area:.2f}")
        .fmt_number(columns="Area", decimals=2)
        .data_color(
            columns="Area",
            palette=["#dce8ff", "#e6f4ea", "#f6bd60", "#d62828"],
            domain=[0, float(area_terms["Area"].max())],
            autocolor_text=True,
        )
    )
    summary_table
    return area_terms, summary_table


@app.cell
def _(mo):
    mo.md(r"""
    ## Findings and limitations

    Dividing the total change in area by $h$ and taking the limit as
    $h$ approaches zero makes the corner term $Delta f\Delta g / h$
    vanish. The two strips give the product rule:

        The two strips give the product rule:

        $$[f(x)g(x)]' = f'(x)g(x) + f(x)g'(x)$$

    The numeric dimensions here are an illustrative snapshot; the geometric
    identity itself holds for any positive factor values and increments.
    """)
    return


if __name__ == "__main__":
    app.run()