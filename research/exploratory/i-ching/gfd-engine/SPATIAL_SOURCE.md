# The signed field reaches the outer shell transversely

A signed Pascal launch at the centre of the open 17-cell cluster sends power to both shells. Its scalar Field Origin vanishes **at every site**. The polar Field Origin on the outer shell is perpendicular to the radius. This result holds with the optional nonlinear contact for as long as a regular solution exists. The polar amplitude is a field coordinate. Its identification with a physical acceleration would require another argument.

## An effective field equation on 73 amplitudes

Use the [resolved interfaces](UNFOLDING.md) with unit coupling, zero depth penalty and no external phase. Label the four tetrahedral vectors $S_i$. The cluster has one centre, four sites $S_i$ and twelve sites $S_i-S_j$ for ordered $i\ne j$. A permutation $p$ of the four labels acts by the orthogonal matrix $R_p$ taking $S_i$ to $S_{p(i)}$. Its determinant is the permutation sign. The combined operator $U_p$ permutes sites, relabels the three tile indices simultaneously, preserves the scalar origin and acts on the three polar coordinates by $R_p$.

The [verifier](spatial_source.py) checks all 24 operations against the integer matrix $36H$ and the contact partition. In particular $U_pH=HU_p$. The contact force $N$ is equivariant because each pair radius is preserved by relabelling. It also commutes with multiplication by any common phase. The central chamber launch $\chi/2$ in B transforms by the sign of $p$. Uniqueness of evolution therefore gives $U_p z(t)=\operatorname{sgn}(p)z(t)$.

The projector onto this space is

$$P=\frac{1}{24}\sum_p \operatorname{sgn}(p)U_p.$$

It has exact rank 73. Take one signed indicator per surviving coordinate orbit to form a matrix $B$ of disjoint columns with entries $0,\pm1$. For $M=B^\dagger B$ the integer test gives $BM^{-1}B^\dagger=P$. On this space the entire 2,244-coordinate field is recovered by $z=Ba$, with

$$i M\dot a=B^\dagger H B a+B^\dagger N(Ba).$$

This exact restriction retains the [hidden child amplitudes](REGISTRATION.md) allowed by the symmetry. Breaking the symmetry requires more variables.

## What a spatial probe sees

Every site has an odd permutation fixing it. At an outer site, exchange the two omitted labels. A scalar amplitude must then equal its own negative. The same argument works for any local amplitude read invariant under that site's stabilizer. A polar amplitude at the origin or first shell would have to lie along several distinct reflection normals at once, so it vanishes. At the outer site the odd stabilizer is a single reflection in the plane of $S_i,S_j$. The admissible polar vector is normal to this plane. Permutations relate all outer sites, leaving **one** complex function $c(t)$ for the entire polar output,

$$v_{ij}(t)=c(t)(S_i\times S_j),\qquad v_{ij}\cdot(S_i-S_j)=0.$$

For $g=0$ and the stated launch, the outer site $(0,1)$ has $v_y=-it^7/8505+O(t^8)$. Direct integer powers give zero through order six and $(H^7 z(0))_y=-16/27$ at that site. Thus the tangential channel is genuinely excited.

At model time 1 the last three columns are maximum absolute amplitudes on the twelve outer sites. Transverse means the norm after subtracting the projection onto the unit radius.

| Central launch | $g$ | Outer fraction of total power | Scalar | Radial | Transverse |
|---|---:|---:|---:|---:|---:|
| Signed B, power 6 | 0 | 0.000156970 | 0 | 0 | 0.000230810 |
| Signed B, power 6 | 1 | 0.000138613 | 0 | 0 | 0.000215876 |
| Scalar origin, power 1 | 0 | 0.000140917 | 0.000240428 | 0.000407615 | 0.000171215 |
| TIME vortex, power 1 | 0 | 0.000349385 | 0.000354606 | 0.000778445 | 0.000339615 |

The [prepared vortex](SWIRL.md) transforms by a nontrivial cube root of unity under the threefold rotation fixing TIME. Its shell sums of scalar and radial amplitudes vanish by that rotation even though individual sites have nonzero readings. Neither the signed nor the vortex preparation yields a scalar monopole in these amplitude reads. The [response to an existing background](RECTIFY.md) is a different measurement.

## Limits and a test beyond two shells

On any larger tetrahedrally symmetric cluster the same signed launch still has zero shell-averaged scalar and radial amplitudes. A generic distant site need not have an odd stabilizer. A scalar spatial Fourier transform $\phi(k)$ transforming by sign vanishes on every reflection plane. If analytic near zero momentum, its first possible homogeneous term is proportional to the six-factor product

$$\prod_{i<j}[(S_i-S_j)\cdot k].$$

Indeed each homogeneous Taylor polynomial must be divisible by every distinct reflecting linear form. This suppresses the signed scalar numerator near the [conditional long-range pole](GRAVITY_POLE.md). Singular steady-state limits require a separate analysis.

Power densities are even under sign reversal. They can have a positive shell average. For any cut in the undriven finite cluster the integrated outward power current equals the loss of enclosed power, so its long-time average vanishes by boundedness. A gravitational Gauss law cannot be identified with a stationary outward *power transport* from a closed finite source by that rule. A different flux or nonlinear source law would need its own derivation.

Run python -B spatial_source.py. The reduced differential equation was integrated independently of the live solver and compared at times 0.25, 0.5 and 1. The largest component discrepancy was below $10^{-10}$ in the tested runs. The two control launches were compared with a full sparse matrix exponential.
