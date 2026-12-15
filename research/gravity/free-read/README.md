# Study 13 · One scalar trace for 21 amplitudes

[Illustrated report](free.pdf) · [Clock certificate](certificate.txt) · [Layout table](layouts.csv) · [Power experiment](power.txt) · [37 tests](checks.txt)

**Question.** Study 12 recovered 21 complex amplitudes by changing the input between measurements. Can a fixed flywheel network distinguish the same inputs during free evolution?

**Conditional mathematical result.** For the stated Walsh encoding and a ring of three paired units, a single scalar center in either neighboring unit sees all 21 amplitudes. Its time series can also reveal the 21 individual powers without a phase reference. The sufficient sample count depends on what the instrument measures.

| Measurement at one neighbor | Time points | Assumption |
|---|---:|---|
| Complex scalar amplitude | 21 | One initial state, shared clock and phase, spacing $\pi/2$ or $\pi$ |
| Mean power | 21 | Diagonal second moment in the 21 input directions, unit spacing |
| Power with unknown interference | 441 | Linear recovery of the entire Hermitian second moment, unit spacing |

These are noiseless sufficiency results. A timed ensemble average can require many preparations. With absolute phase lost, a deterministic input is recoverable only up to a common phase. The 441 count is sufficient for arbitrary second moments. Minimal sampling for a single pure state remains open.

## Construction and provenance

