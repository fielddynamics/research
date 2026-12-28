# 320 years before Pascal · The Chinese triangle and the I Ching

**[Read the ten-page synthesis](Chinese-Triangle-and-the-I-Ching.pdf)** · [Original six-page research note](GFD-Pascal-and-the-I-Ching.pdf) · [Chinese diagram](chinese-triangle.webp) · [All 64 addresses](concordance.csv) · [Verification](checks.txt)

Water below Mountain and Mountain below Water both have two solid lines. Both arrive at the same **15** in the Chinese triangle. Move the two hexagrams into the tetrahedron and each receives the coefficient **105**. Only when we keep the order of the corners do they part company. One has oriented volume $-4$, the other $+4$.

That small difference connects the historical count to a question about the dual tetrad. Can two records that cancel at a contact become visible when the field reads them in a different order? **One Walsh transform exposes exactly the circulation constructed independently in Study 19.** A second question follows. What could create the signed amplitude if it began at zero? Study 22 gives a conditional mechanism. The last section below derives a way to test its central assumption.

## 1. What the Chinese diagram tells us

<img src="chinese-triangle.webp" width="335" alt="Nine rows of circled counting-rod numerals in the Chinese arithmetic triangle, headed 古法七乘方圖">

The heading reads **古法七乘方圖** from right to left. Zhu Shijie (朱世傑) included the diagram in the *Siyuan yujian* (四元玉鑑, *Jade Mirror of the Four Elements*) in 1303. Pascal was born in 1623. The 320-year interval dates the treatise relative to his birth. The edition and printing date of this reproduction are unknown.

The Chinese tradition goes back further. Yang Hui recorded an earlier method associated with Jia Xian. The connection to hexagrams also has a documented history. Zhu Xi’s 1186 charts group the possibilities for changing lines. In the 1790s Jiao Xun explicitly connected the sixth power of a binomial with the 64 hexagrams. The corner coordinates, Walsh transforms and field dynamics below are modern constructions.

The original image is preserved unchanged. The fourth entry from the left in the penultimate row appears to read 34. The numerical reconstruction uses $15+20=35$, also required by reflection symmetry. We cannot assign the discrepancy to a particular author or edition.

**Historical sources**

