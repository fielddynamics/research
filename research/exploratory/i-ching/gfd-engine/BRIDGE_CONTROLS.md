# Which assumptions fix the Pascal current?

**The two coefficients depend on the microscopic Hamiltonian.** The first control keeps every original hopping and every gap among the three modes. It exchanges the two squared peak responses. The second keeps the original three eigenvectors and energies. It reduces both responses by rerouting part of the hopping within each pair of neighboring parent tiles.

All models here use one [refined cell](MODEL.md) with zero depth term and the same [oriented loops](QUOTIENT.md). Only the final experiment adds the optional vacancy law. The controls are mathematical tests, separate from the engine presets.

## Observable and conventions

Use the [I Ching and Yang Hui atlas](CIRCULATION.md) with bottom-first paired lines, the XOR address map and the prescribed alternating sign on the 24 one-hit words. The reflected odd-entry count selects the support. The sign, opposite chamber phases and oriented current are additional conventions.

We tested this convention by holding the physical atlas fixed and reinterpreting its six binary lines. Permuting the six positions and independently complementing any subset gives $6!\,2^6=46{,}080$ transformations. Exactly 48 preserve the original 24 occupied addresses. They permute the three paired columns together, optionally swap the trigrams and optionally complement each entire trigram. Of these 48, half preserve $\chi$ and half reverse it. Reversing only the lower trigram gives an overlap of 16 occupied sites and a signed inner product of zero. This measures sensitivity to how bits are paired with tiles. It gives no historical probability or interpretation.

The following real vectors have opposite signs on the two chambers and zero origin components. On chamber A define

- $a=[f=c=u]$ on the eight central base sites across both chambers.
- $w=[f=c\ne u]$ on the 24 other base sites across both chambers.
- $s=\chi$ on the signed shell, with 48 nonzero sites across both chambers.

They have squared norms 8, 24 and 48. Write $A=a/\sqrt8$, $W=w/\sqrt{24}$, $S=s/\sqrt{48}$. In the orthonormal basis $(A,W)$, the reference Hamiltonian restricts to

$$
H_{AW}=\begin{pmatrix}3&-\sqrt3\\-\sqrt3&5\end{pmatrix}.
$$

The high and low eigenvectors are $B=(w-a)/\sqrt{32}$ and $C=(w+3a)/\sqrt{96}$ at energies 6 and 2. The signed mode $S$ has energy 5. For each oriented loop let $J_l(x+iy)=x^T R_l y$, where an edge $i\to j$ contributes $-2H_{ij}$ to $(R_l)_{ij}$ and its negative to the reversed entry. On all eight loops $A^T R_l S=0$ and $W^T R_l S=1/\sqrt2$.

For a real unit base eigenmode $X$ of energy $E_X$, compare equal-power real launches $(X\pm S)/\sqrt2$. Define the measured separation by subtracting the two currents,

$$
\Delta J_l(t)=(X^T R_l S)\sin[(E_X-E_S)t].
$$

The table reports the **squared peak separation**. Each single launch has half the peak amplitude. The signed gaps remain $+1,-3$ throughout these linear tests.

| Test | Energies high, low, signed | High response squared | Low response squared |
|---|---|---:|---:|
| Reference | 6, 2, 5 | 3/8 | 1/8 |
| Onsite contrast | 7, 3, 6 | 1/8 | 3/8 |
| Equal routing | 6, 2, 5 | 3/32 | 1/32 |

Both changes commute with all tetrahedral label permutations and chamber exchange. Both preserve the same parent matrix $E^T H E$ for the [uniform-child embedding](MEMORY.md). That matrix alone does not determine a full parent history.

## 1. Keep every hopping and gap

Add a diagonal term on each chamber. In a base quartet give the central site $+3$ and all three others $-1$. In each nonbase quartet give the two distinct-digit sites $+1$ and the other two $-1$. Each quartet sums to zero, so the perturbation has zero parent compression. The origin and every bond remain unchanged.

