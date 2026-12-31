# Chiral 111 and the octahedral waist

Exploratory release test against GFD Study 36, engine source c62b0f7. The 128-dimensional hybrid prepares the state. The separate 134-dimensional isolated corner cell evolves it. No new chiral drive is added to that cell. From the Study 36 engine directory run

    OPENBLAS_NUM_THREADS=1 PYTHONPATH=. python -B /path/to/test_hourglass.py

NumPy, SciPy and SymPy are required. Outputs appear alongside the script. Run plot.py in the results directory with Matplotlib installed to regenerate the chart.

## Preparation

With active R from classical36.py and z = exp(2πi/3), use P = (I + z* R + z R²)/3 where z* means complex conjugate. The 19 orthonormal targets are √2 P Y from the Study 35 real frame Y. Its generic columns form exchange pairs. The real frame contains 13 exchange-even and six exchange-odd directions. Projecting directly fixes the phase convention on each orbit. Reversing R exchanges the signs used here. The script checks the hybrid's C6 generators, determinant and zero bulk transfer to B at three angles. The direct map from the 19 chiral targets to the six axial sites has singular values 2, 1 and four numerical zeros. Rank two is expected because R cycles each cap separately and each cap has one z eigenvector.

Launch norm 0.75, B and core empty except in the parity control. Plus uses the pure z target x of label 111. Mixed uses √α g(111) + √(1−α) x as returned by the proposed hybrid at the specified transmission, up to a global phase. Minus uses the conjugate target. Gate and standing are g(111) and the corresponding column of Y. Parity launches x from B, equivalent to inversion through the cell center. Linear disables contact, no_corners keeps contact and removes QJ, no_bypass removes both directions of direct chamber coupling. These three controls use x. The 111 chiral target is constant on each face, with zero amplitude on face 0. A label and a spatial tile address are different objects.

## Measurements

Times 0.02 through 8 in steps of 0.02. DOP853 with relative tolerance 2e−11. The pure positive case was repeated at 1e−12. Current units are power per model time. Net current from X to Y is −2 Im(y_X† H_XY y_Y). A and B denote all chamber coordinates. TIME denotes the 16 tiles on face 0 in the indicated chamber. The negative and positive triangles are the −X,−Y,−Z and +X,+Y,+Z sites in that order, viewed along a common axis. The negative triangle lies on the A TIME face plane and the positive triangle on the B TIME plane. The waist measurement sums currents on the six edges from negative to positive. The direct A to B bypass is reported separately. These currents measure a simultaneous pattern. Both chambers can couple to both triangles and each site can store power.

For a pure z launch the native rotation symmetry and global phase covariance require q± = a± (1,z,z²) throughout. Each triangle has per-edge current √3 |a±|²/2. The waist current is −3 Im(conj(a−) a+), since 1+z+z² = 0 and each site connects to the two other axes on the opposite triangle. Thus opposite-axis odd amplitude alone gives zero waist current. A relative phase between the two cap amplitudes permits net flow. Parity exchanges a+ and a−. Reversing the rotation changes the swirl sign.

In the linear control the 111 release cannot populate the even axial contrasts. The integer check shows QJ annihilates all 128 powers from order zero through 127 of the surface matrix acting on the initial state and on W transpose. Cayley-Hamilton extends the identity to every order. UW drives the scalar and odd triplet, K preserves them, and the scalar is absent by R symmetry. Thus a+ = −a− throughout. Removing QJ also makes this true with contact. This reasoning is specific to the pure 111 launch and the isolated model.

## How to read the CSVs

Swirl is mean per-edge current. Min and max are extrema across the named triangle or the SWIRL.md twelve-edge TIME path on the corresponding chamber. A sign column is +1 if all tested currents exceed 1e−8, −1 if all are below −1e−8, otherwise 0. Chamber sign compares A to core and core to B only. Caps sign compares all six triangle edges in common order. Both TIME sign compares all 24 TIME edges in the two register loops in the same index order. results.txt additionally checks the waist sign and optionally the two local TIME-to-cap cuts. These are exploratory counts on a single trajectory, with no inference about independent trials or infinite-time persistence.

The caps co-rotate in every sample of the pure positive release. Inlet, waist and outlet are simultaneously positive in 49 samples and negative in five. Requiring positive A TIME to negative cap and positive cap to B TIME as well leaves five forward samples. No sample has a common sign on all 24 TIME loop edges. These criteria test different aspects of the proposed hourglass. The model has direct bypasses and these results do not establish a continuum field or spontaneous selection of a chirality.
