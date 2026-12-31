# What do the two Pascal directions transmit under recursive refinement?

**The dual chamber has room for both directions, but the existing coupling transmits them at different orders in time.** The compressed direct hopping between the two designated subspaces has rank one at all four tested mesh depths. A symmetric rotation into a duplicate chamber would give equal transmission on the two directions. This tests a specific proposed realization of the 19 + 2 split.

## Geometry and identification

Hold the spatial cell count at one. Use the [Study 19 mesh law](CHILD_DEPTH.md) at zero contact strength with the original scalar plus vector Origin. Each increase of depth subdivides every triangle into four geometrical children. A depth-one address lifts uniformly to L² descendants with amplitude divided by L, where L = 2^(d−1). This preserves power. The Hamiltonian retains unit internal edges, hopping −2ᵈ across primary boundaries and the corresponding scaled Origin links. At depth one it agrees entry by entry with the linear GFD reference. This is a separate refinement test from the nonlinear six-axis cluster. No rule for adding a six-axis corner interaction to deeper meshes is assumed.

Use [the Study 34 gates](GATES34.md) Vq = 4·1[q·x=0] − 1. Let p and p̄ be (ω,ω²,1) and (ω²,ω,1). The two unit inputs are

    X = (Vp − Vp̄)/√384 = χ/√24
    Y = (Vp + Vp̄)/√384.

X is odd under trigram exchange and Y is even. Both are invariant under cyclic permutation of the three line-pair coordinates. A third unit input occupies A012, A031 and A023 with equal real amplitudes. All experiments start in A with empty B and Origin. The symmetry of the two inputs does not establish that the physical generator has every proposed register symmetry.

## Check the coupling before fitting a clock time

Let A and B denote the two-column isometries placing X,Y in each chamber. Compute Mᵣ = B†HʳA using the exact integer matrix 2ᵈ H and integer gate columns before restoring their normalization. The test also removes every Origin link and recomputes the moments. For each tested depth the moments agree through r = 3 with and without the Origin.

| Depth | Coordinates | diag M₁ | diag M₂ | diag M₃ | Leading squared determinant coefficient |
|---:|---:|---:|---:|---:|---:|
| 1 | 132 | −2, 0 | −12, 0 | −62, −18 | 36 |
| 2 | 516 | −2, 0 | −2, 0 | −157, −17 | 289/9 |
| 3 | 2,052 | −2, 0 | 15, 0 | −1493/2, −65/2 | 4225/36 |
| 4 | 8,196 | −2, 0 | 95/2, 0 | −13093/4, −257/4 | 66049/144 |

All off-diagonal entries vanish through this order. With h = (M₃)₂₂, the two matched amplitudes in K(t) = B†exp(−itH)A begin as 2it and ih t³/6. Hence

    |det K(t)|² = (h/3)² t⁸ + O(t¹⁰).

The ideal two-mode chamber crossing with constant rate λ has squared determinant sin⁴(λt), beginning at λ⁴t⁴. The rank and power discrepancy survives any fixed change of basis inside the pair. The symmetric partner does reach other B modes at second order and the Origin at second order. Its matched B amplitude first appears at third order. The leading matched transfer can occur entirely through the surface. The calculation tests crossing, while the proposed cos⁴ survival factor concerns retention. In a larger unitary system leakage elsewhere also affects retention.

## What the parent misses

At dimensionless time 1, sparse exponential evolution gives the following fractions of unit initial power. Hidden power counts the squared norm discarded by projecting descendants back to uniform depth-one amplitudes in both chambers. It excludes the Origin. Matched B power measures the individual projection onto the copy of the launched X or Y in B.

| Depth | Hidden X | Hidden Y | Hidden TIME | Matched X in B | Matched Y in B |
|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 | .826822 | .168631 |
| 2 | .602683 | .399249 | .625287 | .144696 | .007930 |
| 3 | .937945 | .559070 | .872615 | .002921 | .001278 |
| 4 | .545199 | .444616 | .611480 | .000738 | .000143 |

Hidden power varies nonmonotonically at fixed time. The generator changes with depth. These four meshes do not demonstrate a limiting law. The tests disfavor a uniform static two-mode throat in this register and leave engineered dual-chamber coupling, different embeddings and selected return times open.

Run `OPENBLAS_NUM_THREADS=1 python -B depth35.py` for the exact moments and numerical traces. The code checks conservation to 10⁻¹¹, the depth-one signed transfer against sin²(2), the two gate orientations, and the equality of crossing moments after removing Origin links.
