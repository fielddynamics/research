# Which part of a cell carries only agreement?

**Sixteen individual tiles in each of three cells carry a parity signal.** For synchronized inputs the two equal messages vanish there exactly. The two unequal messages differ only by a common sign on these tiles. The rest of each cell still carries information about the original messages.

## The symmetry selects physical addresses

Use the uninterrupted launch of relay21.py. Two independently chosen bits mark the alternating 24-word Yang Hui pattern in chamber A at sites 1 and 2. Each has amplitude magnitude $1/\sqrt8$ on the occupied addresses. A mark reverses all entries with first paired digit $c=1$ at site 1 or $c=0$ at site 2. The initial phases agree. The six binary I Ching lines give three digits $c,u,k$ and face $f=c\oplus u\oplus k$. At fixed $c$ the sign change preserves both opposite contacts and the four-child cancellations.

Let $S$ exchange labels 0 and 1 throughout the crystal, including the corresponding reflection of the three polar Origin coordinates. It swaps the senders and fixes sites 0, 3 and 13. The sign of the alternating pattern reverses. The Hamiltonian commutes with $S$, and the contact force has the same symmetry and is odd. Uniqueness of the evolution therefore gives, at each fixed site and every regular time,

$$
Sx_{ab}=-x_{ba}.
$$

For any linear read $L$ with $LS=L$, this implies $Lx_{00}=Lx_{11}=0$ and $Lx_{01}=-Lx_{10}$. The subset of tile addresses fixed individually by $S$ consists of all $f,c,u\in\{2,3\}$ in either chamber. There are $2^3=8$ per chamber, or 16 in total. Their ordinary power sum reads agreement without adding a reflection operation to the engine. An observer with a common phase reference may distinguish the sign of the unequal messages.

The center has an additional constraint. Swapping 2 and 3 leaves both marked groups fixed and reverses the sign of every launch. The eight face sums at site 0 must therefore lie along $e_2-e_3$ in each chamber. The scalar Origin vanishes and its polar component lies along $T_2-T_3$, with $T_i$ the corner vectors. These directions are even under $S$. Both the central face sums and the central Origin are parity-only up to phase. The symmetry does not bound the signal away from zero.

## When a local read works

Divide tile amplitudes by the source norm $\sqrt6$. For error of norm at most 0.005 per read, classify a fixed-tile amplitude norm above 0.005 as unequal. This works for all four messages whenever the unequal amplitude exceeds 0.010. The same criterion applies to the projection $(I+S)/2$ on the full tile array. It differs from the illustrative 0.05 detector of Study 20. No threshold enters the dynamics.

| Cells | Site | First 16-tile success | First full even success | First four-message success |
|---:|---:|---:|---:|---:|
| 17 | 0 | 0.45 | 0.25 | 0.20 |
| 17 | 3 | 3.55 | 2.15 | 1.70 |
| 17 | 13 | 9.35 | 5.15 | 6.10 |
| 41 | 0 | 0.45 | 0.25 | 0.20 |
| 41 | 3 | 3.55 | 2.15 | 1.70 |
| 41 | 13 | 8.45 | 4.40 | 4.20 |

These are first passing samples at spacing 0.05. On 17 cells, all three fixed-tile reads work simultaneously over the sampled intervals 9.35–9.60, 9.75–9.85, 10.35–11.20 and 11.50–12.00. On 41 cells these intervals are 8.45–8.95 and 9.10–12.00. The gaps and boundary dependence limit the claim of stability.

## Where source information remains

For normalized full tile vector $x=x_{01}$, write $x_\pm=(I\pm S)x/2$. Since $x_{10}=-Sx$, the distance between the two unequal messages after minimizing over unknown global phase is

$$
d(01,10)=\min_\phi\|x+e^{i\phi}Sx\|=2\min(\|x_+\|,\|x_-\|).
$$

The even component alone cancels order information. Both components together can reveal it. The four-message test requires the smallest of all six such pairwise distances on the 128 tiles to exceed 0.010 at the observation time. **Every passing fixed-tile sample in the table's runs also permits full message recovery on the unrestricted tile array.** There is no evidence here that the field discards the underlying inputs or that the next cell receives only a regenerated bit.

The finite, undriven Hamiltonian preserves phase volume. Bounded power and finite energy keep the trajectory away from the singular contact radius. Recurrence for almost every initial condition on finite invariant volumes limits irreversible settling claims. It does not determine the fate of a specified symmetric launch. A passing time interval establishes readability under the stated assumptions, with no native commit time inferred.

Run **OPENBLAS_NUM_THREADS=1 python -B registration21.py**. The audit checks both relabelings on the initial ensemble, the integer-scaled Hamiltonian and the contact matching of each graph. It verifies the symmetry constraints, the distance identity and the simultaneous read conditions on the trajectories.
