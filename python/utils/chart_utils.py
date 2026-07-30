import os
import plotly.express as px

# -------------------------------------------------
# Output Folder
# -------------------------------------------------

PROJECT_ROOT = os.path.dirname(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

CHART_FOLDER = os.path.join(PROJECT_ROOT, "images", "charts")

os.makedirs(CHART_FOLDER, exist_ok=True)


# -------------------------------------------------
# Theme
# -------------------------------------------------

def apply_theme(fig):

    fig.update_layout(

        template="plotly_white",

        title_x=0.5,

        font=dict(
            family="Arial",
            size=14
        ),

        margin=dict(
            l=30,
            r=30,
            t=70,
            b=30
        )
    )

    return fig


# -------------------------------------------------
# Save Chart
# -------------------------------------------------

def save_chart(fig, filename):

    png = os.path.join(
        CHART_FOLDER,
        filename + ".png"
    )

    html = os.path.join(
        CHART_FOLDER,
        filename + ".html"
    )

    fig.write_image(png)

    fig.write_html(html)

    print(f"✓ {filename} saved")


# -------------------------------------------------
# BAR CHART
# -------------------------------------------------

def create_bar(df, x, y, title):

    fig = px.bar(
        df,
        x=x,
        y=y,
        title=title,
        text_auto=True
    )

    return apply_theme(fig)


# -------------------------------------------------
# LINE CHART
# -------------------------------------------------

def create_line(df, x, y, title):

    fig = px.line(
        df,
        x=x,
        y=y,
        title=title,
        markers=True
    )

    return apply_theme(fig)


# -------------------------------------------------
# PIE CHART
# -------------------------------------------------

def create_pie(df, names, values, title):

    fig = px.pie(
        df,
        names=names,
        values=values,
        title=title
    )

    return apply_theme(fig)


# -------------------------------------------------
# HISTOGRAM
# -------------------------------------------------

def create_histogram(df, column, title):

    fig = px.histogram(
        df,
        x=column,
        title=title
    )

    return apply_theme(fig)


# -------------------------------------------------
# SCATTER
# -------------------------------------------------

def create_scatter(df, x, y, title):

    fig = px.scatter(
        df,
        x=x,
        y=y,
        title=title
    )

    return apply_theme(fig)