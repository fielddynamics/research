# Can the three outer tiles compete as a chamber fills?

The [circulating-state test](CIRCULATING_FACE.md) finds opposite neighbor responses when the circulation axis is normal to the selected face. This note gives the complementary calculation on the scalar matched states.

**Yes, conditionally.** At fixed total occupation, loading one outer tile can raise the incremental energy cost of loading a second. This occurs in a narrow phase interval when the other sites keep their relative amplitudes. It disappears in a local static minimization that permits redistribution. The time evolution also shows a shared response across different faces. A single occupancy count misses this phase information.

![Held mixed energy derivative and the pulse response of a neighboring tile and a different face](side-competition.png)

[Stage VII Hamiltonian](../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py) · [Matched states](PARITY_RESPONSE.md) · [Python verifier](verify_side_competition.py) · [Results](side-competition.json)

## The experiment

Use the existing 33-amplitude Stage VII cell at $t_{\rm vertex}=1$ and unit total occupation. Select the three lateral tiles $(0,1),(0,2),(0,3)$ on face zero of TetA. They have direct pair couplings $-1$ and share a central tile with couplings $-2$. They also interact through a gain that depends on the overlap of the two chambers. We keep the original couplings.

Start at the frequency match with state $z=\sqrt a\,x+e^{i\phi}\sqrt b\,y$, where $x,y$ are the chamber-even and chamber-odd real eigenvectors and $a,b$ are their matched occupations. Here $\phi$ is the relative phase of those **modes**. It is neither a geometrical tilt of the tetrahedron nor a measured angle in the neutron data. Conjugating the state takes $\phi$ to $-\phi$ while preserving every site occupation and the total energy.

Write the three tile amplitudes as $r e$ with $r>0$ and $|e|=1$. Increase their magnitudes by $s_1,s_2,s_3$, keeping their phases fixed. To maintain unit total occupation multiply all 30 remaining amplitudes by the same positive factor

$$
\left(\frac{1-\sum_{j=1}^3(r+s_j)^2}{1-3r^2}\right)^{1/2}.
$$

This specifies an external loading protocol. It does not assume that the isolated cell redistributes this way spontaneously. Define competition by $C_{12}=\partial_{s_1}\partial_{s_2}H>0$ at zero load. For two small positive increments the extra cost relative to applying each separately is $C_{12}s_1s_2$ to second order.

## The two stiffnesses

Set $u=z^\dagger Vz/2$, $F(u)=4[|u|-\chi\log(1+|u|/\chi)]$, $\chi=59/308$, $g=F'(u)/2$ and $L=H_0+gV-\omega I$. At the matched state $Lz=0$. For a tangent variation $v$ the fixed-norm second derivative is

$$
2v^\dagger L v + F''(u)[\operatorname{Re}(v^\dagger Vz)]^2.
$$

Let $J=\mathbf1\mathbf1^\top/3$ on the three sides, $w=\bar e(Vz)_1$ and $p=\operatorname{Re}w-2ur$. The Hessian in the three loads is

$$
K=k_d(I-J)+k_s J,\qquad
k_d=2(1-\omega),\qquad
k_s=\frac{2(-2-\omega)+3F''(u)p^2}{(1-3r^2)^2},
\qquad C_{12}=\frac{k_s-k_d}{3}.
$$

To see this, the three-site block of $L$ is $(1-\omega)I-3J$. A zero-sum variation leaves the rest unchanged at first order and has zero overlap derivative. For the normalized common variation the tangent, modulo a multiple of $z$, is the three-site unit uniform vector times $e/(1-3r^2)$. Its overlap derivative is $\sqrt3 p/(1-3r^2)$. These give the two eigenvalues above.

The direct outer bonds favor joint loading. The convex overlap term stiffens only the common change on this symmetric background. It can outweigh that preference. At $\omega=-11.5115793$ the difference stiffness is 25.023159. The common stiffness is 34.173115 at zero phase and 19.586037 at 90°. The sign changes at approximately **4.95344°** from zero on TetA. The verifier finds the crossing numerically in two ways, including solving the polynomial in $\cos\phi$ obtained by clearing the positive denominator. TetB exchanges roles under a phase shift of 180°.

There is a distinction between competition and choosing the next side. At fixed total added amplitude, putting two equal small increments $s$ on one tile costs $k_d s^2$ more than putting one on each of two tiles, to quadratic order. The common stiffness cancels. This favors spreading the load but leaves the two unoccupied choices tied. A preferred clockwise direction would require additional asymmetry or a prepared circulating state.

## Allowing the other sites to adjust

Minimize the tangent quadratic form over all changes at fixed norm and prescribed three radial changes. For $0<|\phi|<180^\circ$ a change in the relative phase moves all three radial coordinates equally along the exactly degenerate minimum family. The common stiffness therefore vanishes. The endpoints have zero first-order radial phase derivative and are excluded from this argument.