The signed energy increases to 6. On $(A,W)$ the diagonal becomes $(6,4)$ while the off-diagonal entries stay $-\sqrt3$. The new unit high and low modes are $(w-3a)/\sqrt{96}$ and $(w+a)/\sqrt{32}$. Their outer base probabilities exchange places. This reverses the two coefficients even though the frequencies are identical. The change introduces onsite energies beyond the prescribed internal Laplacian. It tests whether geometry, bond amplitudes, parent compression and these frequencies suffice without that prescription.

## 2. Keep all three modes and energies

For each chamber and $f\ne c$, let $u,v$ be the two remaining labels. The rows $(f,f,u),(f,f,v)$ and columns $(f,c,u),(f,c,v)$ form a hopping block. Replace it and its transpose by the equal mixture

$$
-2\begin{pmatrix}0&1\\1&0\end{pmatrix}
\quad\longrightarrow\quad
-\begin{pmatrix}1&1\\1&1\end{pmatrix}.
$$

Row and column sums remain unchanged. In fact $\Delta H E=0$. Both base modes are constant on each row pair. The opposite signs on the two lateral columns cancel in the new block. In the original operator the contributions at any fixed base site canceled across the two permitted lateral channels. Thus $\Delta H$ annihilates $B,C,S$ and preserves all three field trajectories. The original loops sample half the previous active hopping, so the peak amplitudes halve.

The new links remain within adjacent parent tiles but join children beyond the original shared-edge rule. That relaxation matters. With strict edge support, the two symmetry-related child bonds at this parent interface must sum to $-4$ to preserve its compressed hopping of $-1$. Each must then equal $-2$.

## 3. What survives the native vacancy term?

For $z=\alpha B+\beta C+\delta S$, both base modes vanish on every contact coordinate. The signed mode has equal magnitude on all of them. Hence every pair has radius $r=|\delta|/\sqrt{48}$, and the [optional contact force](CONTACT.md) is exactly $N(z)=v\delta S$ with $v=gr/(1-r)$. For $r<1$ this subspace is invariant. The moduli are constant, so

$$
z(t)=\alpha e^{-6it}B+\beta e^{-2it}C+\delta e^{-i(5+v)t}S.
$$

For equal powers at unit total norm, $v=g/(\sqrt{96}-1)$. The signed gaps become $1-v$ and $-3-v$. For nonzero gaps the peak separations stay the same while their times shift. This conclusion applies to these preparations. Other contact inputs can induce a parent response.

For the outer base $W=(\sqrt3 B+C)/2$ and unit launches $(W\pm S)/\sqrt2$, the separation becomes

$$
\Delta J_l(t)=\frac{3\sin[(1-v)t]-\sin[(3+v)t]}{4\sqrt2}
=\frac{\operatorname{Im}\left[e^{-ivt}(\cos^3 t+i\sin^3 t)\right]}{\sqrt2}.
$$

The initial slope is $-v/\sqrt2$. Thus the cubic onset at $g=0$ becomes linear for positive $g$ even though the three-mode subspace remains closed.

At $g=1$ the larger launches $\sqrt{12}(B\pm S)$ have total squared norm 24 and radius $1/2$. The high and signed energies then coincide at 6. Real relative signs give zero current for all time. A prepared complex relative phase could instead support a stationary current. This resonance check uses a different norm from the unit-power tests.

## Reproduction

Run `python -B bridge_controls.py` with NumPy and Node. The script uses the archived GFD64 matrix and integer arithmetic after multiplying the Hamiltonian and embedding by two. It checks all 48 label and chamber actions, the parent compression, the eigenpairs and the exact response fractions on all eight loops.

For the nonlinear comparison it initializes the actual JS engine with both signs for the high and low pairs, a complex three-mode state and both resonant signs. At seven times through $t=3$, including the shifted peak times, the maximum field-vector error was below $3\times10^{-14}$ and the maximum loop error was below $6\times10^{-14}$.
