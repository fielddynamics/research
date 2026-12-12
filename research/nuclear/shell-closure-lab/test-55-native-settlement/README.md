# Test 55 · Does circulation change the nonlinear energy?

**Completed · Exact operator identities and numerical checks**

## Hypothesis and method

A winding might change the nonlinear settlement energy even when the linear eigenvalues coincide. Take the three unit orientations $z=(1,w,w^2)/\sqrt3$ with $w^3=1$ from [Test 54](../test-54-bbp-core/), plus the original $(1,i,0)/\sqrt2$ as a control. Carry only the orientation into the [Stage VII graph](../../../hadamard-null-cone-vortex-flywheel/closure-audit/stage_vii.py). An equivalence between the full 15-site and 33-site states has yet to be derived.

## Exact reduction

Let $S$ be the four signed tetrahedral rows in the code, $q=Sz$, $s=0,1$ the chamber, $\eta=\pm1$ the exchange parity and $x$ a three-component profile. At the outer tiles, local centres and origin respectively set

$$\psi_{sij}=\eta^s(x_1 q_i+x_2 q_j)/\sqrt8,\quad
\psi_{si}=\eta^s x_3q_i/\sqrt8,\quad \psi_O=0.$$

Define $B_\eta$ by $\sqrt8\psi=B_\eta(z\otimes x)$. The verifier constructs the two integer matrices from the tile indices. With the graph's own matrices $G,A,C,H_0,V$, exact multiplication gives

$$B_\eta^T B_\eta=8 I_3\otimes G,\quad B_+^T B_-=0,\quad
H_0B_\eta=B_\eta(I_3\otimes A),\quad VB_\eta=B_\eta(I_3\otimes\eta C).$$

Thus for any unit $z$ the overlap and energy reduce to

$$u=\tfrac12\psi^\dagger V\psi=\tfrac{\eta}{2}x^\dagger GCx,\quad
H=x^\dagger GAx+F_t(u),\quad
F_t(u)=2(1+t)\left[|u|-t\chi\ln(1+|u|/(t\chi))\right],\qquad \chi=59/308.$$

Even the evolution $i\dot x=(A+\eta g_t(u)C)x$, with $g_t=(1+t)u/(t\chi+|u|)$, is independent of orientation. Any unitary rotation on the three orientation components preserves the energy on this sector. This includes complex rotations beyond the geometrical tetrahedron group. The same conclusion holds for superpositions under simultaneous rotation of the three components, by the tensor identities above.

## Observations and conclusion

At $x=(5,15,-4)/\sqrt{616}$ and even parity, $x^TGx=1$, $u=\chi$, $g_t=1$ and $(A+C)x=1.1x$. All four states are stationary up to a common phase for every $t>0$. Their energy at $t=1$ is **0.9520041084 model units**. The [core current moment](native.csv) has magnitude zero for standing and 0.0115440115 for either winding. Its direction reverses. The graph sees circulation in the current, while the scalar energy discards that distinction. No finite MeV conversion changes a zero splitting.

This excludes the orientation mechanism at fixed profile. It leaves relative chamber phases, changes in profile or normalization, and interactions outside this sector open. See [Test 56](../test-56-chamber-phase/).

## Reproduction

From the lab run `python -B test-55-native-settlement/verify_settlement.py` with NumPy, SciPy and SymPy. The [script](verify_settlement.py) checks both parities exactly and evaluates the inherited right-hand side at three positive parameters. [Task](TASK.md)
