# Test 86 · Three neighbors and the proton–neutron interaction

[PDF report](GFD-86.pdf) · [Design](TASK.md) · [Forecasts](forecasts.csv) · [Scores](scores.csv) · [Fits](fits.csv) · [Checks](checks.txt)

**Result.** Sharing the remaining capacity of the proton and neutron shells improved forecasts. Adding the tested rank-four middle channel did not improve mean absolute error over shell sharing alone. Both models use exactly three measured neighbors at evaluation time. Their coefficients were estimated on other elements. This is a retrospective test of the proposed encoding.

## 1. Three-neighbor test

For step $h$ use $D_h=B(Z,N)-B(Z-h,N)-B(Z,N-h)+B(Z-h,N-h)$. The forecast adds the predicted $D_h$ to the two side masses and subtracts the diagonally opposite mass, all expressed as atomic-convention binding energies. The signed forecast error is exactly the error in $D_h$. On even-even nuclei $D_2/4$ is the usual positive-binding convention for the empirical proton–neutron double difference. $D_h$ is an exact finite difference. For a smooth surface it integrates the mixed derivative over the square.

Of the 1,957 [Test 85](../test-85-walsh-forecast/) targets, 1,732 have a complete step-two square. Of those, 462 are even-even. The other 225 lack a required mass. For separate coverage testing we used 115 unit squares and 110 tilted parallelograms, selected only by availability and location. All use three distinct lighter nuclei, with no Garvey–Kelson substitution. The tilted cells change the observable and can retain separate shell terms. Their shell-only error was 1.871 MeV, against 0.384 on unit squares.

| Mean absolute error in MeV | Step two, 1,732 | Step two through A = 192, 1,410 | All shapes, 1,957 |
|:--|--:|--:|--:|
| Symmetry alone | 0.379 | 0.410 | 0.463 |
| Symmetry and Wigner | 0.346 | 0.370 | 0.429 |
| Add shell sharing | **0.311** | **0.344** | **0.403** |
| Add middle channel alone | 0.350 | 0.374 | 0.433 |
| Add both | 0.316 | 0.347 | 0.407 |

The shell term improved 9 of 11 occupied test bands. The middle term improved 4 of 11 bands relative to the shell-only model. With the archived surface, Coulomb and pairing terms also included, the corresponding errors for baseline, shell and both were 0.424, 0.386 and 0.388 MeV on step-two squares. The prior Test 85 combination scored 0.159 on the same 1,732 targets and 0.194 on all 1,957, with up to eleven measured neighbors. The smaller input count costs accuracy.

## 2. Exact baseline

With $M=Z+N-h$ and $d=N-Z$, the four symmetry contributions for $B_s=-a_a d^2/A$ give

$$D_h^s=a_a\left[\frac{(d+h)^2+(d-h)^2}{M}-\frac{d^2}{M+h}-\frac{d^2}{M-h}\right]
=\frac{2a_a h^2}{M}\left(1-\frac{d^2}{M^2-h^2}\right).$$

For $B_W=-W|d|$, the exact result is $D_h^W=2W\max(h-|d|,0)$. At $h=2$ this is $4W$ on the diagonal and $2W$ at $|d|=1$. A diagonal translation by $(-1,-1)$ preserves $d$. Copying an unscaled interaction along that direction preserves a constant Wigner contribution. A rescaling can still change it.

Use $a_a=23.29$ MeV from [Test 03](../test-03-shell-occupancy/). Fit a single $W$ by absolute loss for each training fold, then hold it fixed across the geometry variants. The secondary control adds the Test 03 surface, Coulomb and pairing terms before fitting $W$. No volume coefficient enters because linear terms vanish. The measured residual $D_h-D_h^s$ can contain all omitted interactions and model error. [Test 84](../test-84-antipodal-clock/) selects an input parity by preparation. It does not identify that parity with $N=Z$.

## 3. What the geometry contributes

Use pair counts $p=Z/2,q=N/2$. Average over adjacent integer pair counts for odd species. In a shell of length $L$ with $k$ filled pairs the load is $u=k(1-k/L)$, using edges $0,1,4,10,14,25,41,63,92$. The mixed difference removes an additive sum of separate loads. Instead, the [Test 19](../test-19-parity-transfer/) shared load is $H(u,v)=uv/(u+v)$, defined as zero at joint closure.

For the middle channel let $Q$ average the simultaneous three-cycle of the nonzero labels on three four-valued digits. Let $P_j$ average over suffixes after digit $j$. The equal-weight projector $K=Q(P_2-P_1)$ has rank four. With $x_p$ the binary prefix of length $p\bmod64$, take $G=x_p^TKx_q$. This is the cross term in the quadratic powers of aligned and opposite inputs up to sign and scale. For even-even targets $D_2G=K_{(p-1)\bmod64,(q-1)\bmod64}$, including wraparound since $K\mathbf1=0$.

Fit residuals on $D_hH$ alone, $D_hG$ alone, or both jointly with no intercept. [The sensitivity check](sensitivity.csv) also refits $a_a$ and $W$ together. Baseline, shell and both then score 0.301, 0.287 and 0.290 MeV. Normalized aligned and opposite middle powers added to shell give 0.299 and 0.288. The main conclusion survives these variants.

### An exact limitation on neon and calcium

