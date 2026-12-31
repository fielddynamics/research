# Circulation in the Octahedral Core

[Read the book](../../GFD-Circulation-in-the-Octahedral-Core.pdf) · [With proofs · 55 pages](../../GFD-Circulation-in-the-Octahedral-Core-With-Proofs.pdf) · [Source kit and experiment](GFD-Companion-Data.zip) · [Research index](../../DDEE/README.md)

The 49-page undergraduate companion follows one pulse from its trigram address to the currents on twelve bonds. The PDF uses the 6 × 9 inch print layout of *Field Closure of the Tetrad*. Its linked contents and bookmarks lead to 18 sections in three chapters.

The proof edition adds 15 derivations to the same narrative. See the [editorial record and chapter outlines](Editorial-record.md) for the sources, numerical checks and open questions.

## Figures by chapter

Both editions live in the [I Ching folder](../../). Open any link below for an individual vector figure. The numbered figures use the same orientation as the [illustrated introduction](../../README.md). Earth is the 000 tip of TetA. In the view from Earth, Thunder and the negative x axis appear on the right.

| Reading edition | Subject | Diagrams |
|---|---|---|
| 4–9 | The two tetrahedra | [Shared octahedron](art/solid.pdf) · [Eight trigrams](art/trigrams.pdf) · [Cube parity](art/two.pdf) · [Complementary pairs](art/complement.pdf) |
| 12–20 | From a face to the register | [Sixteen tiles](art/split.pdf) · [Cauldron](art/cauldron.pdf) · [Two cyclic orders](art/orbit.pdf) · [Historical arithmetic triangle](art/yang.pdf) · [Odd multiplicities](art/pascal.pdf) · [Two sets of six](art/sixes.pdf) |
| 22–32 | The core currents | [Projection](art/project.pdf) · [Phase and current](art/phase.pdf) · [First response](art/transfer.pdf) · [Two waves](art/modes.pdf) · [Measured winding](art/wind.pdf) |
| 34–38 | The experiment | [Launch survey](art/map.pdf) · [Mirror traces](art/mirror.pdf) · [Twelve arrows](art/first.pdf) · [Two intervals](art/events.pdf) |
| 39–47 | Transport and interpretation | [Rising and falling bonds](art/pulse.pdf) · [Flow reversal](art/exchange.pdf) · [Samples and hypothesis](art/hourglass.pdf) · [Mirror launches](art/return.pdf) |

[![Current at two times. Only the later sample has all twelve arrows aligned.](art/first.png)](art/first.pdf)

## Rebuild and check

The [manuscript](body.tex) and [layout](book.tex) are shared by both editions. The build requires pdfLaTeX with the packages in the preamble, Python 3 and PyMuPDF. From this directory run the following checks.

```sh
python -B audit.py
python -B count.py
bash compile.sh --check
```

The first command checks the two PDFs in the I Ching root. The last command rebuilds both editions in a temporary directory and checks the pages, links, figure labels and LaTeX logs. Run `bash compile.sh` to replace both PDFs after the checks pass.

To regenerate the vector figures, run `python -B art.py` and then `python -B gallery.py`. The generator uses [the cube geometry](../../scripts/illustrate_readme.py), [pulse records](../time-pulse/), NumPy, ReportLab and DejaVu fonts. The historical triangle and series emblem are supplied plates.

The [downloadable kit](GFD-Companion-Data.zip) includes the chapter sources, diagrams, measurement files and independent review. Follow its README for a standalone build. The experiment is in `evidence/core-circulation/time-pulse/`.
