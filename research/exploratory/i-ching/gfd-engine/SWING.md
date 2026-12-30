# Can the chamber give the square without measuring extrema?

**Yes for the observable. The dynamical selection remains open.** Take a ray returning after time $T$ in the isolated 132-coordinate linear cell, with zero depth penalty. Write $a(t)$ for power fraction in A, $L$ for [projective length](TRANSFER_OPT.md), and $D$ for maximum minus minimum of $a$. Compute the fluctuating power of the read by subtracting its mean. On every such orbit,

$$
8\,\operatorname{Var}_t(a)=D^2,\qquad
\frac{\operatorname{Var}_t(a)}{L}\le \frac{1}{8\pi}\quad (L>0).
$$

The first identity is specific to this spectrum and read. The inequality holds far more generally. The engine can score variance per distance with no range, clock frequency or π in the score. Multiplying it by eight is a reporting convention. Choosing to maximize this score requires a premise beyond the Hamiltonian.

## The sharp bound without prescribing a denominator

For a normalized field $z$ let $P$ be the chamber projector, $R=2P-I$ and $f=z^\dagger Rz=2a-1$. Parameterize any nonconstant closed ray by projective arclength $s$. Choose a unit lift with $z^\dagger z'=0$ and $\|z'\|=1$. The lift may return with arbitrary phase. The scalar signal is periodic. Since $R^2=I$,

$$
|f'|=2|\operatorname{Re}\langle z',(R-fI)z\rangle|\le 2\sqrt{1-f^2}.
$$

Let $m$ and $V$ be the arclength mean and variance of $f$. The periodic Wirtinger inequality follows by keeping the first frequency in the Parseval lower bound for the mean squared derivative. Put $r=L/\pi$. Then

$$
V\le (L/(2\pi))^2\langle |f'|^2\rangle
\le r^2(1-m^2-V),\qquad
V\le \frac{r^2(1-m^2)}{1+r^2}\le \frac r2.
$$

Since $V=4\operatorname{Var}_s(a)$ this proves the bound. Equality requires $r=1$, zero mean of $f$ and only the first sinusoid, with amplitude one. In autonomous linear evolution the speed is constant, so time and arclength means agree. The [previous rank proof](ACTION_AUDIT.md) applied to $D=1$ and $L=\pi$ then singles out full exchange on the signed Pascal pair. For variable speed the arclength version survives, with no assertion that ordinary time averages agree.

## Why the identity holds even outside the signed pair

A single sinusoid plus a constant has variance one eighth of its squared range over any whole number of periods. The same identity is trivial for a constant. Here the chamber power of **every periodic ray** has one of these forms. Exact periodicity is essential.

1. Occupied energies of a periodic ray differ by integer multiples of one gap. Three distinct occupied energies therefore satisfy a rational affine dependence with all three coefficients nonzero.
2. The exact characteristic polynomial of twice the Hamiltonian has rational roots 2, 4, 10 and 12. The eight remaining irreducible factors have degrees 3, 3, 5, 5, 6, 6, 9 and 11. Each factor's roots are doubly transitive under the Galois group. For any two different nonlinear factors, the action on their Cartesian product is transitive.
3. To see the consequence, apply a uniformly random field automorphism in the splitting field to a proposed rational relation. All roots are real. Distinct nonlinear factors have zero cross covariance by product transitivity. Within one factor of degree $n$, each random root has variance $v>0$ and each pair of different roots has covariance $-v/(n-1)$ by double transitivity and a constant root sum. The variance of a weighted sum in that factor vanishes only for coefficients constant across all its roots, including zero coefficients for absent roots. A three-term affine relation cannot do this for any nonlinear factor. Even for a cubic using all three roots, the coefficients must sum to zero. Consequently every triple of occupied energies consists entirely of rational energies.
4. For the original Hamiltonian, restrict the chamber projector between the distinct rational energy spaces 1, 2, 5 and 6. All six cross blocks vanish except the rank-one block between 1 and 5. Thus the signal contains only the gap 4 besides its constant part. Any two-energy orbit already has just one possible beat. This proves the identity.

[The exact verifier](swing.py) checks step 2 by factoring modulo small primes. For a square-free reduction the factor degrees occur as a cycle type of a Galois element by the Frobenius factorization theorem. A cycle of type $(1,n-1)$ gives a transitive point stabilizer in an already transitive action. For each pair a coprime square-free product has a witness cycling all roots of one factor while fixing a root of the other. Transitivity on the second factor then gives transitivity on ordered cross pairs. Restrictions from the full splitting field realize these automorphisms. The verifier prints all 36 prime witnesses, calculates the exact chamber cross ranks and compares six live engine traces with direct bond currents.

## What the dynamics can and cannot choose

Let $p$ be the odd-mode power fraction in the [Yang Hui pair](UNIFICATION.md) with signed profiles on 24 distinct-digit hexagrams. For the even and odd columns $u,v$ with energies 1 and 5, write $z(0)=\sqrt{1-p}\,u+e^{i\phi}\sqrt p\,v$. Direct evolution gives

$$
a(t)=\tfrac12+\sqrt{p(1-p)}\cos(4t-\phi),\qquad
8\operatorname{Var}_t(a)=\tfrac12\langle J^2\rangle=4p(1-p).
$$

Here $J=\dot a$ is the incoming bond current summed over the chamber boundary and divided by total power. The current factor depends on the gap 4. This flux can be nonzero while every within-chamber current vanishes because each chamber has a real profile times one complex amplitude.

The [I Ching density-register construction](https://github.com/fielddynamics/research/blob/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) uses an orthonormal operator read. Applied to these two columns, the Hilbert–Schmidt norm squared of the changing density, averaged after mean subtraction, is $2p(1-p)$. The two off-diagonal entries each contribute $p(1-p)$. The plain field norm is constant. Applying a squared norm to the changing density is an extra readout choice.

Every time average of a fixed Hermitian field observable on this pair equals $(1-p)u^\dagger M u+p v^\dagger M v$. No such average strictly favors an interior mixture. In particular, energy per power is $1+4p$ and fixes $p$ forever. A state with $p=0.1$ has variance score $8\operatorname{Var}(a)=0.36$ on every cycle. It never approaches the $p=0.5$ score of 1. Time-averaged absolute current also supplies a valid read, proportional to $D$, and ties on the signed family per unit length. Thus a squared signal emerges from a natural fluctuation measurement, while the choice of objective and any mechanism to drive the field toward its optimum remain separate.

Run `OPENBLAS_NUM_THREADS=1 python -B swing.py` from the engine folder.
