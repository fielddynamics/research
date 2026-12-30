# Four currents around the core

**Four physical currents in the central cell carry an exact comparison of two pairs of input bits.** With synchronized launches their oriented sum vanishes for every even word. Every odd word produces a nonzero sum at sufficiently small positive time. Later, in specific windows, all four edges carry current around the loop in one direction. The first common pulse occurs near model time 1.96 on three lattice sizes.

The same comparison still reaches the downstream pair when we remove all four links. The two observations answer different questions. The loop can report a relation in the field. These links are dispensable for transmitting that relation in this experiment. We have yet to observe the field restoring the result to a new standard sender, selecting a completion time for both answers, or generating a universal gravitational clock shift.

Open **GFD-Square.html** at time 8.25 and select **Reflect inputs**. The input changes from 0001 to 0010. The four currents reverse together while the answer stays odd. Try **First pulse** to see how the direction changes with time. The full **Hadamard Field Lab → Experiments → Core circulation** includes a live solution for 0001 and seven saved comparisons.

## The experiment

The [six-line and Yang Hui construction](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) pairs the corresponding bits of two trigrams to form $c,u,k$. Each digit ranges from zero to three. Write $f=c\oplus u\oplus k$. Each chamber has 16 subchannels $(c,u)$ on four faces $f$. Two chambers and four Origin components give 132 complex amplitudes per cell.

The four reflected Pascal tests count the digits absent from $(c,u,k)$. Exactly one absence selects 24 words, all with multinomial coefficient 105. Use the alternating sign $\chi=\varepsilon_{cukf}$ on these words. Orientation is an additional convention. The I Ching and Chinese Pascal triangle supply the register and support. The GFD model supplies the interface and dynamics.

Keep the [Study 21 launch](RELAY21.md). In order from the right, bits $b_0,b_1,b_2,b_3$ label sites 11, 12, 14 and 15. Each starts in chamber B at $\chi/4$. A one reverses the signs at $c=1$ for sites 11 and 14 or $c=0$ for sites 12 and 15. All other sites start empty. The two pairs feed 3 and 4, which meet at 0. We inspect the center and the initially empty receivers 1 and 2.

