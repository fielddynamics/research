# Does parity flip exactly the middle grade?

*Research note, `research/gravity/`, direction B2. Status: exploratory study; the algebra below is [T] (exact script, no Lean). Labels follow the [Proof 35 guide](../../../proofs/hadamard-gravity/guide/Hadamard-Guide.pdf): symmetric $H_4$, corners $s_a = H_4[a,1{:}]$, order-3 turn about corner 0.*

## Question

The guide (page 5) obtains $f(4,s) = 1 + 4s + 16$ by giving the four middle-grade contrasts weight $s$. Proof 35's $U = I - 2D_2$ is the case $s = -1$. Is that weight forced by spatial parity, or is it a choice?

**Hypothesis, fixed before computing.** Spatial parity, carried to the 64-cell Tetrix, preserves the 21-dimensional space $\mathcal V$ of invariant contrasts and acts there as $+1, -1, +1$ on grades $1, 4, 16$ (trace 13).

**Candidates, fixed before computing.**
- C1 global parity $r \mapsto -r$, read in TetA's frame;
- C2 global parity on the doubled 512-cell Tetrix (both chambers, $H_2 \otimes H_4$ per digit);
- C3 TetA's corner relabellings, including the mirror reflections;
- C4 parity applied at a single scale $j$, finer scales averaged.

## Results

| Operator | Preserves $\mathcal V$ | Trace on $\mathcal V$ | Per grade (1, 4, 16) |
|---|---|---|---|
| C1 global parity, $R\otimes R\otimes R$ | yes | $-3$ | $(-1, 2, -4)$: sign $(-1)^{\text{Hamming weight}}$ |
| C2 global parity, doubled Tetrix | by sector | $-1$ over 175 contrasts | the 21 TetA contrasts are all even |
| C3 rotations fixing corner 0 | yes | 21 | identity on $\mathcal V$ |
| C3 mirrors fixing corner 0 | yes | 7 | $(1, 2, 4)$ |
| C4 parity at scale 1 | yes | 19 | $(-1, 4, 16)$ |
| **C4 parity at scale 2** | **yes** | **13** | **$(1, -4, 16)$** |
| C4 parity at scale 3 | yes | $-11$ | $(1, 4, -16)$ |

1. **$R$ is parity, and also the TetB reading [T].** For TetA's barycentric coordinates $\lambda(r) = (1 + s_a\cdot r)/4$, one has $\lambda(-r) = R\lambda(r) = \lambda_B(r)$, where $R = 2P - I$ and $\lambda_B$ are the coordinates of the same point in TetB's frame. The companion notes' "$1/2 - \lambda_a$" is this map. $R$ is also Proof 31's local return, $-JRJ = H_4/2$.
2. **Single-digit contrasts are dipoles [T].** The three non-constant rows of $H_4$ are the coordinates $x, y, z$ of the corners. $R$ fixes the monopole and reverses the dipoles.
3. **Global parity does not flip the middle grade [T].** Read in TetA's frame, it reverses every contrast of odd Hamming weight (trace $-3$). On the doubled Tetrix it maps TetA's 64 cells to TetB's and leaves all 21 TetA contrasts even. **The hypothesis fails for global parity.**
4. **Parity at one scale flips exactly that grade [T].** $\Pi_j = I - 2D_j$ is the wiring "apply $R$ at digit $j$, average the finer digits, restore the residual". It is $-1$ exactly on grade $j$. Proof 35's $U$ is $\Pi_2$. Geometrically, $\Pi_2$ keeps each child tetrahedron's mass and all finer detail, and point-reflects each child's centre of mass about the child's centre.
5. **Only the middle scale gives the coupling polynomial [T].** The traces are 19, 13 and $-11$. Among depths 1–6, a single-scale flip gives 13 only at depth 3, scale 2. Over any field $\mathbb F_q$, flipping the middle of grades $1, q, q^2$ gives $q^2 - q + 1 = f(q, -1)$. The even part $(I + \Pi_2)/2 = E$ has trace 17.
6. **Mirrors are Frobenius and fix a Fano subplane [T, classical].** Swapping corners 2 and 3 is $a \mapsto a^2$ on $\mathbb F_4$. It fixes 7 contrasts in grades $1 + 2 + 4$, a Baer subplane $\mathrm{PG}(2,2)$, at cycle positions $\{0, 1, 2, 7, 14, 15, 20\}$. This is **not** one of the three $L^3$ orbits (the $7+7+7$ partition), and Frobenius does not conjugate Proof 35's cycle to a power of itself. The two kinds of Fano plane are different objects.

## What this establishes

- The $-1$ in $U$ is the TetB reading (equivalently, spatial parity) applied **at the middle scale only**. So 21, 17, 13 are the identity, the parity-even part and the parity image of one fixed geometry at that scale. This gives the guide's weight $s$ a geometric meaning: it is parity's eigenvalue at scale 2.

## What it does not establish

- **Why the middle scale.** Global parity gives trace $-3$, not 13. Restricting parity to scale 2 is the choice that produces 13, and nothing here forces it. The only distinguishing fact found is item 5: scale 2 is the unique single-scale flip whose trace is $f(K,-1)$, which is a restatement of the target, not a derivation.
- **Why G takes 17/13.** Reading Field Origin as the parity-even part and TetB as the parity image is the framework's reading; the ratio of their traces as G's prefactor remains the proposed combination rule ([`g_from_topology`](../../g_from_topology/README.md)).
- **P versus PT.** Here parity is $r \mapsto -r$ on the spatial frame. The open P/PT question (CLAUDE.md §6) is not addressed.
- No physical claim follows from the Frobenius Fano plane.

## Next tests

1. **Scale selection.** Is there a premise that singles out the middle scale, stated without the target 13? Candidates to test, each with a counterexample: the scale with both a coarser and a finer neighbour; the scale whose finer detail is the registered record (Proof 26, completed blocks); compatibility with nesting (direction A4).
2. **Composition.** Do $\Pi_1, \Pi_2, \Pi_3$ compose to global parity? (They commute and are diagonal; their product is $I - 2(D_1 + D_2 + D_3)$, which is $-1$ on all of $\mathcal V$, not $R^{\otimes3}$.) Explain the difference between "flip each scale's dipoles" and "reflect the point".
3. **Interaction with the Fano partitions.** Compute how $\Pi_2$ meets the $L^3$ orbits and the Frobenius subplane.

## Reproduce

```sh
python3 -B verify_parity_middle_grade.py      # 26 exact checks, SymPy
```

Output: [`verify_output.txt`](verify_output.txt).
