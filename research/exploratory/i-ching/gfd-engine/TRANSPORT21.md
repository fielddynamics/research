# Can the next receiver identify the route?

**The sixteen reflection-fixed tiles filter the earliest bypass contribution.** On the 41-cell graph, three-hop routes of the same length reach cell 13. A measurement on all reflection-even tiles mixes those paths at the first nonzero order. Restricting the read to tiles physically fixed by the reflection isolates the intended chain for one further order in time. At later times an alternative route can still supply a detectable signal.

## Physical paths

Use the two synchronized, independently marked Yang Hui patterns on sites 1 and 2. Their I Ching addresses are the six-bit register, with alternating signs on the 24 distinct triples. Reflection exchanges the two sources and labels 0 and 1. For the field at an invariant site, the two equal messages remain reflection-odd and the two unequal messages have identical reflection-even norms. One unequal launch 01 thus suffices for the route scans. The audit checks the symmetry separately with all four launches.

In the 17-cell tree, each source must pass through sites 0 and 3 to reach site 13. Removing either link 0–3 or 3–13 leaves the destination in an initially empty connected component. Its field vanishes exactly by uniqueness. Opening the next complete shell changes the topology. In addition to the paths through 0 and 3, there are paths $1\to7\to25\to13$ and $2\to10\to32\to13$. Site 37 is an additional leaf at site 13. All diagnostic cuts remove the coupling in both directions and preserve the exchange symmetry.

## First nonzero powers

Let $S$ exchange the labels, $P_+=(I+S)/2$ on the receiver's 128 tiles, and $P_F$ select the sixteen tiles with each of $f,c,u$ in $\{2,3\}$. Write $A_P(t)=\|Pz(t)\|/\sqrt6$. The launch is $z(0)=v/\sqrt8$ for an integer sign vector $v$ with squared norm 48. For a tile at minimum graph distance $k$ from occupied tiles, evolution has leading term $(-it)^k(H^kv)_j/(k!\sqrt8)$ with remainder $O(t^{k+1})$. To see this, write the native force as a time-dependent diagonal operator along the actual solution. It is bounded near launch. In the iterated integral for the propagator, reaching that tile takes at least $k$ off-diagonal steps. No diagonal insertion contributes at order $k$. This works even when a radius starts at zero.

For the minimum distance to the requested subset, the measured amplitude is $C t^k+O(t^{k+1})$ with $C^2=\|P(18H)^kv\|^2/[48(18^k k!)^2]$. Here the projection includes restriction to the target site. Clearing denominators and accumulating only shortest paths with signed integer weights gives the following exact values on 41 cells.

| Site | Even order | Even $C^2$ | Fixed order | Fixed $C^2$ |
|---|---:|---:|---:|---:|
| 0 | 2 | 7/108 | 3 | 98/2187 |
| 3 | 5 | 7/157464 | 5 | 97/8857350 |
| 13 | 8 | 8047/404983551168 | 8 | 49/20662426080 |

At site 13 the order-eight even vectors carried via the 3–13 link and via the side routes sum to the intact coefficient vector and have zero inner product. The side routes therefore contribute 34.95% of the leading even power. Their projection onto the sixteen fixed tiles is exactly zero at this order. Cutting either 0–3 or 3–13 delays the fixed-site signal to order nine, with $C^2=13793/41004584555760$. Cutting 0–3 also delays the even signal at site 3 from order five to order eleven. These are amplitude onsets in a continuous-time lattice. They give neither a strictly positive waiting interval nor an internally chosen registration event.

## Finite observations

Read site 13 every 0.05 units through time 12. Each time in the table is the first sampled amplitude above 0.010, enough to separate an exactly dark record and an unequal record with independent norm errors up to 0.005 per read in units of the source norm.

| Geometry | First even | First fixed | Largest sampled fixed |
|---|---:|---:|---:|
| 17 cells, intact | 5.15 | 9.35 | 0.012722 |
| 41 cells, intact | 4.40 | 8.45 | 0.015224 |
| 41 cells, cut 0–3 | 6.65 | None | 0.009394 |
| 41 cells, cut 3–13 | 6.55 | 12.00 | 0.010161 |
| 41 cells, only 3–13 left at target | 5.10 | 9.35 | 0.012721 |
| 41 cells, contact force disabled | 4.30 | 8.50 | 0.014580 |

Site 3 crosses 0.010 in the fixed read at 3.55 on the intact 41-cell graph. The fixed amplitude on site 13 never crosses the 0.05 threshold used for the closer receiver in Study 20. A late crossing after removing link 3–13 is an explicit warning against inferring a unique causal path from agreement alone. The linear control also delivers a signal. The data demonstrate propagation of a distinguishable relation under synchronized preparation. They do not establish that an intermediate cell discards its inputs, stores only a bit and re-emits it as a freshly written source.

Run **OPENBLAS_NUM_THREADS=1 python -B transport21.py**. The audit compares independently cut sparse operators, checks integer coefficients and source normalization, verifies power and energy conservation, and compares the single-message solver with a tighter, four-message integration on the tree.
