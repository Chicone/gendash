# =============================================
# VIBRATION ANALYSIS PAGE — EXAMPLE MODULE
# =============================================

import dash
from dash import html, dcc
import dash_bootstrap_components as dbc

# Register this as a new Dash page at URL '/wine'
dash.register_page(__name__, path="/vibration", name="Vibration Analysis")

# ---------------------------------------------
# Define page layout (static content + sample chart)
# ---------------------------------------------
layout = dbc.Container([
    html.H2("Vibration Analysis"),
    html.P("Explore structure's vibration with computer vision."),

    # Example graph (temporary visualization)
    dcc.Graph(
        figure={
            "data": [
                {"x": [1, 2, 3], "y": [3, 1, 2], "type": "bar"}  # Mock data
            ],
            "layout": {"title": "Sample Wine Chart"}             # Chart title
        }
    )
])
