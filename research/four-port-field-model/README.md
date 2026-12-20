# A circular field read through four ports

*Exploration note, Field Dynamics Research, 19 December 2026. Status: research, not a paper and not a proof. Verification: `python -m pytest -q test_four_port_field.py` (10 exact checks, sympy, about 2 seconds).*

`Field Envelope` `Coupling Ports` `port ratio` `spherical design` `four-phase` `electron mass` `exploration`

---

## Why look

Paper V draws a spherical Field Envelope, whose signature is $\pi$, around a tetrahedral Field Chamber whose four faces are the Coupling Ports. It converts between the two with the Port Ratio $\sqrt{k/\pi} = 1.128$. Paper IV uses that ratio to obtain the electron mass from the Hubble constant:
$$m_e = \left(\frac{H e^4 \sqrt{k/\pi}}{2\pi k^2 G (4\pi\varepsilon_0)^2 c^3}\right)^{1/3},$$
which gives $9.100\times10^{-31}$ kg at $H = 70$ km/s/Mpc, 0.10% below the measured value (check D1). Both papers leave the ratio's mechanism open: Paper IV calls it a dimensional argument, and Paper V says the physical mechanism is not established.

This note builds the picture as an exact model, a sphere containing the cube, the stellated octahedron and the four ports, to see what it gives and to serve as a base for further algebra.

## The model

The cube is $[-1, 1]^3$. One tetrahedron has vertices $s_i$, the four sign vectors with product $+1$. Its faces are the ports: face $i$ is opposite $s_i$, lies in the plane $s_i\cdot x = -1$, and has outward unit normal $n_i = -s_i/\sqrt3$. The other tetrahedron has vertices $-s_i$, and the two overlap in the central octahedron $|x| + |y| + |z| \le 1$. The statements below hold whichever tetrahedron is called TetA.

## What the model gives

**1. Three nested spheres [T, exact] (A1).** The port planes touch the sphere of radius $1/\sqrt3$. The octahedral core's six vertices, which are the tetrahedra's edge midpoints and the cube's face centres, lie on the sphere of radius 1. The stellated octahedron's eight tips, the cube's corners, lie on the sphere of radius $\sqrt3$.

**2. Each port takes exactly $\pi$ of the sphere [T, exact] (A2).** The four solid angles, computed with Van Oosterom and Strackee's formula (IEEE Trans. Biomed. Eng. 30, 125, 1983), are each $\pi$, so $4\pi = k\pi$. A point mass at the centre therefore sends a flux $\pi G m$ through each port. This is the mountain-scale proof's statement (Theorem 7), seen from the model. The four normals sum to zero: the ports are balanced.

**3. A displaced source writes its position into the port fluxes [T, exact] (A3).** Moving the source by $\delta$ changes port $i$'s share to $\pi + 4\,n_i\cdot\delta$ at first order, in these units. The four changes sum to zero, as Gauss's law requires, and they give $\delta$ back exactly, $\delta = \tfrac{3}{16}\sum_i \Delta\Omega_i\, n_i$, because the four normals form a tight frame.

**4. Four ports read every quadratic quantity exactly [T, exact; standard] (B1).** With each port weighted by its solid angle, the ports reproduce the sphere's zeroth, first and second moments: $\sum\pi = 4\pi$, $\sum\pi n = 0$, $\sum\pi\, n n^{\mathsf T} = \tfrac{4\pi}{3}I$. So any quantity quadratic in the field direction reads the same through the four ports as over the whole sphere. In the language of spherical designs, the tetrahedron is a 2-design (Delsarte, Goethals and Seidel, Geom. Dedicata 6, 363, 1977).

**5. At third order one chamber is handed [T, exact] (B2).** The cubic moment $\sum\pi\, n_x n_y n_z$ is $-4\pi/(3\sqrt3)$ for these ports and $+4\pi/(3\sqrt3)$ for the other chamber's. Over the sphere it is zero, and the eight ports of both chambers together, the cube's corners, give zero (a 3-design). This is the chiral read of the mountain-scale proof's Theorem 7: one chamber's ports mix a pull with a shear, with a sign set by the chamber, and the pair cancels it.

**6. A turning field drives the ports like a balanced four-phase stator [T, exact] (B3).** A vector turning in a plane, $v = x\cos\omega t + y\sin\omega t$, gives four port signals $n_i\cdot v$ that sum to zero at every instant and give $v$ back exactly, as the Clarke transform does for a three-phase machine (E. Clarke, *Circuit Analysis of A-C Power Systems*, 1943). With $q_i = s_i\cdot(x + iy)$, Proof 24's phase wedge $\mathrm{Im}(\bar q_i q_j)$ equals $(s_i\times s_j)\cdot(x\times y)$: the turning vector's axis, read on the six edges. Nothing in the ports moves; the phase lag between them carries the rotation.

## The port ratio

