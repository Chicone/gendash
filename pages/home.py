# =============================================
# HOME PAGE — GENDASH DASHBOARD HUB
# =============================================

import dash
from dash import html
import dash_bootstrap_components as dbc

# Register this file as a Dash page (path '/' = root)
dash.register_page(__name__, path="/", name="Home")

# ---------------------------------------------
# Define page layout (everything visible on this page)
# ---------------------------------------------
layout = dbc.Container([
    # Page Title
    html.H1("Welcome to Gendash", className="text-center mb-4"),

    # Intro paragraph
    html.P(
        "Unified analytics dashboard for audio, finance, and wine modules.",
        className="text-center mb-5"
    ),

    # ---------------------------------------------
    # Three cards (Audio, Finance, Wine)
    # Each card links to another page
    # ---------------------------------------------
    dbc.Row([

        # AUDIO CARD
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H4("🎵 Audio Module", className="card-title"),
                html.P("Analyze and visualize audio signals."),
                dbc.Button("Open", href="/audio", color="info")  # Link to /audio page
            ])
        ]), md=4),

        # FINANCE CARD
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H4("💰 Finance Module", className="card-title"),
                html.P("View spending, investments, and analytics."),
                dbc.Button("Open", href="/finance", color="success")
            ])
        ]), md=4),

        # WINE CARD
        dbc.Col(dbc.Card([
            dbc.CardBody([
                html.H4("🍷 Wine Module", className="card-title"),
                html.P("Visualize GCMS data and model results."),
                dbc.Button("Open", href="/wine", color="danger")
            ])
        ]), md=4),
    ], justify="center")  # Center cards in row
])
