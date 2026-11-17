"""
List of the teaching modules of the program.

To add a new module:
  1. Create a folder educativo/modules/<name>/ (copy wind3d as a template).
  2. Import it here and add it to MODULES.
It will appear automatically as a card on the home page.
"""

from . import wind3d

# Order in which the modules appear on the home page.
MODULES = [wind3d]
