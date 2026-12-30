# Does the GFD cell enforce adjacent-line interactions?

**The unrotated surface hops within a chamber change only neighboring subsets of the three paired lines. The full Hamiltonian also couples the two outside lines.** For the signed transfer on a single port, an exact symmetry obstruction prevents a particular power read from being both additive on adjacent lines and proportional to BBP with nonzero signal. These statements involve different tests of locality.

## Which positions change?

In the [I Ching atlas](VERTEX_READ.md), pair each lower bit with the corresponding upper bit as 2 × lower + upper. Call the bottom, middle and top digits c,u,k. Their XOR is the missing label f. The 64 physical tile indices per chamber are 16f+4c+u.

At zero rotation, count nonzero off-diagonal entries in the isolated Hamiltonian, counting each undirected edge once. The changed positions are

| Positions updated | Within each chamber | Crossing chambers |
|---|---:|---:|
| Top | 24 | 48 |
| Middle and top | 48 | 0 |
| Bottom and middle | 24 | 0 |
| All three | 0 | 48 |

The table omits edges to the four origin components, which have no paired-line address. It gives a genuine local *update* rule within one chamber. A sum of adjacent pair operators would be more restrictive. In particular its diagonal would be h(c,u)+k′(u,k). Instead the engine's on-site coefficient is

    Hᵢᵢ = 1 + 2[f=u] = 1 + 2[c=k].

At any fixed middle digit, comparing outside digits 0 and 1 gives diagonal values 3,1,1,3 with mixed difference 4. The diagonal alone excludes that operator decomposition. At nonzero depth rotation the added diagonal is constant on tiles, so the same difference survives. The off-diagonal counts above only concern zero rotation.

## From line pairs to an octal digit

For digit d define g(d) by summing a tile observable over the eight starts a with upper trigram b=(a+d) mod 8. The three bits of d include carries and differ from a list of independent line flips. At fixed middle bit, the two outside-line mixed differences are

    Δ₀ = −g(0)+g(1)+g(4)−g(5)
    Δ₁ = −g(2)+g(3)+g(6)−g(7).

Both vanish exactly when g is the sum of a bottom–middle and a middle–top function. The on-site coefficient above gives g=(16,10,12,14,8,14,12,10) with differences (−12,4). This checks the generator. To check an actual evolving state use tile powers below.

## A one-port no-go result

Launch the existing unbiased signed transfer into a cell attached to one empty neighbour through port p. Use the [output matrix](EXPOSURE.md) C(a,d)=χ(a,(a+d) mod 8), and set w=Cg. Let g sum the instantaneous tile powers over starts, using one chamber, either cell, or a fixed linear combination of these groups. Origin components are excluded. Let b=(0,4,0,0,−2,−1,−1,0) in vertex order 0 through 7.

The six permutations fixing p relabel all three digits, permute f accordingly, and act by signed rotations or reflections on the three origin axes. They preserve both the isolated generator and port coupling. They also permute the contact pairs, preserving the barrier. Applying a permutation to the initial state multiplies it by the permutation sign. By uniqueness of the evolution, this remains true at each time on its interval of existence, including for symmetric contact and depth rotation.

Any word missing at least two of the three unmarked labels is fixed by swapping those two. Its amplitude must equal its negative, hence vanish. The remaining 42 records form seven orbits of size six, each of constant power within a chamber. Let M(d,j) count the starts whose paired word lies in orbit j at increment d. Then g=Mv for seven orbit powers v, and w=CMv. This linear envelope need not all be accessible through evolution.

| Port | Rank of CM | Restriction |
|---|---:|---|
| 0 or 3 | 2 | g(d)=g(−d mod 8), so w(a)=w(7−a) |
| 1 | 5 | 2Δ₀=−3w₁−2w₂−3w₃−6w₄−5w₅ |
| 2 | 5 | 2Δ₀=w₁−2w₂−3w₃−2w₄−w₅ |

For ports 0 and 3, the permutation swapping 1 and 2 exchanges the two trigrams and reverses the increment. A nonzero multiple of b violates this symmetry. For ports 1 and 2, the displayed row identities follow by multiplying the seven columns of M. If w=λb then Δ₁=w₃=0 but Δ₀ equals 5λ/2 or 9λ/2. Thus **no nonzero multiple of b can satisfy both locality tests**. Merely observing a silent Wind slot is insufficient. The identities are linear, so a temporal sum or average of these powers obeys the same obstruction for a fixed port.

The claim applies to this power-to-digit mapping and the specified sign-symmetric launch. Different relative phases, independently controlled drives, several marked ports and other observations require separate tests. The absence of BBP from this joint read does not prohibit a different BBP detector.

Run `OPENBLAS_NUM_THREADS=1 python -B native_lines.py`. The script enumerates the surface updates, verifies the identities using integers, and checks the relabelling of the actual engine matrices, contact pairs and live trajectories at time 0.7 for 16 pair configurations and all six stabilizer permutations.
