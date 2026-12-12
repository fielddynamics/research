# Test 53 · 100,000 complete periods of the octal π walk

**Completed · Certified digit prefix, two period scans and a matched random control**

[Task](TASK.md) · [One-page report](pi-100k.pdf) · [Every π period](pi-periods.csv) · [Results](results.json) · [Midpoint counts](distribution.csv) · [Python](verify_periods.py)

**The 100,000th period closed at fractional octal digit 30,349,116.** Its last transition was from trigram 3 to trigram 0. All 93 previously recorded midpoint counts, midpoint steps and endpoints agree. Each period here means a complete coverage of the 64 ordered pairs. This definition makes no claim that the digits of π repeat.

![Comparison of period lengths and responsive addresses at the midpoint](pi-100k.png)

## Question and protocol

Do the first three midpoint counts of 3, 4, 5 recur often in a much longer π walk? Extend [Test 52](../test-52-midpoint-controls/) with the same [12-address support](../test-48-mode-routing/modes.csv), the same initial position and the same stopping condition. Analyze 100,000 real π periods separately from the first 100,000 periods of Test 52's seeded 150,000-period control.

The integer part of π supplies $v_0=3$. For each fractional digit $d_t$, compute $v_t=(v_{t-1}+d_t)\bmod 8$. Record the ordered pair $(v_{t-1},v_t)$. Stop each period on the first transition completing all 64 distinct pairs. Clear the visited set and retain the terminal vertex. The 32nd distinct pair defines the midpoint even if the period takes many more transitions. Count how many of these 32 pairs lie in the responsive support.

## Verified results

| Measure | π | Random control |
|---|---:|---:|
| Complete coverages | 100,000 | 100,000 |
| Transitions consumed | 30,349,116 | 30,374,110 |
| Mean steps per coverage | 303.49116 | 303.74110 |
| Median | 290 | 290 |
| Shortest / longest | 120 / 1,045 | 125 / 1,016 |
| Mean wait from discovery 63 to 64 | 64.05028 | 64.10995 |
| Mean active addresses at the midpoint | 6.06136 | 6.06069 |
| Mean coverage fraction per transition | 0.792423887 | 0.792556172 |
| Exact 3, 4, 5 in 33,333 disjoint triples | 27 | 39 |
| Any two consecutive unit increases in those triples | 707 | 692 |

The comparison groups periods 1–3, 4–6 and so on. The last period remains in the overall statistics and is omitted from the triple count. Omitting the first 93 inspected periods leaves 26 exact occurrences in 33,302 π triples and 39 in the control. Mean midpoint counts in that continuation are 6.06123 and 6.06102. The original motif recurs, with no observed excess over the matched control. This is a descriptive finite comparison. The motif was selected after seeing the first three periods. Adjacent periods share a vertex. This study establishes neither normality of π nor a nuclear energy law.

## Independent checks

1. [MPFR](mpfr_digits.py) rounds π down and up at 93,000,096 bits, then truncates each positive endpoint to 31,000,000 fractional octal digits. Both prefixes agree.
2. [Chudnovsky with GMP](chudnovsky.cpp) uses binary splitting and exact integers. Write $\pi=426880\sqrt{10005}/S$. The initial summand of $S$ is 13591409. For $k\ge1$ the term is $(-1)^k(13591409+545140134 k)\prod_{j=1}^k P_j/Q_j$ with $P_j=(6j-5)(2j-1)(6j-1)$ and $Q_j=10939058860032000j^3$. Since $P_j<72j^3$ and the ratio of neighboring linear factors is below 42, the absolute terms strictly decrease to zero. Two neighboring partial sums bound $S$. An integer square root and its successor bound the scaled radical. Dividing the lower numerator by the upper sum and conversely gives the same truncated octal integer. The complete output matched MPFR byte for byte.
3. The first 36,000 fractional digits also agree with the earlier fixed-point Machin calculation. [Test 47](../test-47-closure-curves/) independently checked the initial walk by BBP.
4. The online bit-mask walker from Test 52 generates the proposed boundaries. A second implementation computes the vertices from cumulative sums, recovers each segment's discovery order and checks that all 64 pairs occur and the final pair occurs only at the end. This proves each boundary is the earliest possible one starting from its predecessor. It also reconstructs the 12 addresses from the paired-bit rule and checks every midpoint.
5. The PCG64 control uses seed 4817 and independent uniform octal draws in the same 262,144-byte blocks as Test 52. It undergoes the same two scans.

## Data and reproduction

In the [ledger](pi-periods.csv), steps are global, one-based fractional digit indices. Start and end are inclusive. The columns step16, mid, step48 and step63 record first arrivals at those discovery counts. Last wait is end minus step63. Active counts responsive addresses at mid. Last lower and last upper specify the final pair. Sum distinct adds the post-step coverage count across the period. Dividing its total by 64 times the total length gives the transition-weighted mean coverage fraction.

From the lab root, with the earlier test tables present, run

~~~sh
python test-53-pi-100k/verify_periods.py --independent --plot
~~~

Python needs NumPy and Matplotlib. The MPFR generator loads the system MPFR shared library. The independent check additionally needs a C++17 compiler named g++ and GMP development libraries. The standard lab runner checks MPFR against the recorded SHA-256 digest. The optional GFD_PI_PREFIX environment variable points to an existing ASCII digit file, whose length, full digest and earlier prefix must match. The downloadable lab archive included **pi-octal-31000000.txt**. The repository stores its generator and checksum. To recreate that file from the lab root, run **python test-53-pi-100k/mpfr_digits.py 31000000 pi-octal-31000000.txt**. The file starts with the integer 3 and contains neither a radix point nor a newline. Its SHA-256 is recorded in [results.json](results.json) alongside the separate digest for the consumed fractional digits. The extra 650,884 certified fractional digits are unused.
