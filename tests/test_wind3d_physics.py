"""
Checks of the physics of the wind3d module against known analytic results.

Run from the project folder with:
    python -m pytest -q
"""

import numpy as np

from educativo.modules.wind3d.physics import (
    WindModel, isovelocity_surface, thick_profile, thin_profile, velocity_grid,
)


def test_velocity_laws_limits():
    """Accelerated laws start at v0 on the star and end at v_inf."""
    ramp = WindModel(law="ramp", v_inf=15, v0=2, r_acc=5, r_out=20)
    assert np.isclose(ramp.velocity(1.0), 2.0)
    assert np.isclose(ramp.velocity(5.0), 15.0)
    assert np.isclose(ramp.velocity(19.0), 15.0)
    beta = WindModel(law="beta", v_inf=15, v0=2, beta=1, r_out=50)
    assert np.isclose(beta.velocity(1.0), 2.0)
    assert beta.velocity(50.0) > 14.0


def test_constant_wind_gives_cones():
    """With constant velocity, cos(theta) = -v_sel / v_inf everywhere."""
    model = WindModel(law="constant", v_inf=15, r_out=20)
    surf = isovelocity_surface(model, v_sel=-7.5)
    r = np.sqrt(surf["x"] ** 2 + surf["y"] ** 2 + surf["z"] ** 2)
    assert np.allclose(surf["z"] / r, 0.5)  # theta = 60 degrees, towards observer
    assert isovelocity_surface(model, v_sel=20) is None  # faster than v_inf


def test_thin_constant_profile_is_flat():
    """Optically thin line from a constant-velocity shell: flat-topped."""
    model = WindModel(law="constant", v_inf=15, r_out=20)
    edges, centres = velocity_grid(model)
    flux = thin_profile(model, edges)
    inside = np.abs(centres) < 0.9 * model.v_inf
    outside = np.abs(centres) > 1.05 * model.v_inf
    assert flux[inside].std() / flux[inside].mean() < 0.05
    assert np.all(flux[outside] == 0)


def test_thick_constant_profile_is_parabolic():
    """Optically thick line, constant velocity: F(v) = 1 - (v/v_inf)^2."""
    model = WindModel(law="constant", v_inf=15, r_out=20)
    _, centres = velocity_grid(model)
    flux = thick_profile(model, centres)
    expected = np.clip(1 - (centres / model.v_inf) ** 2, 0, None)
    assert np.max(np.abs(flux - expected)) < 0.02


def test_bright_star_produces_blue_absorption():
    """A star brighter than the line gives negative flux only on the blue side."""
    model = WindModel(law="constant", v_inf=15, r_out=5)
    _, centres = velocity_grid(model)
    plain = thick_profile(model, centres, star_brightness=0.0)
    bright = thick_profile(model, centres, star_brightness=3.0)
    blue, red = centres < 0, centres > 0
    assert np.all(bright[blue] <= plain[blue] + 1e-12)
    assert np.allclose(bright[red], plain[red])
