# 05 — Polar, axial and TIME-face dynamics

## 3.1 How phase organizes the four-pair read

For a pure central difference preparation m_ii=d_i, no lateral or Origin initial amplitude, the exact resolvent has vector output proportional to S^T d, where S has rows s_i. Its time evolution is b(t)=h_1(t)S^T d with a single scalar response function h_1(t), the inverse spectral evolution of the central-input transfer in Chapter 2. An initial even central preparation c_i similarly gives a(t)=h_0(t) sum_i c_i. The two functions include the sqrt(2) normalization of the paired inputs. Any zero-sum real d up to a common complex phase produces a fixed real axis for b and hence zero axial read. With two independent real contrasts in quadrature the axis becomes elliptical or circular; its axial read need not vanish.

Use the inherited Origin bilinears

$$n=|a|^2+b^\dagger b,\qquad P=2\operatorname{Re}(a^* b),\qquad C=-i\bar b\times b.$$

If b=u+iv, C=2u cross v. Thus one directional contrast cannot on its own produce C; two nonparallel contrasts with relative phase can. A pure odd excitation has a=0, so P=0 even with C nonzero. If a and b are both excited, the polar response depends on their relative phase and different transfer functions. P dot C=0 follows exactly from these definitions. These are model-dependent polar/axial observables; the identity is not an assertion that arbitrary physical E and B are orthogonal. Physical charge and Maxwell current are not derived here.

The real geometric rotation behavior (polar vs axial) is consistent with the distinction between vector and bivector grades in Maxwell-on-the-cube. The Clifford and H36 amplitude spaces differ; the algebra does not yet specify an electromagnetic field-strength map between them.

## 3.2 Is the TIME face the common mode?

The four face pairs are structurally related. A collective scalar a samples the four central sums with equal weights. It is invariant under all tetrahedral relabelings. A designated TIME face, by contrast, is a particular face label. Its selection reduces the label symmetry to S3. The four-dimensional face space then splits into the designated coordinate, the mean of the other three and the two-dimensional plane of their contrasts. Equivalently the original 1+3 decomposition becomes 1+1+2. A geometric or dynamical choice of time orientation is therefore distinct from the common-mode projection. No such choice follows from the isolated Stage IX Hamiltonian. The GFD hypothesis of a coupled TIME-face throat can be investigated by projecting a candidate time direction into this decomposition and examining its dynamics; it should not be inserted as a result of this calculation. Nor is the pairing of antipodal mathematical faces a statement that TetB is spatially adjacent in observable spacetime.

## 3.3 Next investigations, not prescribed outcomes

- **Paired-channel propagation.** Use the exact L±N blocks to map phase-sensitive full and filtered intercell transport in coupled neighbourhoods, including mixed even/odd inputs. Examine the cross-chamber rank-one blocks and whether an effective pair operator emerges.
- **Time-face selection.** Compare all four choices of designated face under oriented boundary excitation and under the inherited nonlinear stationary backgrounds. Record whether a preferred orientation develops, how it transforms, and whether it persists without forcing.
- **Phase-resolved electromagnetic read.** Scan arbitrary paired input phases, track P,C,n and the native graph currents separately; use the closed-form transfer functions as a reference. Examine scalar/polar interference near the close resonance pair. Search for a natural signed conserved charge beyond optical imbalance.
- **Recursive lift.** Build the pair-indexed 64-address geometry of Proof 23, then derive operators from its incidence structure; compare their invariant spaces with the 1/4/16 flag in Proof 26. Do not simply copy H36's couplings into the deeper level.
- **Coupled nonlinear evolution.** Use the distinct Stage VII nonlinear model and test its own paired coordinates. Only then explore a common nonlinear extension of H36 with explicitly stated energy and symmetries. Do not silently combine the two Hamiltonians.

These tasks build on the calculated response, not a requirement that nature reproduce the optional model. Observations, null results and unexpected relationships are equally valuable.

## 3.4 Actual slow interference in the inherited cell [D]

Prepare a normalized superposition of the scalar eigenmode at $\lambda_s=-1.3809919151$ and an x-polar eigenmode at $\lambda_p=-1.3740518373$. Choose their real phases with positive Origin projections $A_s,B_p$. Then the Origin intensities remain constant while $P_x(t)=A_sB_p\cos[(\lambda_p-\lambda_s)t]$. The resulting beat period is about 905.348 dimensionless time units, far longer than either carrier period. The other polar components and axial read vanish for this preparation. A beat requires coherent preparation of both modes; it is not a universal field cycle or a calibrated clock. Nearby resonances may shift under different weights, coupling or load.

![Slow interference](../figures/slow-beat.svg)

Synthesis test 08 evolves the full H36, including the long-time phases, and checks this bilinear against the analytic beat. Test 10 verifies polar versus axial covariance under both proper and improper transformations. Neither $P\cdot C=0$ nor the capacity inequality applies automatically to arbitrary physical Maxwell fields, whose $E\cdot B$ need not vanish.

[Contents](../README.md) · Next: [Clifford and Maxwell](06-clifford-spinor-maxwell.md)
