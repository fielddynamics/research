# Hexagram coordinates for the TetB chamber

**Research synthesis · Finite geometry and discrete dynamics · 12 December 2026**

[Illustrated HTML with interactive atlas](synthesis.html) · [Atlas only](atlas.html) · [Coordinates](coordinates.csv) · [Python verifier](verify.py)

The 64 hexagrams can label the 64 cells of a depth-three Sierpiński tetrahedron in many ways. The useful feature of the construction below is that it preserves the threefold hexagram operation as a rigid rotation. It also gives an independent geometric test of the **shared zone** defined in the I Ching research.

**Main result.** The 40 addresses in the threefold shared zone occupy exactly the four outer radial shells. The other 24 cells form the innermost shell, and each touches exactly one other cell at a junction inside the chamber. On rotation orbits, pairing by these contacts and pairing by trigram exchange both give rank 17 after removing the common mode. Their intersection has rank 16. A single contrast distinguishes the two proposals.

The octal π walk supplies a separate test. It reaches all 64 addresses, yet only 14 of its 331 moves between addresses follow chamber contacts. We can explain most of that restriction from the rule for overlapping trigrams alone.

## 1. From six lines to a point

Follow the [hexagram closure convention](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/HEXAGRAMS_AND_THE_CLOSURE_READ.md). Yin is 0 and yang is 1. Read each trigram from bottom to top with respective weights 4, 2 and 1. The lower trigram gives $a$ and the upper gives $b$. The pair $(a,b)$ specifies the line pattern independently of its King Wen number.

| Value | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|---|
| Trigram | Earth | Mountain | Water | Wind | Thunder | Fire | Lake | Heaven |
| Bits | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |

Pair lines $(1,4)$, $(2,5)$ and $(3,6)$. For each pair set $d_i=2a_i+b_i$. Assign the bottom pair to the largest subdivision and the top pair to the smallest. This scale ordering, the corner labels and the unit of length are conventions. Swapping them can change which addresses are neighbors.

| Lower and upper bits | Digit | TetB corner |
|---|---:|---|
| 00 | 0 | $(1,1,1)$ |
| 01 | 1 | $(1,-1,-1)$ |
| 10 | 2 | $(-1,1,-1)$ |
| 11 | 3 | $(-1,-1,1)$ |

At each corner $v_i$, the map $F_i(p)=(p+v_i)/2$ gives a half-size tetrahedron. The cell with address $d_1d_2d_3$ is the image of the whole chamber under $F_{d_1}\circ F_{d_2}\circ F_{d_3}$. Its center is the image of the origin.

$$
p(a,b)=\frac{4v_{d_1}+2v_{d_2}+v_{d_3}}8
=\frac18\big(7-2a,\;7-2b,\;7-2(a\oplus b)\big).
$$

**Derivation.** At each scale the first two signs are $1-2a_i$ and $1-2b_i$. Their product is the third sign, $1-2(a_i\oplus b_i)$. Summing with weights 4, 2, 1 gives the formula. The inverse recovers $a=(7-8x)/2$ and $b=(7-8y)/2$. The third coordinate checks consistency. Thus the mapping is injective and exhausts all $4^3$ terminal cells.

![The orange corner sequence follows address 301 through three levels.](figures/recursion.svg)

**Worked example.** Thunder below Fire means $(a,b)=(4,5)$. Its bit strings 100 and 101 give 11, 00 and 01, hence address **301**. The center is $(-1,-3,5)/8$. Changing to Fire below Thunder gives **302** at $(-3,-1,5)/8$. The two tetrahedra share a buried vertex. This pair appears again at π steps 304 and 305.

