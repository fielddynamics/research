# From the coupled oscillator to three Hadamard sweeps

[21 tests](test_oscillator_sweeps.py) · [Repository comparison](repository_results.txt) · [64 frequency blocks](walsh_routes.csv) · [21 contrast coordinates](inventory_routes.csv) · [Diagram](oscillator_sweeps.pdf)

**Follow-up.** The [fixed cube model](CUBE_READ.md) generates interaction orders through propagation. It recovers the invariant ledger from raw inputs under an additional pole-to-address coupling rule.

**Result.** Three radix-four sweeps implement the full 64-address Hadamard transform. The original oscillator's normalized cross-chamber coupling splits exactly into a sign and a magnitude. The sign is the four-port resonance return from Test 84. The magnitude is the four-pole average used in the earlier [feedback study](FEEDBACK.md). This identifies where the factor of three comes from and why a complete Walsh read preserves amplitude norm.

**New conditional result.** Use the ordered pole responses as a frequency-dependent probe. A single interaction order loses two of the 21 invariant contrasts. Averaging three cyclic interaction orders before computing the probe spectrum restores every contrast. This is an explicit construction. It requires access to signed amplitudes, a known nonzero polar probe and separate frequency bins. It does not establish a physical source of the three orders or fix the electron mass.

![Observed rank loss and full recovery in the proposed read](oscillator_sweeps.png)

## 1 · Extracting the two operators already in the oscillator

In [the original 3+1 oscillator](../../../quantum%20compute/oscillator%20history/GFD%20oscillator%20v1/gfd_oscillator_3plus1.py), each cell couples to the **other three** cells across the chamber. Write $J$ for the all-ones matrix, $P=J/4$ for the common mode and $Q=I-P$ for the three contrasts. The normalized neighbor average inside the update, before the separate Gram factor and constitutive slopes, is

$$M=(J-I)/3=P-Q/3.$$

With $U_4=H_4/2$ in the [spectral kernel](../../../spectral/spectral_kernel.py) bit order,

$$U_4 M U_4^T=\mathrm{diag}(1,-1/3,-1/3,-1/3).$$

The polar decomposition is unique because the four eigenvalues are nonzero. Its two factors commute.

$$\boxed{M=R F,\quad R=\mathrm{sign}(M)=P-Q,\qquad F=|M|=(M^TM)^{1/2}=P+Q/3.}$$

Here sign is applied to eigenvalues. The kernel's final Boolean sign acts entry by entry. These operations have different effects. The contact graph independently gives $F=\sum_p A_p/4$ from its four pole averages in [the word calculation](CONSERVED.md). In particular one normalized exchange has **negative** contrast. Three such exchanges give $M^3=P-Q/27$. Three magnitude averages give $F^3=P+Q/27$. Three returns on the same ports give $R^3=R$.

**Original oscillator check.** For a homogeneous isolated cell at fixed drive $x=1$, no child and inactive clipping, the Jacobian of the target map is

