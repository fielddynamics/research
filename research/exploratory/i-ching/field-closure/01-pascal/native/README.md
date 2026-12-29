# Can the cell generate both signals?

**The two amplitudes can occur independently.** In Study 22's standard experiment the proposed vacancy interaction excites the signed aperture mode, while symmetry keeps the actual cell's directed triangle amplitude at zero. There is a converse experiment. Add a small input on one tip and use a vacancy sensitive only to the mean. The triangle amplitude then grows while the signed aperture amplitude stays zero. These are consequences of the specified equations, with no physical energy scale assigned.

## 1. Which signal is measured?

Use the corner order 0, 1, 2, 3. An inner address is a permutation $ijk\ell$ with the omitted label appended. Let $\chi_{ijk\ell}$ be its permutation sign. Write $v_{ij}=+1$ on $1\to2\to3\to1$, $-1$ on the reverse edges and zero elsewhere. The direct map $L$ sums over the last digit of the three-digit address at fixed $i,j$. Put $\chi$ on the 24 inner addresses and zero elsewhere. The [Pascal synthesis](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/exploratory/i-ching/pascal-synthesis) gives

$$L\chi=0,\qquad LW\chi=2v.$$

This identity concerns a deliberately applied Walsh transform. To test the dynamics we instead record three coefficients directly from the evolving state. For boundary records $b$ and cell lateral arrays $z_A,z_B$ they are

$$\alpha=\chi^T b/24,\qquad c_A=v^T z_A/6,\qquad c_B=v^T z_B/6.$$

Here $\alpha$ denotes an amplitude, unrelated to the fine structure constant. A triangle component is a projection. It need not be the entire state and does not itself measure bond current or net flow. The 24 boundary records are extra variables introduced in Study 21. The original 36-site cell has no such independent $\alpha$ coordinate.

## 2. Exact obstruction for the native collective interaction

In [Study 19](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/native-transfer), write $H=H_0+V$ with $V$ the cross-chamber links from `throat.py`. Insert $v$ in either chamber as $u_A,u_B$. Because $v$ has vanishing row and column sums and transposes to $-v$,

$$H_0 u_j=u_j,\quad V u_A=u_B,\quad V u_B=u_A.$$

The outlet acts on central coordinates only. The published forcing is a sum of row and column functions, orthogonal to both triangles. Hence for the linear model **and for any common scalar exchange gain** $G(\psi,t)$ multiplying $V$ as in that conditional driven model,

$$i\dot c_A=c_A+G c_B,\qquad i\dot c_B=c_B+G c_A.$$

Zero initial triangle amplitudes remain zero. This includes the asymmetric input below. It does not exclude other circulation observables, a directly loaded triangle, or a nonuniform modification of the links.

## 3. A signed source without the cell triangle

