# Verification of the 51-node GFD bundle

This audit records the original 51-node upload. Its [reconciled snapshot](dag-manifest-51.json) remains available for reproducing the import and radial checks. The [live dependency graph](../../../../proofs/DAG.md) adds seven later research results. The companion Lean umbrella is retained as supplied and was inspected as source.

## What passed

The supplied Python verifier passes in manifest-only mode. An independent traversal confirms 51 nodes, 103 dependency edges, seven tiers, and no cycles or prohibited observational or exploratory ancestors under the stated rules. The manifest includes 27 proof packages and eight bridges. The 2,152 primary and 568 appendix checks are totals declared in the manifest. This run did not execute those suites.

The umbrella names exactly the 18 Lean modules listed in the manifest. I compared their source imports at repository commit f5f13cef538128ebfcf5a11158127a017b57f153. There are 20 direct imports between the 18 canonical files, against 24 declared in the manifest.

| Module | Direct repository imports | Additional transitive imports in the manifest |
| --- | --- | --- |
| TetradScheme | HalfSpaceTwoBoundedRegions | ForcedTetrahedralFrame |
| GramMatrixTetradEquation | TetradScheme | HalfSpaceTwoBoundedRegions, ForcedTetrahedralFrame |
| BimondInteraction | AqualEnergy, TetradScheme | ConstitutiveLaw |

The verifier compares literal import declarations. The three manifest lists should reflect direct imports for that check. The corresponding proof dependency edges may still record broader logical dependencies. [TetradScheme](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/tetrad-scheme-two-bounded-regions/lean/TetradScheme.lean#L1) · [GramMatrixTetradEquation](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/gram-matrix-tetrad-equation/lean/GramMatrixTetradEquation.lean#L1) · [BimondInteraction](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/bimetric-two-potential-energy/lean/BimondInteraction.lean#L1)

The advertised 101-check bridge script is absent from the attachments and from the accessible repository revision. I confirmed on a minimal fixture that the supplied runner can finish successfully with the bridge script absent. It checks for the script, skips it if missing, and then runs the proof scripts. The aggregate success message therefore cannot establish bridge coverage by itself. The Lean umbrella contains six rational theorem declarations. Their statements cover parts of B1, B2, B3, and B7. In particular, B2 there is the polynomial rearrangement. A Lean compiler and a matching Mathlib workspace were unavailable, so the umbrella and its imports have not been built in this audit.

## Strongest new connection between B3, B5, and B6

On the three-dimensional contrast subspace \(V\), take the B5 correction to be \(\mathbf q_*(\mathbf x)=\mathbf x/(1+x)\), with \(x=\|\mathbf x\|\). Elimination from the Proof 27 work energy gives

\[
E(\mathbf x,\mathbf q)=\tfrac12\|\mathbf x\|^2-\mathbf x\cdot\mathbf q+W(\|\mathbf q\|),\qquad
\nabla_\mathbf x E_{\rm reduced}=\mathbf x-\mathbf q_*.
\]

The Hessian of the reduced energy on \(V\) is the Schur complement \(I_V-(\nabla^2_{\mathbf q}W)^{-1}=I_V-D\mathbf q_*\). The radial and transverse eigenvalues of \(D\mathbf q_*\) are \(\chi_r=(1+x)^{-2}\) and \(\chi_t=(1+x)^{-1}\). Its contrast determinant is \((1+x)^{-4}\). Thus

\[
A=1-\chi_r,\qquad \mu=1-\chi_t,\qquad
\frac{c^2}{v_\perp^2}-1=\frac{\chi_t-\chi_r}{1-\chi_t}=\chi_t,\qquad x>0.
\]

This identifies the exterior cone anisotropy with the transverse settlement susceptibility. It also puts the same two eigenvalues in the static boundary problem. The argument uses a fixed foliation and a locally static nonzero gradient for the cone. [Proof 27](https://github.com/fielddynamics/research/blob/f5f13cef538128ebfcf5a11158127a017b57f153/proofs/collective-tetrad-settlement/PROOF.md)

For B6, Gauss's law fixes the total constitutive flux through any enclosing surface. The scalar mass and uniform effective surface density in B6 follow when the static exterior is spherically symmetric. To obtain a Dirichlet-to-Neumann map for changes in the boundary potential, linearize that exterior around its radial solution \(x(R)\). The background satisfies \(R^2 x\mu(x)=GM_{\rm bar}/a_0\). For an angular harmonic of degree \(\ell\geq1\), the radial perturbation \(u_\ell\) satisfies

\[
(R^2 A u_\ell')'-\ell(\ell+1)\mu u_\ell=0.
\]

For a solution that decays at infinity and an exterior domain with inner radius \(R\), the boundary eigenvalue is \(\Lambda_\ell(R)=-A u_\ell'/u_\ell\), taking the outward normal of the exterior domain. The dipole is the infinitesimal translation of the monopole, so \(u_1\propto x(R)\). Differentiating the background flux gives \(x'/x=-2\mu/(RA)\). Therefore

\[
\boxed{\Lambda_1(R)=\frac{2\mu(x(R))}{R}}.
\]

This is exact across the static spherical transition. In the deep limit \(A\sim 2\mu\) and \(\mu\propto R^{-1}\). The decaying modes then behave as \(R^{-\sqrt{\ell(\ell+1)/2}}\), giving \(R\Lambda_\ell/\mu\to\sqrt{2\ell(\ell+1)}\). In the Newtonian limit the same normalized eigenvalue approaches \(\ell+1\). A backward numerical integration of the radial slope equation recovers these limits for \(\ell=1,2,3\) and reproduces \(R\Lambda_1/\mu=2\) across the five test radii.

## Other scope checks

- **B1.** The conjugate involution holds for the closed convex potential. Fenchel–Young gives \(F_\beta(y)+V_\beta(\mu)\geq \mu y\), with the stated equality at a conjugate pair. The exterior and bound induction duals agree with the previous independent calculation.
- **B2.** The determinant and Compton product are exact separately. The determinant has no rule selecting the attenuation rate in cosmic time. The number of Compton cycles per unit \(|\ln H|\) is \(\omega_C H/|\dot H|\).
- **B4.** The rewrite of the auxiliary functional in terms of \(W\) holds at every allowed clock value. Its equality to \(F(y)-y\) holds at the maximizing clock \(w=1+\sqrt y\). The earlier audit gives the exact square identity for both regimes.
- **B7.** The elementary-symmetric polynomial on the stated diagonal is exactly \(49(1+w)\). The normalized shift is \(w-1\). It equals \(x\) using the exterior clock law. If the same diagonal ansatz is extended using the bound auxiliary clock, the shift is \(r=(\sqrt{1+4x}-1)/2=\sqrt{\zeta}\). That extension uses an assumed lapse identification.
- **B8.** The projected potential vanishes wherever \(\bar\mu=1\) throughout the local region. Near a regime boundary the projected gradient has the extra term \(-\bar\Phi\nabla\bar\mu\). Deriving a measured atomic-clock coefficient needs the explicit matter coupling and the clock observable.

## Reproduction

The companion Python script accepts the manifest and umbrella paths as its two arguments. It uses Python, SymPy, NumPy, and SciPy. The JSON snapshot records direct import lines and blob hashes from the pinned repository commit. The results file records the independent manifest audit and radial integration.
