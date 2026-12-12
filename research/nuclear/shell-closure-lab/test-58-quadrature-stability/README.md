# Test 58 · Can the stationary quarter turn persist?

**Completed · Exact instability for every positive settlement parameter**

[Task](TASK.md) · [Calculation](verify_stability.py) · [Rates](growth.csv) · [Illustrated comparison](../test-57-face-intensity/settlement.pdf)

## Hypothesis

The upper quadrature state $Y$ in [Test 56](../test-56-chamber-phase/) might remain stable once the conserved exchange weights are fixed. This would be a necessary check before interpreting it as a persistent closed configuration. We test the model without reference to a nuclear mass or energy scale.

## Method · A perturbation that respects both conserved weights

Write $B_\pm(z)$ for the normalized embeddings in [Test 55](../test-55-native-settlement/) at a common orientation. At phase $\pi/2$ the weights on those two embeddings are $c_\pm=(1\pm i)/2$. Work in the rotating frame at frequency 1. The unit state is $(c_+ B_+ + c_- B_-)Y$ with $Y=(1,3,0)/\sqrt{24}$. At overlap zero the gain slope is $k=(1+t)/(t\chi)$.

Take opposite profile perturbations in the two parity sectors. Let $P=[e_1/\sqrt3,e_3]$, so $P^TGP=I$ and $P^TGY=0$. Set

$$\delta\psi=(c_+B_+-c_-B_-)\left[P(a+i d)+i\theta Y\right]$$

for real two-vectors $a,d$ and a relative phase variable $\theta$. In each parity this perturbation has zero real inner product with the original component, so both weights are unchanged to first order. Define

$$L=P^TG(A-I)P=\begin{pmatrix}-3&-2\sqrt3\\-2\sqrt3&-109/10\end{pmatrix},\qquad
b=P^TGCY=\begin{pmatrix}-\sqrt2/3\\-2\sqrt6/3\end{pmatrix}.$$

Here $\delta u=b^Ta$. The linearized equations are $\dot a=Ld$, $\dot d=-(L+kbb^T)a$, $\dot\theta=-k(Y^TGCY)b^Ta$. Thus the phase component is driven without feedback, and the squared growth rates are the eigenvalues of $-L(L+kbb^T)$.

## Exact result

$L$ is negative definite. The determinant lemma gives

$$\det(L+kbb^T)=\det L\,(1-k q),\qquad q=-b^TL^{-1}b=\frac{458}{1863}>\chi=\frac{59}{308}.$$

For every $t>0$, $k>1/\chi$ and hence $1-kq<0$. The squared-rate matrix has negative determinant, guaranteeing one positive and one negative eigenvalue. The positive one yields an exponentially growing perturbation **within the fixed exchange weights**. Even the limiting gain slope as $t$ tends to infinity exceeds the instability threshold $1/q$. Changing $t$ alone cannot stabilize this state.

At $t=1$ the growth rate is 14.744416 per model time and the e-folding time is 0.0678223 model time units. The script reconstructs the growing vector including the phase term and checks the full 66-real-coordinate Jacobian and a centred numerical derivative of the original nonlinear equations. The checks cover four orientations and three positive $t$ values. No time conversion or decay lifetime follows.

## Competing mixed states at the default gain law

A single-frequency state in the two standard sectors with both parities populated requires a shared eigenvalue of $A+gC$ and $A-gC$. Eliminating the frequency between the two characteristic polynomials gives the resultant

$$\frac{g^3}{5000}(122500g^6+201975g^4-7488180g^2-44558199).$$

At $t=1$, $|g|<2$. Even the two positive terms in parentheses together cannot exceed 11,071,600 in that interval. Therefore $g=0$ is necessary. The three eigenvalues of $A$ are simple. For each corresponding normalized real eigenvector $x$, $x^TGCx\ne0$ because the characteristic polynomial at zero gain has no common root with its gain derivative there. This is the eigenvalue derivative formula in the $G$ metric. Hence the overlap can vanish for such a mixed state only at **equal parity weights**. Equal weights alone do not determine the relative orientation of the two components.

## All three frequencies at the default setting

At zero gain the nonlinear work vanishes, so at unit norm the stationary energy equals the frequency. The [three branches](branches.csv) exhaust the possible energies for mixed-parity, single-frequency states inside these two sectors. Relative to the synchronized $X$ state, the signed differences at the assumed Paper XI conversion are −26.39933 MeV, −3.57946 MeV and +0.104235 MeV. For the two lower profiles the full numerical Jacobian at the original axis pair shows no eigenvalue with real part above $10^{-6}$ in model units at $t=1$. This numerical check does not establish nonlinear stability.

## Findings and reproduction

The 50/50 condition has an exact role in this restricted stationary problem. The highest-frequency quadrature solution is unstable even under the conservation constraints. A stationary energy difference of 104.235 keV at a trial scale consequently provides no stable-state explanation for the carbon–oxygen residual. The proof does not cover the stability of the two lower eigenprofiles, driven solutions or other graph sectors.

Run `python -B test-58-quadrature-stability/verify_stability.py` from the lab with the previous tests present.