Take [Study 21's local link](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/tetrad-comparisons) and [Study 22's proposed pair potential](https://github.com/fielddynamics/research/tree/c44bf55c6cf62c57f468a4b12e330c6662640758/research/gravity/aperture-source). Simultaneously relabel every index by $i\mapsto i\oplus a$, for each two-bit $a$. Every nonidentity translation exchanges two disjoint pairs, so it preserves $\chi$. These permutations commute with the shell swaps, pair sums and cell Hamiltonian. On the three polar origin coordinates they act by the diagonal signs of tip $a$. On each contact, exchanging the records preserves the radius and exchanges the responses. Thus the nonlinear vector field respects these translations.

The standard input $q_{ij}=x_{i\oplus j}$ is invariant, for any directional triple $x=(x_1,x_2,x_3)$. Uniqueness of the evolution preserves this symmetry while all radii are below one. Every invariant lateral array is a function of $i\oplus j$, hence symmetric in $i,j$. Its projection on **every** antisymmetric array vanishes. This holds even when $\alpha$ grows.

The Walsh transform selects an origin. Direct multiplication gives $W\chi=-2\chi$ on permutations of 123 and zero elsewhere. Translating the recovered triangle over all four choices of omitted tip gives a sum of zero. An autonomous conversion to the particular $v$ must explain what physically distinguishes one tip.

## 4. A cell triangle without the signed source

Set the unit couplings and local routing of Study 22. Start with the aperture and TetA empty. Give TetB the real lateral input

$$q_{ij}=x_{i\oplus j}+\epsilon[i=1],\qquad x=(1,0,-1),\quad 0\le\epsilon\le1/2.$$

The extra row has zero projection on every balanced circulation. No triangle is injected. For contact mean $m$ and half-difference $d$, use the study's $r^2=|m|^2+\eta|d|^2$ and gradient $r(m\pm\eta d)/(1-r)$. The new right-hand small-time predictions are

$$\boxed{\alpha(t)=\frac{i\eta(2-\epsilon)}{48}t^4+O(t^5),\qquad c_B(t)=-\frac{i\epsilon}{9}t^4+O(t^5).}$$

If $\eta=0$, the nonlinear force is identical on both records at every contact. Its projection on $\chi$ vanishes exactly, and the linear generator annihilates $\chi$. Therefore $\alpha=0$ throughout that experiment.

**Derivation.** Let $M$ replace each lateral entry by the sum of the other two in its row and $R$ sum the two aperture records at fixed $i,j$. The local link into TetB is $MR$. Put $s=Mq$, so $s_{ij}=-x_{i\oplus j}+2\epsilon[i=1]$. The linear dynamics alone cannot feed $v$ from this input. The first part has the translation symmetry above. The extra part is a function of one label. Shell swaps, row sums and cell links keep sums of single-label functions in that class. In particular the lateral outputs are row plus column functions.

The first boundary term is $-i s_{ij}t$. In the second coefficient, only the shell swap of slots two and three distinguishes the two partners. Thus

$$b_{ijk\ell}-b_{ij\ell k}=\tfrac12(s_{ik}-s_{i\ell})t^2+O(t^3).$$

The leading radius is $|s_{ij}|t+O(t^2)$. The signed projection of the gradient depends only on the record differences. Integrating its first term gives $-i\eta t^4\sum\chi_{ijk\ell}|s_{ij}|s_{ik}/192$. The sum over all permutations is $-8+4\epsilon$. Rows other than 1 contribute $-2$ each and row 1 contributes $-2+4\epsilon$.

In contrast, the common gradient begins with $-i s_{ij}|s_{ij}|t^2$ on each record. The resulting boundary correction is $-s_{ij}|s_{ij}|t^3/3$. Applying $MR$, using $v^T M=-v^T$ and integrating once more gives $-it^4\sum v_{ij}s_{ij}|s_{ij}|/36$. The edge sum is $(1+2\epsilon)^2-1-(2\epsilon)^2=4\epsilon$. Both expansions hold at zero entries of $s$ as well, since their radii are then $O(t^2)$.

## 5. Reproduction and interpretation

The [standalone check](check.py) reconstructs the two generators and integrates the full 60-component dynamics without feeding either diagnostic into the equations. Run `python -B native/check.py` from the study root with NumPy and SciPy. See [all 12 settings](results.txt). The optional `--upstream /path/to/research` compares both matrices, the permutation signs and triangle exactly against a checkout with the gravity package dependencies. The reconstruction was checked against the upstream files. The last two output columns extrapolate the imaginary coefficients from times 0.005 and 0.01.

| Tip offset ε | Sensitivity η | Absolute α at 0.32 | Absolute cB at 0.32 | Absolute cA at 0.32 |
|---:|---:|---:|---:|---:|
| 0 | 0 | < 1e−15 | < 1e−15 | < 1e−15 |
| 0 | 1 | 0.000458619 | < 1e−15 | < 1e−15 |
| 0.25 | 0 | < 1e−15 | 0.000384560 | 0.0000239917 |
| 0.25 | 1 | 0.000431169 | 0.000383231 | 0.0000239293 |

The two fourth-order coefficients respond differently to tip selection and contact sensitivity. A nonzero triangle alone cannot diagnose the signed source. The next physical test is to derive a tip-selecting interaction or preparation independently, then vary the selected tip and measure the signed amplitude, triangle component and bond currents separately. A physical conversion law would have to predict the relative phase and scale as well as which triangle appears.
