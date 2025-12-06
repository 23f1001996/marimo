# This is a Marimo notebook.
# Your email → 23f1001996@ds.study.iitm.ac.in

import marimo

app = marimo.App()

# -----------------------------------------------
# CELL 1: Slider widget (user input)
# -----------------------------------------------
@app.cell
def cell1():
    import marimo as mo
    # Slider controls "k" which will influence later cells
    k = mo.ui.slider(start=1, stop=10, value=5, label="Select a multiplier (k)")
    k
    return k
# -----------------------------------------------

# -----------------------------------------------
# CELL 2: Computation depending on slider value
# -----------------------------------------------
@app.cell
def cell2(k):
    # This variable depends on the value chosen in cell1
    computed_value = k.value * 10
    computed_value
    return computed_value
# -----------------------------------------------

# -----------------------------------------------
# CELL 3: Dynamic Markdown output
# -----------------------------------------------
@app.cell
def cell3(k, computed_value):
    import marimo as mo
    # Markdown text updates interactively when slider moves
    mo.md(f"""
    ## Interactive Output

    You selected **k = {k.value}**.

    Therefore:

    - Computed value = `k × 10 = {computed_value}`
    - Example math equation:  
      \\[
      f(k) = k^2 + 3k + 1
      \\]

    This notebook demonstrates **reactive data flow**:
    - Cell 1 → produces `k`
    - Cell 2 → uses `k` to compute `computed_value`
    - Cell 3 → uses both to render dynamic Markdown
    """)
# -----------------------------------------------

if __name__ == "__main__":
    app.run()
