# Can closure supply the missing 1/28?

**Research follow-up to [Frobenius and scale](../frobenius-scale/README.md) · 15 December 2026.** The finite calculation uses the isolated Stage IX cell at fielddynamics/research revision 953376f. The source, the detector and the physical energy law have separate roles.

**Result.** A drive through the four Field Origin coordinates alone leaves four skew channels silent. The existing chamber parity mode opens them. A prepared state gives 28 equal powers at one instant. In free evolution they cannot stay equal on an interval. A detector integrating power over long times can recover equal shares with a different preparation specified below. The existing actions leave the electromagnetic normalization open.

## What was measured

Use $i\dot\psi=H\psi$ for the real symmetric 36-site matrix in [native_cell.py](native_cell.py), copied from [the repository experiment](https://github.com/fielddynamics/research/blob/953376f/research/distributed-vortex-recruitment/research/energy-registration/native_cell.py). Let $z=E^\top\psi$ be the eight core amplitudes in the sign order of the [native Walsh read](https://github.com/fielddynamics/research/blob/953376f/research/hadamard-null-cone-vortex-flywheel/NATIVE_WALSH_READ.md). In binary labels a negative sign contributes a one. Write $z_a=\sum_p h_p(-1)^{a\cdot p}$. All eight coefficients have the same normalization.

Follow the [skew-channel basis](https://github.com/fielddynamics/research/blob/953376f/research/exploratory/i-ching/WALSH_SKEW_CHANNEL_ACTION.md). With $d\cdot k=1$ over the binary field, define

$$A_{dk}e_a=(-1)^{k\cdot a}e_{a+d},\qquad
r_{dk}=z^\dagger iA_{dk}z,\qquad w_{dk}=r_{dk}^2/\sum r^2.$$

There are 28 real readings. A state with no skew signal has undefined shares. Squaring the readings is a detector choice. The direct quadratic cost is $D=\sum w^2$. The earlier experiment also allowed equal redistribution within each of seven norm groups, giving $R=\sum_g u_g^2/4$ with $u_g=\sum_{dk\in g}w_{dk}$. Both reach $1/28$ for equal shares. These dimensionless statistics omit absolute signal strength.

| Preparation or measurement | Active channels | Direct cost $D$ | Redistributed cost $R$ |
|---|---:|---:|---:|
| Scalar in quadrature with three equal dipoles | 12 | 1/12 | 1/24 |
| Best possible single four-mode snapshot | 24 | 3/64 | 19/512 |
| Equal mixture of six two-mode powers | 24 | 1/24 | 7/192 |
| Five-mode snapshot with parity | 28 | 1/28 | 1/28 |
| Long-time power, equal initial powers in five modes | 28 | 0.04105517 | 0.03638190 |
| Long-time power, compensated five-mode preparation | 28 | 1/28 | 1/28 |

All statements below about the Hamiltonian are exact for this cell and specified measurement. No electromagnetic charge, measured $G$ or measured $\alpha$ enters the computations.

## 1. The four missing channels

The first four modes are the scalar and three dipoles, with Walsh labels $S=\{0,1,2,4\}$. Let $O$ inject the four origin coordinates. The script checks that the rows outside $S$ of $W^\top E^\top H^m O$ vanish for $0\le m<36$. Cayley–Hamilton extends this to all powers. It holds for arbitrary time-dependent additive forcing through $O$ from rest by convolution.

In Walsh coordinates $A_{dk}$ pairs $p$ with $p\oplus k$. The six unordered pairs in $S$ have six distinct nonzero XOR values. The missing one is $k=7$ (binary 111). All four readings with that label vanish. Time averaging cannot restore them. This result concerns origin-only input. The whole cell has more modes.

In the previous field labeling the norm group is $n=d^3k$ using multiplication in $\mathbb F_8$ in the marked self-dual basis. For a fixed accessible $k$, the four readings differ at most by sign. Thus the four powers are equal. Let $v_k$ be their sum and let $A_{gk}$ count labels at norm $g$ for fixed $k$. The enumerated matrix in [the output](verify_output.txt) has

$$A^\top A=2I+2\mathbf1\mathbf1^\top,\qquad
u=Av/4,\qquad D=\|v\|^2/4,\qquad R=(1+\|v\|^2)/32.$$

The missing seventh entry implies $\|v\|^2\ge1/6$. Mixing six separate preparations with equal raw power and one quadrature pair apiece attains this bound. A particular single trajectory need not sample that mixture.

### Why a single snapshot has a stronger bound

The six accessible powers are proportional to $p_{ij}^2$ with $p_{ij}=\operatorname{Im}(\overline{h_i}h_j)$. Normalize the six minors to $\sum p_{ij}^2=1$. As minors of a real two-by-four matrix they satisfy $p_{12}p_{34}-p_{13}p_{24}+p_{14}p_{23}=0$ (indices here run from 1 to 4). Set $a=(p_{12},p_{13},p_{14})$, $b=(p_{34},-p_{24},p_{23})$. Then $a+b$ and $a-b$ are unit vectors. Their coordinate squares form two probability vectors $P,Q$ of length three. Expansion gives

$$8\sum p_{ij}^4=\sum_l(P_l^2+Q_l^2+6P_lQ_l).$$

At a minimum the supports overlap in at most one coordinate. Otherwise transfer a small weight between two shared coordinates in opposite directions for $P,Q$. The second derivative is $-16$, excluding an interior minimum. Disjoint supports give at least $1+1/2$. If one vector is concentrated at the shared coordinate the same bound follows from $1+q^2+(1-q)^2/2+6q$ for overlap $q$. Otherwise the vectors have entries $(p,1-p,0)$ and $(q,0,1-q)$ up to permutation. The sum is $3/2+2(p+q-1/2)^2+2pq$. Hence $\|v\|^2\ge3/16$. Equality occurs for $(h_0,h_1,h_2,h_4)=(1,i,(1+i)/\sqrt2,(-1+i)/\sqrt2)$. The origin transfer has nonzero scalar and dipole coefficients for sufficiently small positive times by its first derivative, so a chosen snapshot in this span is reachable with suitable complex origin data.

## 2. The chamber mode and the timing test

Parity $p=s_xs_ys_z$ is positive on TetA and negative on TetB. It is the native Walsh mode 7 and an exact core eigenmode at energy 3. It has zero overlap with the origin. One extra mode suffices for this preparation,

$$(h_0,h_1,h_2,h_4,h_7)=(i,1,1,1,1+i),$$

with all other coordinates zero. Each nonzero XOR has one pair with nonzero imaginary part of magnitude one. All 28 powers coincide. Under free evolution from this core state $D(t)=1/28+(552/343)t^2+O(t^3)$ in native time units. Even here only three of the twelve core-to-core bond currents $-2\operatorname{Im}(\bar z_i H_{ij}z_j)$ are nonzero. These observables differ operationally.

**No sustained instantaneous equality.** For each Walsh grade the minimal polynomial of its core columns under $H$ is

| Grade | Polynomial |
|---|---|
| 0 | $x^3+6x^2-11x-24$ |
| 1 | $x^4+2x^3-19x^2-4x+32$ |
| 2 | $x^3-7x+2$ |
| 3 | $x-3$ |

The polynomials are pairwise coprime. The energy differences appearing in a reading of even $|k|$ come from grades of like parity. Odd $|k|$ requires opposite parity. For each class form the least common multiple of the resultants $\operatorname{Res}_t(f_i(t),f_j(t+x))$ over the permitted ordered grade pairs. These polynomials have degrees 54 and 60 and gcd one. The possible beat frequencies are disjoint. Equal nonzero squared readings on an interval would make an even and an odd reading equal up to a fixed sign on a subinterval. Finite exponential sums on disjoint frequencies cannot do this. The argument includes arbitrary initial states of the isolated cell, and excludes neither driven operation nor equality at isolated times.

## 3. A detector integrating power changes the result

Now use $\langle r_{dk}^2\rangle/\sum\langle r^2\rangle$ with an infinite-time mean. Averaging a normalized share or squaring the mean reading would be different measurements. Prepare only the core, with equal complex amplitudes in the three dipoles, plus a scalar and parity. Each grade returns through a scalar function $f(t)=\sum_j c_j e^{-iE_jt}$. The script verifies that the central transfer remains diagonal and identical within the three dipoles by checking 36 moments.

The mean return power $\eta=\sum c_j^2$ follows from the poles of the normalized core resolvent $N(x)/f_g(x)$, where $f_g$ is the grade polynomial in the table. At each root the residue is $N/f'_g$. The trace of multiplication by $(N/f'_g)^2$ modulo $f_g$ sums the squared residues exactly.

| Mode | Numerator | Mean return power $\eta$ | Compensating initial power per mode |
|---|---|---:|---:|
| Scalar | $x^2+3x$ | 2315/5422 | 5422/2315 |
| Each dipole | $x^3+x^2-4x$ | 42735/109621 | 109621/42735 |
| Parity | 1 | 1 | 1 |

Let $A,B,C$ denote the three per-mode initial powers multiplied by their respective $\eta$. For each grade pair its energy differences are distinct and contain no pair of opposite signs, verified by resultants. All cross terms in the time mean of the squared imaginary part vanish. The three equal dipoles have zero mutual imaginary products. Consequently the per-channel mean powers for $|k|=1,2,3$ are $128AB,128BC,128AC$ in the stated Walsh convention. With all three positive, equality holds exactly when $A=B=C$. This specifies the preparation ratios in the table without fitting constants. The autonomous dynamics supplies the response factors. It has no demonstrated mechanism selecting those initial powers.

## 4. Does the closure action add the reciprocal?

[Unified closure action, sections 1, 2 and 6](https://github.com/fielddynamics/research/blob/953376f/research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md) distinguishes conserved norm, a scalar response cost and the matter coupling. Its scalar primitive $C_b(r)=r^2/2+br^3/3$ has unit curvature at zero for both $b=0,1$. This gives a conditional way to obtain the desired sign.

Assume a common nonnegative load $r$ goes through 137 unit contributions and is then divided over 28 independent copies with $\sum j_i=r$. Strict convexity makes all $j_i=r/28$. The effective cost is

$$137 C_b(r)+28C_b(r/28)
=\frac12(137+1/28)r^2+\frac b3(137+1/784)r^3.$$

This produces the candidate as a small-signal curvature. The assumed series and parallel arrangement and the identification of the load with an electromagnetic field remain additional premises. In particular the coefficient is a second derivative, while the quadratic energy at unit load carries a factor of one half.

A countermodel with the same count and unit quadratic cost uses 28 relaxed auxiliaries with linear coupling $-rj_i/28$. Minimizing $137r^2/2+\sum_i(j_i^2/2-rj_i/28)$ gives curvature $137-1/28$. Conservation of a fixed total load controls the positive sign in the first example. Pure relaxation subtracts a positive Schur complement.

The [SST Maxwell action](https://github.com/fielddynamics/research/blob/953376f/research/em/maxwell-from-the-sst-action/README.md) fixes a relative factor $Z=e^{-2\Phi/c^2}$. For a charge vertex $q$ in rationalized natural units, $\alpha_{\rm eff}=q^2/(4\pi Z)$. Field rescaling changes both coefficients and preserves the ratio. Neither the 36-site global norm nor the 28 squared readings fixes that ratio. The [gauge-current test](https://github.com/fielddynamics/research/blob/953376f/research/em/paired-field-synthesis/studies/algebraic-exploration/tasks/EM05-gauge-links-and-continuity.md) and [EM09](https://github.com/fielddynamics/research/blob/953376f/research/em/paired-field-synthesis/studies/algebraic-exploration/tasks/EM09-fine-structure-and-gravity.md) explain the missing physical identification. No value of the electromagnetic or gravitational coupling is derived here.

**Next discriminating experiment.** Drive the parity mode through an independently specified boundary port and calculate the gauge-invariant link currents. Test whether the boundary dynamics generates the compensating powers, constrains one common conserved load and supplies a positive correction to the inverse photon response. A preparation tuned to pass the detector test cannot establish those conditions.

## Run the checks

Use Python 3.10+ with NumPy and SymPy, with the sibling directory included in the archive. Run in this directory.

    python -B -m unittest -v
    python -B experiment.py
    python -B dynamics.py
    python -B averages.py

[27 tests](tests.txt) · [Exact output](verify_output.txt) · [28 channels](channels.csv) · [Native measurement](experiment.py) · [Frequency and energy checks](dynamics.py) · [Power averages](averages.py)

