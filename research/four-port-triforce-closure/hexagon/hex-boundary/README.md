# Six hexagon vertices before tile averaging

Run `python verify.py` from this folder with SymPy and assertions enabled. Exact outputs are in [results.txt](results.txt). This is a six-node model, not a continuum boundary condition. Indices p,q,r stand for 0,1,2 locally. Their assignment to stations 0,7,14 uses the Singer flag and requires a physical interface.

## Boundary and tile map

Let $b_i$ be barycentric coordinates on triangle A. Reflection through the common centroid replaces them by $2/3-b_i$ on B. Set $t_i=6b_i-2$. The aperture has $\sum t_i=0$ and $|t_i|\le2$. Vertex $ij$ has $t_i=2,t_j=-2$ and remaining component zero. It belongs to lateral tile i on A and j on B. The boundary order is pq, rq, rp, qp, qr, pr. Let A and B be 6 by 3 indicator matrices of first and second labels. The paired traces are $Ax,Bx$ for a common lateral drive $x$. Their difference $D=A-B$ obeys $D^TD=6I-2\mathbf1\mathbf1^T$.

At the vertices the central tile is absent. A scalar vertex sampling of the four tile constants has rank at most three. The raw area matrix has rank four. It cannot be recovered by just propagating these vertex samples. Recover it by including the interior areas of six sectors.

In the sector where $t_i=u$ is largest and $t_j=-v$ is smallest, $0\le u,v\le2$, $v\le2u$, $u\le2v$. A uses lateral i for $u>1$, B uses lateral j for $v>1$. Clip by both cuts. In units of one tile area the local joint table in central, lateral order is

$$
G=\frac1{18}\begin{pmatrix}2&1\\1&4\end{pmatrix}.
$$

If $E_i$ extracts the central tile and lateral i from four tile values then

$$
W=\sum_{i\ne j}E_i^T G E_j
=\frac19\begin{pmatrix}6&1&1&1\\1&0&2&2\\1&2&0&2\\1&2&2&0\end{pmatrix}.
$$

Each sector has area 4/9 of a tile, hence the hexagon covers 2/3 of a face. Adding the previously hypothesized diagonal tip reflection produces F. The exact identity $DF_{\rm lat}=(2/9)D$ concerns an incident triple and its first bond response. General six-component boundary states need not be in the image of D.

## Dynamics

The face averaging projectors are $AA^T/2, BB^T/2$. Assume lossless reflections preserving each pair mean and reversing its difference. Then $S_A=AA^T-I$ and $S_B=BB^T-I$ are perfect swaps along alternate edges. Their sum is the ring adjacency. The equal-edge graph Laplacian $2I-S_A-S_B$ has eigenvalues 0,1,1,3,3,4. Its existence does not specify a propagation rule.

For one A reflection followed by B the map is $U=S_B S_A$. In the listed order it sends $(z_0,z_1,z_2,z_3,z_4,z_5)$ to $(z_2,z_5,z_4,z_1,z_0,z_3)$. It rotates alternate triples in opposite directions. $U^3=I$. If R is the positive one-site shift and $J=R^3$ exchanges the faces, $JUJ=U^{-1}$. Although $R^2,J$ generate the commuting geometric rotations, U and J do not commute. The two-stage rule uses an ordered encounter with the faces.

## Observations

For any real nonconstant triple $x=(p,q,r)^T$, start with $y=Dx$. In the full boundary measurement, pair opposite vertices as chamber partners. The signed response is $17+4z^TJz/(z^Tz)$, since J acts by opposite signs on common and difference amplitudes. For pure rotation the response remains 13. For U use $JD=-D$ and $D^T(U^j)^TJU^jD=D^TD/2$ for j=1,2. Thus the global readings are 13,19,19,13 for every such input.

For the B edge with reference q, extract $Lz=(z_1,z_0)^T$. Then

$$
LDx=(r-q,p-q),\quad LUDx=(p-r,r-p),\quad LU^2Dx=(q-p,q-r).
$$

Declare these two entries to be common and difference amplitudes a,b. The normalized response $17+4(a^2-b^2)/(a^2+b^2)$ gives $17+4s_0,17,17-4s_0$ for $p\ne r$, where $s_0=((r-q)^2-(p-q)^2)/((r-q)^2+(p-q)^2)$. For the torsion triple (0,1,1) the cycle is 13,17,21,13. Swapping the two readout roles reverses the signed bias. Reversing the ordered encounter gives 13,21,17,13. A reference whose other two values coincide produces zero signal at the second sample. With the torsion triple this happens for reference p. If the q pair itself represents the two physical chamber amplitudes, the signed coefficient is $2ab/(a^2+b^2)$ instead and gives 17,13,17,17 including the return.

The vertex geometry realizes all three candidate pairs. It supplies no preferred handedness or common/difference assignment. The fixed pair is a local detector. Its middle reading is protected by equal magnitudes, while the endpoint 13 requires the initial equality $q=r\ne p$. Changing p through r at fixed q tests the predicted middle null. The global response, the local chirality response and the chamber swap can therefore be distinguished experimentally.
