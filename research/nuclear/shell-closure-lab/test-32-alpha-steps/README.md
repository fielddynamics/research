# Test 32 · Moving by one helium inventory

[Task](TASK.md) · [Figure](alpha-steps.pdf) · [Python](verify_steps.py) · [Centers](centers.csv) · [Sequences](sequences.csv) · [Example weights](weights.csv) · [Combined weights](combined.csv) · [Results](results.json)

## Hypothesis and measurement

Test whether smooth, exchange-symmetric composition corrections explain the local structure around zinc. Moving by $(2,2)$ in $(Z,N)$ holds neutron excess $D=N-Z$ fixed and increases $A=N+Z$ by four. These are ground-state comparisons. There is no assumption that a real nucleus retained earlier alpha clusters.

Use the [Test 30](../test-30-origin-neighbors/) centered mixed difference $Y=X_1[B-V_{\rm charge}]$. Compare it with a local prediction linear in $D^2$ at fixed $A$ using the two centers two protons away. With $w=(D-2)/(2D)$,

$$R(A,D)=Y(A,D)-wY(A,D+4)-(1-w)Y(A,D-4).$$

This choice makes $w(D+4)^2+(1-w)(D-4)^2=D^2$. Each cell below is $R$ in keV per pair. Each row advances in equal steps of four. The last column is the third forward difference $T=-R_0+3R_1-3R_2+R_3$. The bound on its mass standard deviation uses the triangle inequality after combining repeated nuclei.

| D | Ni | Zn | Ge | Se | T | SD bound |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | 62 · +81.25 | 66 · +78.37 | 70 · −36.87 | 74 · +39.40 | +303.89 | 30.59 |
| 8 | 64 · +62.92 | 68 · +100.64 | 72 · +125.27 | 76 · −7.83 | −144.63 | 24.75 |
| 10 | 66 · +146.87 | 70 · +64.24 | 74 · −65.28 | 78 · −32.55 | +209.13 | 28.86 |

**Coverage.** The lab's AME2020 subset supplies 220 eligible even-even centers with $D\ge4$ and complete flanks and 136 consecutive four-center sequences. In 30, $|T|$ exceeds three times the marginal SD bound. Many sequences overlap. The first row was selected during exploration and the comparison across three rows was added after inspection. These counts are descriptive. Oxygen-16 is outside this interpolation because its two flanks have equal squared excess. Zinc-64 lacks complete flanks of its own here. It enters as a flank of Ni-64.

## Conditional algebraic bound

Suppose the binding model has the form

$$B=V_{\rm charge}+f(Z)+g(N)+u(A)+v(D)+P(A,D),$$

where the four single-variable terms are arbitrary and $P$ is an ordinary polynomial of total degree at most ten, even in $D$. This symmetry exchanges protons and neutrons in the polynomial after the specified charge correction.

1. The mixed difference cancels $f,g$. The fixed-mass comparison cancels $u$. The third difference at fixed $D$ cancels $v$.
2. On a polynomial, $X_1$ is the difference of centered second differences in $A$ and $D$ with step 2 divided by four. It lowers total degree by at least two and preserves evenness in $D$.
3. Interpolation removes powers $D^0,D^2$. A third difference in $A$ removes powers up to $A^2$. Thus every symmetric polynomial of degree at most eight in the original binding gives $T=0$. The verifier also checks all unrestricted monomials through degree five.
4. Through original degree ten only $A^3D^4$ and $A^4D^4$ in the mixed difference can survive. Interpolation maps $D^4$ to $-64(D^2-4)$. Consequently $T/(D^2-4)$ must be affine in starting $A$. For the three rows $A=62,64,66$ its second difference must vanish. Multiplying by 480 yields

$$15T_6-16T_8+5T_{10}=0.$$

The measured combination is **+7918.026 keV** after the charge correction and +7918.032 keV raw. The sum of the absolute weights on the 45 distinct masses is 201. Dividing through gives **39.393 keV** as a lower bound on the largest individual binding error at the tabulated central values. The normalized mass SD is bounded above by 4.564 keV, excluding model errors. This is a worst-case lower bound for the stated class. It says nothing about average error, arbitrary nonpolynomial energies or a physical direction of capture.

The verifier computes rational weights for the original mass excesses, tests the individual monomials and confirms a surviving degree-eleven example. All tabular energies in this folder use keV. Run **python verify_steps.py --plot** after Tests 01–31.

## What could produce the reversal?

A term that changes with both shell occupancy and neutron excess survives these cancellations. Ordinary nuclear pairing and shell structure are plausible contributors. A chamber proposal must supply an independent rule for which states share a field and what energy their rearrangement costs. A useful future test would freeze such a rule and compare its signed changes with independent masses.
