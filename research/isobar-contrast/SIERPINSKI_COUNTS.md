# Counting the Sierpiński walk and the nuclear shells

The [follow-up on proton-pair additions](WALK_TRANSFER.md) uses these shell counts to align the tin and lead regions and test how well their measured gap changes transfer.

**A filled address, a landmark and a nuclear shell boundary answer different questions.** The sequential walk counts total occupation. The older landmark algorithm counts nodes with an even number of occupied children. The gated tetrahedral formula counts shell endpoints. Keeping the alpha inventory allows the last test to be applied to protons and neutrons separately.

## What actually fills

[Paper XIII](../../papers/13-nuclear-binding-bidirectional-sst/letter.tex) fills positions $1,\ldots,A$ in order. Its [packing chart](<../../papers/13-nuclear-binding-bidirectional-sst/Figures/Sierpinski Packing/gfd_sierpinski_packing_chart.py>) and the [original landmark code](../matter/element_closure_valance_shells_important_damnnnn.html) enumerate a zero-based sector address $i=16F+4C+S$ with each digit in $0,1,2,3$. The subchannel changes fastest. Digit 3 is visited last at each level. Sorting all 64 positions by total gate depth would give a different ordering. The [binding pipeline](../../papers/13-nuclear-binding-bidirectional-sst/Supplementary/pipelines/nuclear_binding_pipeline.py) sums a function of the ordinal position and constructs sector reflections. It does not specify which individual addresses take neutrons or protons.

Both mass-132 examples reach $132=2(64)+4$. Calling each group of four nucleons an alpha presupposes its composition. Even Zn-64 has 30 protons and 34 neutrons, hence only 15 possible $2p+2n$ groups and four excess neutrons. The [post-alpha test](ALPHA_ISOBARS.md) restarted at address zero after removing groups. That was an additional hypothesis.

## Closed form for the landmark score

The tree has $1+4+16=21$ internal nodes and 64 leaves. Its graded count is $f(4,s)=1+4s+16$. [Proof 26](../../proofs/recursive-field-closure-response/PROOF_26.md) gives the corresponding graded trace on the invariant contrasts. The following count uses the actual tree nodes. It is distinct from the squared projection norm.

Let $r$ denote the number of sequential entries. Define $\epsilon_w(r)=\lceil r/w\rceil\bmod 2$. At the level whose children have capacity $w$, there are $\lceil r/w\rceil$ occupied children. Each full parent accounts for four, empty parents account for zero, and at most one parent has a partial set. Thus exactly $\epsilon_w(r)$ parents fail the original landmark test of having 0, 2 or 4 occupied children. The three counts are

$$
L(r)=(1-\epsilon_{16},\ 4-\epsilon_4,\ 16-\epsilon_1).
$$

The sum is the existing score. Weighting the middle entry by $s$ defines a possible extension $L_s(r)=f(4,s)-\epsilon_{16}-s\epsilon_4-\epsilon_1$. Since adding 32 adds an even number to all three ceilings, $L(r+32)=L(r)$, including at sector boundaries. The verifier matches the original JavaScript output at all 256 positive positions tested.

| Input | Three counts | Sum |
|---|---|---:|
| 28 excess | (1, 3, 16) | 20 |
| 32 excess | (1, 4, 16) | 21 |
| 132 total | (0, 3, 16) | 19 |
| Sn-132, adding separate $L(Z)+L(N)$ | (2, 6, 32) | 40 |
| Te-132, adding separate $L(Z)+L(N)$ | (1, 7, 32) | 40 |

For that separate-species extension Sn minus Te is $1-s$. The same vectors recur at $A=196$ for Pb-196 and Po-196, since both species increased by 32. Their measured neutron-gap contrast is −0.038408 MeV versus +6.037450 MeV at 132. No function of just these two landmark vectors can distinguish the two cases.

## A second use of the polynomial

[Paper XI](../../papers/11-nuclear-shells-tetrahedral-packing/letter.tex) and the [Paper XIII pipeline](../../papers/13-nuclear-binding-bidirectional-sst/Supplementary/pipelines/magic_numbers_pipeline.py) use
$P(n)=\binom{n+2}{3}-\mathbf1_{n\ge K}\binom n2$ and $M(n)=2P(n)$.
Taking a first difference gives

