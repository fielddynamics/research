"""Exact classification of flat, rotation-invariant signs on the Test 45 read."""
from itertools import product, combinations
from pathlib import Path
import json
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-45-hexagram-return"))
from verify_return import W, R, J, Q, I, pairs, save, projections
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def cycles(*perms):
    remaining = set(range(64))
    result = []
    while remaining:
        block = {min(remaining)}
        while True:
            new = block.union(*(set(p[list(block)]) for p in perms))
            if new == block:
                break
            block = new
        remaining -= block
        result.append(sorted(block))
    return result


def search(H, orbits):
    """Enumerate signs with DC sign fixed at +1. Keep exact integer spectra."""
    reps = [block[0] for block in orbits]
    owner = np.empty(64, dtype=int)
    for i, block in enumerate(orbits):
        owner[block] = i
    compressed = np.array([H[reps][:, block].sum(axis=1) for block in orbits],
                          dtype=np.int16)
    assert np.all(compressed[0] == 1)
    assert np.array_equal(compressed[1:, 0], np.full(21, 3))
    hits = []
    candidates = 0
    for start in range(0, 2**21, 2**14):
        nums = np.arange(start, start+2**14)
        bits = ((nums[:, None] >> np.arange(21)) & 1).astype(np.int16)
        signs = 1-2*bits
        chosen = signs[signs.sum(axis=1) == -3]
        candidates += len(chosen)
        hits.append(chosen[(abs(1+chosen@compressed[1:]) == 8).all(axis=1)])
    signs = np.vstack(hits)
    assert candidates == 293930
    return np.c_[np.ones(len(signs), dtype=np.int16), signs][:, owner]


def polynomials():
    """Generate signs of the nine independent invariant binary polynomials."""
    x = np.array(pairs, dtype=np.int16)
    a, b = [(col[:, None] >> np.arange(2, -1, -1)) & 1 for col in x.T]
    basis = list((a+b+a*b).T)
    for i, j in combinations(range(3), 2):
        basis.append(a[:, i]*b[:, j]+a[:, j]*b[:, i])
        basis.append(a[:, i]*a[:, j]+b[:, i]*b[:, j]+a[:, i]*b[:, j])
    return 1-2*((np.array(list(product((0, 1), repeat=9)), dtype=np.int16) @ basis) % 2)


def run():
    H = np.array(8*W, dtype=np.int16)
    r, j = [np.array(A, dtype=np.int16).argmax(axis=0) for A in (R, J)]
    assert np.array_equal(H@H, 64*np.eye(64))
    assert np.array_equal(H[:, r][r, :], H)
    rot, both = cycles(r), cycles(r, j)
    assert [len(k) for k in rot] == [1]+[3]*21 and len(both) == 15
    signs = search(H, rot)
    assert np.all(signs[:, r] == signs) and np.all(abs(signs@H) == 8)
    # Independent check via quadratic Boolean polynomials and their polar forms.
    polys = polynomials()
    assert np.array_equal(polys[:, r], polys) and len(set(map(tuple, polys))) == 512
    lookup = {}
    for m, s in enumerate(polys):
        ix = np.arange(64)
        polar_signs = s[ix[:, None] ^ ix] * s[:, None] * s
        assert all(np.array_equal(polar_signs[:, ix ^ (1 << i)],
                                  polar_signs * polar_signs[:, [1 << i]]) for i in range(6))
        nonsingular = np.count_nonzero((polar_signs == 1).all(axis=1)) == 1
        assert nonsingular == bool(np.all(abs(s@H) == 8))
        if nonsingular:
            lookup[tuple(s)] = format(m, "09b")
    assert set(lookup) == set(map(tuple, signs))
    # Every sign chord has the same total squared kernel norm. A flat
    # impulse splits it into 64 equal shares at all 64 translated inputs.
    ix = np.arange(64)
    rows = []
    for s in signs:
        image = H@s
        assert np.array_equal((H*s)@H, image[ix[:, None] ^ ix])
        assert image@image == 4096
        dual = tuple(-image//8)
        assert dual in lookup
        rows.append(dict(code=lookup[tuple(s)], dual=lookup[dual],
                         exchange=int(np.array_equal(s[j], s)),
                         anti_self_dual=int(np.array_equal(image, -8*s)),
                         signs="".join("+" if k == 1 else "-" for k in s)))
    rows.sort(key=lambda row: row["code"])
    prod = next(row for row in rows if row["code"] == "111000000")
    assert prod["anti_self_dual"] and prod["exchange"]
    assert prod["signs"] == "".join("+" if (a | b).bit_count()%2 == 0 else "-"
                                    for a, b in pairs)
    # Post-census identity. Independently reconstruct the four masks.
    codes = {row["code"] for row in rows if row["exchange"] and row["anti_self_dual"]}
    assert codes == {"111000000", "100000010", "010001000", "001100000"}
    four = [sp.diag(*[1 if c == "+" else -1 for c in row["signs"]])
            for row in rows if row["code"] in codes]
    reflection = four[0]*four[1]*four[2]*four[3]
    assert reflection == 2*Q-I
    assert sp.prod(W*D*W for D in four) == W*reflection*W
    # Verify the return on the same mixed subspace as Tests 45 and 49.
    K, M = projections()["P"]
    step = K*W*reflection*W
    assert step*M == -M/2 and step**3*M == -M/8
    assert (step**3*M).T*(step**3*M) == M/64
    save(HERE/"chords.csv", rows)
    counts = dict(keys=64, sign_operators=2**64, rotation_keys=len(rot), joint_keys=len(both),
                  tested_mod_sign=2**21, flat_mod_sign=len(rows),
                  exchange_flat=sum(row["exchange"] for row in rows),
                  anti_self_dual=sum(row["anti_self_dual"] for row in rows),
                  both=sum(row["anti_self_dual"]*row["exchange"] for row in rows))
    (HERE/"counts.json").write_text(json.dumps(counts, indent=2)+"\n")
    print(counts)


if __name__ == "__main__":
    run()
