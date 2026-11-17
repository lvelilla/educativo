"""
Web page (layout + callbacks) of the "circumstellar envelope in 3D" module.

Every module of the program exposes the same five things, used by app.py:
    PATH                    -> address of the page, e.g. "/wind3d"
    title(), description()  -> texts for the card on the home page
    layout()                -> the page itself (Dash components)
    register_callbacks(app) -> connects the controls with the figures
"""

import numpy as np
from dash import Input, Output, dcc, html

from ...i18n import tr
from . import figures
from .physics import WindModel, isovelocity_surface, thick_profile, thin_profile, velocity_grid
from .texts import TEXTS

PATH = "/wind3d"

# Prefix for the identifiers of all components of this page, so that they
# never collide with those of other modules.
P = "wind3d-"


def _t(key, **values):
    """Shortcut to translate a text of this module."""
    return tr(TEXTS, key, **values)


def title():
    return _t("title")


def description():
    return _t("description")


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

def _slider(name, label, vmin, vmax, step, value, marks):
    """A labelled slider inside its own box (the box can be hidden)."""
    return html.Div(id=P + name + "-box", style={"marginBottom": "14px"}, children=[
        html.Label(label, style={"fontWeight": "bold"}),
        dcc.Slider(id=P + name, min=vmin, max=vmax, step=step, value=value,
                   marks={m: str(m) for m in marks},
                   tooltip={"placement": "bottom", "always_visible": False}),
    ])


def layout():
    """Build the page: controls on the left, 3-D view in the centre,
    spectrum and velocity law on the right, explanations below."""
    controls = html.Div(style={"flex": "0 0 300px", "padding": "10px"}, children=[
        html.Label(_t("law_label"), style={"fontWeight": "bold"}),
        dcc.Dropdown(
            id=P + "law", clearable=False, value="constant",
            options=[{"label": _t("law_constant"), "value": "constant"},
                     {"label": _t("law_ramp"), "value": "ramp"},
                     {"label": _t("law_beta"), "value": "beta"}],
            style={"marginBottom": "14px"},
        ),
        _slider("vinf", _t("vinf_label"), 5, 40, 0.5, 15, [5, 10, 20, 30, 40]),
        _slider("v0", _t("v0_label"), 0.5, 10, 0.5, 2, [1, 5, 10]),
        _slider("racc", _t("racc_label"), 1.5, 30, 0.5, 5, [2, 10, 20, 30]),
        _slider("beta", _t("beta_label"), 0.5, 4, 0.1, 1, [0.5, 1, 2, 3, 4]),
        _slider("rout", _t("rout_label"), 5, 50, 1, 20, [5, 20, 35, 50]),
        _slider("vsel", _t("vsel_label"), -40, 40, 0.5, -8, [-40, -20, 0, 20, 40]),
        html.Label(_t("regime_label"), style={"fontWeight": "bold"}),
        dcc.RadioItems(
            id=P + "regime", value="thin",
            options=[{"label": " " + _t("thin"), "value": "thin"},
                     {"label": " " + _t("thick"), "value": "thick"}],
            labelStyle={"display": "block"}, style={"marginBottom": "14px"},
        ),
        _slider("istar", _t("istar_label"), 0, 3, 0.1, 0, [0, 1, 2, 3]),
        html.Label(_t("options_label"), style={"fontWeight": "bold"}),
        dcc.Checklist(
            id=P + "options", value=["envelope"],
            options=[{"label": " " + _t("opt_envelope"), "value": "envelope"},
                     {"label": " " + _t("opt_cylinders"), "value": "cylinders"}],
            labelStyle={"display": "block"},
        ),
    ])

    view3d = html.Div(style={"flex": "1 1 600px", "minWidth": "450px"}, children=[
        dcc.Graph(id=P + "fig3d", style={"height": "680px"}),
    ])

    side = html.Div(style={"flex": "0 1 480px", "minWidth": "380px"}, children=[
        dcc.Graph(id=P + "spectrum", style={"height": "340px"}),
        dcc.Graph(id=P + "vlaw", style={"height": "340px"}),
    ])

    text_box = {"flex": "1 1 400px", "padding": "10px 20px", "background": "#f6f6f6",
                "borderRadius": "8px", "margin": "8px"}
    explanations = html.Div(style={"display": "flex", "flexWrap": "wrap"}, children=[
        dcc.Markdown(id=P + "info", style=text_box),
        dcc.Markdown(_t("help"), style=text_box),
    ])

    return html.Div([
        dcc.Link(_t("back"), href="/"),
        html.H2(_t("title")),
        html.Div(style={"display": "flex", "flexWrap": "wrap"},
                 children=[controls, view3d, side]),
        explanations,
    ])