$$
M(n)-M(n-1)=
\begin{cases}
f(n,+1)-1 & n<K,\\
f(K,+1)-f(K,-1) & n=K,\\
f(n,-1)+1 & n>K.
\end{cases}
$$

Before activation the difference is $n(n+1)$. At activation the entire gate subtraction $K(K-1)$ is new, leaving $2K$. Later the subtraction grows by $2(n-1)$, leaving $n(n-1)+2$. The polynomial argument here is the shell index $n$ away from the threshold. The structural branching factor stays $K=4$. This is an algebraic rewriting of the inherited gate rule. The three numbers 13, 17 and 21 alone do not determine when to activate that rule.

| Shell index | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Added capacity | 2 | 6 | 12 | 8 | 22 | 32 | 44 |
| Cumulative $M$ | 2 | 8 | 20 | 28 | 50 | 82 | 126 |
| Half-count $P$ | 1 | 4 | 10 | 14 | 25 | 41 | 63 |

For even-even nuclei let $m=\min(Z,N)/2$ and $d=(N-Z)/2$. Retain both. The counts recover exactly as $(Z/2,N/2)=(m+\max(-d,0),m+\max(d,0))$. This is bookkeeping with no assumption of literal bound alpha clusters. We compare each half-count separately to $P$, following the empirical definition of magic proton and neutron numbers. XI and XIII describe the factor of two differently, so the arithmetic alone does not settle its microscopic interpretation.

Sn-132 gives $(25,41)=(P(5),P(6))$. Its 32 excess neutrons equal the entire next shell increment. Te-132 gives $(26,40)=(P(5)+1,P(6)-1)$. It has one proton pair above 50 and one neutron pair missing from 82. O-16 has $(4,4)$, whereas C-12 has $(3,3)$. Both admit the proposed alpha grouping, but only oxygen reaches both shell boundaries.

## Check against the measured neutron gaps

Along the 21 even-even pairs with excesses 32 and 28, Sn-132 is the only simultaneous proton and neutron closure among 42 nuclei. The only two neutron closures are Sn-132 and Xe-136. Among 20 pairs with both gaps available, these give the two largest absolute differences, +6.037450 and −4.139451 MeV respectively, ordered as gap at excess 32 minus gap at excess 28.

Using the [same 2,548-entry sample and gap definition](ALPHA_ISOBARS.md), 146 of 1,048 gap comparisons at fixed mass have exactly one neutron count on a shell boundary. That member has the larger gap in 137 of 146 comparisons across 42 mass numbers. The median difference is +3.470817 MeV. Restricting to neighbors differing by two in $Z$ gives 60 of 65. At $N=50,82,126$ the counts are 34/34, 52/52 and 21/21. At $N=8,20,28$ they are 4/6, 11/15 and 15/18. Nuclei recur across comparisons. These are descriptive checks of established magic numbers, with no fitted energy or independent prediction of gap magnitude.

Run from the repository root with NumPy, SciPy and SymPy installed.

~~~sh
OPENBLAS_NUM_THREADS=1 python research/isobar-contrast/verify_sierpinski_counts.py
~~~

For an optional cross-check the verifier accepts an HTML reference via the option shown below. Execute the original walk definition through the end of computeClosure in Node, then export the three counts for each position.

~~~sh
git show HEAD:research/matter/element_closure_valance_shells_important_damnnnn.html | sed -n '/^const walkOrder = /,/^function scoreColor/{ /^function scoreColor/!p; }' > /tmp/gfd_counts.js
cat >> /tmp/gfd_counts.js <<'JS'
console.log(JSON.stringify(Array.from({length:256}, (_,i) => {
    const v = computeClosure(i+1)
    return [+v.c1Lm,v.c2Lm,v.c3Lm]
})))
JS
node /tmp/gfd_counts.js > /tmp/gfd_counts.json
python research/isobar-contrast/verify_sierpinski_counts.py --html-counts /tmp/gfd_counts.json
~~~
