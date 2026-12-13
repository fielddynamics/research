# Four directional reads on the octahedral core

**Hypothesis.** The twelve edge labels of the octahedral core might contain a natural rule for selecting four ports. A change in the resonance between corners and core might reverse the selected quartet while preserving internal circulation.

**Finding.** In the 15-site vortex model a coordinate-axis circular winding selects exactly one positive corner-current sum per TetA corner. Its four labels form a spanning balanced quartet. Four other labels carry the opposite sign. The remaining four sums vanish on the edges that carry the direct equatorial circulation. A two-step change in the core site energy swaps the signed quartets with no change in the final site populations or equatorial currents.

**Limit.** These are internal currents in one field. Counting only positive reads as active is an extra rule. No boundary in this calculation physically disconnects eight contacts. The imposed pulse demonstrates a possible switch. Its generation by binding remains open.

[Diagram (PDF)](core-ports.pdf) · [72 edge records](channels.csv) · [Exact checks](verify.py) · [Pulse calculation](pulse.py) · [Verification log](checks.txt)

![Cube, two tetrahedra, shared core and the two sign patterns](core-ports.png)

## 1. One geometry, three different measurements

Use the graph in [Vortices of the Stellated Octahedron](../../../../proofs/vortices-of-the-stellated-octahedron/) and the actual matrix-entry convention of [BBP core test 54](../../../nuclear/shell-closure-lab/test-54-bbp-core/). There is one Field Origin, six octahedron vertices and eight cube corners. Take

$$
s_0=(1,1,1),\quad s_1=(1,-1,-1),\quad
s_2=(-1,1,-1),\quad s_3=(-1,-1,1).
$$

The TetA corners are $s_i$ and the TetB corners are $-s_i$. The convex tetrahedra intersect in $|x|+|y|+|z|\le1$. Each pair $A_i,B_j$ with $i\ne j$ shares two adjacent core vertices $f,g$ among $\pm e_x,\pm e_y,\pm e_z$. For example $A_0,B_2$ share $+x,+z$. Define

$$
d_{ij}=f+g=(s_i-s_j)/2 .
$$

The twelve different $d_{ij}$ point toward the twelve edge midpoints, which are $d_{ij}/2$. These directions agree with the contact offsets in [four-port packing](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/FOUR_PORT_PACKING.md). An edge label is internal here. No neighbouring cubes or transport links have been added.

Keep three measurements separate.

