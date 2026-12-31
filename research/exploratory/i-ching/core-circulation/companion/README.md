# Circulation in the Octahedral Core

[Read the book](../../GFD-Circulation-in-the-Octahedral-Core.pdf) · [Download the experiment](GFD-Companion-Data.zip) · [Research index](../../DDEE/README.md)

The 41-page undergraduate companion follows one pulse from its trigram address to the currents on twelve bonds. The PDF uses the 6 × 9 inch print layout of *Field Closure of the Tetrad*. Its linked contents and bookmarks lead to 18 sections in three chapters.

## Figures by chapter

The published PDF lives in the [I Ching folder](../../). Open any link below for an individual vector figure. The numbered figures use the same orientation as the [illustrated introduction](../../README.md). Earth is the 000 tip of TetA. In the view from Earth, Thunder and the negative x axis appear on the right.

| Pages | Subject | Diagrams |
|---|---|---|
| 4–8 | The two tetrahedra | [Shared octahedron](art/solid.pdf) · [Eight trigrams](art/trigrams.pdf) · [Cube parity](art/two.pdf) · [Complementary pairs](art/complement.pdf) |
| 11–17 | From a face to the register | [Sixteen tiles](art/split.pdf) · [Two cyclic orders](art/orbit.pdf) · [Historical arithmetic triangle](art/yang.pdf) · [Odd multiplicities](art/pascal.pdf) · [Two sets of six](art/sixes.pdf) |
| 19–27 | The core currents | [Projection](art/project.pdf) · [Phase and current](art/phase.pdf) · [Two waves](art/modes.pdf) · [Measured winding](art/wind.pdf) |
| 29–32 | The experiment | [Launch survey](art/map.pdf) · [Mirror traces](art/mirror.pdf) · [Twelve arrows](art/first.pdf) · [Two intervals](art/events.pdf) |
| 33–38 | Transport and interpretation | [Rising and falling bonds](art/pulse.pdf) · [Flow reversal](art/exchange.pdf) · [Samples and hypothesis](art/hourglass.pdf) |

[![Current at two times. Only the later sample has all twelve arrows aligned.](art/first.png)](art/first.pdf)

## Figure audit

| Pages | What to check in the revised book |
|---|---|
| 4, 6–8 | Follow the front square from the two tetrahedra to the circled face centre. In the axial view the inner hexagon has half the radius of the outer one. |
| 11, 13, 15–17 | The centre triangle remains visible through the second subdivision. Reflected address cycles turn opposite ways on the page. The arithmetic triangle has room for its labels. The historical plate is enlarged without altering the scan. |
| 19–20, 23, 27 | Filled and open sites distinguish the upper and lower triangles. The clock hands have equal length. The phase diagram separates the labels of sites 0 and 1 while retaining their measured angular separation. |
| 29–32 | The launch map checks all sixteen measured peaks. The two traces come from separate records. Arrow widths use a common scale and the two timing plots share a vertical range. |
| 33–34, 38 | All six rising and falling bonds appear in the side view. The central arrow sums their signed currents. The hourglass is explicitly labelled as a hypothesis. |

## Rebuild

Run the commands below in this directory. The [manuscript](body.tex), [print layout](book.tex) and [artwork](art/) build with pdfLaTeX. The layout uses Latin Modern, microtype, tcolorbox, booktabs, titlesec and the other packages listed in the preamble. The two-pass build checks the PDF with PyMuPDF before replacing the published file in the I Ching root.

To regenerate the figures, keep the [README geometry](../../scripts/illustrate_readme.py), engine and [recorded pulse](../time-pulse/) in the same checkout. The generator needs Python, NumPy, ReportLab and DejaVu fonts in the standard Debian location. The historical reproduction on page 15 is a supplied plate. The [series emblem](art/emblem.pdf) uses the twelve paths in [emblem.json](emblem.json).

```sh
python -B art.py
python -B gallery.py
bash compile.sh
python -B audit.py
```

For a visual check, `bash visual.sh` uses Poppler and Pillow to render all pages and make contact sheets. The optional `make.py` adapts an original Volume I template supplied as its first argument and overwrites `book.tex`. The prepared layout here works independently of that repository.
