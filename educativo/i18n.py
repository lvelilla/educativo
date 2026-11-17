"""
Tiny translation helper shared by all modules.

The language is chosen once, when the program starts (run.py --lang es|en).
Each module keeps its own dictionary of texts, with one sub-dictionary per
language, and asks for a text with tr(TEXTS, "key").
"""

SUPPORTED = ("es", "en")

# Current language of the interface (Spanish by default).
_language = "es"


def set_language(lang):
    """Select the interface language ("es" or "en")."""
    global _language
    if lang not in SUPPORTED:
        raise ValueError(f"Language must be one of {SUPPORTED}, not {lang!r}")
    _language = lang


def tr(table, key, **values):
    """Return the text `key` of `table` in the current language.

    If the text is missing in that language, the English one is used.
    Extra keyword arguments fill the {placeholders} of the text, e.g.
    tr(TEXTS, "fig3d_title", v=-5.0).
    """
    text = table.get(_language, {}).get(key, table["en"][key])
    return text.format(**values) if values else text
