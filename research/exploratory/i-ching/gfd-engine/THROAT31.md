# Does the core need a TIME throat to circulate?

**Removing both TIME-to-core couplings leaves measurable circulation in both six-axis models.** Keeping only those couplings separates the models. In the octahedron model the paired TIME drive produces no core cycle current. With the additional corner coupling it does, even while the reconstructed Origin vector has zero polarization.

## A measurement on twelve edges

For the [two models with core hopping](TRANSFER31.md) write the opposite axis amplitudes as $q_{a\pm}=E_a\pm D_a$. Let $I(a,b)=\operatorname{Im}(\bar a b)$. The outward current from one core vertex to a perpendicular neighbor is $I(q_i,q_j)$ because the hopping is $-1/2$. Project the twelve currents orthogonally onto the divergence-free subspace of the octahedron alone. Call the norm $C$. This measures the component of flow around cycles, and alone cannot show that every edge on one particular path flows forward.

The [monitor](observe31.js) removes the gradient part using the graph Laplacian. An independent decomposition in [throat31.js](throat31.js) gives, with $(a,b,c)$ cycling through the three axes,

$$
 C^2=4\sum I(D_a,D_b)^2
 +2\sum I(D_a,E_b-E_c)^2
 +\frac43\left(\sum I(E_a,E_b)\right)^2 .
$$

To obtain the formula, expand each block of four currents between axes $a,b$ in the orthogonal sign patterns $1,\sigma,\tau,\sigma\tau$. The product pattern is already a cycle around the four-vertex square. The odd patterns at each axis have a common gradient component toward the other two axes. Subtracting their average gives the second term. The constant pattern reduces to the triangle on three axis pairs. Its oriented mean gives the last term. The dimensions are $3+3+1=7$, the cycle rank $12-6+1$.

The reconstructed vector is $v=\sqrt2 D$. The first term equals $|2\operatorname{Re}v\times\operatorname{Im}v|^2/4$. If the extra pair of modes is empty, all $E_a$ are equal, so **the cycle norm is exactly half the Origin polarization magnitude**. With the corner coupling this becomes a lower bound.

## Matched interventions

Launch A001 at real amplitude $\sqrt6$ with unit contact strength and empty core. Keep all surface bonds intact. Remove both directions of the coupling from the selected face pair to all six axes. The table shows the root mean square of $C$ over 160 samples from 0.025 to 4.

| Active core inputs | Octahedron | Corner |
|---|---:|---:|
| All four face pairs | 0.014951 | 0.027105 |
| All except 0 (TIME) | 0.019389 | 0.027301 |
| All except 1 | 0.019203 | 0.023163 |
| All except 2 | 0.030643 | 0.049754 |
| All except 3 | 0.030643 | 0.049754 |
| Only 0 (TIME) | 0 | 0.021679 |
| None | 0 | 0 |

Relabeling the launch to A110 by XOR with 1 swaps the effects of cutting 0 and 1. The coupling distinguishes a face relative to the launch. There is no universal preference for index zero here. Removing TIME-to-core bonds still permits surface propagation on those faces.

With only the TIME couplings, the odd part of the core drive lies on the one real tetrahedral normal. The odd triplet shares the same eigenvalue, so its polarization stays zero. The corner model additionally drives even contrasts. At time 1 its $C$ is 0.042550, entirely outside the polarization term. A000 gives another control. With all links intact its peak $C$ is numerically zero while the gradient norm reaches 0.276007. Cutting pair 1 breaks its symmetry and raises peak $C$ above 0.36 in both models.

## Switching the drive off

In a separate intervention, leave all couplings until time 1, then disconnect all core inputs and their transpose links. In the isolated core the axis differences evolve by one common phase because their eigenvalue is 1. Their polarization is conserved. Thus a nonzero lower bound on $C$ persists indefinitely under this new operator. In the octahedron experiment $C$ stays at 0.026164. In the corner experiment the lower bound is approximately 0.02519. This test shows what the isolated core can store. It does not prove permanent circulation in the connected system, a unique handedness, a continuum vortex or gravitational acceleration.

Run `node throat31.js` for 26 trials, each repeated with half steps. The JSON mask marks active pairs by bits 0 through 3. Power is continuous at disconnection. Energy is checked separately on each fixed Hamiltonian. The largest change in the summary measurements on halving the step was below $10^{-10}$.
