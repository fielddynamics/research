# 04 — Optical chamber exchange and charge

[Contents](../README.md) · Next: [Polar, axial and TIME face](05-polar-axial-and-time-face.md)

## Exact exchange dynamics [D]

Let $Q$ be −1 on geometrically TetA-owned triangles (indices 1–16), +1 on geometrically TetB-owned triangles (17–32), and zero on all four Origin coordinates. Define a second sign operator $Q_{\rm port}$ using the A/B-side paired port groups instead. The two operators differ on all eight central triangles; they are not interchangeable for generic states. Then $q=\psi^\dagger Q\psi$ is an optical occupation-difference read. The inversion operator $P$ satisfies $PHP=H$, $PQP=-Q$, while $[H,Q]\ne0$. Thus the ordinary optical read is generally time dependent.

The full parity characteristic polynomials in Chapter 03 have common roots only at 0 and 2. Exact compression gives $U_E^T Q U_E=0$ on each of these degenerate eigenspaces, and the other eigenspaces have a single parity. Hence the long-time average of $q$ is zero for every initial state of this finite, isolated, linear H36. This is a statement about a Cesàro time average, not instantaneous vanishing.

More strongly, with $u$ any zero mode,

$$Hu=0,\quad HQu=2Qu,\quad Q^2u=u.$$

Each eigenspace has dimension five; $Q$ is an isometry between them. The paired states are orthogonal. For normalized $u$ and $\psi(0)=(u+Qu)/\sqrt2$,

$$\psi(t)=(u+e^{-2it}Qu)/\sqrt2,\qquad q(t)=\cos(2t).$$

Norm and energy are constant (1,1 respectively). The filtered port rows annihilate both eigenspaces. The new audit verifies that $(Q-Q_{\rm port})u=0$ throughout both eigenspaces. Thus the exchange doublets and their dark oscillation are unchanged by this sign convention, even though generic states distinguish it. The full energy-eigenspace compressions also vanish for $Q_{\rm port}$. This dark exchange cycle is consistent with the earlier `CLOSURE_ENGINE_INTERNALS.md` research; the full isometry and eigenspace compression are verified here. It is not a new physical oscillator or proof of priority across every prior script.

![Exchange doublet](../studies/algebraic-exploration/figures/charge-doublet.svg)

## Charge versus retained inventory [E]

The signed read is useful, but optical occupation and retained complete-field inventory are different. The existing `MATTER_VORTEX_CHARGE.md` defines a separate excess-register model with independent phase symmetries. Its $n_B-n_A$ is conserved in that model, unlike ordinary H36 occupation. An inward electron vortex, outward response from retained TetB vortices, and a neutral unbound cell are physical hypotheses distinct from the optical doublets. Explore which additional observables remain conserved in coupled cells, how load modifies the dark states, and how a radial source emerges. Do not assume a physical charge from the sign of $q$ alone.

The 24-real-dimensional parity-odd conserved Hermitian operator family follows from the common energies: multiplicities $(2,3)$ and $(3,2)$ yield $2(2\cdot3+3\cdot2)=24$. This counts nonlocal operators on degenerate eigenspaces, not 24 physical charge degrees of freedom.

**Reproduce:** EM04 in [the earlier verifier](../studies/algebraic-exploration/verify_algebra.py); synthesis tests 07 and 11 verify the isometry, darkness, dephased compression and actual exponential evolution.
