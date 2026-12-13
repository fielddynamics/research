#!/usr/bin/env python3
"""Direct bond-current test, using the Stage VII 33-site Hamiltonian and rho."""
from itertools import combinations, permutations
import numpy as np
import sympy as sp
from verify_hodge import geometry, local_map


def asarray(a):
    return np.array(a, dtype=float)


def setup():
    s, _, v, signs, l, d = geometry()
    # Site numbers 0..7 are bases, 8..31 are outside, 32 is the centre.
    ids = {(c, i, j): 8+k for k, (c, i, j) in enumerate(
        (c, i, j) for c in range(2) for i, j in permutations(range(4), 2))}
    h = sp.zeros(33)

    def bond(i, j, weight=-1):
        if h[i, j] or i == j:
            raise AssertionError("duplicate bond")
        h[i, j] = h[j, i] = weight

    embedding = sp.zeros(33, 9)
    rings = []
    for c in range(2):
        for i in range(4):
            base = 4*c+i
            embedding[base, 6:9] = s.row(i)
            h[base, base] = -sp.Rational(99, 10)
            bond(base, 32)
            others = [j for j in range(4) if i != j]
            # Outward ordering by tile centroids, proportional to +/- (3s_i - s_j).
            a, b, _ = [3*s.row(i)-s.row(j) for j in others]
            if a.cross(b).dot(signs.row(base)) < 0:
                others.reverse()
            ring = [ids[c, i, j] for j in others]
            rings.append(ring)
            for left, right in combinations(ring, 2):
                bond(left, right)
            for j in others:
                site = ids[c, i, j]
                embedding[site, :3] = s.row(i)
                embedding[site, 3:6] = s.row(j)
                bond(site, base, -2)
                bond(site, 4*(1-c)+j)
                if c == 0:
                    bond(site, ids[1, j, i], -sp.S.Half)
                    bond(base, 4+j)
    m = sp.Matrix([[-2, sp.S.Half, -2], [-sp.S.Half, 1, -1],
                   [-5, -1, -sp.Rational(89, 10)]])
    if sum(h[i, j] != 0 for i, j in combinations(range(33), 2)) != 104:
        raise AssertionError("bond count")
    if h*embedding != embedding*sp.kronecker_product(m, sp.eye(3)):
        raise AssertionError("collective dynamics")
    eig = sp.Matrix([sp.Rational(1, 3), 1, -sp.Rational(4, 15)])
    low = sp.Matrix([-7+2*sp.sqrt(22), 1, 10])
    for col, value in [(eig, sp.Rational(11, 10)), (low, -sp.Rational(11, 2)-sp.sqrt(22))]:
        if (m*col-value*col).applyfunc(sp.simplify) != sp.zeros(3, 1):
            raise AssertionError("eigenbranch")
    drive_x = sp.Matrix(sp.symbols("x y z", real=True))
    cw = sp.Matrix(sp.symbols("a b c", real=True))
    cv = sp.Matrix(sp.symbols("d e f", real=True))
    hx, _ = local_map(drive_x, v, l, d)
    stream = -sp.Rational(3, 32)*v*cw
    rings_mean = signs*cv/16
    work = (rings_mean.T*hx*stream)[0]
    if sp.expand(work+sp.Rational(3, 128)*drive_x.dot(cw.cross(cv))) != 0:
        raise AssertionError("symbolic cross law")
    if sp.expand(work.subs(dict(zip(cv, cw)))) != 0:
        raise AssertionError("aligned null")
    print("PASS  exact contraction of the stream and ring formulas, aligned null")
    print("PASS  33 sites, 104 bonds, exact 9-column reduction and two eigenbranches")

    # Associate each directed central bond with its oriented primal edge.
    edges = []
    for i, j in permutations(range(4), 2):
        direction = signs.row(i).cross(signs.row(4+j))/2
        match = [(k, int(o)) for k in range(12) for o in (1, -1)
                 if d[k, i] and d[k, 4+j] and o*(l.T*v).row(k) == direction]
        if len(match) != 1:
            raise AssertionError("primal edge orientation")
        edges.append((i, 4+j, *match[0]))
    if len({k for _, _, k, _ in edges}) != 12:
        raise AssertionError("primal edge coverage")
    drive = np.stack([asarray(local_map(sp.eye(3).col(i), v, l, d)[0]) for i in range(3)])
    return (asarray(h), asarray(embedding), rings, edges, asarray(l),
            asarray(v), asarray(signs), drive, asarray(eig), asarray(low))


def check():
    h, emb, rings, edges, l, vertices, faces, maps, eig, low = setup()
    rho = np.sqrt(3)/8
    rng = np.random.default_rng(3307)
    inverse = np.linalg.pinv(l.T)

    def chirality(v):
        return np.real(-1j*np.cross(v.conj(), v))

    def close(a, b):
        np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)

    def read(coords):
        wave = rho*emb@coords.ravel()
        bonds = 2*h*np.imag(np.outer(wave, wave.conj()))
        ring = np.array([np.mean([bonds[i, j] for i, j in zip(ids, ids[1:]+ids[:1])])
                         for ids in rings])
        signal = np.empty(12)
        for i, j, k, o in edges:
            signal[k] = o*bonds[i, j]
        stream = inverse@signal
        close(l.T@stream, signal)
        cw, cv = chirality(coords[2]), chirality(coords[1])
        close(stream, -2*rho**2*vertices@cw)
        close(ring, faces@cv/16)
        coeff = np.array([ring@a@stream for a in maps])
        close(coeff, -3/128*np.cross(cw, cv))
        return coeff

    for _ in range(128):
        z = rng.normal(size=3)+1j*rng.normal(size=3)
        amplitudes = rng.normal(size=3)+1j*rng.normal(size=3)
        close(read(np.outer(amplitudes, z)), np.zeros(3))
        read(rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)))
    print("PASS  128 shared polarizations give zero and 128 general triplets obey the cross law")
    # Spatial directions have unit norm. The common wave normalization is arbitrary.
    a, b = np.array([[0, 1, 1j], [1j, 0, 1]], complex)/np.sqrt(2)
    first, second = eig*a, low*b
    norm = np.linalg.norm(rho*emb@(first+second).ravel())
    samples = []
    for t in 2*np.pi*np.arange(64)/64:
        coords = (first+np.exp(1j*t)*second)/norm
        close(np.linalg.norm(rho*emb@coords.ravel()), 1)
        samples.append(read(coords))
    mean = np.mean(samples, axis=0)
    target = (-3/128)*((4/15)**2-100)*np.cross(chirality(a), chirality(b))/norm**4
    close(mean, target)
    if mean[2] <= 0:
        raise AssertionError("two-mode positive control failed")
    print("PASS  normalized two-frequency drive, 64 phases over a beat")
    print(f"Average coefficient along z = {mean[2]:.12g} (model units)")
    print("The two-current coefficient is axial. Its contraction with a polar field changes sign under reflection.")


if __name__ == "__main__":
    check()