The drawing represents a recursive address geometry. [Proof 23](https://github.com/fielddynamics/research/tree/main/proofs/recursive-triforce-closure) uses a midpoint lattice with maximal complete dyadic depth two. Only 34 of the 130 distinct vertices here belong to that lattice. The third level and its internal junctions require an additional assumption if interpreted as literal spatial structure.

## 2. Why the threefold read becomes a rotation

Write $R(a,b)=(b,a\oplus b)$. The last coordinate after one application uses $b\oplus(a\oplus b)=a$, so

$$
p(R(a,b))=(y,z,x).
$$

This cyclic permutation is an orthogonal transformation of determinant +1 with trace zero. It fixes the line in direction $(1,1,1)$ and rotates the perpendicular plane by a third of a turn. It permutes the four corners and preserves every contact, including whether the shared point lies inside the chamber. The verifier checks all 126 contacts.

Only $(0,0)$ is fixed among the 64 addresses. Its word **000** has center $(7,7,7)/8$, distinct from the spatial origin. The remaining 63 addresses form 21 triples. For a word whose last nonzero digit is in position $j$, the earlier $j-1$ digits are free and there are three choices for the nonzero digit. Division by the orbit size gives $4^{j-1}$ orbits. The three counts are **1, 4 and 16**.

There are also $1+4+16$ parent tetrahedra subdivided in the construction, each leaving one octahedral gap. The orbit count concerns equivalence classes of cells. The gap count concerns parent regions. Their equality follows from the same fourfold branching. Assigning a particular orbit to a particular gap would require an extra rule.

The alternative operation of cycling the three line positions within both trigrams fixes four addresses. It gives 24 invariant coordinates including the common direction. This differs from the 22 coordinates for $R$. The embedding realizes $R$ geometrically without identifying which operation a physical system performs.

## 3. The five shells and the twelve buried contacts

Write $r=\lVert p\rVert$ and use square brackets for indicators. Equal corners have dot product 3 and distinct corners have dot product −1. Expanding the center formula gives

$$
64r^2=35+64[d_1=d_2]+32[d_1=d_3]+16[d_2=d_3].
$$

The three squared coefficients contribute $3(16+4+1)=63$. The distinct-corner cross terms contribute $-2(8+4+2)=-28$. Each equality raises its dot product by four. Two equalities force the third, leaving exactly five cases.

| $64r^2$ | Digit condition | Cells | Three-member orbits | Fixed cells |
|---:|---|---:|---:|---:|
| 35 | All different | 24 | 8 | 0 |
| 51 | Only the last two equal | 12 | 4 | 0 |
| 67 | Only the first and last equal | 12 | 4 | 0 |
| 99 | Only the first two equal | 12 | 4 | 0 |
| 147 | All equal | 4 | 1 | 1 |

![Rows and columns index trigrams. Each entry gives the three-digit address, colored by squared radius.](figures/shells.svg)

**Contact criterion.** The four vertices of a cell are its center plus $v_j/8$ for $j=0,1,2,3$. Siblings $ijk$ and $ij\ell$ with $k\ne\ell$ meet at the point whose barycentric coordinates in the original tetrahedron are

$$
\frac{4e_i+2e_j+e_k+e_\ell}{8},
$$

where $e_i$ is the unit vector for corner $i$. The contact is interior precisely when all four coordinates are positive. That requires four different labels. Contacts between earlier branches involve at most three labels, so they lie on the exterior.

Every word with three different digits has exactly one missing digit. Replacing its last digit by the missing digit finds its unique buried partner. Thus the $4\cdot3\cdot2=24$ innermost cells are the endpoints of **12 disjoint buried contacts**. Each individual cell still touches at least one exterior face because a three-digit word omits at least one corner. A buried contact and a buried cell are different conditions.

For the full count, each parent adds six contacts between its four children. The recursion $E_d=4E_{d-1}+6$, with $E_0=0$, gives $E_3=126$. Of these, 114 are exterior. The verifier independently reconstructs the shared vertices and compares every edge with the [Test 20 table](contacts.csv).

## 4. An exact geometric test of the shared zone

The [shared-zone study](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/SHARED_ZONE_HEXAGRAM_READ.md) marks the binary axis $u=111_2=7$. Let $L=\{0,7\}$. The initial equal-or-opposite read selects $a\oplus b\in L$. Its union with its two rotations is

$$
U=\{(a,b): a\in L\ \mathrm{or}\ b\in L\ \mathrm{or}\ a\oplus b\in L\}.
$$

**Claim.** Membership in $U$ is equivalent to a repeated address digit, hence to $64r^2>35$.

**Proof.** The three corresponding line pairs are three points of the four-point binary plane. The three nonzero linear functions on that plane are the first bit, the second bit and their XOR. A constant value of any of these functions restricts the pairs to a two-point line, forcing a repetition. Conversely, if there are at most two different pairs, they lie on a line. One of the three functions is constant there. The corresponding trigram is either 000 or 111. This proves both directions.

The shared zone therefore equals the four outer shells **address by address**. On $R$-invariant functions it contributes the fixed address and 13 triples. The excluded inner shell contributes eight triples. This geometric description uses the marked axis 111 and the stated encoding.

## 5. Two rank-17 constructions disagree

A scalar amplitude invariant under $R$ has 22 free values. Let $Q$ retain the 14 orbit coordinates on $U$. To follow the [common-mode proof](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/COMMON_MODE_AND_SHARED_ZONE_PROOF.md), remove the common line spanned by

$$
f(a,b)=[a=0]+[b=0]+[a=b].
$$

This vector has squared norm 30 in the 64-address counting metric and is supported entirely on $U$. With $F=ff^T/30$ restricted to the invariant space, $Q-F$ has rank 13 and $I-F$ has rank 21. Removing this line differs from deleting the fixed cell or subtracting a uniform mean.

There are two natural ways to retain four additional inner coordinates.

- **Exchange $J$** swaps the lower and upper trigrams. It sends each rotation orbit to another orbit because $JRJ=R^{-1}$.
- **Contact $B$** sends each inner cell to its unique buried partner. It commutes with the rotation because rotation preserves the contact matching.

Extend each inner action by the identity on the outer coordinates for this comparison. On the inner eight orbits each is a fixed-point-free involution. Keeping equal amplitudes within each of the four pairs gives

$$
P_M=Q-F+(I-Q)\frac{I+M}{2},\qquad M\in\{J,B\}.
$$

Each projector has rank $13+4=17$. In the following figure each label denotes the lexicographically smallest word in a **rotation orbit**. A line between two labels connects the orbits. Some representatives need to be rotated to recover the actual contacting cells.

![Exchange and contact have two identical pairs. On the other four orbits, exchange pairs horizontally and contact pairs vertically.](figures/pairings.svg)

The first two pairs coincide. For the other four, exchange requires equality along the rows of the square and contact requires equality along its columns. Imposing both makes all four values equal. The joint inner dimension is therefore $1+1+1=3$, and

$$
\dim(\mathrm{im}\,P_J\cap\mathrm{im}\,P_B)=13+3=16.
$$

**A discriminating input.** In the order $(120,130,123,132)$ assign $(1,1,-1,-1)$ to the four orbits and zero elsewhere. Exchange preserves this pattern while contact averaging removes it. The pattern $(1,-1,1,-1)$ reverses the outcome. These vectors give a direct test for a future chamber operator. Agreement on the count 17 alone cannot choose the operator.

This also explains the polynomial $f(4,s)=17+4s$ in this finite model. On the 21-dimensional space the restricted involution is even on 17 dimensions and odd on four. The trace of the operator that acts by 1 on the even part and by $s$ on the odd part is $17+4s$. The two constructions have identical traces at $s=-1,0,1$ despite different responses. This argument supplies no physical attenuation or coupling strength.

## 6. What the octal π walk can reach

The [three-sweep ledger](https://github.com/fielddynamics/research/tree/main/research/3%20sweep%20understanding) starts with the integer octal digit $v_0=3$. For fractional digits $q_n$ of $\pi$, define

$$
v_n=(v_{n-1}+q_n)\bmod 8,\qquad h_n=(v_{n-1},v_n).
$$

Addition here carries between bits. The rotation uses XOR. The verifier bounds the positive tail of the BBP series with rational arithmetic and confirms that the upper and lower bounds yield the same first 332 fractional octal digits. The first pair is $(3,4)$, word 122. The last new pair is $(3,2)$, word 032, at step 332.

**Why the walk skips most contacts.** Two successive addresses have the form $(a,b)$ and $(b,c)$. At each digit the upper bit of the first word must equal the lower bit of the second. Any unchanged digit must therefore be 0 or 3. In a buried contact the two unchanged digits differ, leaving only the prefixes 03 and 30. The changing digit then switches between 1 and 2. The only possible buried steps are **031 ↔ 032** and **301 ↔ 302**. This restriction holds for any sequence of octal increments.

For the full count, cells first differing in position $j$ meet when the two different digits are followed on each side by repetitions of the other digit. This follows by descending to the unique common corner. At $j=3$, each of four allowed prefixes has five reachable unordered digit pairs, all except 0 with 3. At $j=1,2$ both orders of the differing digits must satisfy the bit condition within a single step. Only 1 and 2 can do so, with one possible prefix at $j=1$ and two at $j=2$. The total is $20+1+2=23$ of 126 contacts. Enumeration of all $8^3=512$ trigram triples checks the count.

The first 332 recorded addresses give 331 moves. There are 13 exterior contact moves, one buried contact move, four stays and 313 other moves. Repetition leaves 12 distinct contacts traversed. The buried crossing is **301 → 302**, at steps **304 → 305**. The walk agrees with the operation $R$ on 36 moves. No spatial propagation law follows from the ordering.

![The three cumulative counts reach 21 at steps 156, 192 and 332. The lower marks show moves along contacts.](figures/walk.svg)

### The meaning of 13, 17 and 21 in time

Bank $j$ counts nontrivial orbits for which at least $j$ different members have appeared. The three banks overlap. Their completion times give three useful snapshots.

| Step | Addresses seen | Bank 1 | Bank 2 | Bank 3 | Complete outer | Complete inner |
|---:|---:|---:|---:|---:|---:|---:|
| 156 | 54 | 21 | 19 | 13 | 7 | 6 |
| 192 | 60 | 21 | 21 | 17 | 11 | 6 |
| 332 | 64 | 21 | 21 | 21 | 13 | 8 |

At step 156 the 13 completed triples include six inner triples. The geometric outer set contains none of them. At step 192, two outer triples are still incomplete. The two rank-17 projectors above already retain all outer contrasts. The equality of the counts does not identify the chronological sets with those operators. The [π research note](https://github.com/fielddynamics/research/blob/main/research/exploratory/i-ching/BOOK_OF_CHANGES_AND_PI.md) discusses random-walk controls.

## 7. How to inspect the result

In the [interactive atlas](atlas.html), select **Inspect orbit 120**. Compare **Swap trigrams** with **Cross to 123**, restarting from 120 each time. Exchange reaches cell 210 in orbit 130. Contact reaches 123 in orbit 123. Then use **304 → 305** and the previous-step button to inspect the buried crossing. At **301**, the two operations happen to agree.

The proposed next test is to drive the repository's chamber operator with the two signed patterns in Section 5. Record the output on each orbit before any averaging. If the response mixes these patterns, neither of the two ideal projectors suffices on its own. This is a test specification. No such dynamical result, mass prediction or identification of nuclear shells is claimed here.

## 8. Reproduce the study

From this folder, run the following commands with assertions enabled.

~~~sh
python verify.py
python figures.py
python build_html.py
~~~

- **Numerical checks.** Python 3.10 or later and the standard library suffice for the first command. It regenerates the [64 coordinates](coordinates.csv), [332 addresses](pi_trace.csv), [orbit banks](banks.csv), [matching results](results.json) and [standalone atlas](atlas.html). Import address columns as text to preserve leading zeros. The two numerical inputs are [contacts](contacts.csv) and [certified π digits](certified_octal_pi.txt). The verifier cross-checks the original repository files when present.
- **Figures.** The second command uses NumPy and Matplotlib. It repeats the checks and renders four SVG figures directly from the verified tables and geometry.
- **Illustrated report.** The last command uses Pandoc with MathML output to embed the figures and the interactive atlas in a single HTML file. A current browser with JavaScript enabled runs the controls offline.

The original contact table comes from the Nuclear Shell Closure Lab, Test 20 at commit d7937ce. The [three-sweep engine](https://github.com/fielddynamics/research/blob/main/research/3%20sweep%20understanding/sweep_engine.py) supplies the digit certification method and bank convention. The coordinate choice, shell identity, contact comparison and reachability arguments above are the subject of this synthesis.
