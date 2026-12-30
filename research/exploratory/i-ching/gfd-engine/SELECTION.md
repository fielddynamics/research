# What the field selects, and where a vortex appears

**GFD Field Lab 12 · Six coordinated studies**

A chamber readout produces the squared swing without searching for its maximum or minimum. It gives the same optimum as the previous length-per-squared-swing rule. The conservative equations sustain a range of mixtures. A second resolved cell actually receives more power on average from a different preparation.

The clearest new dynamical observation is local. **Exciting one real tile generates a temporary three-turn phase winding** with all twelve TIME currents aligned. There is also an exact persistent one-turn vortex with a central node, selected by preparing a particular complex mode. The signed exchange and that vortex are distinct motions.

Open **GFD-Vortex.html** for the animated face. Choose **One tile · 102** and press Play to see a bond reverse. The full **Hadamard-Field-Lab.html** has seven new experiments under **Flow & gravity**. The movie **GFD-TIME.mp4** shows two stationary orientations followed by the single-tile event at a slower model-time rate.

## What produces the square?

Use the isolated linear 132-coordinate Hamiltonian at zero depth penalty. Set $a$ equal to the fraction of power in chamber A. For a ray returning to its initial field up to a global phase, let $L$ be the length of the normalized path with that phase removed. Let $D$ be the range of $a$ over a cycle. Two independent arguments establish

$$
8\operatorname{Var}_t(a)=D^2,\qquad
\operatorname{Var}_t(a)\leq \frac{L}{8\pi}.
$$

The first identity is specific to this readout and the spectrum. The chamber signal on any periodic ray is either constant or a single sinusoid. Three equally spaced samples over the **first return period** suffice to recover its variance, even if none is an extremum. Sampling every third of a longer return can miss the signal. The first proof uses exact spectral factorization. The independent audit reconstructs the matrix from the live engine and checks 36 polynomials formed from sums of eigenvalues.

The second inequality bounds a detector's fluctuations per unit distance. It follows from the derivative bound for a projection and the periodic Wirtinger inequality. Its arclength version holds for general closed rays. Linear solutions have constant speed, which lets us use ordinary time averages. The [previous uniqueness result](ACTION_AUDIT.md) then fixes the equality case.

**How to use this result.** Measure the variance of A's power fraction per unit length. Compute it before looking at the swing. Maximizing this measured efficiency over moving, periodic rays gives precisely the complete signed Pascal exchange. Its length is π. Neither π nor $D$ is needed to compute the score. The choice to maximize fluctuating chamber power per unit distance remains an additional physical assumption.

| Odd-mode share $p$ | Measured $8\operatorname{Var}(a)$ | Isolated length | Mean power received in a second resolved cell |
|---:|---:|---:|---:|
| 0 | 0 | 0 | 50.000% |
| 0.10 | 0.36 | 1.884956 | 46.538% |
| 0.50 | 1 | 3.141593 | 32.692% |
| 1 | 0 | 0 | 15.385% |

The table compares separate experiments starting from the same signed mixture. The two stationary endpoints have undefined $L/D^2$. In isolation, energy per unit power equals $1+4p$, so $p$ stays fixed. Starting at 10% odd never evolves toward 50% odd. In the pair, direct calculation on all four ports gives the long-time receiver mean $(1-9p/13)/2$ for any positive resolved coupling. It measures stored power. The mean net flux vanishes. For a finite read at model time 1 and unit coupling, optimizing phase as well gives $p=0.634863$. Thus neither the Hamiltonian nor this receiver supplies a universal maximization rule.

There are two further controls. Measuring total density fluctuations instead gives a tie among all balanced eigenpairs, even ones with zero chamber swing. With contact strength 2 and power 6 the signed launch still transfers completely, yet its measured $8\operatorname{Var}_t(a)$ falls to 0.993731. Both the observable and the evolution law matter.

## The I Ching and Yang Hui test

The six lines supply two trigrams. Pair their bits bottom first to obtain three digits $(c,u,k)$ with binary place weights 4, 2 and 1. The physical face is $c\oplus u\oplus k$. The distinct-digit triples give the 24 signed positions among 64 addresses on each chamber. Each has multinomial coefficient 105 and one reflected odd hit in the Chinese Pascal triangle. The signs agree with the [matrix recovery](TRANSFER_OPT.md).

Word 102, lower 001 and upper 100, maps to B310, array index 116. The launch is a single real unit value there. Its signed projection has power $1/24$. The rest matters for circulation. The 12-edge TIME loop lies on face 0 of the same chamber. In the native real hopping convention we measure both the directed currents and the sum of principal phase differences. A node on the path or an ambiguous half-turn makes the winding undefined.