- [Proof 35](https://github.com/fielddynamics/research/blob/527566f/proofs/hadamard-gravity/proof.tex) supplies the three grades and the conditional product of intensities. [Study 12](../common-amplitude/common.py) defines the table before the comparison step. We retain the 21-to-64 table and change the input placement.
- Each unit contains two [36-coordinate cells](../origin-read/origin.py). Each cell has both TetA and TetB and a four-coordinate Origin. Each chamber has a table with four ports, three outer tiles and a base per port. We assign the four slices to B1, A1, B2 and A2 of unit zero. Only the first cell's scalar Origin coordinate is observed in each unit. This coordinate is a complex amplitude, distinct from a circulation or a vortex count.
- Port labels $0,1,\omega,\omega^2$ have offsets $(0,0,1,2)$ modulo three. The real reciprocal bonds connect A1 in unit $j$ to B2 in unit $j+d_i$ with the full interface in Study 11. No external shift or phase switch acts after preparation. The 216-coordinate evolution is unitary in dimensionless hopping units.
- A cyclic Fourier transform produces three 72-coordinate blocks. For the nontrivial characters the port phases are $(1,1,\rho,\rho^2)$ and their conjugates, where $\rho=\exp(2\pi i/3)$ is a complex number. The field digit $\omega$ belongs to a different algebra. The tests check this decomposition in the cyclotomic ring and compare propagation against [Study 09's geometric construction](../clock-alignment/native_cell.py) at wave vectors $0,\pm(0,\pi/3,-\pi/3)$.

## Why the source loses information

The exact bounds follow from simultaneous permutations of both tile indices. Exchange $0,1$ for the symmetry $L$. Exchange $\omega,\omega^2$ together with reflection of unit numbers for the symmetry $R$. The scalar center stays fixed inside each cell and the polar coordinates transform under $S^\top P_g S/4$.

On a 16-tile slice, the four permutations $I,L,R,LR$ fix 16, 4, 4 and 0 tiles respectively. Averaging their fixed counts gives six orbits at the source. A neighbor retains just $I,L$, giving ten. Across all four slices the upper bounds are 24 and 40. Applying the averages to the integer encoder $E$ lowers them to 17 and 21. With $K=9H$ and $P$ the tile placement, modular elimination of the rows $e_j^\top K^nPE$ attains both bounds using primes 1009 and 1013. A nonzero modular minor witnesses a nonzero integer minor. All 24 permutations of the slice placement attain the same derivative dimensions since the simultaneous permutations act identically on each slice.

The four hidden input directions are entirely within the 16-member grade and sum to zero there. The source recovers the first five amplitudes and the sum in every grade. Its 17-dimensional reading differs from the Field Origin mask. One hidden contrast exchanges contributions between $(0,\omega,1)$ and $(0,\omega^2,1)$. [The synthetic example](demo.py) keeps all grade amplitude sums and all grade power sums fixed while changing the product by a factor of $5/9$. The amplitude records at the source agree for every time.

For all 81 labeled layouts the symmetry bound from equal-offset permutations matches the best modular lower bound across three centers. All three offsets must occur and the repeated pair must include label zero. Exactly 18 layouts pass. The last three columns of [layouts.csv](layouts.csv) are lower bounds for individual detectors. The classification concerns continuous records. The finite clock certificate uses only the displayed layout and placement.

## Clock certificate

[certify.py](certify.py) brackets half of pi with Machin's formula and alternating arctangent sums, then uses a rational step within $10^{-35}$. The maximum absolute row sum of $H$ is 14. The Taylor expansion through order 120 therefore has argument norm below 22. Integer floor arithmetic uses 50 decimal places in each component.

Per step, rounding contributes at most $21\cdot120\cdot3^{22}/10^{50}$ in Euclidean row norm since $\sqrt{432}<21$ and $e^{22}<3^{22}$. For a row of norm at most two the integral remainder and clock error together are bounded by $2(22^{121}/121!+14/10^{35})$ using unitarity. Over 42 steps the sum is below $1.18\times10^{-32}$, sustaining the norm bound by induction. Since $E^\top E=12I$, each unnormalized transfer entry is accurate within $10^{-28}$.

Floating point proposes an inverse on a $10^{-16}$ grid. Integer arithmetic bounds the row sum of the residual plus the inverse norm times the dimension and entry error. All six bounds fall below $2.2\times10^{-10}$. The Neumann series guarantees invertibility. [clock.csv](clock.csv) reports numerical conditioning separately.

## Independent power calculation

[power.py](power.py) iterates commutators of $K$ with the detector projector and compresses them to the input. Even and odd derivatives yield respectively real symmetric and imaginary skew directions. The tests independently expand selected orders through 464 by the product rule, using only the scalar amplitude rows. Both primes certify the same dimensions.

| Time-dependent power observations | Symmetric | Skew | Total | Diagonal ensemble |
|---|---:|---:|---:|---:|
| Source | 153 | 136 | 289 | 20 |
| Either neighbor | 231 | 210 | 441 | 21 |

For a diagonal ensemble the first independent even orders at a neighbor are 4 through 44. For arbitrary Hermitian input, independent even and odd orders run through 464 and 423. Page 5 gives the analytic argument using the generalized Vandermonde determinant and the Lindemann–Weierstrass theorem. It covers any positive algebraic spacing, including 1. The transcendental clock spacings above have separate certificates for complex amplitudes only.

**Numerical limits.** In 128 simulated trials with relative record error $10^{-6}$, unit 1's median product error was 46% at 441 samples for the unconstrained Hermitian solve. At 1764 it fell to 0.36%. For a diagonal ensemble it was 0.00332% at 84 samples. These are synthetic perturbations of a single signal with fixed noise norm and unregularized least squares. The mean-power experiment presupposes the elimination of interference and does not include sampling error from a finite ensemble.

**Open physical premises.** The input placement, cyclic boundary, interface, known time and non-disturbing readout are assumptions. Neither the network nor the test selects the Singer cycle, sets a gain equal to the electromagnetic coupling, or derives Newton's constant. The next discriminating measurement is how residual off-diagonal coherence biases a diagonal reconstruction.

## Reproduction

Keep the gravity directory intact. With Python 3.10+, NumPy, SciPy and SymPy, run the following in this folder. Compiling the illustrated report also requires pdfLaTeX, Latin Modern and TikZ.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python3 -B ring.py > results.txt
    python3 -B certify.py > certificate.txt
    python3 -B demo.py > demo.txt
    python3 -B power.py > power.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex free.tex
    pdflatex free.tex

The program regenerates the layout and clock tables, two complex time series, and the plotted traces. Floating-point residuals and runtimes can vary between platforms.
