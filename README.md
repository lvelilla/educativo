# educativo

**Interactive teaching material on radio astronomy and circumstellar envelopes.**

Small, self-contained Python tools for students and anyone curious about how
molecular lines form in the envelopes of evolved stars. You can change a few
parameters and see what happens. Each tool explains its physics step by step,
and the models are kept as simple as possible.

![3-D envelope module](docs/images/wind3d_3d.png)

## Contents

### Interactive app: circumstellar envelope in 3D

A web app that runs locally in your browser. It shows a star surrounded by a
spherical wind expanding radially. For a chosen velocity channel it draws the
surface where the gas has that **line-of-sight velocity**. With constant velocity
this surface is a cone, cos θ = |v|/v∞. With an accelerating wind it bends near
the star. The app shows:

* the 3-D view, which you can rotate freely, with buttons for the observer's,
  side and perspective views;
* gas hidden behind the star (occultation) and gas in front of it (absorption);
* the line profile, optically thin (flat-topped) or optically thick (parabolic),
  with a P Cygni-like blue absorption when the star is brighter than the line;
* three velocity laws to choose from: constant, linear acceleration, or β law;
* a Spanish and an English interface.

![Line profile](docs/images/wind3d_spectrum.png)

### Notebook: molecular excitation and line emission

[`notebooks/molecular_excitation.ipynb`](notebooks/molecular_excitation.ipynb)
goes from first principles to a non-LTE model of an AGB envelope. It uses a
made-up diatomic molecule, "XY", so that every number is transparent. It covers:

1. rotational energy levels and statistical weights;
2. Einstein coefficients and the lines observable with the IRAM 30m (EMIR bands);
3. collisional rates and detailed balance; critical densities;
4. LTE, the partition function and excitation temperatures;
5. the statistical equilibrium equations: building and solving the rate matrix;
6. an LTE emission model for the 30m: optical depth, beam dilution, efficiencies,
   and the rotational diagram;
7. non-LTE with the LVG (Sobolev) approximation in an AGB envelope, ray tracing
   and convolution with the 30m beam;
8. exercises.

| Statistical equilibrium vs density | LTE vs LVG line profiles (30m) |
| --- | --- |
| ![](docs/images/notebook_statistical_equilibrium.png) | ![](docs/images/notebook_lte_vs_lvg.png) |

The notebook is stored with its outputs, so you can read it directly on GitHub.

## Quick start

You need Python 3.10 or newer.

1. Download the repository: green **Code** button → **Download ZIP**, or `git clone`.
2. Open a terminal in its folder and install the packages in a virtual environment:

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # on Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the interactive app (it opens in your browser at <http://127.0.0.1:8050>):

   ```bash
   python run.py              # Spanish interface
   python run.py --lang en    # English interface
   ```

4. Open the notebook:

   ```bash
   jupyter lab notebooks/molecular_excitation.ipynb
   ```

Everything runs locally: once the packages are installed, no internet
connection is needed.

## Physics and simplifications

The goal is teaching, not research-grade modelling. The main simplifications are:

* **3-D app**: a thin line has emissivity ∝ density, with n ∝ 1/(r² v). A thick
  line has a uniform source function and one resonance point per line of sight.
  The source is unresolved, and there is no thermal or turbulent broadening.
* **Notebook**: the molecule and its collisional rates are invented, though
  their values are plausible. There is no dust or infrared pumping and no
  hyperfine structure, and the level ladder is truncated at J = 20. The Sobolev
  approximation is used, the star is ignored in the ray tracing, and the IRAM 30m
  efficiencies are approximate (use the official IRAM values for real observations).

For real work, use molecular data from CDMS, JPL, LAMDA or BASECOL, and a
dedicated radiative transfer code.

## Repository structure

```
run.py                       start the interactive app
educativo/                   Python package of the app
    app.py                   home page and routing between modules
    i18n.py                  interface language (es / en)
    modules/wind3d/          3-D envelope module
        physics.py           wind model, iso-velocity surfaces, line profiles
        figures.py           Plotly figures
        page.py              page layout and callbacks
        texts.py             interface texts (es / en)
notebooks/                   Jupyter notebooks
tests/                       checks of the physics against analytic results
docs/images/                 figures for this README
```

Run the tests with `python -m pytest -q`. They also run automatically on GitHub
(see `.github/workflows/tests.yml`).

### Adding a module to the app

1. Copy `educativo/modules/wind3d/` to `educativo/modules/<new_name>/`.
2. Change `PATH` and the identifier prefix `P` in its `page.py`.
3. Add the module to `MODULES` in `educativo/modules/__init__.py`.

## How this material was made

The code, the notebook and the texts were developed with the help of an AI
assistant (Claude, by Anthropic), under the direction of the author. The author
chose the content and the physical models, and reviewed and is responsible for
everything in this repository.

## Feedback

Comments, corrections and suggestions are welcome. Please open an *issue* in
this repository.

## License

* **Code** (all `.py` files and the code cells of the notebooks): [MIT License](LICENSE).
* **Teaching content** (texts, explanations and figures of the notebooks and of
  this README): [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-CONTENT.md).

You may reuse and adapt everything, including in your own courses, as long as
you credit the author.

## How to cite

If you use this material, please cite it (see [`CITATION.cff`](CITATION.cff);
GitHub shows a "Cite this repository" button).

Author: Luis Velilla, Instituto de Física Fundamental (IFF-CSIC), Madrid.
