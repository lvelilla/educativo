# educativo

Interactive teaching modules on radio astronomy and circumstellar envelopes,
written in Python ([Dash](https://dash.plotly.com/) + [Plotly](https://plotly.com/python/)).
Each module is a small web page where students change a few parameters and
see the effect at once. Everything runs locally in the browser; no internet
connection is needed once the packages are installed.

> The project name is provisional.

## Modules

### 1. Circumstellar envelope in 3D (`wind3d`)

A star surrounded by a spherical wind expanding radially. The observer is
on the +z axis. For the selected velocity channel the program draws the
surface where the gas has that **line-of-sight velocity**:

* constant velocity: a cone around the line of sight, cos θ = |v| / v∞;
* accelerated wind: the surface bends near the star, where the gas is slower.

The colours mark the gas that is visible, hidden behind the stellar disc
(occultation) or in front of it (where it can absorb the starlight).

Alongside the 3-D view:

* **Line profile**, optically thin (flat-topped for constant velocity) or
  optically thick (parabolic), with optional absorption of the stellar
  continuum (P Cygni-like blue dip).
* **Velocity law v(r)**: constant, linear acceleration then constant, or a β law.
  The radii that can contribute to the selected channel are highlighted.

Simplifying assumptions (on purpose, for teaching):

* thin line: emissivity ∝ density, n(r) ∝ 1 / (r² v(r)); unresolved source;
* thick line: uniform source function S; one resonance point per line of sight;
  continuum-subtracted flux; in front of the star the flux is S − I*;
* no thermal or turbulent broadening; lengths in stellar radii.

## Notebooks

### Molecular excitation and line emission (`notebooks/molecular_excitation.ipynb`)

A step-by-step Jupyter notebook with a made-up linear molecule "XY":
energy levels, Einstein coefficients, collisional rates and detailed balance,
LTE and the partition function, the statistical equilibrium equations and their
solution, an LTE emission model for the IRAM 30m (with optical depth effects and
the rotational diagram), and a non-LTE model with the LVG (Sobolev) approximation
for the circumstellar envelope of an AGB star, including ray tracing and the
30m beam. Exercises at the end.

Open it with:

```bash
jupyter lab notebooks/molecular_excitation.ipynb
```

## Installation

Python 3.10 or newer.

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python run.py              # Spanish interface
python run.py --lang en    # English interface
```

The browser opens at <http://127.0.0.1:8050>. Stop the program with Ctrl+C.

Tests of the physics against analytic results:

```bash
python -m pytest -q
```

## Structure

```
run.py                     start the program
educativo/
    app.py                 home page and routing between modules
    i18n.py                language selection (es / en)
    modules/
        __init__.py        list of modules shown on the home page
        wind3d/
            physics.py     wind model, iso-velocity surfaces, line profiles (NumPy only)
            figures.py     Plotly figures
            page.py        page layout and callbacks
            texts.py       interface texts in Spanish and English
notebooks/                 Jupyter notebooks
tests/                     checks of the physics
```

## Adding a module

1. Copy `educativo/modules/wind3d/` to `educativo/modules/<new_name>/`.
2. Change `PATH` and the prefix `P` in its `page.py` (component ids must be unique).
3. Add the module to `MODULES` in `educativo/modules/__init__.py`.

## Licence

To be decided.
