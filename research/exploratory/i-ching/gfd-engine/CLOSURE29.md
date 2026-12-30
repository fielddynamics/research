# When does a GFD field close?

**A field has a stationary shape exactly when the full native force rotates every populated component at one common rate and leaves every empty component empty.** This includes the two tetrahedra, the shared Origin and every active interface. A vortex can pass. A field with constant power on every tile can fail.

This is a precise interpretation of *settled field closure* for the current engine. Enclosing a volume, accounting for all flux, repeating after a cycle, and recording independent information are different requirements in the research. The equations let us test which of them imply the others. They do not uniquely select a physical meaning for the word closure.

## One scalar computed from the field

Use the autonomous [GFD model](MODEL.md) with fixed geometry and no drive. A resolved cell has four faces with sixteen subchannels each. Its 64 addresses carry two chamber amplitudes each, plus a shared scalar and three spatial Origin amplitudes. For $N$ cells, $z\in\mathbb C^{132N}$. Let $P=z^\dagger z>0$ and

$$
i\dot z=F(z)=Hz+N_g(z),\qquad H=H^\dagger .
$$

Here $H$ includes the active links. On each contact pair $e=(i,j)$ the nonlinear shift on both entries is $g r_e/(1-r_e)$, where $2r_e^2=|z_i|^2+|z_j|^2$ and $0\le r_e<1$. Unpaired coordinates have no shift. The linear case $g=0$ omits the contact term. All rates use model time.

Removing a shared phase leaves the shape $\Pi=zz^\dagger/P$. It records every normalized power on the diagonal and all pair coherences off the diagonal. Power is conserved since $z^\dagger F$ is real. The following conditions are equivalent.

1. $\Pi$ stays constant.
2. $F(z)=\mu z$ for a single real $\mu$.
3. $z_i F_j-z_j F_i=0$ for every $i<j$.
4. The field is a critical point of the native energy at fixed $P$.

To see this, differentiate $\Pi$ to obtain $-i(Fz^\dagger-zF^\dagger)/P$. If this vanishes, multiply on the right by $z$. Conversely the force is covariant under a common phase, so condition 2 gives the exact solution $e^{-i\mu t}z$ by uniqueness. For condition 3 choose any nonzero pivot $z_i$ and solve for each $F_j$. The multiplier is real because $z^\dagger F$ is real. Finally the energy differential is $2\operatorname{Re}(F^\dagger dz)$, so the multiplier equation is constrained stationarity. A minimum requires a separate test.

The best rate and the speed of change of shape satisfy

$$
\mu_*=\frac{\operatorname{Re}(z^\dagger F)}{P},\qquad
\rho^2=\min_{\mu\in\mathbb R}\frac{\|F-\mu z\|^2}{P}
=\frac{\sum_{i<j}|z_iF_j-z_jF_i|^2}{P^2}
=\frac{\|\dot\Pi\|_F^2}{2}.
$$

Expanding the squares gives each equality. **Exact closure is $\rho=0$.** This is an exterior product of two vectors, the field and its force. It does not require 21 independent launches. The engine computes the residual directly in linear time after evaluating the force. The independent reference constructs every minor and the projector derivative.

A polynomial formulation is available. For each paired coordinate $i$ impose

$$
(1-r_e)((Hz)_i-\mu z_i)+g r_e z_i=0,\qquad
2r_e^2=|z_i|^2+|z_j|^2 .
$$

Use real and imaginary parts, the original radius inequalities and the unshifted equation elsewhere. The inequalities exclude extraneous roots from clearing denominators. The zero field is an equilibrium with undefined normalized shape.

## What fails when a field moves?

For $p_i=|z_i|^2>0$, set $b_i=\operatorname{Im}(\bar z_i F_i)=\dot p_i/2$ and $\omega_i=\operatorname{Re}(\bar z_i F_i)/p_i$. Resolve the residual parallel and perpendicular to each occupied complex amplitude. Then

$$
P\rho^2=\sum_{p_i>0}\frac{b_i^2}{p_i}
+\sum_{p_i>0}p_i(\omega_i-\mu_*)^2
+\sum_{p_i=0}|F_i|^2 .
$$

| Contribution in JSON | Physical question in the model |
| --- | --- |
| balance | Do incoming and outgoing currents balance at each occupied coordinate? |
| phase | Do the occupied coordinates share a rotation rate? |
| empty | Is the force trying to populate an empty coordinate? |

