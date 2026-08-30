import marimo

__generated_with = "0.24.0"
app = marimo.App()


@app.cell
def _():
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle


    return Rectangle, plt


@app.cell
def _():
    # Dimensions (adjust to scale the diagram)
    g_x = 6    # Width of the "g(x)" region
    delta_g = 2  # Width of the "Δg" region
    f_x = 4    # Height of the "f(x)" region
    delta_f = 1.5  # Height of the "Δf" region
    return delta_f, delta_g, f_x, g_x


@app.cell
def _(Rectangle, delta_f, delta_g, f_x, g_x, plt):
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.set_xlim(0, g_x + delta_g + 1)  # Add space on the right
    ax.set_ylim(0, f_x + delta_f + 1)  # Add space on the top
    ax.set_aspect('equal')  # Ensure squares look square
    ax.axis('off')  # Hide axes

    # --- Draw the Big Rectangle (Border Only) ---
    big_rect = Rectangle(
        (0, 0),          # Bottom-left corner
        g_x + delta_g,   # Total width
        f_x + delta_f,   # Total height
        linewidth=2,
        edgecolor='black',
        facecolor='none'
    )
    ax.add_patch(big_rect)

    # --- Draw Vertical/Horizontal Dividers ---
    ax.axvline(x=g_x, color='blue', linewidth=1.5)  # Vertical divider (g(x) vs Δg)
    ax.axhline(y=f_x, color='blue', linewidth=1.5)  # Horizontal divider (f(x) vs Δf)

    # --- Draw the Four Small Rectangles (Filled with Light Blue) ---
    # 1. Bottom-Left: Area = f(x)·g(x)
    rect1 = Rectangle(
        (0, 0),
        g_x,
        f_x,
        facecolor='lightblue',
        alpha=0.7,
        edgecolor='blue'
    )
    ax.add_patch(rect1)

    # 2. Bottom-Right: Area = f(x)·Δg
    rect2 = Rectangle(
        (g_x, 0),
        delta_g,
        f_x,
        facecolor='lightblue',
        alpha=0.7,
        edgecolor='blue'
    )
    ax.add_patch(rect2)

    # 3. Top-Left: Area = Δf·g(x)
    rect3 = Rectangle(
        (0, f_x),
        g_x,
        delta_f,
        facecolor='lightblue',
        alpha=0.7,
        edgecolor='blue'
    )
    ax.add_patch(rect3)

    # 4. Top-Right: Area = Δf·Δg
    rect4 = Rectangle(
        (g_x, f_x),
        delta_g,
        delta_f,
        facecolor='lightblue',
        alpha=0.7,
        edgecolor='blue'
    )
    ax.add_patch(rect4)
    return (ax,)


@app.cell
def _(ax, delta_f, delta_g, f_x, g_x):
    # --- Left Side Labels (Δf, f(x), f(x+h)) ---
    ax.text(
        -0.5,  # Left of the axis
        f_x / 2,  # Middle of bottom-left rectangle
        'Δf',
        ha='right',
        va='center',
        fontsize=12,
        color='blue'
    )
    ax.text(
        -0.5,
        f_x + delta_f / 2,  # Middle of top-left rectangle
        'f(x+h)',
        ha='right',
        va='center',
        fontsize=12
    )
    ax.text(
        -0.5,
        f_x / 2 - 0.5,  # Below f(x)
        'f(x)',
        ha='right',
        va='center',
        fontsize=12
    )

    # --- Bottom Labels (g(x), Δg, g(x+h)) ---
    ax.text(
        g_x / 2,  # Middle of bottom-left rectangle
        -0.5,  # Below the axis
        'g(x)',
        ha='center',
        va='top',
        fontsize=12,
        color='blue'
    )
    ax.text(
        g_x + delta_g / 2,  # Middle of bottom-right rectangle
        -0.5,
        'Δg',
        ha='center',
        va='top',
        fontsize=12,
        color='blue'
    )
    ax.text(
        (g_x + delta_g) / 2,  # Middle of the entire bottom
        -1.0,  # Further below
        'g(x+h)',
        ha='center',
        va='top',
        fontsize=12
    )

    # --- Area Labels Inside Each Region ---
    ax.text(
        g_x / 2,  # Middle of bottom-left
        f_x / 2,  # Middle of bottom-left
        'Area = f(x)·g(x)',
        ha='center',
        va='center',
        fontsize=10
    )
    ax.text(
        g_x + delta_g / 2,  # Middle of bottom-right
        f_x / 2,  # Middle of bottom-right
        'Area = f(x)·Δg',
        ha='center',
        va='center',
        fontsize=10,
        rotation=90  # Rotate text vertically
    )
    ax.text(
        g_x / 2,  # Middle of top-left
        f_x + delta_f / 2,  # Middle of top-left
        'Area = Δf·g(x)',
        ha='center',
        va='center',
        fontsize=10
    )
    ax.text(
        g_x + delta_g / 2,  # Middle of top-right
        f_x + delta_f / 2,  # Middle of top-right
        'Area = Δf·Δg',
        ha='center',
        va='center',
        fontsize=10
    )
    return


@app.cell
def _(ax, delta_f, delta_g, f_x, g_x):
    # Arrow to Top-Left Region (Area = Δf·g(x))
    ax.annotate(
        '',  # No text
        xy=(g_x / 2, f_x + delta_f + 0.3),  # End of arrow
        xytext=(g_x / 2, f_x + delta_f - 0.3),  # Start of arrow
        arrowprops=dict(arrowstyle='->', color='blue')
    )

    # Arrow to Top-Right Region (Area = Δf·Δg)
    ax.annotate(
        '',
        xy=(g_x + delta_g / 2, f_x + delta_f + 0.3),
        xytext=(g_x + delta_g / 2, f_x + delta_f - 0.3),
        arrowprops=dict(arrowstyle='->', color='blue')
    )

    # Arrow to Bottom-Right Region (Area = f(x)·Δg)
    ax.annotate(
        '',
        xy=(g_x + delta_g + 0.3, f_x / 2),
        xytext=(g_x - 0.3, f_x / 2),
        arrowprops=dict(arrowstyle='->', color='blue')
    )
    return


@app.cell
def _(plt):
    # Title
    plt.title("Product Rule for Differentiation (Area Interpretation)", 
              fontsize=14, fontweight='bold')

    # Adjust layout and show
    plt.tight_layout()
    plt.show()
    return


if __name__ == "__main__":
    app.run()
