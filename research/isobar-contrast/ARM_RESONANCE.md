# Can resonance sustain the three paths?

**Result.** In the edge-coupled refinement tested here, every proposed 16-tile connection immediately excites tiles outside it. This holds for arbitrary phases and for any state in the other chamber. The phase of the three inputs controls whether the center can respond. The calculation gives no dynamical stability or decay threshold at 208.

![One minimum layout and two normalized maps of the fourth face](arm-resonance.png)

[Diagram PDF](arm-resonance.pdf) · [Python](verify_arm_resonance.py) · [Results](arm-resonance.json) · [Unfolded geometry](UNFOLDED_FILL.md) · [Earlier outlet calculation](TIME_FACE.md)

## Which equations are being tested?

The [Stage IX model](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) has 32 primary triangles across two chambers and four Field Origin coordinates. Each triangular face contains four amplitudes. It cannot resolve the eight proposed fine layouts by itself. The previous 33-coordinate Stage VII model has a different gain and Origin.

We independently reconstruct the Stage IX generator and compare it entry by entry with the repository verifier. We then apply the [illustrative refinement](../vortex-induced-triforce-refinement/README.md) twice, making 36 → 132 → 516 coordinates. Each face now has 64 tiles. The second application is an additional modeling choice. At each step each parent has four children. Each external bond of weight $w$ splits into two edge bonds of weight $2w$. Within a parent we add a graph Laplacian of strength $\kappa$ to the inherited diagonal. Each Origin coupling is divided by two among four children. For the isometric lift $E$ that assigns half the parent amplitude to each child, the script checks $E^\dagger H_{\rm fine} E=H_{\rm parent}$ at each step. This static identity does not imply identical evolution.

The mesh represents couplings between amplitudes. It does not specify a spatial travel time. No tuning to isotope data or conversion of tiles to physical particles enters the tests.

## 1. Rotation and reflection give different restrictions

Let $R$ cycle the three sides and let $c$ be the fixed central tile of the fourth face. The dynamics commute with $R$. If the initial state transforms by $\rho=e^{2\pi i/3}$ or its conjugate, the center obeys $x_c=\rho x_c$ throughout evolution. Therefore **the pure rotating input has zero central amplitude at all times**. This applies to any linear rotation-equivariant Hamiltonian. Equal phases permit a central response.

Equal, uniform, in-phase side inputs with the other coordinates zero also preserve reflection. In the earlier path problem we required only threefold rotation. Exhausting all unions of rotation-and-reflection orbits on the 64-tile mesh increases the smallest connected, center-containing set touching all three edges from **16 to 22**. There is one 22-tile minimum. This is another geometric lower bound, with no implication that a 22-tile resonance exists.

## 2. A local obstruction at every frequency

Let $S$ be one of the eight 16-tile sets in the time face, with nonzero amplitudes throughout $S$ and zeros elsewhere on that face. For each layout the full Hamiltonian contains an empty row $j$ with no off-diagonal inputs from outside the face and exactly one occupied neighbor $i$. Thus

$$i\dot x_j=H_{ji}x_i\ne0,\qquad |x_j(t)|^2=t^2|H_{ji}x_i(0)|^2+O(t^3).$$

No relative phase, frequency or diagonal potential can cancel a single nonzero term. In particular a stationary state $Hx=\omega x$ would require the left side of that row to vanish. The proof also covers a diagonal nonlinearity that leaves empty sites undriven. The conclusion assumes nonzero couplings on the same graph. A new nonlocal input to that row or a vanishing bond could evade the argument.

| Exact support tested on one time face | Cases | Cases forced to spread | Minimum distinct occupied sources with such rows |
|---|---:|---:|---:|
| Three arms and center | 8 | 8 | 3 |
| Same layout plus any one empty tile | 384 | 384 | 2 |

