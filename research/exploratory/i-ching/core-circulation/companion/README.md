# Circulation in the Octahedral Core

[Read the book](GFD-Circulation-in-the-Octahedral-Core.pdf) · [Download the experiment](GFD-Companion-Data.zip) · [Research index](../../DDEE/README.md)

The 41-page undergraduate companion follows one pulse from its trigram address to the currents on twelve bonds. The PDF uses the 6 × 9 inch print layout of *Field Closure of the Tetrad*. Its linked contents and bookmarks lead to 18 sections in three chapters.

## Figures by chapter

Open a link for the individual print figure. Page 4 uses the Volume I convention, with 000 on TetA at the positive diagonal. The earlier mobile illustration complements the tip labels. The simulation tile address stays the same.

| Pages | Subject | Diagrams |
|---|---|---|
| 4–8 | The two tetrahedra | [Shared octahedron](art/solid.pdf) · [Eight trigrams](art/trigrams.pdf) · [Cube parity](art/two.pdf) · [Complementary pairs](art/complement.pdf) |
| 11–17 | From a face to the register | [Sixteen tiles](art/split.pdf) · [Two cyclic orders](art/orbit.pdf) · [Historical arithmetic triangle](art/yang.pdf) · [Odd multiplicities](art/pascal.pdf) · [Two sets of six](art/sixes.pdf) |
| 19–27 | The core currents | [Projection](art/project.pdf) · [Phase and current](art/phase.pdf) · [Two waves](art/modes.pdf) · [Measured winding](art/wind.pdf) |
| 29–32 | The experiment | [Launch survey](art/map.pdf) · [Mirror traces](art/mirror.pdf) · [Twelve arrows](art/first.pdf) · [Two intervals](art/events.pdf) |
| 33–38 | Transport and interpretation | [Rising and falling bonds](art/pulse.pdf) · [Flow reversal](art/exchange.pdf) · [Samples and hypothesis](art/hourglass.pdf) |

[![Current at two times. Only the later sample has all twelve arrows aligned.](art/first.png)](art/first.pdf)

## Rebuild

Use this directory as the working directory. The [manuscript](body.tex), [print layout](book.tex) and [artwork](art/) are sufficient to build the PDF with pdfLaTeX. The layout uses Latin Modern, microtype, tcolorbox, booktabs, titlesec and the other packages listed in the preamble. Run `bash compile.sh` for two passes. It writes `book.pdf`, leaving the published copy intact.

To redraw the figures, use the adjacent engine and the [recorded pulse](../time-pulse/highres.npz). The generator needs Python, NumPy, ReportLab and the DejaVu fonts in the standard Debian location. PyMuPDF supports the preview and page checks. The historical reproduction on page 15 is a supplied plate. The [series emblem](art/emblem.pdf) uses the twelve paths in [emblem.json](emblem.json).

```sh
python -B art.py
python -B gallery.py
bash compile.sh
python -B audit.py
```

For a visual check, `bash visual.sh` uses Poppler and Pillow to render all pages and make contact sheets. The optional `make.py` adapts an original Volume I template supplied as its first argument and overwrites `book.tex`. The prepared layout here works independently of that repository.