1. The **corner read** for $(i,j)$ adds the two currents from $A_i$ to $f$ and $g$. Each physical corner bond appears in two such sums. Adding all the reads as independent fluxes would double count those bonds.
2. The **direct core current** is the current along the bond from $f$ to $g$.
3. The [optical four-port model](https://github.com/fielddynamics/research/blob/main/research/hadamard-null-cone-vortex-flywheel/OPTICAL_FOUR_PORT_RESONATOR.md) uses four symmetric combinations and eight zero-sum modes of twelve amplitudes. Its rank statement is a separate result. The orthogonality of those combinations does not prove an individual contact is switched off.

## 2. A signed comparison that selects four labels

For a complex polarization $b=x+iy$ with real vectors $x,y$, the Hadamard corner signal is $u_i=s_i\cdot b$. Use $c_\pm=(1\pm i)/2$ from the BBP endpoint. Direct expansion gives

$$
\frac{|c_+u_i+c_-u_j|^2-|c_-u_i+c_+u_j|^2}{2}
=\operatorname{Im}(\bar u_i u_j)
=(s_i\times s_j)\cdot(x\times y)=C_{ij}.
$$

The BBP identity expresses a phase-sensitive measurement. It does not dynamically impose a quarter-turn. With $b=(1,i,0)$, proportional to Test 54's $r_z$, the four samples are $1+i,1-i,-1+i,-1-i$. Each corner has exactly one partner with relative phase $+i$, one with $-i$, and one with $-1$. Their scores are $+2,-2,0$. The positive pairing follows

$$
0\longrightarrow2\longrightarrow3\longrightarrow1\longrightarrow0 .
$$

The negative pairing follows the inverse permutation. These arrows describe a pairing of labels. A time sequence of port firings has not been assumed. The winding is already present in the state. A standing wave has $C=0$ throughout.

**Why only six spanning patterns?** Choosing one label $(i,\pi(i))$ per TetA corner gives $3^4=81$ choices. Balance demands $\sum_i s_{\pi(i)}=0$. The sole linear dependence among the four $s_j$ is their sum, hence every TetB corner must appear once. The nine fixed-point-free permutations consist of three double transpositions and six four-cycles. The former select opposite pairs in a plane. The latter span three dimensions. Exhaustive enumeration of all 495 four-element subsets also gives exactly these six balanced spanning sets.

For a positive circular winding about coordinate axis $n$ the selected cycle satisfies

$$
\frac18\sum_i s_i\times s_{\pi(i)}=n,\qquad
\frac12\sum_i d_{i,\pi(i)}d_{i,\pi(i)}^\top=I+nn^\top .
$$

Checking one cycle and rotating or conjugating it gives all six $n=\pm e_k$. The first identity gives the signed axis as an axial vector. The second recovers the anisotropy of the four-contact packing. This quartet of edge directions does not form a regular tetrahedron.

**Axis dependence.** With $n=x\times y$, the six unordered scores are, up to signs, twice $n_x\pm n_y$, $n_y\pm n_z$, $n_z\pm n_x$. Each nonzero unordered score gives one positive ordered score. Exactly four positive scores require two of the six expressions to vanish. For nonzero $n$, this happens precisely on a coordinate axis. Two vanishing expressions involving different coordinate pairs force a third equality. A body diagonal gives three positive scores, a generic axis gives six. Axis-aligned elliptical polarization also gives four even when the phase spacings differ from quarter-turns. Geometry alone selects no preferred axis.

## 3. The same score appears in the actual currents

Write $h$ for the signed matrix entry along a core edge and $g_A,g_B$ for the signed entries from a corner to each adjacent core vertex. The original vortex paper uses a minus sign before its hopping parameters. Here we use the entries themselves throughout. For energy $E\ne\epsilon_A,\epsilon_B$ the stationary vector of Test 54 has

$$
\psi_O=0,\quad \psi_f=f\cdot b,\quad
\psi_{A_i}=\frac{g_A u_i}{E-\epsilon_A},\quad
\psi_{B_j}=-\frac{g_B u_j}{E-\epsilon_B},\qquad
E-D_f=2\left(\frac{g_A^2}{E-\epsilon_A}+\frac{g_B^2}{E-\epsilon_B}\right).
$$

The graph has 50 bonds including all 14 Origin bonds. The eigenvector equations hold for arbitrary common Origin couplings within each family. Use the proof's current convention $J_{a\to b}=2\operatorname{Im}(\bar\psi_b H_{ba}\psi_a)$. Since $\psi_f+\psi_g=(u_i-u_j)/2$, summing the two corner bonds gives

$$
J^A_{ij}=\frac{g_A^2}{E-\epsilon_A}C_{ij},\qquad
J^B_{ij}=-\frac{g_B^2}{E-\epsilon_B}C_{ij}.
$$

The two reads have opposite signs when the denominators have the same sign and the couplings are nonzero. The direct current is instead

$$
J_{f\to g}=-2h(f\times g)\cdot(x\times y).
$$

For the $+z$ example, the four edges joining the equatorial vertices have zero summed corner read but nonzero direct current if $h\ne0$. The eight inclined edges have zero direct current and split into four positive and four negative corner reads. Every stationary corner has zero net outflow. This is compatible with circulation. No material source or drain is present.

## 4. Can the graph reverse the quartet?

There are two ways to reverse the signed corner sums. Complex conjugation changes the winding, reversing the direct current too. A relative sign change between all corner amplitudes and the core amplitudes reverses only the corner bonds. The second operation preserves the winding axis and every site intensity. The following test realizes it by changing a single uniform energy in the existing graph.

Take $g_A=g_B=1$, $\epsilon_A=\epsilon_B=0$ and baseline $D_f=0$. Fix $b=(1,i,0)$. In the two-component state $(a,c)$ write the core values as $a(f\cdot b)$ and the corner values as $c(q\cdot b)/2$ for either family of corners $q$. The Origin remains zero. Substitution into all 15 equations gives the exact block

$$
i\frac{d}{dt}\binom a c=
\begin{pmatrix}D_f(t)&2\\2&0\end{pmatrix}\binom a c.
$$

The initial and final eigenvectors at baseline are $(1,1)$ and $(1,-1)$ with eigenvalues $+2$ and $-2$. The corresponding 15-component vectors have squared norm 8 before normalization. Set $D_f=+4$ and then $-4$, each for $\tau=\pi/(4\sqrt2)$, and finally restore zero. Removing the two cancelling scalar phases, the exact propagator is

$$
U=-\frac{(\sigma_x-\sigma_z)(\sigma_x+\sigma_z)}{2}
=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
$$

The first pulse puts the entire norm on the core. The second brings the corner amplitudes back with opposite sign. In particular the initial and final occupations of both corner families match. For the normalized numerical test with $h=1/2$, each positive read changes from $+1/8$ to $-1/8$ and vice versa. The direct equatorial currents stay fixed at the endpoints. For the stated phase convention the total right-handed circulation across a half-plane about $+z$ changes from $(-2-2h)/8$ to $(2-2h)/8$. Thus total circulation reverses for $|h|<1$ despite an unchanged direct core contribution. Three separate cuts give the same result. The sign change of the corner reads holds for any $h$.

**Checks and limits.** Full 15-site matrix exponentiation agrees with the target to within $7\times10^{-16}$ in norm. After release the target is stationary. It is not an attracting state. At 90% and 110% of the specified pulse durations the target squared overlap is about 0.952. At twice the durations the initial state returns up to phase. The exact switch uses normalized external work $-4$ in graph energy units. An actuator must absorb that energy. The change in site energies is imposed, and the Origin stays unexcited throughout. This is neither spontaneous binding nor a derivation of a mass, charge or MeV scale.

## 5. Does this also open and close physical ports?

At either endpoint let $W$ have one column per edge, placing equal amplitude on its two vertices, normalized by $1/\sqrt2$. These twelve probes span six core coordinates. Apply the same small probe on top of either stationary state and subtract the unperturbed amplitude. For any fixed linear injection and read the state cancels exactly. For this reciprocal choice the response is

$$
\frac{W^\top[e^{-iHt}(\psi+\eta Wv)-e^{-iHt}\psi]}{\eta}=W^\top e^{-iHt}Wv .
$$

The response matrix is symmetric and all twelve diagonal entries agree by tetrahedral symmetry. The script probes all twelve labels at three times and two amplitudes for both states. This tests incremental amplitude, not background interference in an intensity detector. The signed patterns are distinguishable in the currents, while the linear graph alone supplies no state-dependent switch in transmission. A physical four-open/eight-closed claim would need an independently justified interaction or boundary law that changes the probe response.

## Reproduce

Run from this folder with Python 3, SymPy, NumPy, SciPy and Matplotlib.

    python verify.py
    python pulse.py
    python plot.py

The first script verifies the geometry, arbitrary-polarization current identities and six coordinate-axis cases. The second checks the exact two-state reduction and the full graph. The third renders the original coordinates and calculated signs. This is a local model study, separate from the formal vortex proof.