The certificate uses the full matrix, including all cross-chamber bonds and Origin links. The JSON lists zero-based pairs of empty row and occupied source for each minimum layout. Exact compact support is a stronger requirement than approximate localization. Occupation elsewhere on the face is allowed in the next test.

## 3. Can most of the response still concentrate on a layout?

Let $B$ inject three complex starting amplitudes onto the three outer faces of TetA, uniformly within each face, with TetB, the fourth face and Origin initially empty. For any tile set $S$, the infinite-time average of its squared norm is $a^\dagger M_Sa$, where

$$M_S=\sum_\lambda B^\dagger P_\lambda \Pi_S P_\lambda B.$$

Here $P_\lambda$ projects onto the **whole** eigenspace of $H$, preserving degeneracies, and $\Pi_S$ selects the tiles. Cross terms between distinct frequencies average to zero. The largest eigenvalue of $M_T^{-1/2}M_S M_T^{-1/2}$ maximizes the ratio of time averages for layout $S$ relative to the fourth face $T$. This optimization includes arbitrary complex phases and magnitudes of the three uniform inputs. It excludes time-dependent drives, nonuniform sources and unrelated initial fields. A transient maximum could differ.

| $\kappa$ on both levels | Best layout, equal in-phase inputs | Best layout, 120° inputs | Best over all inputs and eight layouts |
|---:|---:|---:|---:|
| 1 | 28.88% | 24.95% | 28.88% |
| 4 | 28.70% | 24.11% | 28.70% |
| 16 | 33.03% | 26.41% | 33.03% |

A uniform fourth face would put 25% on any 16 tiles. The maximal ratio is a numerical spectral result. The script groups eigenvalues at absolute tolerance $10^{-10}$ and checks that tolerances from $10^{-11}$ to $10^{-9}$ give the same groups. The first panel in the figure is the proposed support. The other two are separate experiments starting with the fourth face empty.

## 4. Does one more tile destabilize the pattern?

Prepare 192 equal positive amplitudes on the three sides plus the 16 on one layout, with the remaining coordinates zero. For unnormalized initial amplitudes $x$ and currently empty fourth-face sites $U$, define

$$C=\|\Pi_U Hx\|^2/\|x\|^2.$$

This is the coefficient of $t^2$ in occupation spreading into those initially empty sites. At 207, removing the center leaves its three neighbors occupied. They contribute $-3\kappa$ to the center row, and all other empty rows are unchanged. Thus filling the center removes $9\kappa^2$ from the numerator and changes the denominator from 207 to 208. Part of this decrease is built into which sites we count as empty.

Then add one equal-magnitude amplitude in every possible position. In the subset where it shares an edge with an arm there are 108 layout-position pairs. The counts below give the sign of the change in $C$ compared with 208.

| $\kappa$ | In phase, increases / decreases | Opposed, increases / decreases |
|---:|---:|---:|
| 1 | 60 / 48 | 24 / 84 |
| 4 | 60 / 48 | 24 / 84 |
| 16 | 78 / 30 | 48 / 60 |

The full 384-case counts are in the JSON. This is a redistribution measurement in a closed, norm-conserving system. It is neither a radioactive width nor a linear stability eigenvalue. The proposed compact 208 state already fails the stationary-state test, so no loss of its stability at 209 can be inferred.

## What would change the result?

A genuinely nonlocal resonance model would have to supply a second input at each forced row, with the appropriate cancellation, or derive why the corresponding edge coupling vanishes. Merely changing the phases of the three starting faces cannot do it. A separate route is to predict a distributed state and an observable sensitive to its phase, without requiring literal 16-tile support. The distinction between a central tile, the shared Origin, and the directional outlet remains essential.

Run `python verify_arm_resonance.py --plot` in this directory with Python 3.10+, NumPy and Matplotlib. The core calculation without the plot needs NumPy only and imports the accompanying unfolded-fill verifier. In the full workspace add `--check-repo` with SciPy and SymPy installed for the independent Stage IX comparison.
