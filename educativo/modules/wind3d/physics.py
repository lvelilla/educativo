"""
Physics of the "circumstellar envelope in 3D" module.

Everything here is plain NumPy, with no plotting, so it can be tested and
reused by other modules.

Geometry and conventions
------------------------
* Lengths are in units of the stellar radius R* (so the star has radius 1).
* The observer is far away on the +z axis. The z axis is the line of sight.
* Velocities are in km/s.
* Radio-astronomy sign convention for the line-of-sight (LOS) velocity:
      v_los < 0  -> gas approaching the observer (blueshift)
      v_los > 0  -> gas receding from the observer (redshift)
  A gas parcel at radius r moving radially outwards with speed v(r) has
      v_los = -v(r) * z / r = -v(r) * cos(theta)
  where theta is the angle between the parcel's position vector and the
  +z axis (pointing to the observer).
* The wind starts at the stellar surface (r = R*) and ends at r_out.
"""

from dataclasses import dataclass

import numpy as np

# Names of the available velocity laws (used by the user interface too).
LAWS = ("constant", "ramp", "beta")


@dataclass
class WindModel:
    """All parameters that define the expanding wind.

    Attributes
    ----------
    law : str
        "constant" -> v(r) = v_inf everywhere.
        "ramp"     -> v grows linearly from v0 at R* to v_inf at r_acc,
                      then stays constant.
        "beta"     -> classical beta law:
                      v(r) = v0 + (v_inf - v0) * (1 - R*/r)**beta
    v_inf : float
        Terminal (maximum) expansion velocity [km/s].
    v0 : float
        Velocity at the stellar surface [km/s] (ignored by "constant").
    r_acc : float
        Radius where the "ramp" law reaches v_inf [R*].
    beta : float
        Exponent of the "beta" law (larger beta = slower acceleration).
    r_out : float
        Outer radius of the envelope [R*].
    """

    law: str = "constant"
    v_inf: float = 15.0
    v0: float = 2.0
    r_acc: float = 5.0
    beta: float = 1.0
    r_out: float = 20.0
    r_star: float = 1.0  # always 1 in these units; kept for readability

    def __post_init__(self):
        # Protect the model against impossible combinations coming from the
        # sliders of the interface.
        if self.law not in LAWS:
            raise ValueError(f"Unknown velocity law: {self.law}")
        # The initial velocity cannot be larger than the terminal one.
        self.v0 = min(self.v0, self.v_inf)
        # The acceleration radius must lie between the star and the outer edge.
        self.r_acc = float(np.clip(self.r_acc, 1.01 * self.r_star, self.r_out))

    def velocity(self, r):
        """Expansion velocity v(r) [km/s] at radius r [R*] (array or scalar)."""
        r = np.asarray(r, dtype=float)
        if self.law == "constant":
            return np.full_like(r, self.v_inf)
        if self.law == "ramp":
            # Fraction of the way between R* and r_acc, limited to [0, 1].
            frac = np.clip((r - self.r_star) / (self.r_acc - self.r_star), 0.0, 1.0)
            return self.v0 + (self.v_inf - self.v0) * frac
        # law == "beta"
        x = np.clip(1.0 - self.r_star / r, 0.0, 1.0)
        return self.v0 + (self.v_inf - self.v0) * x**self.beta


def los_velocity(model, p, z):
    """Line-of-sight velocity [km/s] of the gas at cylindrical position (p, z).

    p is the distance to the line of sight through the star centre (the
    "impact parameter") and z the coordinate along the line of sight.
    """
    r = np.hypot(p, z)  # distance to the centre of the star
    return -model.velocity(r) * z / r


def velocity_grid(model, n_channels=201):
    """Channel edges and centres covering the whole line (with some margin)."""
    v_max = 1.25 * model.v_inf
    edges = np.linspace(-v_max, v_max, n_channels + 1)
    centres = 0.5 * (edges[1:] + edges[:-1])
    return edges, centres


def isovelocity_surface(model, v_sel, n_r=120, n_phi=73):
    """Surface where the gas has line-of-sight velocity exactly v_sel.

    For a constant-velocity wind this surface is a cone around the line of
    sight with half-opening angle theta, cos(theta) = |v_sel| / v_inf
    (pointing to the observer for blueshifted channels and away from it for
    redshifted ones). With acceleration, the surface bends near the star.

    Returns
    -------
    dict with 2-D arrays x, y, z (shape n_r x n_phi) and "region":
        0 -> gas visible to the observer,
        1 -> gas hidden behind the stellar disc (occultation),
        2 -> gas in front of the stellar disc (it can absorb the starlight).
    Returns None if no gas in the envelope reaches |v_sel|.
    """
    # 1) Find the smallest radius where the wind is fast enough to produce
    #    v_sel: we need v(r) >= |v_sel| because |v_los| <= v(r).
    r_fine = np.linspace(model.r_star, model.r_out, 4000)
    fast_enough = model.velocity(r_fine) >= abs(v_sel)
    if not fast_enough.any():
        return None
    r_min = r_fine[np.argmax(fast_enough)]  # first radius that qualifies

    # 2) For each radius, the polar angle theta where v_los = v_sel:
    #    -v(r) cos(theta) = v_sel  ->  cos(theta) = -v_sel / v(r)
    r = np.linspace(r_min, model.r_out, n_r)
    cos_t = np.clip(-v_sel / model.velocity(r), -1.0, 1.0)
    sin_t = np.sqrt(1.0 - cos_t**2)

    # 3) Rotate around the line of sight (azimuth phi) to build the surface.
    phi = np.linspace(0.0, 2.0 * np.pi, n_phi)
    rr, pp = np.meshgrid(r, phi, indexing="ij")
    x = rr * sin_t[:, None] * np.cos(pp)
    y = rr * sin_t[:, None] * np.sin(pp)
    z = rr * cos_t[:, None] * np.ones_like(pp)

    # 4) Classify every point: is it hidden by the star or in front of it?
    impact = rr * sin_t[:, None]  # distance to the line of sight
    region = np.zeros_like(x)
    behind_disc = (impact < model.r_star) & (z < 0)
    front_of_disc = (impact < model.r_star) & (z > 0)
    region[behind_disc] = 1
    region[front_of_disc] = 2
    return {"x": x, "y": y, "z": z, "region": region}


