import marimo

__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import polars as pl


    return


@app.cell
def _():
    import os
    import numpy as np
    import pandas as pd
    import matplotlib.pyplot as plt
    from great_tables import GT, style, loc

    # ---------------------------------------------------------------
    # 1. Function and dense sample points
    # ---------------------------------------------------------------
    f = lambda x: x**2
    x_vals = np.linspace(-2.0, 2.0, 17)

    # ---------------------------------------------------------------
    # 2. Mini curve images (narrow domain)
    # ---------------------------------------------------------------
    os.makedirs("curves", exist_ok=True)
    img_names = []

    for i, v in enumerate(x_vals):
        xs = np.linspace(v - 0.15, v + 0.15, 200)
        fig, ax = plt.subplots(figsize=(0.7, 0.7), dpi=200)
        ax.plot(xs, f(xs), lw=1.8, color="#08306B")
        ax.scatter([v], [f(v)], s=12, color="#D73027", zorder=3)
        ax.set_ylim(f(v) - 0.6, f(v) + 0.6)
        ax.set_xticks([]); ax.set_yticks([])
        name = f"curve_{i:02d}.png"
        fig.savefig(f"curves/{name}", transparent=True, bbox_inches="tight")
        plt.close(fig)
        img_names.append(name)

    # ---------------------------------------------------------------
    # 3. Build DataFrame
    #    - "Item" -> stub labels (rowname_col)
    #    - "sel"  -> helper column for row selection (kept in data, hidden)
    # ---------------------------------------------------------------
    cols = [f"x{i:02d}" for i in range(len(x_vals))]

    df = pd.DataFrame({"Item": ["Input x", "Return f(x)", "Local curve"],
                       "sel":  ["input",  "return",       "curve"]})
    for c, v, img in zip(cols, x_vals, img_names):
        df[c] = [v, f(v), img]

    # ---------------------------------------------------------------
    # 4. Style with great_tables
    # ---------------------------------------------------------------
    gt_table = (
        GT(df, rowname_col="Item")          # "Item" becomes the stub
        .tab_header(
            title="Function Variation of f(x) = x²",
            subtitle="17 interpolated points — heatmap on return values"
        )
        .tab_stubhead(label="car")
        # Row 1: input values
        .fmt_number(columns=cols, rows=lambda d: d["sel"] == "input", decimals=2)
        # Row 2: return values + HEATMAP
        .fmt_number(columns=cols, rows=lambda d: d["sel"] == "return", decimals=2)
        .data_color(
            columns=cols,
            #direction="row",
            rows=lambda d: d["sel"] == "return",
            #method = "numeric",     # <-- WORKS now
            palette=["#F7FBFF", "#C6DBEF", "#6BAED6", "#2171B5", "#08306B"],
        
        )
        # white bold text so numbers read well on dark cells
        .tab_style(
            style=style.text(color="white", weight="bold"),
            locations=loc.body(columns=cols, rows=lambda d: d["sel"] == "return")
        )
        # Row 3: mini curves
        .fmt_image(
            columns=cols,
            rows=lambda d: d["sel"] == "curve",
            path="curves",
            height="42px",
        )
        # ---- PADDING: the correct way in Python great_tables ----
        .tab_options(data_row_padding="2px")          # compact cells, heatmap look
        # ---- Styling ----
        .tab_style(
            style=style.borders(sides="all", color="white", weight="2px"),
            locations=loc.body(columns=cols)
        )
        .tab_style(
            style=style.text(size="13px", weight="bold"),
            locations=loc.stub()
        )
        .cols_width({c: "68px" for c in cols})
        .cols_hide("sel")                              # hide the helper column
    )

    gt_table
    return GT, np, os, pd, plt


@app.cell
def _(GT, cm, html, np, os, pd, plt):
    def table2():

        # ---------------------------------------------------------------
        # 1. Function and dense sample points
        # ---------------------------------------------------------------
        f = lambda x: x**2
        x_vals = np.linspace(-2.0, 2.0, 17)

        # ---------------------------------------------------------------
        # 2. Mini curve images (row 3)
        # ---------------------------------------------------------------
        os.makedirs("curves", exist_ok=True)
        img_names = []

        for i, v in enumerate(x_vals):
            xs = np.linspace(v - 0.15, v + 0.15, 200)
            fig, ax = plt.subplots(figsize=(0.7, 0.7), dpi=200)
            ax.plot(xs, f(xs), lw=1.8, color="#08306B")
            ax.scatter([v], [f(v)], s=12, color="#D73027", zorder=3)
            ax.set_ylim(f(v) - 0.6, f(v) + 0.6)
            ax.set_xticks([]); ax.set_yticks([])
            for s in ax.spines.values():
                s.set_color("#CCCCCC")
            name = f"curve_{i:02d}.png"
            fig.savefig(f"curves/{name}", transparent=True, bbox_inches="tight")
            plt.close(fig)
            img_names.append(name)

        # ---------------------------------------------------------------
        # 3. Compute heatmap colors with a real matplotlib colormap
        #    (this replaces data_color entirely)
        # ---------------------------------------------------------------
        y_vals = f(x_vals)
        norm   = (y_vals - y_vals.min()) / (y_vals.max() - y_vals.min())   # 0..1

        def heat_color(n, cmap_name="Blues"):
            rgb = cm.get_cmap(cmap_name)(0.15 + 0.85 * n)   # skip near-white end
            return "#{:02x}{:02x}{:02x}".format(*(int(255 * c) for c in rgb[:3]))

        bg_colors = [heat_color(n) for n in norm]
        fg_colors = ["white" if n > 0.55 else "#08306B" for n in norm]  # readable text

        # ---------------------------------------------------------------
        # 4. Build DataFrame with raw-HTML cells
        #    (abs path makes <img> work no matter where the kernel runs)
        # ---------------------------------------------------------------
        abs_dir = os.path.abspath("curves").replace("\\", "/")

        rows = {"Item": ["Input x", "Return f(x)", "Local curve"]}
        for i, (v, y, bg, fg, img) in enumerate(zip(x_vals, y_vals, bg_colors, fg_colors, img_names)):
            col = f"x{i:02d}"
            rows[col] = [
                f"{v:.2f}",                                              # row 1: plain text
                html(                                                     # row 2: heatmap cell
                    f'<div style="background:{bg}; color:{fg}; '
                    f'padding:8px 4px; text-align:center; '
                    f'font-weight:bold; border-radius:3px;">{y:.2f}</div>'
                ),
                html(                                                     # row 3: curve image
                    f'<img src="curves/{img}" '
                    f'style="height:42px; display:block; margin:auto;">'
                ),
            ]

        df = pd.DataFrame(rows)

        # ---------------------------------------------------------------
        # 5. Assemble the table — NO data_color, NO fmt_image, NO selectors
        # ---------------------------------------------------------------
        gt_table = (
            GT(df, rowname_col="Item")
            .tab_header(
                title="Function Variation of f(x) = x²",
                subtitle="Heatmap + local curves, rendered via raw HTML"
            )
            .tab_stubhead(label="car")
            .cols_width({f"x{i:02d}": "68px" for i in range(len(x_vals))} | {"Item": "110px"})
        )

        return gt_table
    table2()   # display

    return


if __name__ == "__main__":
    app.run()
