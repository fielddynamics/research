# Static spherical AQUAL boundary response

**GFD-TN-001 · Version 1.1 · 11 December 2026**

[Technical note (PDF)](GFD-TN-001.pdf) · [Spectrum figure](figures/spherical-spectrum.pdf) · [Numerical evidence](results.json) · [LaTeX source](docs/technical-note.tex)

For the drained law \(\mu=x/(1+x)\), each decaying spherical multipole in a static vacuum exterior has a closed-form response. The dipole Dirichlet-to-Neumann eigenvalue is \(\Lambda_1=2\mu/R\). The quadrupole-to-dipole ratio varies monotonically from its Newtonian limit \(3/2\) to its deep-field limit \(\sqrt3\). At one sphere the ratio determines the local field strength and predicts the other multipole ratios.

The calculation assumes a static, spherical background and infinitesimal boundary perturbations. The additional cone relation in the note assumes a fixed foliation and a nonzero background gradient. The numerical verifier compares the closed form with 1,692 radial ODE evaluations and nine high-precision Euler integrals, and checks the inverse calibration at 141 points.

With the dependencies in [requirements.txt](requirements.txt), run:

    python spherical_response.py

The script reports numerical results as JSON and renders the spectrum. The companion [unified-action audit](../../unified-closure-action/algebraic-bridges/) derives the two settlement regimes and records the scope of the cone assumptions.

[Proof 29](../../../proofs/aqual-angular-geometry/) gives the exact angular correspondence with central-field atomic orbitals and derives the induced second-order quadrupole for a dipolar trace on a finite annulus.
