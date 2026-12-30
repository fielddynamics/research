# Does the deflection depend on the probe?

**Two packets with matching initial position, velocity, energy, contact power and phase have opposite excess axial accelerations at time 0.5.** In this experiment the microscopic choice of tiles matters.

## Matched inputs

Use the [moving packet geometry](PACKET.md) with the signed Yang Hui field in central B, power 6 and $g=1$. Use cells 1 and 5 and the outward axis $x_5/\sqrt8$. For a pair of local tile indices $(i,j)$ prepare a unit probe

$$
w_{ij}=(e_{1,i}-i_{\mathrm{imag}} e_{5,j})/\sqrt2,\qquad i_{\mathrm{imag}}^2=-1.
$$

Each selected tile belongs to a contact. Its diagonal matrix element is 1. All four selected links have hopping $-2/3$. Thus each packet has linear energy 1 and equal power on the same two sites. The lever arms are $\sqrt2$ and $2\sqrt2$. The common initial centroid is $3/\sqrt2$ and its axial velocity is $-2\sqrt2/3$, from the imaginary link current. Both occupied cells are initially free of background. The probes differ only in the internal tiling of the launch. Indices start at zero, with A occupying 0 through 63 and B occupying 64 through 127.

## Direct tangent check

Evolve the full signed background $z$ and simultaneously solve $i\dot w=Hw+DN(z)w$. For pair $a$ on the background and pair $b$ on the probe, the contact contribution is

$$
DN(a)b=g\frac{r}{1-r}b+g\frac{\operatorname{Re}(a^\dagger b)}{2r(1-r)^2}a,\qquad r=\|a\|/\sqrt2.
$$

Use zero at $r=0$. Subtract each probe's own vacuum centroid, computed from its free evolution. Normalize the centroid at each time since the tangent norm can change. The script differentiates the resulting positions with a five-point stencil and checks half the spacing. For the separate lowest-band packet from the browser, the direct tangent calculation agrees with the JavaScript finite-probe calculation to within $10^{-7}$ in displacement and acceleration at times 0.5 and 1.

| Tile link | 17 cells | 41 cells | 83 cells |
|---|---:|---:|---:|
| 100 to 6 | +0.01509692 | +0.01509751 | +0.01509751 |
| 103 to 54 | −0.00016734 | −0.00016764 | −0.00016764 |
| 70 to 36 | +0.00006235 | +0.00006283 | +0.00006283 |
| 71 to 52 | +0.00006235 | +0.00006283 | +0.00006283 |

Values are excess axial acceleration at time 0.5. Positive means outward relative to vacuum. Swapping tetrahedral labels 2 and 3 fixes both launch sites and maps the last two links into one another. This reflection changes the sign of the background and preserves its contact derivative, explaining the agreement. All responses disappear at zero coupling.

The first two links give different signs despite their matched launch conditions. These are extended, deformable field packets and the source moves power between sites. The measurement rules out a common deflection for this set of initial data. It leaves open a possible long-wavelength law for restricted packet families. It cannot test the equivalence principle for actual matter.

Run **OPENBLAS_NUM_THREADS=1 python -B equivalence.py** to reproduce the comparison.
