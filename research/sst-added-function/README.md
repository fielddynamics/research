# Why the SST adds F(y) − y

*An audit of the added function in the SST action, with 30 checks · Gravity Field Dynamics (GFD) · December 2026*

## What it shows

**[T] for the algebra; [O] for the SPARC comparison.** The papers write the SST with $-(a_0^2/8\pi G)\,F(y)$. Proof 13 (revision 2) writes $-(a_0^2/8\pi G)\,[F(y) - y]$. The two are not alternatives with the same content. Once $\Phi$ is the metric's own clock potential, which the papers state, only $F - y$ gives the field equation the papers use.

1. **Curvature already supplies Newton.** In the static weak field, $\sqrt{-g}R/16\pi G$ contributes $(1/8\pi G)[(\nabla\Psi)^2 - 2\nabla\Phi\cdot\nabla\Psi]$. With $\Psi = \Phi$ that is $-(a_0^2/8\pi G)\,y$, the full Newtonian energy. Curvature plus matter alone gives $\nabla^2\Phi = 4\pi G\rho$ (checks 5–9).
2. **The papers varied only the F term.** The RAR letter says "variation of the $F(y)$ term with respect to $\Phi$". The Letter 3 supplement does the same, while also stating that $\Phi$ is not a new field and appears in $g_{00}$. Varying only $F$ and matter does give $\nabla\cdot[\mu\nabla\Phi] = 4\pi G\rho$ (checks 10–12). But the curvature term depends on $\Phi$, so a full variation cannot leave it out (check 9).
3. **Adding F literally counts Newton twice.**
   - A full variation with $F$ gives $\nabla\cdot[(1+\mu)\nabla\Phi] = 4\pi G\rho$.
   - Near a star $1 + \mu \to 2$, so gravity is halved, and Earth's year would last $\sqrt2$ years.
   - In the deep field $1 + \mu \to 1$, so the rotation curves fall like Newton's and are not flat.
   - Rescaling $G$ cannot repair both ends (checks 13–18).
   - Paper II's $F/2$ fails the same way, with weight $1 + \mu/2$ (checks 19–20).
4. **The rule.** For any added function $A(y)$, the full variation gives weight $1 + A'(y)$. Weight $\mu$ requires $A' = \mu - 1$, and $A(0) = 0$ then gives $A = F - y$ (checks 21–22).
5. **F − y reproduces everything the papers report.** It gives the papers' equation by a full variation, keeps $\Psi = \Phi$ ($\gamma = 1$), Newton near a star and $v^4 \to GMa_0$. Curvature plus $H$ is $F \ge 0$, while $H$ alone is $\le 0$ (checks 23–25).
6. **The data.** On the 3,284 SPARC points, $F - y$ reproduces the published mean and scatter, $-0.027$ and $0.181$ dex. Literal $F$ misses by $+0.52$ dex on average: its pull is about 3.3 times too weak. That is worse than plain Newton without $a_0$ (checks 26–27).
7. **The later proofs already use F − y.**
   - Proof 14 finds Blanchet and Marsat's $f(a) = a_0^2[F(y) - y]$ with $\mu_{\rm total} = 1 + f'/2a = \mu$.
   - The khronon proof writes the same $f$.
   - The mountain-scale proof writes $[F(\bar y) - \bar y]$.
   - Proof 13 revision 2 writes $H = F - y$ (checks 28–30).

## The premises

- **$\Phi$ is the lapse potential, $\Phi = c^2\ln N$.** It enters both clocks and the curvature term. This is the papers' own statement ("not a new field") and is what gives $\gamma = 1$.
- **The intended static equation is $\nabla\cdot[\mu\nabla\Phi] = 4\pi G\rho$, with the added energy zero when there is no field.**
- Static weak field, minimal matter coupling, electromagnetic stresses neglected, as in Proof 13.

## What it does not establish

- **Which spacetime term the native theory adds.** $H = F - y$ is fixed only within actions that add a function of $y$ to curvature. Other spacetime terms can have the same static limit. This remains the premise of Proof 13.
- **That AQUAL with a separate scalar is wrong.** If $\Phi$ in $F$ were a separate field, as in Bekenstein and Milgrom's relativistic AQUAL or Paper II's conformal coupling, then $F$ itself is the right function. But that theory has two potentials and does not give $\gamma = 1$ by itself, which the GFD papers reject.
- **Anything about the metric equations beyond leading order.** These stay open, as in Proof 13's scope.

**Nothing observable in the papers changes.** The field equation, the spherical field equation, the decoder, the SPARC numbers and $\gamma = 1$ are the same. What changes is that the written action now gives them by an honest variation.

## How to reproduce it

```bash
pip install sympy numpy pytest
python -m pytest -q test_sst_added_function.py      # 30 passed
```

The checks read the RAR letter, the Letter 3 supplement, Proofs 13 and 14, the khronon proof, the mountain-scale proof and the bundled SPARC CSV from this repository.
