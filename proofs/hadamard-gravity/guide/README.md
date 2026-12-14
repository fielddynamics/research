# The Walsh–Hadamard transform in both directions

[Illustrated guide](Hadamard-Guide.pdf) · [Interactive lab](Hadamard-Lab.html) · [Proof 35](../GFD-Proof-35.pdf)

Open the HTML in a browser with JavaScript enabled. It runs offline. Change a cell, change a coefficient, or try the four settings. In the 64-point demonstration, choose a source and compare reconstruction at the same and at another address. The grid lists Walsh coefficients in base-four order.

The six-page guide assumes basic algebra and some familiarity with binary numbers and matrix notation. No background in gravity or Fourier analysis is needed. Start with the four cups on page 1, follow the gold cell through the Tetrix on page 3, and use the lab to try a different cell. Page 4 shows how odd Pascal entries locate the cells and how to compute a Walsh sign. Page 5 distinguishes the three counts of 1 + 4 + 16. Page 6 returns to the cups to show what changes when you modify the coefficients before transforming back.

The diagrams use the symmetric tetrahedral ordering. The field notation in Proof 35 swaps two output labels in each digit.

To check the examples and rebuild, use Python 3.10+ and pdfLaTeX with TikZ.

~~~sh
python -B verify_guide.py
python -B draw.py
python -B blocks.py > blocks.tex
pdflatex -jobname=Hadamard-Guide guide.tex
pdflatex -jobname=Hadamard-Guide guide.tex
~~~

The cube illustration is from the Field Dynamics Research coupling polynomial material. The labeled compound and the four-point sign table use the corner convention of GFD Proof 4. The source links in the PDF document which results are classical.


### Reproducing the Tetrix on page 3

The four PNG files are included so the guide builds without Blender. To regenerate them from this directory with Blender 4.3, run

~~~sh
blender -b --python-exit-code 1 -P render_tetrix.py
~~~

The large view highlights cell 012 in gold. The three smaller views show the sign of the product of row 1 entries at each depth. All four use the same camera and unit-edge tetrahedron. Each retained cell has a solid mesh, so nearer cells can hide portions of the far side. The small edge bevel is for lighting only. If you move the camera, use the projected corner positions printed by the script to adjust the labels in `paths.tex`.