# ---------------------------------------------------------------------------
# Dynamic explanation
# ---------------------------------------------------------------------------

def _info_text(model, v_sel, regime, star_brightness):
    """Explanation (Markdown) of what the selected channel shows."""
    if abs(v_sel) > model.v_inf:
        return _t("info_empty", v=abs(v_sel), vinf=model.v_inf)

    # 1) Which part of the envelope.
    if v_sel < -figures.V_ZERO:
        parts = [_t("info_blue", v=v_sel)]
    elif v_sel > figures.V_ZERO:
        parts = [_t("info_red", v=v_sel)]
    else:
        parts = [_t("info_zero")]

    # 2) Shape of the surface. Half-opening angle at the outer edge, measured
    #    from the axis that points to the gas (+z for blue, -z for red).
    theta = np.degrees(np.arccos(min(abs(v_sel) / model.velocity(model.r_out), 1.0)))
    if model.law == "constant":
        parts.append(_t("info_cone", theta=theta))
    else:
        r = np.linspace(model.r_star, model.r_out, 4000)
        r_min = r[np.argmax(model.velocity(r) >= abs(v_sel))]
        parts.append(_t("info_curved", rmin=r_min, theta=theta))

    # 3) Gas in front of the stellar disc: absorption or not.
    surf = isovelocity_surface(model, v_sel)
    if surf is not None and (surf["region"] == 2).any():
        if regime == "thin":
            parts.append(_t("info_thin_front"))
        elif star_brightness > 1:
            parts.append(_t("info_absorption", istar=star_brightness))
        else:
            parts.append(_t("info_no_absorption", istar=star_brightness))

    return "\n\n".join(parts)


# ---------------------------------------------------------------------------
# Callbacks
# ---------------------------------------------------------------------------

def register_callbacks(app):
    """Connect the controls of this page with its figures."""

    @app.callback(
        Output(P + "v0-box", "style"),
        Output(P + "racc-box", "style"),
        Output(P + "beta-box", "style"),
        Input(P + "law", "value"),
    )
    def show_law_parameters(law):
        """Show only the sliders that the chosen velocity law uses."""
        shown, hidden = {"marginBottom": "14px"}, {"display": "none"}
        return (shown if law in ("ramp", "beta") else hidden,
                shown if law == "ramp" else hidden,
                shown if law == "beta" else hidden)

    @app.callback(
        Output(P + "fig3d", "figure"),
        Output(P + "spectrum", "figure"),
        Output(P + "vlaw", "figure"),
        Output(P + "info", "children"),
        Input(P + "law", "value"),
        Input(P + "vinf", "value"),
        Input(P + "v0", "value"),
        Input(P + "racc", "value"),
        Input(P + "beta", "value"),
        Input(P + "rout", "value"),
        Input(P + "vsel", "value"),
        Input(P + "regime", "value"),
        Input(P + "istar", "value"),
        Input(P + "options", "value"),
    )
    def update(law, v_inf, v0, r_acc, beta, r_out, v_sel, regime, star_brightness, options):
        """Recompute the model and redraw everything when a control changes."""
        model = WindModel(law=law, v_inf=v_inf, v0=v0, r_acc=r_acc,
                          beta=beta, r_out=r_out)

        # Line profile in the chosen regime.
        v_edges, v_centres = velocity_grid(model)
        if regime == "thin":
            flux = thin_profile(model, v_edges)
        else:
            flux = thick_profile(model, v_centres, star_brightness)

        fig3d = figures.make_3d_figure(model, v_sel,
                                       show_envelope="envelope" in options,
                                       show_cylinders="cylinders" in options)
        spectrum = figures.make_spectrum_figure(v_centres, flux, v_sel, model.v_inf)
        vlaw = figures.make_vlaw_figure(model, v_sel)
        info = _info_text(model, v_sel, regime, star_brightness)
        return fig3d, spectrum, vlaw, info
