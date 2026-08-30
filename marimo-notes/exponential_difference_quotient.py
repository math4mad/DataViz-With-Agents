import marimo


__generated_with = "0.24.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Numerical values for a difference quotient

    For $f(x)=2^x$, the forward difference quotient at $x=0$ is

    $$
    \frac{f(0+h)-f(0)}{h}=\frac{2^h-1}{h}.
    $$

    As $h$ approaches zero, these numerical values approach the exact
    derivative $f'(0)=\ln 2$.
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
    h_values = np.array([-1.0, -0.5, -0.25, -0.125, -0.0625, 0.0625, 0.125, 0.25, 0.5, 1.0])
    quotient_values = np.expm1(h_values * np.log(2)) / h_values
    exact_derivative = np.log(2)
    plot_h_values = np.linspace(-1, 1, 500)
    plot_h_values = plot_h_values[np.abs(plot_h_values) > 1e-12]
    plot_quotient_values = np.expm1(plot_h_values * np.log(2)) / plot_h_values
    return exact_derivative, h_values, plot_h_values, plot_quotient_values, quotient_values


@app.cell
def _(exact_derivative, h_values, plot_h_values, plot_quotient_values, plt, quotient_values):
    figure, plot_axis = plt.subplots(figsize=(8, 5))
    plot_axis.plot(
        plot_h_values,
        plot_quotient_values,
        color="#264653",
        linewidth=2.4,
        label=r"$(2^h - 1) / h$",
    )
    plot_axis.scatter(h_values, quotient_values, color="#e76f51", s=40, zorder=3, label="Table values")
    plot_axis.axhline(exact_derivative, color="#2a9d8f", linewidth=2, linestyle="--", label=r"Exact value $\ln 2$")
    plot_axis.axvline(0, color="#6c757d", linewidth=0.8)
    plot_axis.set(
        title=r"Difference quotient for $f(x)=2^x$ near $x=0$",
        xlabel=r"Increment $h$",
        ylabel="Difference quotient",
        xlim=(-1, 1),
        ylim=(0.45, 1.05),
    )
    plot_axis.grid(alpha=0.25)
    plot_axis.legend(frameon=False)
    figure
    return figure,


@app.cell
def _(GT, exact_derivative, h_values, np, pl, quotient_values):
    quotient_summary = pl.DataFrame(
        {
            "h": h_values,
            "2^h": np.exp2(h_values),
            "Difference quotient": quotient_values,
            "Absolute error": np.abs(quotient_values - exact_derivative),
        }
    )
    summary_table = (
        GT(quotient_summary)
        .tab_header(title=r"Difference quotients approaching ln(2)")
        .fmt_number(columns=quotient_summary.columns, decimals=6)
        .data_color(
            columns="Absolute error",
            palette=["#d9f0d3", "#f6bd60", "#d62828"],
            domain=[0, float(quotient_summary["Absolute error"].max())],
            autocolor_text=True,
        )
    )
    summary_table
    return quotient_summary, summary_table


@app.cell
def _(mo):
    mo.md(r"""
    ## Findings and limitations

    Quotients from both sides of zero move toward $f'(0)=\ln 2$. The error
    heatmap becomes lighter as $|h|$ decreases, revealing the numerical
    convergence. Very small increments can eventually introduce floating-point
    roundoff error, which is not visible at these step sizes.
    """)
    return


if __name__ == "__main__":
    app.run()