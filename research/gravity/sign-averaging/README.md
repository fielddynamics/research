# Study 14 · Removing interference with 24 sign settings

[Illustrated argument](study.pdf) · [Thirty research questions](questions.md) · [Exact schedule](schedule.csv) · [Tests](test_signs.py) · [Results](results.txt)

[Study 13](../free-read/) distinguished 21 powers from 21 timed averages at a neighboring scalar center when cross terms vanished. What if the input is coherent? Here we remove the need for naturally independent phases by assuming repeatable preparation and selected sign reversals. This is an externally controlled experiment.

## Main result

**[T] Exactly 24 real sign settings are necessary and sufficient** for a positive weighted average that cancels every off-diagonal entry of an arbitrary 21-dimensional second moment while preserving its diagonal. Every row can be implemented by multiplying conjugates of the middle-grade reflection $U$ by the Singer cycle $C$ from [Proof 35, sections 2 and 3](https://github.com/fielddynamics/research/blob/53e3ac0/proofs/hadamard-gravity/proof.tex).

For sign matrix $S$, the output entry $Q_{ij}$ acquires the multiplier $(S^T S)_{ij}/24$. The schedule has $S^T S=24I$. In detector terms, for every complex input $x$ and linear response $a$,

$$
\frac1{24}\sum_{r=1}^{24}\left|\sum_i a_i S_{ri} x_i\right|^2=\sum_i |a_i|^2 |x_i|^2.
$$

The number 24 counts sign preparations in this experiment. It has no assumed relation to any geometric inventory. See page 4 for the positive-weight lower bound, which also allows unequal weights. Complex phases permit a 21-setting Fourier construction. The optimality result concerns universal real sign averaging and leaves open more specialized detectors and nonlinear reconstruction.

## How to read the schedule

Each CSV row starts afresh from the same input. Apply $C^k U C^{-k}$ for each zero-based index $k$ in the shift list. An empty list leaves the input unchanged. Each factor flips positions $1+k,4+k,14+k,16+k$ modulo 21. The columns s0 through s20 give the final signs in Singer order beginning with $(1,0,0)$. The numerical graph instead uses lexicographic order. The program converts between the two.

- The binary span of the 21 shifts has dimension 17. Even parity and a three-bit check over the seven residues characterize its 131072 words. This 17 is a code dimension with its own derivation.
- We use the classical order-24 Paley matrix and a tagging construction to obtain 21 orthogonal columns in that span. The order-24 design is a choice of external controls. A second construction uses the 7 and 3 factors of 21 with 32 settings and five binary switches.
- Breadth-first search gives minimum shifted-reflection counts for individual words. Exhausting the $6^7$ permutations within the seven retained triples gives a schedule with peak seven and sum 110, minimizing the peak and then the sum for the fixed tagging. This cost omits the cost of physically moving a signal and preparing or resetting it.
- Every weight in the 24-row schedule is fixed by the averaging equations. Losing one setting leaves off-diagonal multipliers of magnitude $1/23$ after renormalization. The effect on the inferred powers can be large.

## What the experiment decides

**Free evolution.** In the Study 13 graph the energy matrix compressed to the input space connects all directions, for every slice order. Any average of commuting unitary evolutions that preserves every encoded input projector must act by a common phase on that space. Page 2 gives a direct energy witness using just two directions. Averages of detector readings and projections that discard power are distinct operations.

**Power measurement.** At either neighbor, average the 24 powers at each of 21 times, for 504 observations assuming repeatable non-disturbing sampling. This changes the linear inverse problem from an arbitrary Hermitian matrix with 441 real coordinates to a diagonal with 21. It costs more scalar observations than Study 13's 441-point full inversion. We independently replay the signs on the 64 addresses, synthesize the graph by Fourier blocks and invert on the real graph. The two synthetic signals in Study 13 give the predicted product ratio $5/9$. Their source-center ambiguity survives.

For both spacings $\pi/2$ and $\pi$, the integer enclosure in [Study 13](../free-read/certify.py) bounds the unnormalized amplitude error by $10^{-28}$ and the amplitude magnitude by $\sqrt{12}$. Thus each squared magnitude has error below $8\cdot10^{-28}$. The four candidate inverse residuals, including these errors, are below $2.5\cdot10^{-11}$ in row-sum norm. Since each bound is below one, each sampled power matrix is invertible.

**Scope for gravity.** If $x$ is the vector of transmission amplitudes of a diagonal operator, its power product is the quantity in Proof 35. With arbitrary mixing, even every real sign probe's total transmitted power can agree while the squared determinant changes from 1 to $3/4$. The controlled experiment neither selects a physical route nor fixes a gain or a gravitational constant. A useful next question is which phase-sensitive measurements certify orthogonality when mixing is allowed.

## Reproduction

Keep the sibling studies intact. Python 3.10+, NumPy, SciPy and SymPy are required. The report uses pdfLaTeX, Latin Modern and TikZ. Run in this directory.

    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
    python3 -B signs.py >results.txt
    python3 -B -m unittest -v >checks.txt 2>&1
    python3 -B plot.py
    pdflatex study.tex
    pdflatex study.tex

The [30 checks](checks.txt) correspond to the numbered questions. The universal lower bound is an analytic argument. Test 22 verifies its arithmetic and the complementary projection at equality. Timing and floating-point residuals can vary between platforms.