The three stored terms include division by $P$. Their sum is the squared speed, called defect. Zero net flow at every coordinate allows directed circulation. An empty chamber can receive amplitude even with zero initial power derivative. A small numerical speed describes this instant only.

## From six lines and Yang Hui to the two tetrahedra

The [I Ching and Chinese Pascal synthesis](https://github.com/fielddynamics/research/tree/e686fecbb87e65bce987c3232f1fdd295163cbb7/research/exploratory/i-ching/pascal-synthesis) provides a reversible address map. Read each trigram bottom first. Pair corresponding lower and upper bits as $2a_r+b_r$ to get digits $(c,u,k)$. The tile is $(f,c,u)$ with $f=c\oplus u\oplus k$. The four reflected odd-entry tests in Yang Hui's triangle count missing digits. Exactly one hit selects 24 distinct-digit words with maximal multinomial weight 105. The orientation convention gives $\chi=\varepsilon_{cukf}$ on that shell and zero elsewhere. See the [address proof](UNIFICATION.md). This is a modern encoding.

The same parity rule supplies the change of basis. For bit masks let $Z_{ij}=[j\subseteq i]$ be Pascal parity. For the Walsh matrix $W$ we have

$$
(Z\operatorname{diag}((-2)^{|j|})Z^T)_{ab}
=\sum_{j\subseteq a\cap b}(-2)^{|j|}
=(-1)^{|a\cap b|}=W_{ab}.
$$

Here $|j|$ counts set bits. For two bits write $W=[\mathbf1,T]$ up to ordering. The four rows $T_i$ are tetrahedral signs with $TT^T=4I-J$ and $T^TT=4I$. This one identity gives both a wall test and an exact recursive read.

**Walls.** In the [field closure construction](https://github.com/fielddynamics/research/blob/main/research/field-closure/README.md), choose inward normals $n_i=s_i T_i$ for signs $s_i=\pm1$ and equal positive supports, scaled so $n_i\cdot x\ge-1$. For $d=\sum_i n_i$, each $n_i\cdot d=4-s_i\sum_j s_j$. All mixed choices admit the escape ray $x=td$ for $t\ge0$. For equal signs, the four projections sum to zero and each is at least $-1$, so all are bounded above by 3. The normals span space, hence the region is bounded. These two choices give the dual tetrahedra in the stellated octahedron. The proof reflects the normals with supports held positive. Flipping the inequality on four fixed affine planes would change the offsets too.

**Recursive read.** Evaluate the complete residual $R=F-\mu_*z$ first. For each group of four child residuals $r_i$ form

$$
s=\tfrac12\sum_i r_i,\qquad v=\tfrac12\sum_i T_i r_i,\qquad
\sum_i|r_i|^2=|s|^2+\|v\|^2.
$$

Pass $s$ upward and retain $v$ at that node. In each chamber the 16 bottom groups, four intermediate groups and one top group give $48+12+3$ contrasts plus one root. At every cell, require **all contrasts, both roots and the four Origin residuals to vanish for the same rate**. Orthogonality makes this necessary and sufficient. The five output grades sum to $\rho^2$. A register retaining only the roots loses the contrasts. The 21 internal nodes each carry three contrasts. Their count alone cannot identify the 21 receiver directions of the determinant study.

The actual Origin equation also contains a Hadamard map. With base sums $b_f^X=\sum_u z^X_{ffu}$ and $D=\operatorname{diag}(1,-1,-1,-1)$ it reads $F_O=-(DW^Tb^A+W^Tb^B)/2$. This measures four combinations of eight sums. It leaves the two chambers independent. A full change of basis must transform the contact selectors with the field.

## An exact experiment that distinguishes return from closure

Take $X=(\chi,\chi,0_4)$, $h=[f=c](1+2[f=u])$ and $Y=(h,-h,0_4)$. In the isolated cell at zero depth penalty, $HX=X$ and $HY=2Y$. Their supports are disjoint and only $X$ touches contacts. Their squared norms are 48 and 96. Prepare $z=a(X+e^{i\phi}Y/\sqrt2)$ at unit contact strength. The two sectors carry equal power, with rates $1/(1-a)$ and $2$. Thus $\rho=|1/(1-a)-2|/2$.

| Preparation | Total power | Shape speed | Exact consequence |
| --- | ---: | ---: | --- |
| $a=1/4$ | 6 | $1/3$ | Orthogonal to launch at $3\pi/2$, returns at $3\pi$ |
| $a=1/2$ | 24 | 0 | Common rate 2 for every initial relative phase |

Every coordinate keeps its power in both runs. At the second amplitude, $\phi=\pi/2$ sustains internal currents. The linear TIME vortex separately carries a directed loop current about 0.130285 at fixed shape. Closure permits both handednesses. The amplitude selection applies within this family and changes the total power.

## What the six investigations established

| Investigation | Result |
| --- | --- |
| [Dual tetrahedron](DUAL29.md) | Inversion splits the isolated cell into 65 even and 67 odd coordinates. The common-rate test detects motion hidden from every power measurement. |
| [Hadamard read](READ29.md) | Two states of equal power have identical 46-component reads and projected forces. Their full squared residuals at the only possible rate 5 are zero and $128/5$. |
| [Interface](SETTLE29.md) | Joining two isolated solutions can give speed $1/3$. At the same power, a periodic pair closes at amplitude ratio $9/8$ with a growing perturbation of rate about 0.79446. |
| [Registration](REGISTER29.md) | Two numerical sets of stationary trials have ranks 21 and 20 with identical parent, Origin and occupation histories. Directed currents distinguish them. |
| [TIME](CLOCK29.md) | A projected record can repeat while the full field has no exact period. The 332-step coverage of the supplied octal π sequence depends on digit order. |
| [Action and gravity](WORK29.md) | At equal power two stationary branches give opposite responses to an imposed link gradient, even with positive axial curvature. This prescription fails universality. |

For the periodic pair the exact signed amplitudes are $(a,9a/8,9a/8,a)$ with $a=(155-\sqrt{9913})/126$. This is a prepared solution. The autonomous equations have unique trajectories in the regular domain. If a trajectory reached an exact stationary ray at a finite time, backward uniqueness would put it on that ray already. The residual measures compatibility. A mechanism for relaxation, a clock for completing a read, and a gravitational field equation remain separate research questions.

## How much must a neighbor report?

For a fixed candidate $x$ and rate $\mu$, a neighbor $y$ enters the local equation through the link matrix $C$ as $F_A(x)+Cy-\mu x$. A record $L(y)$ suffices to reconstruct this local residual exactly if and only if

$$
L(y_1)=L(y_2)\quad\Longrightarrow\quad C(y_1-y_2)=0.
$$

For linear reads on the full space this is $\ker L\subseteq\ker C$, or $C=BL$ for some decoder $B$. The reverse link has its own equation with $C^\dagger$. This implements the [read, settle and register criterion](https://github.com/fielddynamics/research/blob/98013234489e4c24342d0beb82bc2d918c93041a/research/g_from_topology/updated-research/NECESSITY_OF_READ_SETTLE_REGISTER.md). It concerns instantaneous force evaluation. An autonomous reduced evolution for a moving field requires $LF(z_1)=LF(z_2)$ whenever $Lz_1=Lz_2$ for a linear read $L$. That further condition follows by differentiating the read and asking whether its derivative is single valued.

## Reproduction and limits

Open **GFD-Field-Closure.html** to run six preparations. In **Hadamard-Field-Lab.html**, choose **Experiments → Field closure → Current lab state** for a copy of the active field. Inspect the per-coordinate contributions or export JSON. The viewer labels speed below $10^{-9}$ numerically stationary. The theorem uses exact zero.

Run these commands in the source directory with the dependencies in the README.

    export OPENBLAS_NUM_THREADS=1
    python -B closure29_data.py
    python -B team29_data.py
    node closure29_test.js
    python -B bundle.py
    python -B closure29_browser_test.py
    node experiments.js field29 1 --csv
    node experiments.js --check

The reference checks both directions of the integer tree identity, all wall masks, dense forces, exterior minors and projector derivatives. The six studies cross-check overlapping preparations. The JavaScript tests compare actual engine states, guard the capacity domain and verify that inspection preserves the session. Evidence includes numerical tests as well as algebraic proofs. The stationary-ray criterion uses the [native action](https://github.com/fielddynamics/research/blob/main/research/unified-closure-action/unification/UNIFIED_CLOSURE_ACTION.md) under fixed model parameters. No weighting of the 64 addresses, prescribed digit sequence, gravitational constant or update clock was added to the force.
