"""
Plotly figures of the "circumstellar envelope in 3D" module.

Three figures are built from a WindModel (see physics.py):
  * make_3d_figure      -> the envelope, the star and the iso-velocity surface
  * make_spectrum_figure -> the line profile with the selected channel marked
  * make_vlaw_figure    -> the velocity law v(r)
"""

import numpy as np
import plotly.graph_objects as go

from ...i18n import tr
from .physics import isovelocity_surface
from .texts import TEXTS

# Colours used everywhere in this module.
BLUE = "#2166ac"      # approaching gas
RED = "#b2182b"       # receding gas
GREEN = "#1b7837"     # gas at systemic velocity (v ~ 0)
HIDDEN = "#9e9e9e"    # gas hidden behind the star
FRONT = "#252525"     # gas in front of the stellar disc
STAR = "#f4a020"      # the star
ENVELOPE = "#b0b0b0"  # outer edge of the envelope
RACC = "#d4b000"      # sphere where the acceleration ends

# Channels with |v| below this value [km/s] are drawn as "systemic" (green).
V_ZERO = 0.25

# Initial point of view of the 3-D figure (an oblique perspective).
DEFAULT_CAMERA = dict(eye=dict(x=1.6, y=1.2, z=0.7), up=dict(x=0, y=0, z=1))


def channel_colour(v_sel):
    """Colour of a velocity channel: blue, red or green (systemic)."""
    if v_sel < -V_ZERO:
        return BLUE
    if v_sel > V_ZERO:
        return RED
    return GREEN


def _t(key, **values):
    """Shortcut to translate a text of this module."""
    return tr(TEXTS, key, **values)


def _sphere(radius, n=40):
    """x, y, z arrays of a sphere of the given radius centred at the origin."""
    theta = np.linspace(0.0, np.pi, n)
    phi = np.linspace(0.0, 2.0 * np.pi, 2 * n)
    th, ph = np.meshgrid(theta, phi, indexing="ij")
    return (radius * np.sin(th) * np.cos(ph),
            radius * np.sin(th) * np.sin(ph),
            radius * np.cos(th))


def _cylinder(radius, z0, z1, n=40):
    """x, y, z arrays of a cylinder around the z axis, from z0 to z1."""
    z = np.linspace(z0, z1, 2)
    phi = np.linspace(0.0, 2.0 * np.pi, n)
    zz, ph = np.meshgrid(z, phi, indexing="ij")
    return radius * np.cos(ph), radius * np.sin(ph), zz


def _plain_surface(x, y, z, colour, opacity, name):
    """A surface of a single colour, without colour bar."""
    return go.Surface(
        x=x, y=y, z=z,
        colorscale=[[0, colour], [1, colour]],
        showscale=False, opacity=opacity,
        name=name, hoverinfo="name", showlegend=False,
    )


def _legend_entry(name, colour):
    """Invisible 3-D point used only to put a coloured entry in the legend
    (surfaces do not show nicely in the legend by themselves)."""
    return go.Scatter3d(
        x=[None], y=[None], z=[None], mode="markers",
        marker=dict(size=9, color=colour, symbol="square"), name=name,
    )


