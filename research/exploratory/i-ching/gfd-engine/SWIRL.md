# Can we see a vortex?

**A real single-tile launch develops co-directed circulation.** The isolated linear cell also supports a prepared, stationary lattice vortex with exactly one phase turn and a central zero. These are different observations. Neither requires an external link field. Both concern flux on a finite graph.

## What a vortex measurement sees

Use the TetB face opposite tip 0 (TIME), with the existing [engine loop](MODEL.md) in the order

    B010 → B012 → B003 → B021 → B020 → B023
      → B001 → B032 → B030 → B031 → B002 → B013 → B010.

The three digits here label face, channel and subchannel. For each successive pair let $c_{ij}=\bar z_i z_j$. Measure current $J_{ij}=-2H_{ij}\operatorname{Im} c_{ij}$. Sum currents along the loop to obtain $J$. Count positive bonds separately. For nonzero endpoint amplitudes the winding $W$ is the sum of principal arguments of the products divided by a full turn. When a product vanishes or sits exactly on the negative real axis the phase interpolation has an ambiguity. This winding is a discrete measurement in the engine's real hopping convention. It is sensitive to crossings of the phase branch cut. It does not certify a continuum singularity.

| Launch | Model time | W | J | Positive bonds |
|---|---:|---:|---:|---:|
| Real B310, word 102 | 7.6 | +3 | 0.2215677750 | 12 of 12 |
| Real B123, word 230 | 2.9 | +2 | 0.2349878325 | 8 of 12 |
| Prepared vortex | All | +1 | 0.1302851921 | 12 of 12 |
| Conjugate | All | −1 | −0.1302851921 | 0 of 12 |
| Signed chamber exchange | All | Undefined | 0 | 0 of 12 |

All examples use one resolved cell with $g=\omega=0$. The first four launches have unit power. The last has zero internal bond currents at any normalization. The signed columns are real up to one common phase per chamber and vanish at three loop positions. The [earlier hidden current](CIRCULATION.md) has nodes there too. A nonzero sum alone cannot identify winding or prove that all edges flow together.

## What develops from one tile

Engine index 116 is B310. Recover the paired trigram word by taking channel 1, subchannel 0 and $3\oplus1\oplus0=2$. The six-line address is lower 001 and upper 100, using the bottom-first convention. The Chinese Pascal coefficient is $7!/(4!2!1!)=105$. The sign of the permutation (1,0,2,3) is negative. **Only the real unit amplitude at index 116 is launched.** Its signed projection accounts for one twenty-fourth of the initial power.

The example was found by scanning single-coordinate launches in increments of 0.025 through time 75. No phase was imposed. Near time 7.6 all currents are positive for approximately 0.1664121 model time units, from 7.4762646 to 7.6426767. The smallest current at 7.6 is 0.00217916. The central B000 tile has power 0.00526910 there. At 7.7 one bond has reversed. The complex pattern is transient. Time reversal changes the sign of the current, and the infinite-time mean is zero for real initial data by the spectral projector argument in [Persistent current](CIRCULATION.md).

The numerical interval uses roots of the minimum bond current, then a 20,001-point interior check, allowing one micro-unit at each endpoint. For a unit initial state $b$, each second derivative of current is bounded by $4(\|H^2 b\|+\|Hb\|^2)$ on these edges by Cauchy–Schwarz. The observed minimum on the interior mesh exceeds the linear interpolation error bound from this curvature. This is a numerical audit, with floating-point eigendecomposition.

## A persistent lattice vortex

Set the complex coefficients of the three positions B010, B020, B030 in the proportions $1,(-1+i\sqrt3)/2,(-1-i\sqrt3)/2$. Orthogonally project onto the energy triplet near 1.414 and normalize. The engine uses shifted inverse iteration to compute this preparation. The eigenvalue is the real root in (1.4134832705, 1.4134832706) of

$$f(x)=x^5-9x^4+3x^3+161x^2-464x+356.$$

The two chambers have the same profile. B000 is exactly zero. Each of the twelve directed currents is positive. The sequence of values 0.00565752, 0.01605668, 0.01605668, 0.00565752 repeats three times. Off-loop currents balance local inflow and outflow. Every tile power is stationary and divergence vanishes. The entire state advances by a common phase. This vortex has no origin amplitude, no signed overlap and no chamber swing. Consequently $L/D^2$ is undefined on this preparation.

The [independent certificate](swirl.py) uses the symmetric 64-dimensional chamber block. Divide the square-free part of its characteristic polynomial by $f$ to obtain $q$. On the seed apply $q(H)$ times the polynomial divided difference of $f$ at the matrix and the selected eigenvalue. This kills every other spectral component. Duplicate that column into the two chambers and append zero origins. Check the full 132-component eigen-equation modulo $f$. Rational interval evaluation at the isolated root gives positive real and imaginary parts of every edge product. Each increment is strictly between zero and a quarter-turn. After four steps the amplitudes are multiplied by $(-1+i\sqrt3)/2$, so those steps make exactly one third of a turn. Three copies give winding +1. Conjugation preserves the density and reverses every current.

Run `python -B swirl.py` to check the algebra, diagonalize the independent full matrix and compare all four moving phase patterns with the live JavaScript solver. These results establish graph circulation. They give no identification of a gravitational source, a value of Newton's constant or a preference for handedness.
