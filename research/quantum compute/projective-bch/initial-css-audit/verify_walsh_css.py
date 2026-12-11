"""Construct and check two length-64 binary CSS codes from quadratic evaluations."""

from itertools import combinations
import json


POINTS = range(64)
PAIRS = list(combinations(range(6), 2))
MATCHING = {(0, 1), (2, 3), (4, 5)}


def parity(value):
    return value.bit_count() % 2


def monomial(indices):
    mask = sum(1 << index for index in indices)
    return sum(1 << point for point in POINTS if point & mask == mask)


def remainder(word, pivots):
    for bit in sorted(pivots, reverse=True):
        if word & (1 << bit):
            word ^= pivots[bit]
    return word


def echelon(rows):
    pivots = {}
    for row in rows:
        reduced = remainder(row, pivots)
        if reduced:
            pivots[reduced.bit_length() - 1] = reduced
    return pivots


def syndrome(word, checks):
    return sum(parity(word & row) << index for index, row in enumerate(checks))


def omega(point):
    rotated = 0
    for index in range(0, 6, 2):
        first, second = (point >> index) & 1, (point >> (index + 1)) & 1
        rotated |= second << index
        rotated |= (first ^ second) << (index + 1)
    return rotated


def permute(word):
    return sum(1 << omega(point) for point in POINTS if word & (1 << point))


def certify_no_words_below_eight(checks):
    # Two distinct weight <= 3 words with the same syndrome would have a
    # nonzero difference of weight <= 6. Every word of weight <= 6 splits
    # into two such words. The all-ones check excludes every odd weight.
    assert checks[0] == monomial(())
    column_syndromes = [syndrome(1 << point, checks) for point in POINTS]
    seen = {0}
    for weight in (1, 2, 3):
        for columns in combinations(column_syndromes, weight):
            accumulated = 0
            for column in columns:
                accumulated ^= column
            assert accumulated not in seen
            seen.add(accumulated)
    return len(seen)


def verify_code(x_checks, z_checks):
    x_pivots, z_pivots = echelon(x_checks), echelon(z_checks)
    assert len(x_pivots) == len(x_checks)
    assert len(z_pivots) == len(z_checks)
    assert all(not parity(x & z) for x in x_checks for z in z_checks)
    assert all(not remainder(permute(x), x_pivots) for x in x_checks)
    assert all(not remainder(permute(z), z_pivots) for z in z_checks)
    low_x = certify_no_words_below_eight(z_checks)
    low_z = certify_no_words_below_eight(x_checks)
    witness = monomial((0, 1, 2))
    assert witness.bit_count() == 8
    assert not syndrome(witness, x_checks) and not syndrome(witness, z_checks)
    assert remainder(witness, x_pivots) and remainder(witness, z_pivots)
    return {
        "parameters": [64, 64 - len(x_pivots) - len(z_pivots), 8],
        "x_rank": len(x_pivots),
        "z_rank": len(z_pivots),
        "distinct_weight_at_most_three_syndromes_for_x_errors": low_x,
        "distinct_weight_at_most_three_syndromes_for_z_errors": low_z,
        "omega_permutation_preserves_both_stabilizer_spaces": True,
        "logical_weight_eight_support": [p for p in POINTS if witness & (1 << p)],
    }


def weight_eight_moment_witness():
    # The base support {0, e_1,...,e_6, (1,...,1)} has a zero first moment
    # and alternating second moment with all off-diagonal entries equal to 1.
    def form(left, right):
        return (parity(left) * parity(right)) ^ parity(left & right)

    pool = [1 << index for index in range(6)]
    rows = []
    while pool:
        first = pool.pop(0)
        partner = next(index for index, vector in enumerate(pool) if form(first, vector))
        second = pool.pop(partner)
        rows.extend((first, second))
        pool = [
            vector ^ (form(vector, second)*first) ^ (form(vector, first)*second)
            for vector in pool
        ]
    base = [0, 63, *(1 << index for index in range(6))]
    support = sorted(
        sum(parity(row & point) << index for index, row in enumerate(rows)) for point in base
    )
    assert len(set(support)) == 8
    word = sum(1 << point for point in support)
    assert not syndrome(word, [monomial(())] + [monomial((i,)) for i in range(6)])
    for pair in PAIRS:
        assert parity(word & monomial(pair)) == (pair in MATCHING)
    return word, support


def main():
    assert all(omega(omega(omega(point))) == point for point in POINTS)
    assert [point for point in POINTS if omega(point) == point] == [0]
    affine = [monomial(())] + [monomial((index,)) for index in range(6)]
    quadratic = {pair: monomial(pair) for pair in PAIRS}
    rm2 = affine + list(quadratic.values())
    matching_checks = [quadratic[(0, 1)] ^ quadratic[pair] for pair in ((2, 3), (4, 5))]
    restricted = affine + [quadratic[pair] for pair in PAIRS if pair not in MATCHING] + matching_checks

    results = {
        "field_address_space": {"points": 64, "fixed_points": 1, "length_three_orbits": 21},
        "walsh_reed_muller": verify_code(rm2, rm2),
        "symplectically_invariant_subcode": verify_code(restricted, rm2),
    }
    extra_z, support = weight_eight_moment_witness()
    extra_x = quadratic[(0, 1)]
    assert not syndrome(extra_z, restricted)
    assert not syndrome(extra_x, rm2)
    assert parity(extra_z & extra_x) == 1
    assert remainder(extra_z, echelon(rm2)) and remainder(extra_x, echelon(restricted))
    results["extra_logical_pair"] = {
        "x_logical_weight": extra_x.bit_count(),
        "z_logical_weight": extra_z.bit_count(),
        "z_logical_support": support,
        "anticommutes": True,
    }
    # The quadratic x0*x1 + x2*x3 + x4*x5 belongs to RM(2,6) and has
    # weight 28. On the uniform stabilizer coset, bare transversal T
    # therefore assigns a different phase to this word than to the zero word.
    phase_test = quadratic[(0, 1)] ^ quadratic[(2, 3)] ^ quadratic[(4, 5)]
    assert phase_test.bit_count() == 28 and phase_test.bit_count() % 8 == 4
    results["standard_rm_code_bare_transversal_T_witness_weight"] = phase_test.bit_count()
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    main()