def make_3d_figure(model, v_sel, show_envelope=True, show_cylinders=False):
    """3-D view of the envelope with the surface of the selected channel."""
    fig = go.Figure()
    r_out = model.r_out

    # --- The star ---
    fig.add_trace(_plain_surface(*_sphere(model.r_star), STAR, 1.0, _t("leg_star")))
    fig.add_trace(_legend_entry(_t("leg_star"), STAR))

    # --- Iso-velocity surface of the selected channel ---
    surf = isovelocity_surface(model, v_sel)
    if surf is not None:
        base = channel_colour(v_sel)
        # region = 0 (visible), 1 (hidden), 2 (in front of the star) is
        # mapped to colours with a "stepped" colour scale.
        colorscale = [[0.00, base], [0.25, base],
                      [0.25, HIDDEN], [0.75, HIDDEN],
                      [0.75, FRONT], [1.00, FRONT]]
        fig.add_trace(go.Surface(
            x=surf["x"], y=surf["y"], z=surf["z"],
            surfacecolor=surf["region"], cmin=0, cmax=2,
            colorscale=colorscale, showscale=False, opacity=0.85,
            showlegend=False, name=_t("leg_visible"),
            hovertemplate="x=%{x:.1f}  y=%{y:.1f}  z=%{z:.1f}<extra></extra>",
        ))
        fig.add_trace(_legend_entry(_t("leg_visible"), base))
        if (surf["region"] == 1).any():
            fig.add_trace(_legend_entry(_t("leg_hidden"), HIDDEN))
        if (surf["region"] == 2).any():
            fig.add_trace(_legend_entry(_t("leg_front"), FRONT))

    # --- Outer edge of the envelope (very transparent) ---
    if show_envelope:
        fig.add_trace(_plain_surface(*_sphere(r_out), ENVELOPE, 0.08, _t("leg_envelope")))
        fig.add_trace(_legend_entry(_t("leg_envelope"), ENVELOPE))

    # --- Sphere where the "ramp" acceleration ends ---
    if model.law == "ramp" and model.r_acc < r_out:
        fig.add_trace(_plain_surface(*_sphere(model.r_acc), RACC, 0.12, _t("leg_racc")))
        fig.add_trace(_legend_entry(_t("leg_racc"), RACC))

    # --- Columns in front of the star (absorption) and behind it (shadow) ---
    if show_cylinders:
        z_edge = np.sqrt(r_out**2 - model.r_star**2)
        fig.add_trace(_plain_surface(*_cylinder(model.r_star, 0.0, z_edge),
                                     "#7b3294", 0.15, _t("leg_cyl_front")))
        fig.add_trace(_legend_entry(_t("leg_cyl_front"), "#7b3294"))
        fig.add_trace(_plain_surface(*_cylinder(model.r_star, -z_edge, 0.0),
                                     HIDDEN, 0.25, _t("leg_cyl_back")))
        fig.add_trace(_legend_entry(_t("leg_cyl_back"), HIDDEN))

    # --- Arrow and label pointing to the observer (+z) ---
    fig.add_trace(go.Scatter3d(
        x=[0, 0], y=[0, 0], z=[1.05 * r_out, 1.3 * r_out], mode="lines",
        line=dict(color="black", width=5), showlegend=False, hoverinfo="skip",
    ))
    fig.add_trace(go.Cone(
        x=[0], y=[0], z=[1.42 * r_out], u=[0], v=[0], w=[1],
        anchor="tip", sizemode="absolute", sizeref=0.12 * r_out,
        colorscale=[[0, "black"], [1, "black"]], showscale=False, hoverinfo="skip",
    ))
    fig.add_trace(go.Scatter3d(
        x=[0], y=[0], z=[1.5 * r_out], mode="text", text=[_t("observer")],
        textfont=dict(size=14), showlegend=False, hoverinfo="skip",
    ))

    # --- Axes, camera and legend ---
    lim = 1.55 * r_out
    axis = dict(range=[-lim, lim], showbackground=False, zeroline=False)

    # Predefined points of view. "eye" is where the camera sits (in units of
    # the plot box) and "up" is the direction shown as "up" on the screen.
    views = [
        (_t("view_observer"), dict(eye=dict(x=0, y=0, z=2.2), up=dict(x=0, y=1, z=0))),
        (_t("view_side"), dict(eye=dict(x=2.2, y=0, z=0), up=dict(x=0, y=0, z=1))),
        (_t("view_perspective"), DEFAULT_CAMERA),
    ]
    view_buttons = [
        dict(label=label, method="relayout", args=[{"scene.camera": camera}])
        for label, camera in views
    ]

    fig.update_layout(
        title=dict(text=_t("fig3d_title", v=v_sel), x=0.5),
        scene=dict(
            xaxis=dict(axis, title=_t("axis_x")),
            yaxis=dict(axis, title=_t("axis_y")),
            zaxis=dict(axis, title=_t("axis_z")),
            aspectmode="cube",
            camera=DEFAULT_CAMERA,
            # "orbit": the mouse rotates freely around the three axes
            # (the default "turntable" always keeps the z axis vertical).
            dragmode="orbit",
        ),
        # Buttons above the figure to jump to the predefined views.
        updatemenus=[dict(type="buttons", direction="right", buttons=view_buttons,
                          x=0.0, y=1.0, xanchor="left", yanchor="top",
                          pad=dict(l=5, t=5), showactive=False)],
        # Keep the camera where the user left it when the figure is updated.
        uirevision="wind3d",
        margin=dict(l=0, r=0, t=40, b=0),
        legend=dict(orientation="h", y=0.0, x=0.5, xanchor="center"),
    )
    return fig


