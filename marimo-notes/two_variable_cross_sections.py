import marimo

__generated_with = "0.24.0"
app = marimo.App(width="full")


@app.cell
def _():
    import marimo as mo

    mo.md(r"""
    # Two-variable function cross-sections

    A function of two variables can be studied as related one-variable
    functions. For the saddle surface

    $$
    f(x,y)=x^2-y^2,
    $$

    holding $y$ fixed traces curves in the $x$ direction, while holding $x$
    fixed traces curves in the $y$ direction.
    """)
    return (mo,)


@app.cell
def _():
    import matplotlib.pyplot as plt
    import numpy as np
    import polars as pl
    from great_tables import GT

    return np, plt


@app.cell
def _(np):
    surface_axis = np.linspace(-3, 3, 121)
    slice_values = np.array([-2, -1, 0, 1, 2])


    # def saddle_function(x, y):
    #     return x**2 - y**2

    def f1(x, y): return x**2 - y**2
    def f2(x, y): return 1.23**(-(x**2) -(y**2))
    def f3(x, y): return y**2+0*x
    def f4(x, y) : return 2 + 2*x -y
    def f5(x, y) :return  x + 2*y + 3
    def f6(x, y) :return x**2 + y**2
    def f7(x, y) :return -x**2 - y**2
    def f8(x, y) : return x**2 +0*y
    function_arr=np.array([f1,f2,f3,f4,f5,f6,f7,f8])
    #function_label = r"$f(x, y)=x^2-y^2$"
    x_grid, y_grid = np.meshgrid(surface_axis, surface_axis)
    #surface_values = saddle_function(x_grid, y_grid)
    return function_arr, slice_values


@app.cell
def _(np):
    latexstr_arr=np.array([r"$f(x, y) = x^2 - y^2$",r"$f(x,y)=ℯ^{−x^2 −y^2}$",r"$f(x,y)=y^2$",
    r"$f(x,y)=2 + 2x - y$",r"$f(x,y)=x + 2y + 3$",r"$f(x,y)=x^2 + y^2$",r"$f(x,y)=-(x^2+y^2)$",r"$f(x,y)=x^2$"])
    return (latexstr_arr,)


@app.cell
def _(function_arr, latexstr_arr, np, plt, slice_values):
    def plot_cross_sections(function,function_label):
    
        surface_axis = np.linspace(-3, 3, 121)
        x_grid, y_grid = np.meshgrid(surface_axis, surface_axis)
    
        surface_values = function(x_grid, y_grid)
        figure = plt.figure(figsize=(13, 9), constrained_layout=True)
        grid_spec = figure.add_gridspec(2, 3, height_ratios=[1.25, 1])
        fixed_y_axis = figure.add_subplot(grid_spec[0, 0], projection="3d")
        surface_plot_axis = figure.add_subplot(grid_spec[0, 1], projection="3d")
        fixed_x_axis = figure.add_subplot(grid_spec[0, 2], projection="3d")
        fixed_y_2d_axis = figure.add_subplot(grid_spec[1, 0])
        combined_axis = figure.add_subplot(grid_spec[1, 1], projection="3d")
        fixed_x_2d_axis = figure.add_subplot(grid_spec[1, 2])

        surface_plot_axis.plot_surface(x_grid, y_grid, surface_values, cmap="Blues", alpha=0.8, linewidth=0)
        combined_axis.plot_surface(x_grid, y_grid, surface_values, cmap="Blues", alpha=0.55, linewidth=0)
        for fixed_y in slice_values:
            cross_section = function(surface_axis, fixed_y)
            fixed_y_axis.plot(surface_axis, np.full_like(surface_axis, fixed_y), cross_section, color="#1f2937", linewidth=2)
            fixed_y_2d_axis.plot(surface_axis, cross_section, color="#1f2937", linewidth=2)
            combined_axis.plot(surface_axis, np.full_like(surface_axis, fixed_y), cross_section, color="#1f2937", linewidth=2)
        for fixed_x in slice_values:
            cross_section = function(fixed_x, surface_axis)
            fixed_x_axis.plot(np.full_like(surface_axis, fixed_x), surface_axis, cross_section, color="#e76f51", linewidth=2)
            fixed_x_2d_axis.plot(surface_axis, cross_section, color="#e76f51", linewidth=2)
            combined_axis.plot(np.full_like(surface_axis, fixed_x), surface_axis, cross_section, color="#e76f51", linewidth=2)

        fixed_y_axis.set(title="Fixed y: vary x", xlabel="x", ylabel="y", zlabel="f(x, y)")
        surface_plot_axis.set(title="Surface", xlabel="x", ylabel="y", zlabel="f(x, y)")
        fixed_x_axis.set(title="Fixed x: vary y", xlabel="x", ylabel="y", zlabel="f(x, y)")
        combined_axis.set(title="Surface and cross-sections", xlabel="x", ylabel="y", zlabel="f(x, y)")
        fixed_y_2d_axis.set(title="Fixed-y slices", xlabel="x", ylabel="f(x, y)")
        fixed_x_2d_axis.set(title="Fixed-x slices", xlabel="y", ylabel="f(x, y)")
        for two_dimensional_axis in [fixed_y_2d_axis, fixed_x_2d_axis]:
            two_dimensional_axis.axhline(0, color="#6c757d", linewidth=0.8)
            two_dimensional_axis.axvline(0, color="#6c757d", linewidth=0.8)
            two_dimensional_axis.grid(alpha=0.25)
        figure.suptitle(f"Cross-sections of {function_label}", fontsize=16)
        return figure


    def plot_function(num): return plot_cross_sections(function_arr[num],latexstr_arr[num])

    return (plot_function,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


@app.cell
def _(plot_function):
    figure1 = plot_function(0)
    figure1
    return


@app.cell
def _(plot_function):
    fig2=plot_function(1)
    fig2
    return


@app.cell
def _(plot_function):
    fig3=plot_function(3)
    fig3
    return


@app.cell
def _(plot_function):
    fig4=plot_function(4)
    fig4
    return


@app.cell
def _(plot_function):
    fig5=plot_function(5)
    fig5
    return


@app.cell
def _(plot_function):
    fig6=plot_function(6)
    fig6
    return


@app.cell
def _(plot_function):
    fig8=plot_function(2)
    fig8
    return


@app.cell
def _(plot_function):
    fig10=plot_function(7)
    fig10
    return


if __name__ == "__main__":
    app.run()
