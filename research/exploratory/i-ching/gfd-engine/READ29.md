# Study 29 · What TetA and TetB actually read

For the isolated [resolved cell](MODEL.md) with unit contact strength and zero depth term, the Origin equation itself specifies a Hadamard read. Put $h=[\mathbf 1,T]$, with $T$ the four TetA tip signs, $D=\operatorname{diag}(1,-1,-1,-1)$ and $b^X_f=\sum_u z^X_{ffu}$. The four base sums in each chamber enter the force as

$$
F_O=-\tfrac12(D h^T b^A+h^T b^B)=\mu z_O.
$$

The scalar samples the sum of both chambers. Each spatial component samples their difference against a column of $T$. The opposite face normals give the signs. Each separate four by four map is orthogonal. Combining them leaves four of eight combinations, with $b^B=-h D h^T b^A/4$ invisible. On the 128 tiles the map has rank four and kernel dimension 124. The transpose drives the base tiles back. At $\mu=0$ the equation constrains the sums and cannot determine $z_O$ by division.

## Full Walsh coordinates

Pair corresponding lower and upper I Ching lines into digits $c,u,k$ and set $f=c\oplus u\oplus k$. The [reflected Yang Hui tests](UNIFICATION.md) select 24 distinct-digit words of weight 105. Orientation gives $\chi=\varepsilon_{cukf}$. The word Walsh matrix $(h/2)^{\otimes3}$ acts on $(c,u,k)$ and sends $\chi$ to $-2\chi [f=0]$. [Singer 27](singer27.py) uses trace characters on the tile labels $(f,c,u)$ and then groups nonzero characters into triples. Keeping all 64 characters before grouping is reversible in either convention.

Let $U$ apply a full transform on each chamber and leave all four Origins alone. Write $y=Uz$ and $A_p=E_p U^*$ for each physical pair selector $E_p$. Then

$$
F_U(y)=UHU^* y+\sum_p A_p^*\frac{r_p}{1-r_p}A_p y,\qquad
r_p=\|A_p y\|/\sqrt2.
$$

Thus $F_U(y)-\mu y=U(F(z)-\mu z)$, preserving the full residual norm and domain. The two chambers retain independent amplitudes. No equation here requires one to equal the Walsh transform of the other.

For $z=(\chi,\chi,0)/4$ we have $Hz=z$, occupied radii $1/4$ and $\mu=4/3$. Reusing physical tile indices on $y$ gives occupied radii $1/\sqrt8$ with contact force parallel to $y$. In both frames $y^*Hy=\|y\|^2=3$. The squared residual **even after refitting frequency** is therefore $\|(H-I)y\|^2$, exactly 36 in word coordinates and 39 in Singer tile coordinates. At amplitude $4/5$ the same mistake gives radius $4\sqrt2/5>1$ on a valid native solution.

## Equal records, unequal closure

Retain both sets of 21 complex Singer contrasts and all four Origins. This read $P$ has rank 46 and loses 86 complex directions. An explicit pair also defeats a check of the projected force. In tile order define

$$
a=[f=c]([f\oplus u=1]-[f\oplus u=2]),\quad
b=2(e_{001}-e_{002}),\quad
z_x=\tfrac15(4\chi+x,4\chi-x,0).
$$

Both added patterns have zero average over the threefold rotation of the nonzero labels and zero base sums on each face. They occupy no contact. The signed part has frequency $1+4=5$. The remaining residual is $(H-5I)(x,-x,0)/5$. Integer products in [read29.py](read29.py) give

| State | Power | Squared projected residual at 5 | Squared full residual at 5 |
| --- | --- | --- | --- |
| $z_a$ | 784/25 | 0 | 0 |
| $z_b$ | 784/25 | 0 | 128/5 |

The complex records agree exactly, $Pz_a=Pz_b$, and so do the projected forces. The shared nonzero signed projection forces frequency 5 for any closed candidate. The second state therefore fails at every frequency. This is an instantaneous ambiguity. It makes no claim about reconstruction from a time history.

Run `OPENBLAS_NUM_THREADS=1 python -B read29.py` for the integer checks and an independent complex force comparison.
