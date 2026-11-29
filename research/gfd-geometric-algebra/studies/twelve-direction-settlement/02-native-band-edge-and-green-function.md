# 02 — Native scalar band edge, response metric and Green function

This chapter uses the preceding candidate conservative Stage VII lattice, in its unloaded linear background. The original ring matrix is $R=[[-2,-2\sqrt3],[-2\sqrt3,-99/10]]$, centre coupling $c=(0,-1)^T$, and the inherited symmetric ring-block overlap is $W_s=[[4,\sqrt3],[\sqrt3,6]]/9$ (full) or $W_f=hh^T/54$, $h=(\sqrt3,6)^T$ (filtered). Write $Z_0=\omega I-R$ and set intercell gain η=1 for the numerical results below. Define $t_0=c^TZ_0^{-1}c$, $t_\pm=c^T(Z_0\pm\eta W)^{-1}c$. Then

$$d=\omega-4t_0-2(t_++t_-),\qquad b=(t_+-t_-)/2.$$

The exact scalar origin block in momentum space is

$$K_O(k,\omega)=\begin{pmatrix}d&-b\gamma(k)\\-b\overline{\gamma(k)}&d\end{pmatrix},\quad \gamma(k)=\sum_i e^{ia k\cdot s_i}.$$

Eliminating one sublattice (away from d=0 and internal elimination poles) gives $[d^2-16b^2+b^2 L_{12}]O_A=df_A+bTf_B$.

## Exact scalar edge rather than presumed zero frequency

The upper scalar edge solves $d+4b=0$ and has b<0 in the two inherited examples. Its origin mode at k=0 is staggered, $(1,-1)/\sqrt2$. With w=ω, the exact rational numerator of $d+4b$ is

- Filtered: $1800w^5+41540w^4+252118w^3+117671w^2-334130w-213600$; denominator $(10w^2+119w+78)(180w^2+2012w+1305)$.
- Full: $2700w^5+61260w^4+355987w^3+61346w^2-479656w-210080$; denominator $(10w^2+119w+78)(270w^2+2913w+988)$.

Both rational expressions are verified by symbolic elimination. The roots and derivatives agree with the complete 66-coordinate Bloch Hamiltonian.

| Quantity | Filtered | Full |
|---|---:|---:|
| Upper scalar edge ω* | 1.135251520047 | 1.167683098429 |
| b* | −0.005973853494 | −0.015029064017 |
| Z = d′+4b′ | 1.350179617950 | 1.399193577475 |
| D = −2b*/Z | 0.008848975966 | 0.021482465699 |
| Full background upper edge | 1.135251520047 | 1.222222222222 |

The full interface has eight exactly flat upper modes at 11/9 (η=1) with no scalar Origin weight. This follows because the lateral zero-sum modes have on-site eigenvalue 1 and full port difference overlap −2/9; an active dimer splits to 1±2η/9. The filtered overlap annihilates lateral differences. Thus the upper scalar band edge is not the upper edge of the complete full-overlap spectrum. The scalar projected resolvent is the relevant quantity, not a general inverse bound for the full operator at arbitrary frequencies.

## Boundary norm and quadratic dispersion

At the edge let u be the normalized staggered Origin record, C the coupling from retained Origin coordinates to eliminated internal coordinates, and H_I the eliminated block. Differentiating the exact Schur complement gives

$$Z=u^T K'_O u=1+\|(\omega_*I-H_I)^{-1}Cu\|^2.$$

Thus the squared Origin weight of the normalized native eigenmode is 1/Z. This is the same frozen-response derivative mechanism used in the previous closure registration study. All terms are independently evaluated in the 66-coordinate model.

Since $|\gamma(k)|=4-2a^2|k|^2+O(a^4|k|^4)$, the upper scalar dispersion is

$$\omega(k)=\omega_*-Da^2|k|^2+O(a^4|k|^4),\qquad D=-2b_*/Z>0.$$

In the rotating frame, its leading dynamic envelope is $i\partial_t O=Da^2\nabla^2 O$, not a Maxwell wave equation. The screened static operator near detuning δ=ω−ω*>0 is

$$[2d_*Z\delta+16b_*^2 a^2(-\nabla^2)]O_A\simeq f_{\rm eff}.$$

The formal screening length obeys $\xi\sim a\sqrt{D/\delta}$. The previous localized nonlinear states remain far from this continuum regime; approaching the edge in a linear forced calculation does not prove continuation of a nonlinear branch to that edge.

![Computed screening length](figures/screening-length.svg)

## Source selection and physical interpretation

At the staggered edge $d_*=-4b_*$, the effective source is $f_{\rm eff}=d_*f_A+b_*Tf_B$. Summing all sites of a periodic or summable infinite system yields

$$Q_{\rm eff}=d_*\left(\sum f_A-\sum f_B\right).$$

An equal common source on both sublattices has no overlap with this massless mode. It is the staggered source that survives, not arbitrary unsigned inventory. These are spatial lattice sublattices, NOT TetA and TetB inside one field object. The identification of a physical conserved electric or gravitational source remains open. A nonzero net source on a finite periodic massless lattice is incompatible with a zero-mean inverse; one needs a compensating background or appropriate boundary flux.

At small momentum the massless operator is $16b_*^2 a^2 |k|^2$. In an infinite lattice the leading long-distance point Green function (with unit discrete source and fixed edge coefficient) is

$$G(r)\sim\frac{16a^3}{16b_*^2 a^2}\frac{1}{4\pi r}=\frac{a}{4\pi b_*^2 r}.$$

The primitive volume factor is essential; it follows from reciprocal-space normalization. For small positive detuning the leading continuum Green function has an additional $e^{-r/\xi}$ factor, valid in the joint long-distance, small-detuning regime. No numerical measurement of G or physical coupling normalization is inferred. At the exact massless edge a nonzero monopole gives a 1/r amplitude that is not square summable in 3D, while a dipole field decays as 1/r² and is square summable at infinity. Thus a finite-norm localized coherent stationary state cannot acquire an unscreened coherent monopole tail with fixed nonzero strength. This does not rule out physical charge registered in a separate static field or energy variable.

For a normalized numerical comparator $L_{12}+16\kappa^2 I$, a unit point-source squared response norm diverges as $1/(128\pi\kappa)$ (a=1), from the continuum reciprocal-space integral with volume 16. A nearest-neighbour difference source has a finite limit. The 192³ reciprocal-grid calculations give:

| κ | Point-source squared norm | Difference-source squared norm |
|---:|---:|---:|
| 0.16 | 0.0180491 | 0.0151208 |
| 0.08 | 0.0342459 | 0.0169728 |
| 0.04 | 0.0656496 | 0.0178499 |
| 0.02 | 0.1280033 | 0.0182701 |

![Infrared response](figures/source-infrared.svg)

These are direct quadrature results, with a 160³/192³ refinement test. They are not simulations of a charged physical particle.