| Launch | Time | Winding | Forward bonds | Sum of edge currents |
|---|---:|---:|---:|---:|
| One real tile, word 102 | 7.6 | +3 | 12 | 0.221568 |
| One real tile, word 230 | 2.9 | +2 | 8 | 0.234988 |
| Prepared one-turn mode | All | +1 | 12 | 0.130285 |
| Conjugate mode | All | −1 | 0 | −0.130285 |
| Full signed exchange | All | Undefined | 0 | 0 |

The word 102 event was found by scanning initial coordinates and times. The all-forward interval lasts approximately 0.16641 model units, from 7.47626 to 7.64268. The central tile has nonzero power. Word 230 shows why the sum alone is insufficient. The prepared eigenmode has an exact central zero, constant tile powers and a nonzero steady loop current. Its chamber swing vanishes. These are lattice observables. A continuum vortex or a gravitational source would require additional evidence.

## The local response and gravity

We interpret “u(x)” as the GFD interpolation function $\mu(x)$. The optional vacancy force gives a local phase shift per unit coupling $x_0=m/(1-m)$ at tile amplitude $m$. A separate imbalance experiment gives a stiffness variable $x_1=m/(1-m)^2$. Solving for $m$ gives precisely the two [archived closure responses](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md).

$$
\mu_d(x_0)=\frac{x_0}{1+x_0},\qquad
\mu_b(x_1)=\frac{2x_1}{1+2x_1+\sqrt{1+4x_1}}.
$$

The second is the internal bound response. Both inversions recover the amplitude in 42 trials. The engine includes the vacancy term by choice. A relation of either measured $x$ to gravitational acceleration remains missing. The same contact law gives a positive leading mean energy cost proportional to $D^2$ for small linear swings. At unit strength the opposite signed state is unstable to a small imbalance above $m=(9-\sqrt{17})/8$. This threshold lies above the standard power-6 preparation.

**Two different gravity questions give different evidence.**

- Can the lattice support a long-range response? Yes, conditionally. The measured bottom band near zero momentum has curvature 0.10012429 for resolved ports. A scalar drive tuned to the band edge gives an inverse momentum squared response, hence a $1/r$ envelope contribution with $1/r^2$ gradient magnitude in three dimensions. The calculation uses a forced response. Detuning screens it. The signed and vortex fields have zero direct overlap with that lowest mode. Choosing intensity as the source restores a pole, and its coefficient depends on the source and interface. On the signed pair the mean projected intensity is independent of swing. Only the fluctuation variance carries $D^2$.
- Is there a universal source coupling? The open 17-cell probe gives opposite signs for its trial coupling at unit source power and time 1. The values are −0.008296 in phase and +0.003142 in quadrature. These numbers are in model units. Source power is only a candidate mass. A positive universal constant fails this particular transient test.

The [GFD normalization research](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/hadamard-null-cone-vortex-flywheel/G_NORMALIZATION_BRIDGE.md) proposes $G^{(0)}=(17/13)\alpha_{\mathrm{EM}}^{21}\hbar c/m_e^2$. The [coupling polynomial and determinant](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/docs/06-engine-synthesis/12-coupling-polynomial-alpha-21-and-gravitational-normalization.md) explain the conditional factors. The present engine does not derive the physical attenuation per level, the matter coupling to that determinant, or an absolute Newton constant. We did not use that expression to tune the band or the probe.

## How to challenge the interpretation

A physical mechanism linking the three findings would have to convert fluctuating signed exchange into a time-averaged source that couples to the lowest band. Test it with matched source powers and opposite vortex handedness, and vary the interface and detuning. A linear projection of the signed field cancels. An imposed density drive is insensitive to the handedness. A proposed source law should predict which distinctions survive before it is used to fit data.

## Reproduce

Build with Python and run the checks from the source directory. The six chapters below describe their independent assumptions and certificates.

    python -B bundle.py
    node selection_test.js
    node experiments.js selection 0 --csv
    python -B swing.py
    python -B swing_review.py
    python -B receiver_score.py
    python -B swirl.py
    python -B response_law.py
    python -B gravity_pole.py
    python -B vortex_browser_test.py
    python -B research_browser_test.py

Use NumPy, SciPy, SymPy and Node. The browser checks use Playwright and Chromium. The optional movie uses ffmpeg. The ZIP includes seven experiment CSV files and test logs.
