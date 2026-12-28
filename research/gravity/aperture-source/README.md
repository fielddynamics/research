# Study 22 · What drives the signed aperture mode?

[Eight-page report](study.pdf) · [Model](source.py) · [30 tests](test_source.py) · [Test log](checks.txt) · [Results](results.txt) · [Mode amplitudes](response.csv) · [Flux samples](sampling.csv) · [Report source](study.tex)

**Do the opposite orientations of TetA and TetB excite the signed mode through their shared aperture?** The geometry gives the sign at each vertex. The linear action of [Study 21](../tetrad-comparisons/) conserves the initial amplitude of that pattern. We find a conditional route from zero amplitude to a nonzero value when a local vacancy responds to the difference between two face records. A real directional load supplies the asymmetry. No signed forcing term enters the equations.

## 1. Two different exchanges [T]

Take word 012 on the face omitting 3. Across the shared aperture it meets **210** in the neighbouring TetA. At the same point on the adjoining face of the original TetB it meets **013**. These are two distinct exchanges on the [24 inner I Ching addresses](../pascal-selection/words.csv).

With TetB tips $w_i$, the [registered point](../../../proofs/hexagonal-aperture/) is $X=(2w_i+w_j)/3$. Crossing to the neighbour sends $ijk$ to $kji$. The normal reverses and the two boundary tangents exchange places. Hence

$$(-n)\cdot(t_2\times t_1)=n\cdot(t_1\times t_2)=\frac43\chi_{ijk},\qquad \chi_{ijk}=\varepsilon_{ijk\ell}.$$

Here $n=-w_\ell$ and $\ell$ is the missing digit. This gives a geometric realization of the signed volume in [Study 20](../pascal-selection/). To determine whether the sign acts as a source, let $\Psi=(b,c)$ consist of 24 aperture and 36 cell amplitudes. Write $\tilde\chi=(\chi,0)$ and $\alpha=\tilde\chi^*\Psi/24$. For either linear routing of Study 21, $\mathcal H^*\tilde\chi=0$, so

$$i\dot\Psi=\mathcal H\Psi+F \quad\Longrightarrow\quad i\dot\alpha=\tilde\chi^*F/24.$$

Any drive confined to the original cell gives zero. The same holds for the gradient of any energy that sees the aperture only through the twelve sums at shared points. This holds at resonance as well.

## 2. What consumes the available capacity? [D]

We test a new dynamical use of the static vacancy cost $W(r)=-r-\log(1-r)$ of [Proof 27, §5](../../../proofs/collective-tetrad-settlement/PROOF.md). Use the Study 21 coupling to both adjacent tiles. At each of twelve points write $s$ for the mean and $d$ for half the difference of the two TetB incidences. Add $2[2W(r)-r^2]$ per point to the Hamiltonian, where

$$r^2=|s|^2+\eta|d|^2,\qquad 0\le\eta\le1,\qquad r<1.$$

The subtraction retains the linearized equation. Variation gives $N_\pm=r(s\pm\eta d)/(1-r)$. Thus a contact reading only the mean cannot excite the mode, even if every contact has a different gain. At full sensitivity the radius is the root mean square of the two amplitudes. This rule treats the two records identically.

Set all aperture amplitudes to zero. Load the three lateral directions at each TetB tip with a real zero-sum triple $x$. Tile $ij$ takes the component along the Cartesian axis where tips $i$ and $j$ have the same coordinate. The corresponding TetA load is $\sigma x$ with $\sigma=0,+1,-1$. For pair strengths $u,1$ and real coupling $g$, the right-hand expansion is

$$\alpha(t)=\frac{i\eta u g|g|}{48}\left[\sum_{a=0}^2 |x_a|(x_{a+1}-x_{a-1})\right]t^4+O(t^5)$$

with cyclic indices. For $u>0$, $g\ne0$ and $\eta>0$ the coefficient is nonzero exactly when the three loads are distinct. Exchanging two directions reverses the sign. The chamber phase $\sigma$ drops out at this order. If two loads coincide, their exchange fixes the preparation and reverses the mode, so uniqueness keeps the amplitude zero.

| Response for $x=(1,0,-1)$ and $u=g=1$ | First signed amplitude |
|---|---|
| Study 21 linear evolution | Zero at every time |
| One collective vacancy for all 24 records | Zero at every time |
| Twelve vacancies sensing only the means | Zero at every time |
| Twelve vacancies sensing both records equally, $\eta=1$ | $it^4/24+O(t^5)$ |
| Separate smooth quartic correction on each incidence | $it^5/30+O(t^6)$ |

With TetB loaded alone and $\eta=1$, the signed mode carries about $6.31\times10^{-7}$ of the squared norm at dimensionless time 0.32. The transfer conserves total norm and energy. It starts from an occupied cell and establishes a small transient. Long-term occupation and the physical basis of the local capacity remain open.

## 3. What can cross a shared aperture? [D, E]

Two independent calculations probe the same signs. Neither observable is used to drive the 60-coordinate equation.

- **Bond current.** For two 36-site cells coupled by the [face overlap of Proof 41](../../../proofs/triforce-transmission/), a circulating eigenstate has [Proof 49 currents](../../../proofs/proof-49-hadamard-quadratures-and-face-vortices/) $J=\pm(2\sqrt3/9)\chi$ at unit active lateral amplitude. Every participating tile has zero net current. Conjugating both waves reverses the loop. Conjugating just one gives zero signed projection. Current is invariant under a common phase, while the desired amplitude carries that phase.
- **Normal flux.** For a displaced sphere in [Proof 43](../../../proofs/proof-43-vacancy-energy-field-stiffness-and-the-deep-field-limit/), the signed vertex sample has the opposite sign to $\prod_{i<j}(a_j-a_i)$ with $a_i=w_i\cdot d$ for centre $d$. It vanishes on ties and begins at sixth order in displacement. At $(1/2,1/4,0)$ the signed mean per unit $GM$ changes from $-0.017400$ at vertices to $+0.205816$ over whole sectors. The outward fluxes cancel under the shared variation of [Proof 48](../../../proofs/proof-48-recursive-field-closure-and-conservation-of-the-source/). A directed read would require a separate degree of freedom and a specified sampling area.

The unresolved question is whether two opposite face amplitudes at one point consume capacity even when their sum vanishes. In this family of models, that measurement decides whether a generic directional input can supply the signed source.

## Reproduction

Keep the other gravity studies in place. Use Python 3.10 or later with NumPy, SciPy, SymPy and mpmath. The report builds with pdfLaTeX, TikZ and Latin Modern. From this directory run

    python3 -B source.py > results.txt
    python3 -B -m unittest -v > checks.txt 2>&1
    pdflatex -halt-on-error study.tex
    pdflatex -halt-on-error study.tex

The first command regenerates both CSV files. In response.csv, chamber_sign is $\sigma$ and pair uses $\eta=1$. The contrast sweep in results.txt extrapolates the normalized imaginary amplitude from two small times. The report gives the exact limits. Tests 07, 11–14, 24 and 28–30 include numerical checks. Test 30 integrates the field directly with a 72-by-72 Gauss–Legendre rule on each triangle to check the solid-angle calculation. Run the [full gravity suite](../verify_all.py) from the parent directory.
