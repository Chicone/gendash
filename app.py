# =============================================
# GENDASH MAIN APPLICATION
# =============================================

# Import the Dash framework and UI components
import dash
from dash import html
import dash_bootstrap_components as dbc

# ---------------------------------------------
# Initialize the Dash app
# ---------------------------------------------
app = dash.Dash(
    __name__,                       # Name of the current module
    use_pages=True,                 # Enables multi-page support (loads files from /pages)
    external_stylesheets=[          # Adds Bootstrap for professional UI styling
        # dbc.themes.CYBORG           # You can change this theme (e.g., BOOTSTRAP, DARKLY, etc.)
        dbc.themes.BOOTSTRAP  # or dbc.themes.FLATLY, LUMEN, SANDSTONE
    ],
    suppress_callback_exceptions=True  # Allows callbacks defined on other pages to work smoothly
)

# Set browser tab title
app.title = "Gendash"

# ---------------------------------------------
# Define the global layout of the app
# ---------------------------------------------
app.layout = dbc.Container([
    # Navigation bar at the top
    dbc.NavbarSimple(
        brand="Gendash",     # App name (clickable logo)
        color="primary",     # Bootstrap color theme
        dark=True,           # Inverts text for dark mode
        brand_href="/"       # Clicking logo returns to Home page
    ),

    html.Br(),               # Add space after navbar

    # This placeholder dynamically loads the page content
    dash.page_container,

    # Footer at the bottom
    html.Hr(),               # Horizontal line separator
    html.Footer(
        "© 2025 Gendash",
        style={"textAlign": "center"}  # Center align the footer text
    )
], fluid=True)  # 'fluid=True' makes layout responsive to screen width

# Expose Flask server instance (needed for deployment on Render, Heroku, etc.)
server = app.server

# ---------------------------------------------
# Run the app
# ---------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)   # debug=True = auto-reload when files change
