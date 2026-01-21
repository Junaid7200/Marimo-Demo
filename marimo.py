import marimo

__generated_with = "0.19.4"
app = marimo.App(width="medium", layout_file="layouts/marimo.slides.json")


@app.cell
def _(mo):
    mo.md(r"""
    # Marimo Notebook

    this notebook is a basic to advanced tutorial on marimo. To get started with it, you just gotta do `uv add marimo` in a uv project and then `uv run marimo edit .pyfilename`.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Reactive

    x and y are delcared after result, still there is no error, marimo read the cell with the variable declaration and initialization of x and then y and then result.
    """)
    return


@app.cell
def _(x, y):
    import marimo as mo

    result = x*y
    result
    return mo, result


@app.cell
def _(x):
    y = x + 1
    y
    return (y,)


@app.cell
def _():
    x = 10
    x
    return (x,)


@app.cell
def _(mo):
    mo.md(r"""
    ## UI Slider

    you can create simple UI with marimo and then that will be in sync with the notebook, as the slider moves, the value in the next cell changes.
    """)
    return


@app.cell
def _(mo):
    slider = mo.ui.slider(step=5, stop=100, start=1)
    slider
    return (slider,)


@app.cell
def _(slider):
    slider.value
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Execute markdown

    - You can execute markdown in python cells and have f-strings or CSS classes attached to that markdown.
    - the normal markdown has also been extended and we can make dropdowns without using html easily.
    """)
    return


@app.cell
def _(mo):
    mo.md("This will have a green border around it").callout(kind="success")
    return


@app.cell
def _(mo):
    mo.md("This will have a blue border around it").callout(kind="info")
    return


@app.cell
def _(mo):
    mo.md("This will have a orange border around it").callout(kind="warn")
    return


@app.cell
def _(mo):
    mo.md("This will have a red border around it and will also be centered").callout(kind="danger").center()
    return


@app.cell
def _(mo, result, x):
    mo.md(f"this is the value of x: {x} and this is the value of result: {result} and this is an f-string being rendered as markdown with CSS classes").style({"color": "yellow", "width": "300px"}).left()
    return


@app.cell
def _(mo, slider):
    mo.md(f"""
    - **The square of your value is:** {slider.value ** 2}
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// details | Some additional details

    These are the additional details
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// details | Some additional details
        type: info

    These are the additional details
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// details | Some additional details
        type: warn

    These are the additional details
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// details | Some additional details
        type: danger

    These are the additional details
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// attention | This is an attention markdown cell

    Pay attention to this text!
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    /// admonition | this is an admonition markdown cell

    Here's some information.
    ///
    """)
    return


@app.cell
def _(mo):
    mo.md("""
    <img src="public/perceptron_numerical.png" width="500" />

    or

    ![alt text](public/perceptron_numerical.png)
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## More interactive UI elements

    - you can have multiple UI elements in an array or a vstack or hstack
    - you can make forms with text areas and submit and clear buttons
    - you can have buttons with onclick handlers
    - you can have checkboxes and radio buttons
    - you also have the wigglystuff library that has many more cool widgets
    """)
    return


@app.cell
def _(mo):
    array = mo.ui.array([
        mo.ui.text(),
        mo.ui.slider(1, 10),
        mo.ui.date()
    ])
    array
    return (array,)


@app.cell
def _(array):
    array.value
    return


@app.cell
def _(mo):
    form = mo.ui.text_area(placeholder="...").form(bordered=False, submit_button_label="Done", submit_button_tooltip="Click to submit", show_clear_button=True, clear_button_label="Reset", clear_button_tooltip="Click to reset the form")
    return (form,)


@app.cell
def _(form, mo):
    mo.vstack([form, mo.md(f"Has value: {form.value}")])
    return


@app.cell
def _(form, mo):
    mo.hstack([form, mo.md(f"Has value: {form.value}")])
    return


@app.cell
def _(mo):
    form1 = (

    mo.md('''
        **Your form.**

        {name}

        {date}
    ''')

    .batch(

    name=mo.ui.text(label="name"),

    date=mo.ui.date(label="date"),

    )

    .form(show_clear_button=True, bordered=True)
    )
    form1
    return


@app.cell
def _(mo):
    button = mo.ui.button(
        value=0, on_click=lambda value: value + 1, label="increment", kind="warn"
    )
    button
    return (button,)


@app.cell
def _(button):
    button.value
    return


@app.cell
def _(mo):
    checkbox = mo.ui.checkbox(label="Check me!")
    checkbox
    return (checkbox,)


@app.cell
def _(checkbox):
    checkbox.value
    return


@app.cell
def _(mo):
    initial_code = """# implement foo below
    def increment(x):
        ...
    """

    code_editorr = mo.ui.code_editor(value=initial_code, language="python")
    code_editorr
    return


@app.cell
def _(mo):
    run_btn = mo.ui.run_button(label="Run this cell")
    run_btn
    return (run_btn,)


@app.cell
def _(run_btn):
    run_btn.value
    return


@app.cell
def _(mo, result, run_btn):
    mo.stop(not run_btn.value, "You need to click the run button to proceed.")
    print(result)
    return


@app.cell
def _():
    from wigglystuff import Slider2D

    slider_2d = Slider2D(width=300, height=300)
    slider_2d
    return


@app.cell
def _(mo):
    from wigglystuff import Paint

    mo.ui.anywidget(Paint())
    return


@app.cell
def _(mo):
    mo.md(r"""
    go to https://koaning.github.io/wigglystuff/ and explore more
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Manipulating DataFrames and visualizations
    """)
    return


@app.cell
def _(mo):
    import pandas as pd

    df = pd.DataFrame({"A": [1, 2, 3], "B": ["a", "b", "c"]})
    editor = mo.ui.data_editor(data=df, label="Edit Data")
    editor
    return (pd,)


@app.cell
def _(mo, pd):
    df_iris = pd.read_csv("https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv")
    mo.ui.data_explorer(df_iris)
    return (df_iris,)


@app.cell
def _(df_iris, mo):
    mo.ui.dataframe(df_iris)
    return


@app.cell
def _(df_iris):
    df_iris
    return


@app.cell
def _(df_iris, mo):
    selected_stuff = mo.ui.table(df_iris)
    selected_stuff
    return (selected_stuff,)


@app.cell
def _(selected_stuff):
    selected_stuff.value
    return


@app.cell
def _(selected_stuff):
    selected_stuff.value.plot(x="sepal_length", y="sepal_width", kind="scatter")
    return


@app.cell
def _(df_iris, mo):
    import altair as alt
    altair_widget = mo.ui.altair_chart(alt.Chart(df_iris).mark_point().encode(x="sepal_length", y="sepal_width", color="species"))
    return (altair_widget,)


@app.cell
def _(altair_widget, mo):
    mo.hstack(
        [altair_widget,
        altair_widget.value])
    return


@app.cell
def _(df_iris, mo):
    _df = mo.sql(
        f"""
        SELECT * FROM df_iris
        """
    )
    return


if __name__ == "__main__":
    app.run()
