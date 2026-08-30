import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Regular polygons in a unit circle

    Each panel places a regular polygon inside a circle of radius one. Repeating
    the first vertex closes the polygon, so its boundary is drawn completely.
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
    polygon_sides = np.arange(3, 15)
    circle_angles = np.linspace(0, 2 * np.pi, 200)
    return circle_angles, polygon_sides


@app.cell
def _(circle_angles, np, polygon_sides, plt):
    figure, plot_axes = plt.subplots(4, 3, figsize=(9, 12), constrained_layout=True)

    for plot_axis, side_count in zip(plot_axes.flat, polygon_sides, strict=True):
        vertex_angles = np.linspace(0, 2 * np.pi, side_count, endpoint=False)
        polygon_x = np.cos(vertex_angles)
        polygon_y = np.sin(vertex_angles)
        closed_x = np.append(polygon_x, polygon_x[0])
        closed_y = np.append(polygon_y, polygon_y[0])

        plot_axis.plot(circle_angles, np.sin(circle_angles), color="#34495e", linewidth=1.2)
        plot_axis.fill(closed_x, closed_y, color="#2a9d8f", alpha=0.25)
        plot_axis.plot(closed_x, closed_y, color="#2a9d8f", linewidth=1.4)
        plot_axis.text(0, 0, rf"$A_{{{side_count}}}$", ha="center", va="center", fontsize=12)
        plot_axis.set_aspect("equal")
        plot_axis.set_xlim(-1.15, 1.15)
        plot_axis.set_ylim(-1.15, 1.15)
        plot_axis.set_title(f"{side_count}-gon")
        plot_axis.set_xticks([])
        plot_axis.set_yticks([])

    figure.suptitle("Regular polygons inscribed in the unit circle", fontsize=15)
    figure
    return figure,


@app.cell
def _(GT, np, pl, polygon_sides):
    circle_area = np.pi
    polygon_summary = pl.DataFrame(
        {
            "Sides": polygon_sides,
            "Perimeter": 2 * polygon_sides * np.sin(np.pi / polygon_sides),
            "Area": 0.5 * polygon_sides * np.sin(2 * np.pi / polygon_sides),
            "Area gap to pi": circle_area - 0.5 * polygon_sides * np.sin(2 * np.pi / polygon_sides),
        }
    )
    summary_table = (
        GT(polygon_summary)
        .tab_header(title="Inscribed polygon area approaches pi")
        .fmt_number(columns=["Perimeter", "Area", "Area gap to pi"], decimals=4)
        .data_color(
            columns="Area gap to pi",
            palette=["#d9f0d3", "#f6bd60", "#d62828"],
            domain=[0, float(polygon_summary["Area gap to pi"].max())],
            autocolor_text=True,
        )
    )
    summary_table
    return polygon_summary, summary_table


@app.cell
def _(mo):
    mo.md(r"""
    ## Findings and limitations

    As the side count increases, the regular polygons more closely approximate
    the circle. Their perimeters approach $2\pi$ and their areas approach
    $\pi$. This illustration uses only inscribed polygons, so both measures
    remain below the corresponding circle measure for every finite side count.
    """)
    return


if __name__ == "__main__":
    app.run()