# Three local subgates and a fourth face

[Diagram PDF](nested-gates.pdf) · [Python](verify_nested_gates.py) · [Results](nested-gates.json)

![A tetrahedron unfolded around the large gate, with one local gate on each face](nested-gates.png)

## Two different questions

The [earlier experiment](ARM_RESONANCE.md) looked for a persistent path of 16 occupied tiles in the fourth face. Here that **entire face** is the large gate, with its own central subgate. Its activity can be distributed across its four children. The previous compact-path constraint is unnecessary.

The [medial geometry](../../proofs/recursive-triforce-closure/) gives three corner triangles and one center on each face. The [historical engine](https://github.com/fielddynamics/research/blob/main/docs/06-engine-synthesis/02-recursive-triforce-3-plus-1-and-64-address-closure.md) records a face center once all three corner flags have been set. A registration flag, the capacity of a region and the complex field amplitude there are different quantities.

## Counting under a proposed fill rule

Give each primary triangle $m$ positions. For the diagram, assume three equally advanced outer faces, corners filled before local centers, and the large gate reserved until all three sides fill. These are hypotheses about population order. The [published serial walk](SIERPINSKI_COUNTS.md) uses a different order.

| Milestone | Count | $m=4$ | $m=16$ |
|---|---:|---:|---:|
| Nine outer corner blocks | $9m$ | 36 | 144 |
| Three local subgates also full | $12m$ | 48 | 192 |
| One more block of capacity | $13m$ | 52 | 208 |
| All three corners of the large gate filled, its center empty | $15m$ | 60 | 240 |
| Complete net | $16m$ | 64 | 256 |

For example, under synchronized progress the three sides can each receive one corner block per round, giving 48, 96 and 144, then 192 after the local centers. The $m=16$ column uses an extra refinement relative to a 64-position net. The coefficient $13=3K+1=f(4,-1)$ at $K=4$ is an arithmetic identity. The polynomial does not supply the instruction to stop after one more block.

Under 120° rotation, the three corner blocks of the fourth face are permuted and its own center is fixed. For **whole blocks**, the only rotation-invariant single block is that center. Filling it first would reverse the local corners-first rule. Even at the individual position level, with the center block empty the remaining three corners are in orbits of length three, so 16 occupied positions cannot be exactly rotation invariant. Fractional fields, a rotating instantaneous asymmetry and exact binary symmetry are different models.

## What the native Stage IX equations actually couple

Use the [36-coordinate Stage IX graph](../hadamard-null-cone-vortex-flywheel/verify_coupled_origins.py) with $i\dot x=Hx$, using the tile order of the [two-chamber verifier](verify_arm_resonance.py). Prepare only TetA's three outer faces. On each such face $i$, let $p_i$ be the corner at the shared tip $P$, $g_i$ its central subgate and $a_i,b_i$ its other corners. Initially

$$i\dot g_i=-(p_i+a_i+b_i).$$

Read the fourth face of **TetB** as three corners $T_1,T_2,T_3$ and its center $G$. Set $u_i=p_i+g_i$. Direct extraction of the coupling matrix gives

$$
i\,\frac{d}{dt}
\begin{pmatrix}T_1\\T_2\\T_3\\G\end{pmatrix}_{t=0}
=-
\begin{pmatrix}
1&0&0\\0&1&0\\0&0&1\\1&1&1
\end{pmatrix}
\begin{pmatrix}u_1\\u_2\\u_3\end{pmatrix}.
$$

These equations are initial derivatives for the stated input. Later the other sites also contribute. The initial squared norm of the drive to the whole fourth face is

$$D_B=\sum_i |u_i|^2+\left|\sum_i u_i\right|^2.$$

The central drive vanishes for three equal inputs separated by 120°. The whole-face drive vanishes exactly when **every** local pair cancels, $g_i=-p_i$. For example, if the local centers are still empty and the tip corners are occupied, the opposite gate already responds. A strict waiting rule would require additional dynamics. This distinction survives the two illustrative refinements for uniform primary inputs. At $n=2,4$ edge subdivisions per primary triangle the squared whole-face drive becomes $(2n-1)\|u\|^2+|\sum u_i|^2$. The central block itself can contain nonuniform detail even when its average vanishes.

## Can the whole gate stay quiet?

Let $E$ inject the 12 outer-face amplitudes in TetA, and $P$ select the four outputs of TetB's fourth face. The stacked matrices $PH^jE$, $j=1,\ldots,r$, have exact cumulative ranks 3, 6, 9, 11 for $r=1,2,3,4$. Selecting both fourth faces gives 6, 11, 11, 11. The only common direction remaining, up to scale, is

$$v_A=(0,-1,1,0\,;\ 1,0,-1,0\,;\ -1,1,0,0)$$

in face-major order, with the center of face $i$ at column $i$ and the tip at column four. Let $v_B$ be the same pattern in TetB. The exact identities $Hv_A=Hv_B=v_A+v_B$ make their span invariant. Starting at $v_A$ gives

$$x(t)=e^{-it}(\cos t\,v_A-i\sin t\,v_B).$$

The chambers exchange the pattern completely at dimensionless time $\pi/2$ while both fourth faces stay empty. This uses the graph's direct chamber couplings. All three local subgates and all three tip corners are empty in that special mode. A state with all twelve populated can delay the response but cannot keep the gate dark indefinitely under this preparation. The uniform lift of $v_A$ already excites fine detail on TetA's fourth face in the example refinements. The all-time result applies to the primary graph.

These are closed-system amplitude calculations. They do not establish a nuclear filling law, a stability boundary or radioactive decay. The open physical question is what sets local relative phases and whether the full face, its mean, or a particular contrast couples to an external channel.

Run `python verify_nested_gates.py --plot` with NumPy, SymPy and Matplotlib. Without the plot, NumPy and SymPy suffice. The script uses the adjacent arm-resonance and unfolded-fill modules to recover the existing graph and test both refinements at three internal coupling strengths.
