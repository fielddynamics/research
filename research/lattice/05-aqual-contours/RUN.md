# Reproduce Study 05

Run inside research/lattice/05-aqual-contours with Python 3, NumPy, SciPy, SymPy and Matplotlib. The final PDF step additionally requires Pandoc and pdflatex. The archive preserves the AQUAL boundary solver and the needed parts of Studies 01 and 04 at the expected relative paths.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B radial.py
python3 -B fourth.py
python3 -B compare.py
python3 -B test_contours.py
python3 -B plot.py
python3 -B paper.py
```

- radial.py calls the existing AQUAL boundary solver for the first and second variations. profiles.csv spans 48 annuli with 61 interior radii each. at_radius_two.csv restricts to outer radius 8. A small nonzero slope is necessary for a regular expansion.
- fourth.py computes the highest azimuthal term at each of four orders and performs the implicit radius expansion. highest_modes.csv uses two Chebyshev resolutions. The four observation radii per annulus are 1.2, 1.5, 2 and 85% of the outer radius. Values of kappa become large close to the outer wall, where the odd amplitude tends to zero.
- compare.py uses nonlinear.py for 54 parameter combinations at two resolutions. The drives are tetra, mixed and circulation at phase 0, pi/4 and pi/2. Relative amplitude is epsilon divided by the inner slope. Values of 0.1, 0.2 and 0.4 were used. The solver samples latitude at 2L+2 Gauss nodes and uses 2L+1 uniform azimuthal nodes per sector. It terminates at coefficient change below 2e-14 and fails after 80 iterations. The flux spread is normalized by the background flux. Current conservation and resolution checks do not prove an absolute error bound.
- In nonlinear.csv positive and negative are the radii at opposite drive peaks, and node1 and node2 are the radii at the two adjacent opposite nodes. Gap is the paired peak minus the paired node divided by the reference radius. Chi uses the longer direction first in all cases, allowing the proposed channel model to choose the more favorable orientation. h_matched matches those two directions only. quarter_residual is the signed displacement from the arithmetic mean of long and short radii. extrap in convergence.csv means (4 times the smaller-amplitude result minus the larger) divided by 3.
- The test suite reads the three output tables as well as recomputing selected cases. It uses small-amplitude extrapolation to distinguish a fourth-order prediction from drift at finite drive. Floating-point roundoff, especially on the smallest quarter residuals, may vary by platform.
- plot.py writes rays.csv and radii.png. Angles there are physical directions measured from the fixed cube axis projected onto the plane, without relabeling the tetrahedral drive.