The standard run evolves the resolved diamond lattice with unit hopping, no depth penalty and $i\dot z=Hz+N(z)$. At each paired contact $e=(j,j')$,

$$
N_j=g\frac{r_e}{1-r_e}z_j,\qquad r_e^2=(|z_j|^2+|z_{j'}|^2)/2.
$$

The standard strength is $g=1$. The linear control takes $g=0$. Initial power is six and initial energy matches across messages within each run. No reset, angular drive, potential, imposed lapse or threshold enters the evolution. All quantities are in model units.

## A two-bit comparison inside the octahedron

Two reflection-fixed sets of addresses have exactly eight edges between them, forming two squares. In the engine geometry the tile centers of the first square lie at $x=-2/3$ and $(y,z)=(\pm1/6,\pm1/6)$ around the negative $x$ tip. The four shared edges give the actual couplings $H_{ij}=-2$. The tiles start empty and have repeated digits. The alternating launch shell contains none of them.

Consider the order A001, B223, A110, B332 and back to A001. Each oriented current is $J_{ij}=-2H_{ij}\operatorname{Im}(\bar z_i z_j)/6$. Call their sum $C$. For synchronized inputs define

$$
s=(b_0\oplus b_3)-(b_1\oplus b_2).
$$

If the two diagonal comparisons agree then $s=0$. If they disagree then $s=\pm1$. Thus $|s|$ is the parity of all four bits. The [exact calculation](ONSET22.md) gives, for every regular time,

$$
C_w(t)=s F_{\mathrm{wt}(w)}(t),\qquad
C_w(t)=-\frac{299}{26572050}\,s\,t^{11}+O(t^{12}).
$$

Only weights one and three require nonzero envelopes. They are identical throughout the linear control. In the nonlinear run they generally differ. The mirror square at the opposite tip starts at order 15. Both leading coefficients follow from integer powers of the native Hamiltonian, including a check on the first possible nonlinear correction.

A **directed loop** is a stronger event. Every edge must have the same current sign and magnitude above $10^{-10}$. Each resolved event winds by one turn, positive or negative. The exact signed-sum identity does not guarantee a directed loop at every time. Four aligned currents imply a nonzero sum, so no synchronized even input can produce a directed event. This four-edge circuit differs from the twelve-edge TIME loop in Study 21.

## Can the loop flag its own arrival?

We searched from 0 to 2.5 on grids spaced 0.002 and 0.001, bracketed changes of sign in the weakest directed current minus the floor and solved for the crossing times using dense integration output. Every odd input belongs to one of two symmetry classes represented by 0001 and 0111. Taking the intersection of their first overlapping directed intervals gives the following results. The two numerical checks agree within $10^{-6}$ in timing. Extremely short undetected events between samples remain possible.

| Lattice | First common start | End | Successful samples over 0–12 |
|---|---:|---:|---:|
| 17 cells | 1.960712 | 2.079672 | 32 / 241 |
| 41 cells | 1.956500 | 2.075719 | 27 / 241 |
| 83 cells | 1.956498 | 2.075720 | 29 / 241 |
| 17 cells, linear | 1.989518 | 2.085842 | 43 / 241 |

The last column uses the coarser 0.05 grid and requires correct classification of every input at the same sample. The 83-cell sweep uses the seven exact word orbits. The other three sweeps use all sixteen words.

On the 17-cell nonlinear run a floor of $10^{-6}$ narrows the first common interval to 2.023799–2.035628. At $10^{-5}$ no common pulse is detected through 2.5. **A turn provides a one-sided signal.** A silent square could have an even input, an early observation or a weak odd signal. Calling silence a completed even answer requires a timing mechanism or a second positive event.

We selected 8.25 **after examining** the synchronized 17-cell grid, maximizing the weakest odd edge among fully passing samples. At that time every odd input has directed current magnitude at least $8.17\times10^{-5}$ on every edge. The 41- and 83-cell runs also pass there. Across offsets of the second input pair from 0° to 180° in 15° steps, nine of thirteen settings give sixteen correct answers at 8.25. The other four give fourteen. The 90° setting gives only fourteen at both 8.20 and 8.30, and admits false positive events elsewhere. A successful sample does not establish phase locking.

## Does it generate the next input or gravity?

| Test | Finding |
|---|---|
| [Outgoing ports](PORTS22.md) | One instantaneous drive still distinguishes all 16 inputs at time 12. Neither output has collapsed to a standard two-state message. |
| [Downstream receivers](RECEIVER22.md) | With the two sites in one phase convention a three-sector read passes at 7.70. Allowing independent phases gives a passing comparison at 10.30. |
| [Remove the loop](ABLATION22.md) | Without its four links the center still passes at 3.60 and the independent-phase comparison first passes at 10.05. Removing these links changes sums of amplitudes. Circulation measures differences. |
| [Thirteen clocks](CLOCK22.md) | At site 13 the nearby input bits explain over 99% of the across-word variation of both the signed deficit and the mean marked deficit. Every input gives both faster and slower marked clocks. |
| [Energy geometry](GRAVITY22.md) | The energy difference between opposite winding groups has zero total and dipole by symmetry. The quadrupole changes sign. Linear interference also produces it. |

The clock experiment imposes a second exact constraint. For a weak chamber-transfer probe, the initial quadratic coefficient of its power is independent of the field. A differentiable increasing change of time acting alone on the entire vacuum transfer curve would have to have unit rate at every start. This would leave the later peaks unchanged, contradicting the measured shifts. A smaller shared contribution mixed with other interactions remains unidentified. The geometry test measures an energy distribution, with no inference of acceleration or a gravitational constant.

**The next distinguishing experiment** would look for a complementary physical event for even inputs, including 0000 and 1111, and test whether either event launches the same two standard outputs under changes in phase, lattice size and timing. A second pulse detector would still leave the task of showing that a native interface actually uses the event.

## Reproduction

The JavaScript solver reconstructs the four edges and independently evolves 16 aligned words, two phase-offset words and two linear controls. Across 4,820 states the largest normalized edge error against the Python DOP853 traces was below $5.7\times10^{-12}$, with identical directed event labels. The archive includes the chapter audits, timing logs and eight CSV exports in the evidence folder.

    export OPENBLAS_NUM_THREADS=1
    for f in onset22 ports22 receiver22 ablation22 clock22 gravity22
    do
        python -B "$f.py"
    done
    python -B square22_data.py
    python -B timing22_data.py
    node square22_test.js --full
    node experiments.js --check
    python -B bundle.py
    python -B square22_browser_test.py
    python -B research_browser_test.py