**C1. No quadratic read produces a port ratio [T, exact for the cases checked].** By result 4, the conversion factor between the sphere and the four ports is exactly 1 for every quadratic quantity: energy densities $|g|^2$, second moments, the Newtonian and curvature parts of the field. A non-quadratic read, the unsigned flux $\sum|n\cdot u|$, differs by an algebraic factor: none along a port normal, $2/\sqrt3$ along a cube axis. More generally, by Archimedes' hat-box theorem the sphere read of any function of the normal component is $2\pi$ times a one-dimensional integral over $[-1, 1]$, and the port read is $\pi$ times a finite sum. Comparing them does not produce a square root of $\pi$. So within the model, $\sqrt{k/\pi}$ cannot come from reading the field's flux or energy through the ports.

**C2. $k/\pi$ is a cube face over the field's cross-section [T for the identity; its use as the port ratio is a reading, E].** The sphere of radius 1, the one through the octahedral core's vertices, is the cube's insphere. Its shadow on a cube face is a disc of area $\pi$, and the face has area $2^{D-1}$. That area equals $D + 1 = k$ exactly when $2^D = 2(D+1)$, the closure condition that selects $D = 3$. So
$$\frac{k}{\pi} = \frac{\text{cube face}}{\text{field's shadow}}, \qquad \sqrt{k/\pi} = \frac{2}{\sqrt\pi},$$
the face's side over the side of a square with the shadow's area. This matches Paper V's reasoning that $k/\pi$ is a ratio of areas and the square root converts it to lengths.

**C3. Look-elsewhere control [T, exact].** The same model offers other sphere-to-polyhedron ratios. Cube volume over the insphere's, cube surface over the insphere's, and the cube's mean shadow over the insphere's shadow (Cauchy's formula) are all $6/\pi$. The tetrahedron's mean shadow over the same disc is $2\sqrt3/\pi$. The face ratio $k/\pi$ is singled out only by reading along a cube axis, so choosing it is a step the model does not take for us.

**What this locates.** The model rules out the flux and energy reads as the source of the port ratio, and it places $k/\pi$ exactly: as a ratio of a flat area to a circular cross-section, the one equal to $k$ because of the closure condition. It does not derive why a measurement of $H$ should pass through that ratio. That remains open, as Papers IV and V say.

## The electron mass

The calculation is exact once its factors are in place, and the papers give a reason for each (check D1):
- Paper IV's route from $H$ gives $9.100\times10^{-31}$ kg at $H = 70$ km/s/Mpc, 0.10% below the measured value. Its factor $\sqrt{k/\pi}$ is the port ratio, and the relation that carries it, from $a_0$ to $H$, is graded [E] in the repository.
- The route from $a_0$, $m_e = (a_0\alpha^2\hbar^2/k^2Gc^2)^{1/3}$, gives $9.097\times10^{-31}$ kg at $a_0 = 1.22\times10^{-10}\,\mathrm{m\,s^{-2}}$, 0.14% below. Its factor $k^2 = 16$ is the tetrad's sixteen components, engaged together because gravity is isotropic (Paper IV), and the data give $a_0/(Gm_e/r_e^2) = 15.93$. It is graded [D]. The electron-mass documentation page quotes $9.11\times10^{-31}$ kg for this route; the recomputed value is $9.097\times10^{-31}$ kg.

## Using the model for further algebra

The model turns questions about the envelope and the ports into exact computations. Four that follow from the results above:

1. **The SST's non-quadratic term through the ports.** By C1, only the part of the field that is not quadratic can read differently through the ports than over the sphere. In the SST that part is the added function $H = F - y$. Computing its port read for a displaced source, or in an external field, is the place where the four ports could matter for the dynamics.
2. **Moving sources and the flywheel.** Results 3 and 6 give the port signals of a source circling the centre. Comparing them with Proof 24's core currents, and with the axial torsion of turning frames in the [value at 001](../value-at-001/) note, would test the four-phase picture against the flywheel.
3. **The electron's closure sphere.** Placing the model at the closure radius $r_e$ would show whether the face-to-shadow ratio of C2 enters closure saturation itself, or only the relation between $a_0$ and $H$.
4. **Both chambers.** One chamber's ports are handed at third order and the pair is not (result 5). What that handedness means for the split between TetA and TetB is open.

## Premises, stated so that they can be tested

- *The ports are one tetrahedron's faces*, following Paper V.
- *Each port is weighted by its solid angle* in results 2–5. Other weightings would change the moments.
- *The field sphere in C2 is the one through the core's vertices.* Choosing that sphere, and reading along a cube axis, are choices made here.

## What this note does not show

- **No mechanism for the port ratio.** C2 is an exact identity; using it as the port ratio is a reading [E], and C3 shows that the model offers other ratios.
- **No new value of $H$ or $m_e$.** D1 recomputes Paper IV and the documentation.
- **No dynamics.** The four-phase picture (result 6) is exact kinematics; the flux results (2 and 3) are for a static Newtonian source.
- **No SST read yet.** The ports' read of the non-quadratic term is the first open computation above.

## How to run

```
python -m pytest -q test_four_port_field.py
```

Every check is exact except D1, which uses CODATA constants and $H = 70$ km/s/Mpc, $a_0 = 1.22\times10^{-10}\,\mathrm{m\,s^{-2}}$ (measured).