def make_spectrum_figure(v_centres, flux, v_sel, v_inf):
    """Line profile, with the selected channel and ±v_inf marked."""
    fig = go.Figure()
    v_lim = float(np.max(np.abs(v_centres)))

    # Light background: blue half (approaching) and red half (receding).
    fig.add_vrect(x0=-v_lim, x1=0, fillcolor=BLUE, opacity=0.06, line_width=0)
    fig.add_vrect(x0=0, x1=v_lim, fillcolor=RED, opacity=0.06, line_width=0)

    fig.add_trace(go.Scatter(
        x=v_centres, y=flux, mode="lines", line=dict(color="black", width=2),
        line_shape="hvh", name=_t("leg_profile"),
        hovertemplate="v=%{x:.1f} km/s<br>F=%{y:.3f}<extra></extra>",
    ))
    fig.add_hline(y=0, line_color="gray", line_width=1)

    # Marks at -v_inf and +v_inf.
    for sign in (-1, 1):
        fig.add_vline(x=sign * v_inf, line_dash="dot", line_color="gray",
                      annotation_text=("−" if sign < 0 else "+") + _t("vinf_mark"),
                      annotation_position="top")

    # Selected channel.
    fig.add_vline(x=v_sel, line_color=channel_colour(v_sel), line_width=3)

    fig.update_layout(
        title=dict(text=_t("spectrum_title"), x=0.5),
        xaxis=dict(title=_t("spectrum_x"), range=[-v_lim, v_lim]),
        yaxis=dict(title=_t("spectrum_y")),
        showlegend=False, margin=dict(l=60, r=20, t=50, b=50),
        plot_bgcolor="white",
    )
    return fig


def make_vlaw_figure(model, v_sel):
    """Velocity law v(r), highlighting the radii that can reach |v_sel|."""
    r = np.linspace(model.r_star, model.r_out, 400)
    v = model.velocity(r)
    contributes = v >= abs(v_sel)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=r, y=v, mode="lines", line=dict(color="black", width=2),
                             name=_t("leg_vlaw")))
    # Same curve, thicker and coloured only where v(r) >= |v_sel|.
    fig.add_trace(go.Scatter(x=r, y=np.where(contributes, v, np.nan), mode="lines",
                             line=dict(color=channel_colour(v_sel), width=6),
                             name=_t("leg_contrib")))
    fig.add_hline(y=abs(v_sel), line_dash="dash", line_color=channel_colour(v_sel),
                  annotation_text=_t("leg_vsel"), annotation_position="bottom right")
    fig.update_layout(
        title=dict(text=_t("vlaw_title"), x=0.5),
        xaxis=dict(title=_t("vlaw_x"), range=[0, model.r_out]),
        yaxis=dict(title=_t("vlaw_y"), range=[0, 1.1 * max(model.v_inf, abs(v_sel))]),
        legend=dict(orientation="h", y=-0.3),
        margin=dict(l=60, r=20, t=50, b=50), plot_bgcolor="white",
    )
    return fig