$$D=\begin{pmatrix}0&rM\\sM&0\end{pmatrix},\quad
r=\frac{\gamma T'(b)}{[2+\gamma T(b)]^2},\quad
s=\frac{\gamma(1-b)^2}{1+2(1+\gamma a)(1-b)},$$

where $\gamma=1/3$, $a,b$ are the settled chamber means and $T(b)=b/(1-b+b^2)$. Differentiating the two constitutive laws gives these slopes. Conjugating by the diagonal rescaling with blocks $\sqrt r I,\sqrt s I$ reduces the Jacobian to $\sqrt{rs}\,X\otimes M$ with $X$ the chamber exchange. The eight vertices in chamber order are $0,5,6,3,7,2,1,4$ in binary cube labels. Each cross-chamber edge flips one bit. The cube adjacency eigenvalues are $3-2w$ on binary Walsh characters of weight $w$.

| Weight | Multiplicity | Target eigenvalue at unit drive |
|---:|---:|---:|
| 0 | 1 | +0.0701103813 |
| 1 | 3 | +0.0233701271 |
| 2 | 3 | −0.0233701271 |
| 3 | 1 | −0.0701103813 |

This reproduces the [archived eigenspectrum](../../../quantum%20compute/oscillator%20history/GFD%20oscillator%20v1/gfd_eigenspectrum_synthesis.md). Central differences on the original code differ from the analytic Jacobian by at most $1.52\times10^{-11}$. For Euler step $d$ the derivative is $(1-d)I+dD$. The default $d=0.1$ therefore shifts the displayed spectrum. The calculation concerns the isolated target at fixed drive, excluding the other nested levels. Following a signed contrast through **three chamber crossings** also ends in the opposite chamber. The normalized contrast ratio divides out the common gain along that path.

**The full eight-coordinate polar factor.** Even with unequal positive slopes the target Jacobian factors as

$$D=(X\otimes R)\,[\mathrm{diag}(s,r)\otimes F].$$

The first factor is orthogonal and the second is positive definite. Hence the entire orthogonal part is independent of the constitutive slopes. On opposite chamber inputs $(x,-x)$ it induces $-R$ because chamber exchange contributes a minus sign. The symmetric input induces $R$. This global sign matters when the read interferes with another path. Polar decomposition extracts a component of the update mathematically. It does not imply that the nonlinear oscillator evolves by that component alone.

## 2 · The sign gives the clock read and the 64-address operator

On the [antipodal clock](../../../nuclear/shell-closure-lab/test-84-antipodal-clock/clock.py), prepare $E x=(0_7,x,-x)/\sqrt2$ with matched chambers and resonant core. The uniform mode is dark. On the contrasts the incidence has singular value $2g$, so the corner compression at time $t$ is $P+\cos(2gt)Q$. At $\tau=\pi/(2g)$ core leakage vanishes and the return is $R$. This supplies the **sign factor** from §1 by a separate resonant dynamics.

Let $D_0=\mathrm{diag}(-1,1,1,1)$ and let $S$ exchange labels 1 and 2 in zero-based bit order. Direct multiplication gives

$$U_4=-S D_0 R D_0,\qquad
U_{64}=(U_4\otimes I\otimes I)(I\otimes U_4\otimes I)(I\otimes I\otimes U_4)=H_{64}/8.$$

The fixed sign convention and output wire exchange matter. Each sweep reads 16 parallel four-port lines on one digit. The factors commute in all six orders and $U_{64}^TU_{64}=I$. This is a construction with routed clock blocks. It requires digit selection, timing and the indicated wiring. A single autonomous 15-site graph has only four encoded corner inputs.

The [three-sweep engine](../../../3%20sweep%20understanding/sweep_engine.py) gives the same matrix via its 21-node tree followed by mixing the detail coordinates. Its tree alone organizes the common mode and detail grades. The full transform costs 48 four-way reads. One linear spectral tick uses a forward transform, a bridge and an inverse transform, hence two sets of three sweeps. The subsequent threshold is nonlinear.

**Cross-check.** At repository revision 82cbad6, all 64 basis columns agree with the tree plus detail mixing. Direct diagonalization of the original 15-site graph at $g=1/4,1,3$ gives maximum return or transfer error $1.22\times10^{-15}$. We also executed the source functions build_H and spectral with validation off via a small NumPy CPU adapter because PyTorch was unavailable. The bit matrix and 2,880 one-tick examples matched, including zero ties. This comparison does not test the PyTorch runtime, GPU or preflight validator.

## 3 · Where the factor 1/27 lives

**A spectral bridge on addresses.** For three two-bit frequency digits let $w$ count nonzero digits. Multiplying frequencies by $(\pm 1/3)^w$ between the transforms gives $F^{\otimes3}$ for plus and $M^{\otimes3}$ for minus. The lifted input $x(i\oplus j\oplus k)$ has only four frequencies $(a,a,a)$. Its three nonconstant frequencies all have $w=3$. This selects the factors $\pm1/27$. A flat bridge instead gives identity. The 16 lifted Boolean inputs demonstrate why thresholding matters. For balanced signs it removes the size of the contrast and preserves or reverses the signs. For an unbalanced input it returns the majority everywhere.

**A frequency response of interaction histories.** The second calculation starts from a different object, the four-by-four operator $B(i,j,k)=A_k A_j A_i$ at each address. Use the three Walsh sweeps on its word index and divide the unnormalized coefficients by 64 so that the zero bin equals the mean. The matrix-valued transform factors in the original interaction order,

$$\widehat B(a,b,c)=\widehat A_c\widehat A_b\widehat A_a,\qquad
\widehat A_q=\tfrac14\sum_p(-1)^{q\cdot p}A_p.$$

In port Walsh coordinates the common entry of $A_p$ is 1. Its polar entries at $u,v\ne0$ are $(-1)^{(u\oplus v)\cdot p}/3$. Orthogonality gives

$$\widehat A_0=\mathrm{diag}(1,1/3,1/3,1/3),\qquad
3(\widehat A_q)_{uv}=\mathbf1[u\oplus v=q]\quad(u,v\ne0).$$

Each polar input can take three paths per digit. One leaves the axis unchanged and two take it to the other axes. The remaining digit would take it to zero and is forbidden. Thus each polar axis reaches exactly **27 words**, with amplitude $1/27$ per surviving word. The mean is $\widehat B(0,0,0)=F^3$.

$$\sum_{a,b,c}\widehat B^*\widehat B=P+Q/27,\quad
\widehat B(0)^*\widehat B(0)=P+Q/729.$$

The other bins carry $26Q/729$. The prior averaging calculation measured only the zero-frequency response. This energy accounting includes the lossy pole projectors and mean normalization. The orthonormal Walsh transform itself loses no energy.

## 4 · Which 21 contrasts can be seen?

The [graded inventory](../graded-inventory/README.md) groups the 63 nonconstant frequencies into triples under a simultaneous cycle of the three nonzero digit labels. We use its original coordinates with the symplectic bit swap. The following is a **proposed measurement** of an orbit-averaged spectrum. Keep each frequency bin and multiply its coefficient by the polar block of $\widehat B$ acting on one known probe $v\ne0$. The detector is matrix-valued. It goes beyond the scalar Boolean kernel.

Each nonzero digit swaps two axes and kills the third. Ignoring zero digits, one repeated symbol leaves two routes. Two different symbols leave one route. A third symbol kills the last route precisely for $aba$ with $a,b\ne0$ and $a\ne b$. This proves the rank counts by elementary enumeration.

| Polar rank | Frequency words | Nonconstant orbits | Reason |
|---:|---:|---:|---|
| 3 | 1 | — | Common word |
| 2 | 21 | 7 | One nonzero symbol type |
| 1 | 36 | 12 | Mixed symbols with one survivor |
| 0 | 6 | 2 | Forbidden alternation |

The 21 rank-two **words** belong to just seven contrasts. They coincide with phase zero. In the inventory convention these are $x=d\,u$ with $d\in\mathrm{GF}(8)^*$ and $u\in\mathrm{GF}(4)^*$. Their orders divide 21. These 21 distinct products exhaust the roots of $x^{21}=1$. The remaining phases split between rank one and zero.

For each orbit the three partial permutations have input Gram matrices summing to the rank times $I_3$, after removing the factor $1/27$. The cycle treats the three axes equally. Different orbits occupy disjoint bins. Therefore a single order sees **19** independent contrasts for every nonzero probe. It loses trigram 100 in phases 1 and 2, both at depth three. Reversing the word transposes its matrix and leaves the blind pair unchanged.

### A cyclic read that restores all 21

The three interaction sequences $ijk,jki,kij$ miss distinct pairs, respectively at trigrams 100, 010 and 001. Any two separately recorded sequences suffice. An alternative is to construct a single bridge using the coherent mean

$$\bar B(i,j,k)=\tfrac13(A_kA_jA_i+A_iA_kA_j+A_jA_iA_k).$$

This changes the order of **interactions**, whose projectors generally fail to commute. Permuting the three Hadamard sweeps makes no difference. The coherent mean can be formed before the three sweeps that compute the probe spectrum. Using the probe to read a separate input ledger still requires transforming that input.

**Exact inverse.** Let $C_v$ be the 192-by-21 detector matrix on orbit means with three output axes at each of 64 frequencies. The Gram matrix is diagonal by disjoint support. Each orbit's three-by-three probe Gram is a scalar identity, verified entrywise with integer matrices in [the calculation](inventory_routes.py). For a direct derivation, each input axis $u$ that survives a word ends at $u\oplus a\oplus b\oplus c$ in every order. Different inputs never reach a common output. Summing over the three rotated words equalizes the diagonal entries. Squaring the surviving path counts produces the following weights.

| Nonzero symbol pattern | Orbits | Weight |
|---|---:|---:|
| One symbol type | 7 | 18 |
| Two types with one repeated | 6 | 2 |
| Two types and a zero | 6 | 5 |
| Three distinct | 2 | 3 |

$$C_v^* C_v=\frac{\|v\|^2}{81^2}\mathrm{diag}(w_j),\qquad
c=(C_v^* C_v)^{-1}C_v^*y,\qquad \mathrm{cond}_2(C_v)=3.$$

This restores the full $1+4+16$ inventory. The earlier grade weighting $\mathrm{diag}(1,sI_4,I_{16})$ then has trace $17+4s$ as before. The detector preserves access to that weighting. It does not select $s$ or derive an energy law.

**Boundary test.** In [the implementation](inventory_routes.py), measure first forms orbit means explicitly. Recover combines the measured mean with the decoded contrasts. Applied to all 64 unit inputs the composite is exactly the expected rotation projector to numerical precision, $(I+C+C^2)/3$, of rank 22. The difference of addresses 1 and 2 vanishes. The experiment cannot distinguish raw inputs within that kernel. The proposed probe tests transmission of an existing invariant ledger. It does not explain how the field creates that ledger.

## 5 · Consequence for feedback and electron closure

The signed normalized neighbor factor suggests a new control in the [conserved-source model](CONSERVED.md). We substituted it in the four-port feedback kernel while retaining the original chamber routing. This is a test of the sign alone. It does not reproduce the oscillator's full cross-chamber dynamics.

| Contrast multiplier | Growing cases out of 1,573 |
|---:|---:|
| +1/3 | 221 |
| −1/3 | 0 |
| +1/9 | 1,303 |
| +1/27 | 0 |
| −1/27 | 0 |

[Signed grid](signed_summary.csv) · [Magnitude grid](conserved_summary.csv). The sampled difference makes the sign worth tracking. A numerical absence of growing eigenvalues does not establish nonlinear stability. In particular the positive three-pass result cannot by itself determine the number of physical exchanges. The static one-sixteenth gain and the separate instability of the minimum-coupling source remain unchanged. The next physical test is to derive or exclude the cyclic average from an explicit timed chamber coupling and read the 21 amplitudes without prescribing the orbit means.

## Reproduce

Use Python 3.11 or later with NumPy, SciPy, SymPy and Matplotlib. From this folder run

~~~sh
export OPENBLAS_NUM_THREADS=1
python3 -B oscillator_sweeps.py
python3 -B inventory_routes.py
python3 -B plot_sweeps.py
python3 -B -m unittest discover -v
~~~

For the optional comparison run **python3 -B compare_repository.py** inside a full checkout or supply a trusted path to the repository's research directory. The standalone bundle includes the cell matrix and the graded coordinates. The source comparison requires the original repository. [Suite record](suite_checks.txt) · [Source comparison script](compare_repository.py)