- [HPM 通訊 22(2), p. 5, figure 3](https://math.ntnu.edu.tw/~horng/letter/hpmletter22%282%29.pdf#page=5) gives the heading, the 1303 attribution and the earlier Chinese tradition.
- MacTutor at the University of St Andrews covers [Zhu Shijie and the surviving text](https://mathshistory.st-andrews.ac.uk/Biographies/Zhu_Shijie/) and [Pascal’s birth](https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/).
- [Zhu Xi, *Introduction to the Study of the Changes*, translated by Joseph Adler, pp. 64–67](https://www2.kenyon.edu/Depts/Religion/Fac/Adler/Writings/Qimeng-3.pdf#page=67) provides the changing-line charts.
- [Andrea Bréard, *Incognito*, figure 2 and notes 32–35](https://journals.sagepub.com/doi/10.1177/20966083251411941) documents Jiao Xun’s use of the arithmetic triangle. A [comparison reproduction](https://commons.wikimedia.org/wiki/File:Yanghui_triangle.gif) flags the apparent 34.

## 2. Three rows, three different questions

Number the top row zero. Broken and solid lines represent 0 and 1. Write the lower trigram first and each trigram from the bottom upward. Pair lines 1 and 4, 2 and 5, 3 and 6. Interpret each pair as a two-bit number.

| Hexagram | Six choices | Paired word | Corner totals | Completed permutation | Sign |
|---|---|---|---|---|---|
| Water below Mountain | 010 001 | 021 | (4,1,2,0) | 0213 | −1 |
| Mountain below Water | 001 010 | 012 | (4,2,1,0) | 0123 | +1 |

**Row six counts paths.** The entries $1,6,15,20,15,6,1$ sum to 64. There are 40 paths with a repeated paired digit and 24 with three distinct digits. Among the fifteen paths with two solid lines, nine have repeats and six have distinct digits.

**The seventh power locates the paths.** Assign the [TetB atlas](../tetb-coordinates/) weights 4, 2 and 1 to the corners named by the paired word. The corner totals are $e_0,\ldots,e_3$. Modulo two,

$$\left(\sum_i x_i\right)^7 \equiv \left(\sum_i x_i^4\right)\left(\sum_i x_i^2\right)\left(\sum_i x_i\right).$$

Each of the three binary weights can go to any of four corners, giving 64 distinct monomials with odd coefficients. In the integer expansion their coefficients are $7!/\prod_i e_i!$. For the atlas tips the Gram matrix gives $64r^2=4\sum_i e_i^2-49$.

| Sorted totals | Coefficient | $64r^2$ | Cells |
|---|---:|---:|---:|
| 7,0,0,0 | 1 | 147 | 4 |
| 6,1,0,0 | 7 | 99 | 12 |
| 5,2,0,0 | 21 | 67 | 12 |
| 4,3,0,0 | 35 | 51 | 12 |
| 4,2,1,0 | **105** | **35** | **24** |

The 105 comes from $\binom74\binom32\binom11$. An independent check uses four reflections of the lower triangular array $\binom ab$ for $0\le a,b<8$. The unreflected entry is odd precisely when no paired digit is 01. Reflecting one or both axes excludes each of the other three digits in turn. The number of odd hits is the number of unused digits. **One hit, coefficient 105, minimum radius and three distinct digits all pick the same 24 words.**

**Row eight counts subsets of trigrams.** The entries $\binom82=28$ and $\binom83=56$ count unordered pairs and triples. [Study 17](../../../gravity/trigram-routes/) uses the 56 affine maps of the eight-element field. Each starting pair visits every pair twice. Each starting triple visits every triple once. This explains the size of a balanced schedule. It leaves the physical implementation open.

## 3. From 64 records to 13, 17 and 21

The [XOR turn](../HEXAGRAMS_AND_THE_CLOSURE_READ.md) sends $(a,b)$ to $(b,a\oplus b)$. Earth with Earth stays fixed. The other 63 records form 21 triples. With Heaven marked, the 40 records with repeats comprise the fixed point and 13 triples. The remaining 24 form eight triples, paired by trigram exchange. These are exterior to the shared set and innermost in spatial radius.

On the turn-invariant space, remove the [common direction](../COMMON_MODE_AND_SHARED_ZONE_PROOF.md) $f=[a=0]+[b=0]+[a=b]$. The 14 shared coordinates leave 13 contrasts. The eight inner coordinates give four sums and four differences. Weight the differences by $s$ to obtain

$$13+4+4s=17+4s=1+sK+K^2\quad(K=4).$$

The shared projector has rank 13. The [orientation gate](../ORIENTATION_CHARACTER_AND_SEED_DUAL.md) has trace 13 because it preserves 17 directions and reverses four. Equal counts can arise from different operations. [Study 18](../../../gravity/tetb-transfer/) gives probes that distinguish trigram exchange, contact exchange and frame parity.

On the 24 words append the missing digit $\ell$ and set $\chi_{ijk}=\varepsilon_{ijk\ell}$, with $\varepsilon_{0123}=1$. Set $\chi$ to zero on repeats. The two signs agree with the two twelve-word sectors of [Study 16](../../../gravity/hexagram-controls/). They also occur as the coefficients in the alternating polynomial

$$\sum_{i,j,k} \chi_{ijk} x_i^4 x_j^2 x_k = (x_0+x_1+x_2+x_3)\prod_{i<j}(x_j-x_i).$$

The ordered TetA tips of [Study 20](../../../gravity/pascal-selection/) give $\det(v_i,v_j,v_k)=4\chi_{ijk}$. Inverting all tips reverses the sign. The zero sum of the four tips guarantees direct contact cancellation. Alternation guarantees that the same Walsh transform applied in each slot leaves the output on distinct words.

## 4. Why a contact can see nothing and then see a triangle

Let $L$ sum over the last digit at each ordered pair of different first digits. Write $W$ for the normalized three-slot Walsh transform. The original note shows that $L\chi=0$, while $W\chi$ is $-2\chi$ on permutations of 123 and zero elsewhere. Averaging this transformed signal with its contact partner gives precisely the Y probe of Study 18.

**A consequence of combining the studies.** Decompose $\chi_\pm=(\chi\pm W\chi)/2$. Since $W$ is a symmetric involution and $\langle\chi,W\chi\rangle=-12$, the components are orthogonal with squared norms 6 and 18. Let $v$ be the directed triangle of [Study 19](../../../gravity/native-transfer/), with +1 on $1\to2\to3\to1$, −1 on the reverse edges and zero elsewhere.

| Component | Squared norm | Direct $L$ | After Walsh $LW$ |
|---|---:|---:|---:|
| $\chi_+$ | 6 | $v$ | $v$ |
| $\chi_-$ | 18 | $-v$ | $v$ |
| $\chi$ | 24 | $0$ | $2v$ |

The contact hides the whole pattern because the readings cancel. Walsh reverses one reading, exposing twice the triangle. Under the stated 36-site preparation, the TetA share is $\sin^2 t$ while all filtered ports stay silent. The open-core calculation also permits a change of TetA occupation at fixed outlet flux. These observables must be measured separately.

## 5. What the action can select and what it can excite

| Question | Result and its scope |
|---|---|
| Do confinement after Walsh and cancellation before Walsh select one direction? | Yes. On 24 inputs, confinement has rank 20 as a constraint. Adding direct cancellation raises the rank to 23. The remaining line is $\mathbb C\chi$, including zero. |
| Does the existing static field automatically pass those tests? | [Study 20](../../../gravity/pascal-selection/) gives a stationary counterexample for the chosen input map. Its leakage fraction is $5/8$. Reversing six signs of $\chi$ also fools the fixed pair of load measurements. |
| Can one interface perform all three comparisons? | [Study 21](../../../gravity/tetrad-comparisons/) cycles the pair read through slots 12, 31 and 23. The joint nullities fall from 12 to 4 to 1. For local coupling the static direction is unique away from $8g^2=3(u+1)$. For the alternative direct link the exception is $2g^2=3(u+1)$. |
| Does the opposing TetA create a source? | Crossing the opening sends 012 to 210. The adjoining face of the same TetB pairs 012 with 013. Across the opening the outward normal and tangent order both reverse. The linear Hamiltonian conserves the signed amplitude. |
| Can the opening carry the signs in another observable? | [Study 22](../../../gravity/aperture-source/) constructs stationary bond currents proportional to $\chi$ with zero net transport. In a separate displaced-sphere calculation the signed flux changes from −0.017400 at the vertices to +0.205816 over entire sectors. The sample area matters. |

The proposal that actually excites the mode uses [Proof 27’s vacancy potential](../../../../proofs/collective-tetrad-settlement/PROOF.md) locally at twelve points. The two records at one point are on adjacent TetB faces. Let $s$ be their mean and $d$ half their difference. Set $r^2=|s|^2+\eta |d|^2$ with $0\le\eta\le1$. Use the same response at every point. Here $\eta$ measures sensitivity to differences.

For a real zero-sum directional load $x$ and an empty aperture, Study 22 gives the right-hand expansion

$$\alpha(t)=\frac{i\eta u g|g|}{48}\left[\sum_{a=0}^2 |x_a|(x_{a+1}-x_{a-1})\right]t^4+O(t^5),$$

with cyclic indices. For $\eta>0$, $u>0$ and real $g\ne0$, every distinct triple excites the mode. A tie or zero sensitivity keeps it empty. The sign of an added TetA load drops out at this order. With TetB alone, $x=(1,0,-1)$ and unit couplings and sensitivity, the amplitude begins at $it^4/24$. Its squared-norm share at time 0.32 is approximately $6.31\times10^{-7}$. This is evidence of transfer in the model. The native origin of the local law and stable occupation remain open.

## 6. A separate test of the proposed mechanism

The added energy per point after subtracting the quadratic part is

$$E(r)=2[2(-r-\log(1-r))-r^2]=\frac43 r^3+O(r^4).$$

Compare equal records $(a,a)$ with opposite records $(a,-a)$ at one contact. Their respective radii are $|a|$ and $\sqrt{\eta}|a|$. The limiting ratio of extra costs is therefore

$$R=\lim_{a\to0}\frac{E(\sqrt{\eta}|a|)}{E(|a|)}=\eta^{3/2}.$$

**Conditional prediction.** In the unit experiment, $\alpha(t)=iR^{2/3}t^4/24+O(t^5)$. An independently derived cost ratio of $1/8$ would predict one quarter of the full fourth-order response. This gives two ways to assess the same proposed mechanism. Measuring or deriving the small-amplitude costs from a more fundamental action would be independent of fitting the trajectory.

### Place in the wider programme

[Studies 01–15](../../../gravity/) establish the earlier problems of balancing seven groups of four, retaining phase information and reading the common amplitude. Studies 16–22 connect them to the hexagrams, the native cell and the aperture. Three further distinctions constrain any physical synthesis.

- The [π walk](../BOOK_OF_CHANGES_AND_PI.md) takes 333 indexed positions to cover the register in the published convention. Addition with carries and the XOR turn implement different operations.
- The [density calculation](../DENSITY_REGISTER_AND_THREE_SNAPSHOT_THEOREM.md) reaches 21 dimensions with three independent snapshots. The physical trace and the Walsh common direction have squared overlap $3/10$. Three sweeps of one snapshot cannot establish the required independence.
- The [work metric](../WORK_METRIC_RIGIDITY.md) gives the ratio $17/13$ at equal weights. The [reciprocal tower](../FROBENIUS_RECIPROCAL_TOWER.md) counts 137 even directions. Neither the historical triangle nor the signed transfer fixes a measured gravitational or electromagnetic coupling.

## Reproduction

The [original note](GFD-Pascal-and-the-I-Ching.pdf) and [original verifier](verify_pascal_iching.py) are preserved as supplied. The note refers to revision f275ed5. This synthesis compares against [the tree through Study 22](https://github.com/fielddynamics/research/tree/acb8e486a7422867c1479013a0c8f89b1c307f51). From this folder run

    python3 -B verify_pascal_iching.py --repo ../../../..
    python3 -B verify_synthesis.py

The first command uses only Python 3.10+ and the repository CSVs. The second needs NumPy, SciPy, SymPy and mpmath. It reruns the original checks, compares the contact and orientation data, verifies the two Walsh components against the independently constructed triangle, proves the cubic coefficient symbolically and checks the cost and time predictions numerically at four sensitivities. It compares [concordance.csv](concordance.csv) byte for byte. Use the optional flag `--write` to regenerate the table. Import the bit, word, orbit and partner columns as text to retain leading zeros.

[build.py](build.py) renders the synthesis with ReportLab and Pillow with WebP support. Set SYNTHESIS_FONTS to a folder containing IBMPlexSans_400Regular.ttf, IBMPlexSans_700Bold.ttf, Lora_400Regular.ttf and DejaVuSans.ttf. The search includes subdirectories. Run `python3 -B build.py`. The [gravity regression suite](../../../gravity/verify_all.py) runs independently from the gravity directory.
