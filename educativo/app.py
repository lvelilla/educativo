"""
The web application: home page with one card per module, and the routing
that shows the page of each module at its own address.
"""

from dash import Dash, Input, Output, dcc, html

from .i18n import tr
from .modules import MODULES

# Texts of the home page.
TEXTS = {
    "es": {
        "title": "educativo",
        "subtitle": "Módulos interactivos de radioastronomía y envolturas circunestelares",
        "open": "Abrir →",
    },
    "en": {
        "title": "educativo",
        "subtitle": "Interactive modules on radio astronomy and circumstellar envelopes",
        "open": "Open →",
    },
}


def home_layout():
    """Home page: one card per module."""
    cards = []
    for module in MODULES:
        cards.append(html.Div(
            style={"border": "1px solid #ccc", "borderRadius": "8px", "padding": "16px",
                   "width": "320px", "margin": "10px"},
            children=[
                html.H3(module.title()),
                html.P(module.description()),
                dcc.Link(tr(TEXTS, "open"), href=module.PATH),
            ],
        ))
    return html.Div([
        html.H1(tr(TEXTS, "title")),
        html.P(tr(TEXTS, "subtitle")),
        html.Div(cards, style={"display": "flex", "flexWrap": "wrap"}),
    ])


def create_app():
    """Build the Dash application with all the modules."""
    app = Dash(
        __name__,
        title="educativo",
        # The pages of the modules are created only when visited, so their
        # components do not exist at start-up: this tells Dash not to worry.
        suppress_callback_exceptions=True,
    )
    app.layout = html.Div(
        style={"fontFamily": "Helvetica, Arial, sans-serif", "margin": "10px 20px"},
        children=[dcc.Location(id="url"), html.Div(id="page")],
    )

    # Each module connects its own controls and figures.
    for module in MODULES:
        module.register_callbacks(app)

    @app.callback(Output("page", "children"), Input("url", "pathname"))
    def route(pathname):
        """Show the page of the module whose PATH matches the address."""
        for module in MODULES:
            if pathname == module.PATH:
                return module.layout()
        return home_layout()

    return app