For a unit zero-sum difference $d=(e_1-e_2)/\sqrt2$ embedded on the two tile coordinates, the minimum stiffness is $2/(d^\top L^+d)=24.972088$, where $+$ denotes the Moore–Penrose inverse. The difference is orthogonal to the scalar modes. The minimizing displacement along $eL^+d$ has zero scalar overlap derivative by permutation symmetry. The other independent difference has the same stiffness. Thus the relaxed mixed derivative is **−8.324029** throughout the interior. This is a static tangent minimum. The conservative evolution supplies no dissipative relaxation law.

## A pulse separates local and shared effects

Start the actual nonlinear evolution from the loaded state with only $s_1$ nonzero. For each tile measure $R_j(t)=\partial |z_j(t)|/\partial s_1$ at zero pulse. Both neighboring sides initially have the same rate

$$
\dot R_2(0)=\dot R_3(0)=\frac{F''(u)\,p\,\operatorname{Im}w}{2(1-3r^2)}.
$$

The change of gain is $F''(u)p/[2(1-3r^2)]$. The direct change of the real, co-phased lateral bonds gives no initial radial current. The gain also drives the outer control tile $(1,0)$ on a different face of TetA with the same initial rate. The control has a small immediate rescaling from the norm constraint.

| Phase | Held mixed cost | Initial neighbor rate | Neighbor at time 0.1 | Other face at time 0.1 |
|---:|---:|---:|---:|---:|
| +3° | +1.24036 | −1.20956 | −0.05713 | −0.13095 |
| −3° | +1.24036 | +1.20956 | +0.14188 | +0.06805 |
| 0° | +3.04999 | 0 | +0.04236 | −0.03146 |

The ±3° cases illustrate the interior of the positive interval. Time and amplitudes are in model units. The sign of the initial flow is separate from the sign of the energy cost.

**The phase-odd part is shared.** In the rotating frame the linearized equation has a term proportional to $Vz$ times the varying scalar gain. This term is uniform within the outer tiles of TetA, and the uniform sector is invariant under $L$. Subtracting two outer reads eliminates it at all times to first order. Let $d'$ select the neighbor minus the control, $e_j$ now denote real coordinate vectors and $q=e_1+[r^2/(1-3r^2)]\sum_{j=1}^3 e_j$. Their response difference is

$$
R_2(t)-R_{\rm control}(t)=d'^\top\cos(Lt)\,q .
$$

Here $r^2$ is even in $\phi$. The two opposite phases give the same difference, +0.073823 at time 0.1. The observed initial suppression cannot be assigned exclusively to competition between adjacent tiles. The code checks the full tangent flow against centered finite differences of the nonlinear evolution at eight phases and 161 times per phase.


## Does this improve the nuclear walk?

There is no derived map from tile amplitudes to nucleons here. As a separate sensitivity test, average the four leaves in each primary tile with the unit vector $(1,1,1,1)/2$, subtract the four-tile mean on each face, and take its three lateral components $\ell_i$ (tile index $j\ne i$). Try a sum of independent face responses

$$
h=DA\sum_i \left(\|(I-J)\ell_i\|^2+
   \frac{k_s}{k_d}\|J\ell_i\|^2\right)
$$

using the [previous numerical scale and two ledgers](THREE_SWEEPS.md). The ratio is zero in the relaxed test. Normalizing by the difference stiffness, assigning the resulting shape to binding and summing isolated face costs are hypotheses. The shared chamber gain would in general also give cross-face terms. No mass data set the weights. The mean subtraction makes this a contrast, and the common lateral direction has only one quarter of its squared norm after the four-tile mean projection. Since the tested ratios are below four, these operators remain within the earlier normalized quadratic bound.

| Fill | Relaxed | Held at 0° | Held at 90° |
|---|---:|---:|---:|
| Post-alpha, serial | 0.841840 | 0.837324 | 0.838952 |
| Post-alpha, rotating | 0.806793 | 0.809458 | 0.808203 |
| Flat, serial | 0.855824 | 0.860462 | 0.857789 |
| Flat, rotating | 0.802594 | 0.802911 | 0.802632 |

These are mean absolute errors in MeV over 933 same-mass comparisons of the 456 even-even neutron gaps. The mass-only reference is **0.790643 MeV**. The twelve tests all give the wrong sign for Sn-132 minus Te-132. A static face cost alone fails this check. A more specific test for directional filling would prepare a state with circulating currents, interchange two sides and reverse the circulation, and ask whether the preferred next side swaps. The scalar matched state cannot choose between the two neighbors.

## Reproduce

From the repository root with NumPy, SciPy, SymPy and Matplotlib installed, run

~~~sh
cd research/isobar-contrast
OPENBLAS_NUM_THREADS=1 python verify_side_competition.py --json side-competition.json --figure side-competition.png
~~~

The numerical output for each time-0.1 vector lists the pulsed tile, its two neighbors and the different-face control in that order.