[Proof 32](../../../../proofs/shell-reflection-obstruction/) extends this argument to three reflected pairs, all three prefix grades and a freely retuned common symmetry coefficient. It also tests a signed shell correction.

For both Ne-20 and Ca-40 the tuple $(D_2[-|d|],D_2H,D_2G)$ equals $(4,5/12,1/48)$. But after subtracting the symmetry term the two observed residuals are 5.962624 and 3.401456 MeV. Any common function of just those three numbers must miss at least one by **1.280584 MeV**. This bound assumes the same function, whereas the held-out forecasts use different training folds. A new model has to distinguish entering a shell from finishing one.

| Absolute error in MeV | Test 85 | Basic null | Shell | Both |
|:--|--:|--:|--:|--:|
| O-16 | 0.262 | 0.420 | 0.653 | 0.769 |
| Ne-20 | 2.840 | 3.916 | 2.572 | 2.568 |
| Ca-40 | 0.359 | 1.576 | 0.191 | 0.200 |
| Fe-56 | 0.090 | 0.595 | 0.378 | 0.407 |
| Zn-64 | 0.039 | 0.430 | 0.616 | 0.616 |

Test 85 underpredicted Ne-20. Its step-one estimate was low by 1.427 MeV and its rescaled step-two estimate was low by 5.094 MeV. The two-geometry model reduces this miss, but the additional gain over shell alone is just 0.004 MeV. The fixed Test 03 contact control misses Ne-20 by 1.037 MeV and O-16 by 2.641 MeV.

## 4. Boundary integration

On a rectangular lattice indexed by step counts, telescope $D_{ij}$ to obtain

$$B_{mn}=B_{m0}+B_{0n}-B_{00}+\sum_{i=1}^{m}\sum_{j=1}^{n} D_{ij}.$$

One target requires three boundary values. A full block needs the two boundary traces. The undetermined terms $u(Z)+v(N)$ lie in the kernel, so geometry for $D$ alone cannot supply absolute binding. For $s$ by $s$ cells a constant bias accumulates as $s^2$ times the bias. Standard deviation grows as $s$ only under uncorrelated equal-variance errors. Overlapping differences need not obey this. In particular, differenced mass errors telescope back to the corners.

On the [same 571 endpoints](matched_blocks.csv) with complete grids through four cells per side, the shell model scored 0.157, 0.508, 1.032 and 1.780 MeV for sides one through four. Its signed bias at side four was +0.968 MeV. The upper limit for an average cell error to keep one such sum within 0.2 MeV is 0.0125 MeV in absolute value. The experiment used no interior measurements as predictors. Full grid availability was required to verify the algebra. Each larger square used a correspondingly enlarged exclusion for coefficient fitting.

## 5. Validation and reproduction

Targets are grouped by ten consecutive proton numbers. For a band beginning at $l$, discard every training square that touches a proton number from $l-4$ to $l+9$ inclusive. Fit only on the remaining step-two squares. For side $s$ in the integration exercise the lower limit is $l-\max(4,2s)$. Coefficients are shared across targets in a band. Held-out masses can serve as known neighbors of other targets during evaluation, as in a single-missing-mass test. The data have been inspected before, the windows overlap, and these scores do not establish a microscopic mechanism.

Run the following with Python 3.10+, NumPy, SciPy and SymPy from this folder.

~~~sh
OPENBLAS_NUM_THREADS=1 python -B verify.py
~~~

[gate.py](gate.py) rebuilds the test and [integration.py](integration.py) adds the sensitivity checks and boundary sums. [verify.py](verify.py) checks the algebra, held-out split, perturbations and target identities. Required inputs are the [AME2020 extract](../data/SOURCES.md) and Test 85's local_forecasts.csv for verification. The source data and those files accompany the portable package.

In forecasts.csv the three named inputs enter as plus_1 + plus_2 - minus. The D columns hold observed contrasts and components. Model columns from zero onward are **total predicted bindings** in MeV. In scores.csv bias is predicted minus observed. The basic and physics prefixes denote the two baselines. The fixed model uses the earlier $3(17m_ec^2/4)/4$ shell coefficient. Contact is a separate control using the Test 03 liquid drop and its even $N=Z$ bonus. Read [integration_scores.csv](integration_scores.csv) for every available grid and [matched_blocks.csv](matched_blocks.csv) for identical targets.


## 6. Binding-energy curve

[Proof 32 with the curve](../../../../proofs/shell-reflection-obstruction/#how-close-is-the-binding-energy-curve) · [PDF comparison](../../../../proofs/shell-reflection-obstruction/figures/binding-curve.pdf) · [Offline HTML](../../../../proofs/shell-reflection-obstruction/figures/binding-curve.html) · [Isotope errors](../../../../proofs/shell-reflection-obstruction/figures/isotope-errors.csv)

Run `python3 binding_curve.py` here with Python 3.10+, NumPy, pandas and Matplotlib. An optional directory argument redirects the outputs. The script reads the archived forecasts and scores, the AME2020 extract, Test 85's local forecasts and [the HTML template](curve_template.html). It checks the measured values, the three-neighbor contribution and the reported errors without refitting. The PNG and PDF show standard step-two squares. The interactive view can also include the unit and tilted neighborhoods. The CSV records all 1,957 cases and labels those shapes as `h2`, `h1` and `tilted`.
