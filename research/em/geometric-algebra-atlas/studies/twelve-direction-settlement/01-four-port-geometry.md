# 01 — Four ports, twelve directions and the coupling polynomial

![Exact axial projection](figures/actual-axial-projection.svg)

Let $s_i$ be the four rows of $S$ from the GFD tetrahedral frame, with entries ±1 and sign product +1. Use a spatial scale $a$ so the four diamond displacements are $as_i$. The second neighbours are $a(s_i-s_j)$, $i\ne j$. All twelve are distinct and have length $2\sqrt2 a$. The primitive FCC basis is $a(s_1-s_j)$, $j=2,3,4$, with volume $16a^3$. The first neighbour length is $\sqrt3 a$. Along the [111] projection three immediate neighbours coincide with three of the short projected second-neighbour positions, and the fourth projects at the centre. A projected coincidence is not an identification of lattice sites.

## Route multiplicity and distinct sites

For K=4, the four returns and twelve nonreturning two-step routes yield $K^2=K+K(K-1)$. Counting distinct sites on the original sublattice gives $1+K(K-1)=13$. Counting distinct sites across both sublattices out to distance two gives $1+K+K(K-1)=17$. Counting walks of length zero, one and two, rather than distinct endpoints, gives $1+K+K^2=21$. The difference between 21 and 17 is four returning walks. This is an alternative spatial counting realization of the numerical values of $f(K,s)=1+sK+K^2$, not an identification of the Proof 26 contrast spaces with lattice walks.

The four-port incidence block T obeys $TT^\dagger=4I+\mathcal A_{12}$ on the infinite or periodic diamond lattice. Therefore $L_{12}=16I-TT^\dagger=12I-\mathcal A_{12}$. The number 16 is derived from the row sums of the two-step operator, not fitted. At an open boundary, missing links change the diagonal counts; the bulk identity is not to be imposed there.

## Controlled continuum expansion

With $q=s_i-s_j$, the exact symbol is

$$\ell(k)=\sum_{q}(1-\cos(aq\cdot k))=16-\left|\sum_i e^{ia k\cdot s_i}\right|^2.$$

The second moment is $\sum_q qq^T=32I$. The fourth moment gives

$$\ell(k)=16a^2|k|^2-a^4\left[\frac{16}{3}\sum_i k_i^4+16\sum_{i<j}k_i^2k_j^2\right]+O(a^6|k|^6).$$

Consequently the leading normalized Laplacian is isotropic. The first lattice correction is cubic-anisotropic: at fixed |k| the normalized fourth-order term is $-a^2|k|^4/3$ on [100] and $-4a^2|k|^4/9$ on [111]. The relative difference at leading order is $(a|k|)^2/9$. This is a calculable geometric lattice correction, not yet a physical prediction without an identified lattice scale and observable. Exact integer moments, symbolic fourth moments and sixth-order remainder convergence are checked in Python.
