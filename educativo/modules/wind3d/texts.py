"""
User-interface texts of the "circumstellar envelope in 3D" module.

Every text exists in Spanish ("es") and English ("en"). To add a language,
copy one of the dictionaries and translate the values (never the keys).
Texts between {braces} are filled in by the program.
"""

TEXTS = {
    "es": {
        # --- Module card on the home page ---
        "title": "Envoltura circunestelar en 3D",
        "description": (
            "Viento esférico en expansión: superficies de igual velocidad en la "
            "línea de visión (los «conos» de cada canal), perfil de la línea y "
            "ley de velocidad."
        ),
        "back": "← Volver al índice",
        # --- Controls ---
        "law_label": "Ley de velocidad",
        "law_constant": "Constante",
        "law_ramp": "Aceleración lineal y luego constante",
        "law_beta": "Ley β",
        "vinf_label": "Velocidad terminal v∞ [km/s]",
        "v0_label": "Velocidad en la superficie estelar v₀ [km/s]",
        "racc_label": "Radio donde se alcanza v∞ [R*]",
        "beta_label": "Exponente β",
        "rout_label": "Radio externo de la envoltura [R*]",
        "vsel_label": "Canal de velocidad seleccionado [km/s]",
        "regime_label": "Régimen de la línea",
        "thin": "Ópticamente delgada",
        "thick": "Ópticamente gruesa",
        "istar_label": "Brillo de la estrella / función fuente de la línea (solo línea gruesa)",
        "options_label": "Mostrar",
        "opt_envelope": "Borde de la envoltura",
        "opt_cylinders": "Columnas delante y detrás de la estrella",
        # --- Figures ---
        "fig3d_title": "Gas del canal v = {v:+.1f} km/s",
        "spectrum_title": "Perfil de la línea",
        "spectrum_x": "Velocidad respecto a la sistémica [km/s]   (− se acerca, + se aleja)",
        "spectrum_y": "Flujo (unidades arbitrarias)",
        "vlaw_title": "Ley de velocidad v(r)",
        "vlaw_x": "r [R*]",
        "vlaw_y": "v(r) [km/s]",
        "axis_x": "x [R*]",
        "axis_y": "y [R*]",
        "axis_z": "z [R*] (línea de visión)",
        "observer": "Hacia el observador",
        "view_observer": "Como el observador",
        "view_side": "De lado",
        "view_perspective": "Perspectiva",
        "leg_star": "Estrella",
        "leg_visible": "Gas del canal (visible)",
        "leg_hidden": "Gas del canal tapado por la estrella",
        "leg_front": "Gas del canal delante del disco estelar",
        "leg_envelope": "Borde de la envoltura",
        "leg_racc": "Fin de la aceleración",
        "leg_cyl_front": "Columna delante de la estrella",
        "leg_cyl_back": "Sombra detrás de la estrella",
        "leg_profile": "Perfil de la línea",
        "leg_vlaw": "v(r)",
        "leg_contrib": "Radios que contribuyen al canal",
        "leg_vsel": "|v| del canal",
        "vinf_mark": "v∞",
        # --- Dynamic explanation ---
        "info_empty": (
            "**Canal vacío.** Ningún gas de la envoltura tiene |v| = {v:.1f} km/s, "
            "porque el viento nunca supera v∞ = {vinf:.1f} km/s. Este canal está "
            "fuera de la línea."
        ),
        "info_blue": (
            "**Canal azul (v = {v:+.1f} km/s):** gas que **se acerca** al observador. "
            "Está en el hemisferio delantero de la envoltura."
        ),
        "info_red": (
            "**Canal rojo (v = {v:+.1f} km/s):** gas que **se aleja** del observador. "
            "Está en el hemisferio trasero; la parte que queda justo detrás de la "
            "estrella (gris) no la vemos: es la **ocultación**, que recorta un poco "
            "el lado rojo de la línea."
        ),
        "info_zero": (
            "**Canal central (v ≈ 0):** gas que se mueve **perpendicular** a la línea "
            "de visión. Forma un disco en el plano del cielo que pasa por la estrella."
        ),
        "info_cone": (
            "Con velocidad constante, la superficie es un **cono** alrededor de la "
            "línea de visión con semiapertura θ = {theta:.1f}° (cos θ = |v|/v∞). "
            "Cuanto más cerca de ±v∞, más estrecho es el cono."
        ),
        "info_curved": (
            "Con aceleración la superficie **ya no es un cono**: cerca de la estrella "
            "el gas va más despacio y la superficie se curva hacia la línea de visión. "
            "Solo contribuye gas a r ≥ {rmin:.1f} R* (en la gráfica v(r), el tramo "
            "resaltado). En el borde externo la semiapertura es θ = {theta:.1f}°."
        ),
        "info_absorption": (
            "**Absorción:** la estrella es más brillante que la línea (I*/S = {istar:.1f} > 1), "
            "así que el gas de este canal que está delante del disco estelar (oscuro) "
            "absorbe su luz. Por eso el lado azul de la línea se hunde: perfil tipo **P Cygni**."
        ),
        "info_no_absorption": (
            "Hay gas de este canal delante del disco estelar (oscuro), pero con "
            "I*/S = {istar:.1f} ≤ 1 la estrella no es más brillante que la línea y no "
            "aparece absorción. Sube el brillo de la estrella por encima de 1 para verla."
        ),
        "info_thin_front": (
            "Hay gas de este canal delante del disco estelar (oscuro). En una línea "
            "ópticamente delgada absorbe muy poco: cambia a «ópticamente gruesa» para "
            "ver su efecto."
        ),
        # --- Static help ---
        "help": """
**Qué estás viendo.** Una estrella (naranja) rodeada de un viento que se expande
radialmente. El observador está muy lejos, arriba (eje z). Un radiotelescopio
mide solo la componente de la velocidad **a lo largo de la línea de visión**.
Cada canal del espectro recoge el gas que tiene esa velocidad: en el espacio
forma una superficie (la que se dibuja en color). Arrastra con el ratón para
girar la figura en cualquier dirección, usa la rueda para acercarte y los
botones de arriba para ir a la vista del observador, de lado o en perspectiva.

**Prueba esto:**
1. Mueve el canal desde −v∞ hasta +v∞ y mira cómo el cono se abre y se cierra.
2. Compara la línea **delgada** (perfil plano) con la **gruesa** (perfil parabólico).
3. Pon la línea gruesa y sube el brillo de la estrella por encima de 1: aparece
   absorción en el lado azul.
4. Cambia a una ley con aceleración: aparece una componente estrecha en el
   centro de la línea delgada, del gas lento y denso cerca de la estrella.
""",
    },
    "en": {
        "title": "Circumstellar envelope in 3D",
        "description": (
            "Spherically expanding wind: surfaces of equal line-of-sight velocity "
            "(the 'cones' of each channel), line profile and velocity law."
        ),
        "back": "← Back to index",
        "law_label": "Velocity law",
        "law_constant": "Constant",
        "law_ramp": "Linear acceleration, then constant",
        "law_beta": "β law",
        "vinf_label": "Terminal velocity v∞ [km/s]",
        "v0_label": "Velocity at the stellar surface v₀ [km/s]",
        "racc_label": "Radius where v∞ is reached [R*]",
        "beta_label": "Exponent β",
        "rout_label": "Outer radius of the envelope [R*]",
        "vsel_label": "Selected velocity channel [km/s]",
        "regime_label": "Line regime",
        "thin": "Optically thin",
        "thick": "Optically thick",
        "istar_label": "Star brightness / line source function (thick line only)",
        "options_label": "Show",
        "opt_envelope": "Envelope edge",
        "opt_cylinders": "Columns in front of and behind the star",
        "fig3d_title": "Gas in channel v = {v:+.1f} km/s",
        "spectrum_title": "Line profile",
        "spectrum_x": "Velocity relative to systemic [km/s]   (− approaching, + receding)",
        "spectrum_y": "Flux (arbitrary units)",
        "vlaw_title": "Velocity law v(r)",
        "vlaw_x": "r [R*]",
        "vlaw_y": "v(r) [km/s]",
        "axis_x": "x [R*]",
        "axis_y": "y [R*]",
        "axis_z": "z [R*] (line of sight)",
        "observer": "To the observer",
        "view_observer": "As the observer",
        "view_side": "Side view",
        "view_perspective": "Perspective",
        "leg_star": "Star",
        "leg_visible": "Channel gas (visible)",
        "leg_hidden": "Channel gas hidden by the star",
        "leg_front": "Channel gas in front of the stellar disc",
        "leg_envelope": "Envelope edge",
        "leg_racc": "End of acceleration",
        "leg_cyl_front": "Column in front of the star",
        "leg_cyl_back": "Shadow behind the star",
        "leg_profile": "Line profile",
        "leg_vlaw": "v(r)",
        "leg_contrib": "Radii contributing to the channel",
        "leg_vsel": "|v| of the channel",
        "vinf_mark": "v∞",
        "info_empty": (
            "**Empty channel.** No gas in the envelope has |v| = {v:.1f} km/s, because "
            "the wind never exceeds v∞ = {vinf:.1f} km/s. This channel is outside the line."
        ),
        "info_blue": (
            "**Blue channel (v = {v:+.1f} km/s):** gas **approaching** the observer. "
            "It lies in the front hemisphere of the envelope."
        ),
        "info_red": (
            "**Red channel (v = {v:+.1f} km/s):** gas **receding** from the observer. "
            "It lies in the rear hemisphere; the part right behind the star (grey) is "
            "hidden: this **occultation** slightly trims the red side of the line."
        ),
        "info_zero": (
            "**Central channel (v ≈ 0):** gas moving **perpendicular** to the line of "
            "sight. It forms a disc in the plane of the sky through the star."
        ),
        "info_cone": (
            "With constant velocity the surface is a **cone** around the line of sight "
            "with half-opening angle θ = {theta:.1f}° (cos θ = |v|/v∞). The closer to "
            "±v∞, the narrower the cone."
        ),
        "info_curved": (
            "With acceleration the surface is **no longer a cone**: near the star the "
            "gas is slower and the surface bends towards the line of sight. Only gas at "
            "r ≥ {rmin:.1f} R* contributes (highlighted part of the v(r) plot). At the "
            "outer edge the half-opening angle is θ = {theta:.1f}°."
        ),
        "info_absorption": (
            "**Absorption:** the star is brighter than the line (I*/S = {istar:.1f} > 1), "
            "so the channel gas in front of the stellar disc (dark) absorbs its light. "
            "The blue side of the line dips: a **P Cygni**-like profile."
        ),
        "info_no_absorption": (
            "There is channel gas in front of the stellar disc (dark), but with "
            "I*/S = {istar:.1f} ≤ 1 the star is not brighter than the line and there is "
            "no absorption. Raise the star brightness above 1 to see it."
        ),
        "info_thin_front": (
            "There is channel gas in front of the stellar disc (dark). An optically thin "
            "line absorbs very little: switch to 'optically thick' to see its effect."
        ),
        "help": """
**What you see.** A star (orange) surrounded by a radially expanding wind. The
observer is far away, at the top (z axis). A radio telescope only measures the
velocity component **along the line of sight**. Each channel of the spectrum
collects the gas with that velocity: in space it forms a surface (drawn in colour).
Drag with the mouse to rotate the figure in any direction, use the wheel to zoom
and the buttons on top to jump to the observer's, side or perspective view.

**Try this:**
1. Move the channel from −v∞ to +v∞ and watch the cone open and close.
2. Compare the **thin** line (flat-topped) with the **thick** one (parabolic).
3. Choose the thick line and raise the star brightness above 1: absorption
   appears on the blue side.
4. Switch to a law with acceleration: a narrow central component appears in the
   thin line, from the slow, dense gas close to the star.
""",
    },
}
