# Can the native clock choose a TIME sign pattern?

**No selection occurs in the symmetric signed launch.** The clock overlaps each of the six TIME patterns equally. On the lattice individual sites begin to distinguish them, but summing over all sites restores equality. An exact part of the six-pattern space is the positive Yang Hui support. Its *complex amplitude* first appears at graph distance five and has alternating spatial signs.

## What the six filters measure

Use the [six-line signs](PHASE_ALGEBRA.md) in chamber B with masks $m=29,30,43,46,51,53$ in this order. Put $V_{im}=\chi(i)(-1)^{m\cdot i}$, $\sigma_m=\chi(m)$ and $q_i=\chi(i)^2$. Here $\chi$ is the signed 24-word Yang Hui pattern and $q$ is its unsigned support. With integer coordinates ordered by physical tile, direct counting gives

$$V\mathbf1=2\chi,\qquad V\sigma=4q,\qquad V^TV=16I+8\sigma\sigma^T.$$

The six columns span the functions on this support constant under simultaneous XOR translation of the three digits. There are six disjoint orbits of four words. The columns are invariant under the translations and have rank six by the Gram matrix. For any unit target $V_m/\sqrt{24}$ the squared fractions along $\chi/\sqrt{24}$ and $q/\sqrt{24}$ are $1/9$ and $4/9$. The remaining four-dimensional space carries $4/9$.

For a chamber field $z$ set $c=\chi^Tz/\sqrt{24}$, $a=q^Tz/\sqrt{24}$. Let $d$ be its squared norm in those four remaining directions. The Gram matrix then gives

$$\sum_m \left|V_m^Tz/\sqrt{24}\right|^2
= \frac23\left(|c|^2+4|a|^2+d\right).$$

These six matches are nonorthogonal. Their sum is not a conserved power. In particular $a$ is a projection on a positive template and can cancel spatially. Summing tile powers instead changes the observable.

There is a precise link to the [six distinct address-shift patterns](CHANGE_TEST.md). Write $P$ for the orthogonal projector onto the sign-filter span, $R$ for the address-shift projector and $C=\chi\chi^T/24$. Integer multiplication with the two inverse Gram matrices gives $4PRP=P+3C$. The two spaces have the signed clock direction in common. All five remaining principal angles are 60 degrees.

## Exact clock and energy obstructions

Start with $\chi/2$ in central B only. In an isolated cell the [native clock](NATIVE_CLOCK.md) stays in two columns, one copy of $\chi$ per chamber. The linear generator on those columns has diagonal 3 and off-diagonal $-2$. The contact force preserves each column since each occupied pair has equal radius in a given chamber. Consequently the projection on each phase target is $c/3$ at every regular time. Summed across both chambers, each matched power fraction is exactly $1/9$ including at the first opposite exchange extremum. The other five directions in the six-dimensional space remain empty.

Even a perfect return to a target in just one chamber with all other coordinates empty is energetically forbidden. The unmasked launch has linear energy 18 and every $V_m/2$ has linear energy 2. Contact energies are identical. The gap of 16 at zero depth penalty holds on the lattice too, since the initial and hypothetical target states each occupy a single chamber. This check permits partial matches and redistribution of energy.

## What leaving the cell changes

Any simultaneous tetrahedral relabeling takes the six columns to their permutation times the parity of the relabeling. This action is transitive. The unmasked central launch retains its alternating symmetry under the [resolved lattice dynamics](SPATIAL_SOURCE.md). At the center and first four neighbors the subgroup fixing each site projects every target to $\chi/3$ in the alternating sector. From two bonds away, local overlaps can differ. Summing squared overlaps over both chambers and all sites leaves six identical values by transitivity.

The template $q$ is invariant under all face permutations. Thus $a$ vanishes at every site with an odd stabilizer, as for the [first scalar orbit](CHANGE_TEST.md). At $(-5,-3,-1)$ the first linear terms computed by exact powers of $36H$ on 147 cells are

$$q^Tz_B=-\frac{385024}{2187}\frac{(-it)^{15}}{15!}+O(t^{16}),\qquad
q^Tz_A=\frac{192512}{243}\frac{(-it)^{16}}{16!}+O(t^{17}).$$

With contact strength one, time 2, unit resolved hopping and zero depth penalty, the full nonlinear integration gives the following fractions of total power 6. The density column reports the sum of $|a|^2$.

| Cells | Clock | Density template | Four other directions | Each TIME match |
|---:|---:|---:|---:|---:|
| 147 | 0.80224763 | $1.3070\times10^{-15}$ | 0.00027696 | 0.08916940 |
| 239 | 0.80224763 | $1.3444\times10^{-15}$ | 0.00027696 | 0.08916940 |

At the 24 sites of squared radius 35 both chamber projections are nonzero, and each chamber's complex sum cancels. This calculation finds no autonomous conversion to a preferred global TIME sign operation or gravitational monopole. A deliberately asymmetric boundary, preparation or detector changes the symmetry argument.

Run **OPENBLAS_NUM_THREADS=1 python -B time16.py** for the exact identities, native JavaScript clock, spatial Taylor coefficients and two nonlinear graph checks.
