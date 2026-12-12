# Test 61 · Exact nonlinear drift inside the return window

**Completed · Local existence proof and independent numerical evolution**

[Question](TASK.md) · [Calculation](verify_drift.py) · [24 solutions](drift.csv) · [Illustration](return-drift.pdf)

![The spectral interval and two nonlinear beat curves](return-drift.png)

## Hypothesis

Can the [Test 60 return](../test-60-return-window/) hold the quarter turn under arbitrarily small changes of the initial exchange weights? This tests robustness across nearby conserved quantities. Each individual evolution preserves its own weights.

## Two-frequency construction

Let $\epsilon=N_+-N_-$, with $N_\pm=(1\pm\epsilon)/2$. Continue the unit profile $Y$ in each parity at a common, initially unknown gain $g$. The profile operators are

$$A+gC,\qquad A+2\rho W_{\rm prof}-gC,$$

where $2W_{\rm prof}=Pbb^TP^TG/2$ from Tests 58–60. Write the two eigenpairs as $(\omega_\pm,x_\pm)$ and $h_\pm=x_\pm^TGCx_\pm/2$. Solve

$$u=N_+h_+-N_-h_-,\qquad g=2u/(\chi+|u|).$$

With normalized embeddings $B_\pm(z)$ the exact solution is

$$\psi(s)=\sum_{\sigma=\pm1}\sqrt{N_\sigma}e^{i\sigma\pi/4-i\omega_\sigma s} B_\sigma(z)x_\sigma.$$

Cross terms between parities vanish in the overlap. Thus $u$ and $g$ remain constant even as the relative phase changes. This is an exact family once the scalar root is selected.

## Why drift is unavoidable for this family

At zero imbalance and zero gain, write $c=Y^TGCY=-1/6$ and $q=-b^TL^{-1}b=458/1863$. Differentiating the eigenvectors in the transverse plane gives $h_+'=q$ and $h_-'=-q_-$, where the rank-one inverse gives

$$q_-=-b^T(L+\rho bb^T/2)^{-1}b=\frac{q}{1-\rho q/2}.$$

The derivative of the implicit gain equation with respect to gain is $D=1-(q+q_-)/\chi$. Its only pole and zero occur at $1863/229$ and $320829093/7132663$ respectively. Throughout the open no-growth interval $D$ is finite and nonzero, the two carrier eigenvalues are individually simple in their profile spaces, and the implicit function theorem applies. Since $\omega_\pm'(g=0)=\pm c$,

$$\left.\frac{d(\omega_+-\omega_-)}{d\epsilon}\right|_0
=\frac{2c^2}{\chi D}\ne0.$$

Chamber A starts at half occupation. Its subsequent share is

$$N_A(s)=\tfrac12+\sqrt{N_+N_-}\,(x_+^TGx_-)\sin[(\omega_+-\omega_-)s].$$

The beat amplitude tends to 1/2 as the perturbation tends to zero. The time to the first extremum diverges as $1/|\epsilon|$. Thus arbitrarily close initial states eventually differ by order one in chamber occupation. This excludes robust locking across nearby weights, even modulo a common phase. A data set restricted to exactly equal parity weights would miss this mechanism.

## Checks and calibration

At $\epsilon=0.001$, the first maxima occur at 4827.18 and 2849.40 model time units for $\rho=17$ and 21. Each exceeds 99.9999% chamber A occupation. The [table](drift.csv) uses the analytic solution, with both signs of imbalance. We check the full equation at selected times including extrema. A separate 33-site numerical evolution through 12 model units agrees within $10^{-8}$ in state norm. The long beat curves use the formula above.

As a control, restrict the [registered vertex](../../../hadamard-null-cone-vortex-flywheel/closure-audit/time-face-resonance/REPORT.md) to matched frequencies before applying the gain. On the $Y$ carrier $C$ then acts by $c$, removing profile mixing. The phase slope is still $2c^2/\chi=0.290019$. With both states on this carrier the signed quadrature-minus-synchronized difference is $-F_1(1/12)$, or −122.881 keV at the trial scale. This changes the synchronized state. Its sign does not match the positive mass residual.

The original return leaves the signed gap unchanged. Equating that gap to the AME2020 residual would require 2.350817 MeV per model unit, obtained by division using the target. No independent conversion follows. Multiplying the whole Hamiltonian by an energy scale and rescaling time preserves these dimensionless trajectories.

Run `python -B test-61-phase-drift/verify_drift.py --plot` from the lab. [Test 62](../test-62-intensity-lock/) asks whether the repository's intensity mismatch can couple exchange sectors.
