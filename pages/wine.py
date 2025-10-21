# =============================================
# WINE PAGE — EXAMPLE MODULE
# =============================================

# pages/wine.py
import dash
from dash import html
import dash_bootstrap_components as dbc

dash.register_page(__name__, path="/wine", name="Wine Project")

layout = dbc.Container([
    html.H2("🍷 Wine Analysis (React UI Embedded)"),
    html.Iframe(
        src="http://127.0.0.1:3000",   # React app URL
        style={
            "width": "100%",
            "height": "85vh",
            "border": "none"
        }
    )
])

