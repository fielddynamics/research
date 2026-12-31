"""Draw three reading previews from the print figures. Requires PyMuPDF."""
from pathlib import Path

import fitz


for name in ("map", "first", "exchange"):
    path = Path(__file__).resolve().parent / "art" / (name + ".pdf")
    with fitz.open(path) as doc:
        doc[0].get_pixmap(matrix=fitz.Matrix(3, 3)).save(path.with_suffix(".png"))