def thin_profile(model, v_edges, n_r=600):
    """Optically thin line profile (arbitrary units, peak normalised to 1).

    Assumptions (kept simple on purpose):
    * Emissivity proportional to the gas density, and the density follows
      mass conservation of a steady wind: n(r) ~ 1 / (r**2 v(r)).
    * The star is unresolved by the telescope: we add up all the gas.
    * Gas behind the stellar disc is hidden (occultation).

    In an optically thin line every parcel contributes, so the flux in a
    channel is just the amount of gas with that line-of-sight velocity.

    How it is computed: we split the envelope into thin spherical shells.
    In a shell of radius r the gas is spread uniformly in mu = cos(theta),
    and v_los = -v(r) mu, so the shell fills the velocity interval
    [-v(r), +v(r)] UNIFORMLY (a flat "box"). The occulted gas (behind the
    stellar disc) is the reddest part of the box, v_los > v(r) sqrt(1 - (R*/r)^2),
    so the visible part of the box is [-v(r), v_cut]. The line profile is
    the sum of all these boxes; each channel receives the fraction of each
    box that falls inside it (exact, no sampling noise).
    """
    # Shells in radius (logarithmic spacing: more shells near the star,
    # where the velocity changes fastest).
    r_edges = np.geomspace(model.r_star, model.r_out, n_r + 1)
    r = np.sqrt(r_edges[1:] * r_edges[:-1])  # shell centres
    dr = np.diff(r_edges)
    v = model.velocity(r)

    # Amount of gas per shell: volume 4 pi r^2 dr times density ~ 1/(r^2 v),
    # so it is proportional to dr / v. Spread over a box of width 2 v, the
    # height of the box (gas per km/s) is proportional to dr / v**2.
    height = dr / v**2

    # Visible part of each box: from -v to v_cut (occultation on the red side).
    v_cut = v * np.sqrt(1.0 - (model.r_star / r) ** 2)
    box_low, box_high = -v, v_cut

    # Overlap of every box (rows) with every channel (columns).
    ch_low, ch_high = v_edges[:-1], v_edges[1:]
    overlap = (np.minimum(box_high[:, None], ch_high[None, :])
               - np.maximum(box_low[:, None], ch_low[None, :]))
    overlap = np.clip(overlap, 0.0, None)

    # Flux per channel (divided by the channel width to get flux per km/s).
    flux = (height[:, None] * overlap).sum(axis=0) / np.diff(v_edges)
    if flux.max() > 0:
        flux = flux / flux.max()
    return flux


def thick_profile(model, v_centres, star_brightness=0.0, n_p=2000):
    """Optically thick line profile, continuum subtracted (arbitrary units).

    Assumptions:
    * The line is so opaque that, along any line of sight that crosses gas
      with the channel velocity, we see the line source function S, which
      we take as uniform (S = 1).
    * Along each line of sight there is at most one point with a given
      v_los (true when v(r) never decreases outwards).
    * Lines of sight that hit the star: the gas behind is hidden; the gas in
      front replaces the stellar continuum I* by S. After subtracting the
      continuum, those lines of sight give S - I*: if the star is brighter
      than the line (I* > S) we get ABSORPTION (P Cygni-like blue dip).

    The result is the projected area (on the sky) of the iso-velocity
    surface, normalised by the area of the envelope, pi * r_out**2.
    """
    # Rings of impact parameter p, from the axis to the outer edge.
    p_edges = np.linspace(0.0, model.r_out, n_p + 1)
    p = 0.5 * (p_edges[1:] + p_edges[:-1])
    ring_area = np.pi * (p_edges[1:] ** 2 - p_edges[:-1] ** 2)

    # Where each line of sight enters/leaves the envelope.
    z_max = np.sqrt(model.r_out**2 - p**2)
    hits_star = p < model.r_star
    z_star = np.sqrt(np.clip(model.r_star**2 - p**2, 0.0, None))  # star surface
    # Visible gas: from z_star to z_max if the ray hits the star (the back
    # part is hidden), otherwise the whole chord from -z_max to z_max.
    z_start = np.where(hits_star, z_star, -z_max)

    # v_los changes monotonically along each ray, so the range of velocities
    # present is given by the two ends of the visible segment.
    v_a = los_velocity(model, p, z_max)
    v_b = los_velocity(model, p, z_start)
    v_low = np.minimum(v_a, v_b)
    v_high = np.maximum(v_a, v_b)

    # present[i, k] is True if ray i contains gas with velocity v_centres[k].
    present = (v_centres[None, :] >= v_low[:, None]) & (v_centres[None, :] <= v_high[:, None])

    # Contribution of each ray when it is "on": S = 1, or S - I* in front of
    # the star (continuum-subtracted).
    contribution = np.where(hits_star, 1.0 - star_brightness, 1.0) * ring_area
    flux = (present * contribution[:, None]).sum(axis=0)
    return flux / (np.pi * model.r_out**2)
