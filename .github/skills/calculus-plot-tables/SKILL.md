---
name: calculus-plot-tables
description: "Create Marimo calculus visualizations for single-variable or two-variable functions, including explanatory Great Tables summaries with heatmap-style color encoding. Use when plotting derivatives, integrals, limits, curves, surfaces, contours, approximation error, or function-value tables for calculus learning."
argument-hint: "Describe the function, variables, and concept to visualize"
---

# Calculus Plot Tables

Create runnable Marimo notes that pair a mathematically faithful plot with a
small Great Tables summary. The visual and table should explain the same
calculus idea rather than repeat raw values without purpose.

## When to Use

- Plotting a one-variable function, derivative, integral, tangent line, or
  approximation sequence.
- Plotting a two-variable surface, contour map, partial derivative, gradient,
  or level set.
- Showing convergence, residual, error, distance, or area approximation in a
  table with a heatmap-style color scale.

## Workflow

1. Start with a precise mathematical definition, domain, units, and any
   constraints. State the concept in a `mo.md()` cell.
2. Use NumPy to create the evaluation grid. Check for invalid values, empty
   domains, singularities, and discontinuities before plotting.
3. Select the plot that matches the concept:
    - One variable: line plot, filled area, tangent/normal overlay, or a
       discrete approximation sequence. When a derivative exists, add short
       tangent-line segments at several representative points to show local
       slope without obscuring the function curve.
   - Two variables: contour plot for level sets; surface plot only when height
     is central to the explanation.
4. Label all axes and use a title that names the function or relationship. Use
   an accessible palette and avoid misleading axis truncation.
5. Build a compact `polars.DataFrame` of values that a learner needs to compare.
   Use `great_tables.GT` to render it in the note.
6. Add a heatmap-style fill with `GT.data_color()` only for a quantitative
   learning signal, such as absolute error, residual, area gap, or distance to
   a limiting value. Set an explicit domain so colors remain interpretable.
7. Include a final `mo.md()` cell with findings and limitations.

## One-Variable Table Pattern

For a function $f(x)$, include a small selection of representative $x$ values
and columns such as $f(x)$, $f'(x)$, accumulated area, or approximation error.
For convergence examples, color the nonnegative error column so smaller values
are visually distinct from larger values.

For tangent segments at points $x_0$, use the local linearization
$L(x)=f(x_0)+f'(x_0)(x-x_0)$ over a short interval around each point. Mark each
point $(x_0, f(x_0))$, distinguish tangent segments from the main curve with a
secondary color or dashed line, and include a legend entry or direct label.

```python
summary_table = (
    GT(sample_values)
    .tab_header(title="Approximation approaches its limit")
    .fmt_number(columns=["Approximation", "Absolute error"], decimals=4)
    .data_color(
        columns="Absolute error",
        palette=["#d9f0d3", "#f6bd60", "#d62828"],
        domain=[0, float(sample_values["Absolute error"].max())],
        autocolor_text=True,
    )
)
```

## Two-Variable Table Pattern

Do not mirror every cell of a dense $x \times y$ plot grid in a table. Instead,
summarize interpretable points or slices: selected coordinates, extrema,
critical points, or contour levels. Useful columns include `x`, `y`, `f(x, y)`,
and a derived learning signal such as gradient magnitude or distance from an
optimum. Apply `data_color()` to that derived signal when it helps comparison.

## Validation

1. Run `marimo check <note>.py`.
2. Export a no-code HTML artifact with `marimo export html ... --no-include-code`.
3. Confirm the export contains the plot and Great Tables markup, including the
   table title and the color styling.
4. For publication, export the note to the `website/` Quarto project, run
   `quarto render website`, and verify the plot asset and table appear in the
   rendered page.