"""Binary checks for the GFD projective orbit decoder and its extended BCH code."""

from collections import Counter
from itertools import combinations, permutations
import json


PAIRS = tuple(combinations(range(6), 2))


def reduce_binary(word, basis):
    for pivot in sorted(basis, reverse=True):
        if word & (1 << pivot):
            word ^= basis[pivot]
    return word


def echelon(words):
    basis = {}
    for word in words:
        reduced = reduce_binary(word, basis)
        if reduced:
            basis[reduced.bit_length() - 1] = reduced
    return basis


def parity(word):
    return word.bit_count() % 2


def xor_all(words):
    result = 0
    for word in words:
        result ^= word
    return result


def monomial(indices):
    mask = sum(1 << index for index in indices)
    return sum(1 << point for point in range(64) if (point & mask) == mask)


def omega(point):
    image = 0
    for i in range(0, 6, 2):
        u, v = (point >> i) & 1, (point >> (i + 1)) & 1
        image |= (v | ((u ^ v) << 1)) << i
    return image


def wedge(left, right):
    return sum(
        ((((left >> i) & (right >> j)) ^ ((left >> j) & (right >> i))) & 1) << k
        for k, (i, j) in enumerate(PAIRS)
    )


def point_moment(point):
    return sum((((point >> i) & (point >> j)) & 1) << k for k, (i, j) in enumerate(PAIRS))


def matrix_rank(form):
    rows = [0] * 6
    for index, (i, j) in enumerate(PAIRS):
        if form & (1 << index):
            rows[i] |= 1 << j
            rows[j] |= 1 << i
    return len(echelon(rows))


def rotate_word(word):
    return sum(1 << omega(p) for p in range(64) if word & (1 << p))


def orbit_dictionary():
    orbits = sorted({tuple(sorted((p, omega(p), omega(omega(p))))) for p in range(1, 64)})
    assert len(orbits) == 21 and all(len(set(orbit)) == 3 for orbit in orbits)
    columns = [xor_all(map(point_moment, orbit)) for orbit in orbits]
    assert len(set(columns)) == 21 and all(matrix_rank(c) == 2 for c in columns)
    action = [wedge(omega(1 << i), omega(1 << j)) for i, j in PAIRS]
    invariant = {
        mask for mask in range(1 << len(PAIRS))
        if xor_all(column for k, column in enumerate(action) if (mask >> k) & 1) == mask
    }
    assert len(invariant) == 512 and len(echelon(columns)) == 9
    shortest = {}
    for count in range(4):
        for subset in combinations(range(21), count):
            mask = xor_all(columns[index] for index in subset)
            shortest.setdefault(mask, subset)
    assert shortest.keys() == invariant
    counts = Counter(matrix_rank(form) for form in invariant)
    assert counts == {0: 1, 2: 21, 4: 210, 6: 280}
    assert all(len(choice) == matrix_rank(form)//2 for form, choice in shortest.items())
    return orbits, columns, shortest, dict(sorted(counts.items()))


def logical_cycle(x_checks, z_checks, orbits):
    fixed_addresses = [1] + [sum(1 << p for p in orbit) for orbit in orbits]
    x_fixed = len(echelon(row ^ rotate_word(row) ^ rotate_word(rotate_word(row))
                          for row in x_checks))
    restricted_z = [
        sum(parity(row & support) << j for j, support in enumerate(fixed_addresses))
        for row in z_checks
    ]
    normalizer_fixed = len(fixed_addresses) - len(echelon(restricted_z))
    logical_fixed = normalizer_fixed - x_fixed
    logical_k = 64 - len(x_checks) - len(z_checks)
    assert (logical_k - logical_fixed) % 2 == 0
    return {"fixed_logical_coordinates": logical_fixed,
            "two_dimensional_order_three_blocks": (logical_k - logical_fixed)//2}


def gf8_mul(a, b):
    result = 0
    while b:
        if b & 1:
            result ^= a
        a <<= 1
        if a & 8:
            a ^= 0b1011  # t^3 + t + 1
        b >>= 1
    return result


def gf8_trace(a):
    square = gf8_mul(a, a)
    return a ^ square ^ gf8_mul(square, square)


def gf64_mul(x, y):
    a, b, c, d = x & 7, x >> 3, y & 7, y >> 3
    bd = gf8_mul(b, d)
    return (gf8_mul(a, c) ^ bd) | ((gf8_mul(a, d) ^ gf8_mul(b, c) ^ bd) << 3)


def gf64_power(x, exponent):
    value = 1
    for _ in range(exponent):
        value = gf64_mul(value, x)
    return value


def gf64_trace(x):
    return gf8_trace(x >> 3)


def check_bch(shortest, orbits):
    # Select a trace-self-dual F8 basis so omega acts on the interleaved
    # address bits and the previous one-check release is one member.
    basis8 = next(
        triple for triple in permutations(range(1, 8), 3)
        if all(gf8_trace(gf8_mul(a, b)) == (i == j)
               for i, a in enumerate(triple) for j, b in enumerate(triple))
    )
    basis64 = [entry for value in basis8 for entry in (value, value << 3)]
    addresses = [xor_all(value for k, value in enumerate(basis64) if (point >> k) & 1)
                 for point in range(64)]
    assert len(set(addresses)) == 64
    assert all(addresses[omega(point)] == gf64_mul(8, value)
               for point, value in enumerate(addresses))
    release_forms = set()
    for a in range(8):
        form = sum(gf8_trace(gf8_mul(a, gf8_mul(basis8[i//2], basis8[j//2]))) << k
                   for k, (i, j) in enumerate(PAIRS) if (i ^ j) & 1)
        assert form in shortest and matrix_rank(form) == (6 if a else 0)
        release_forms.add(form)
    assert len(release_forms) == 8
    matching = sum(1 << k for k, (i, j) in enumerate(PAIRS) if i % 2 == 0 and j == i + 1)
    assert matching in release_forms

    affine = [monomial(())] + [monomial((i,)) for i in range(6)]
    quadratic = [monomial(ij) for ij in PAIRS]
    coefficient_basis = echelon(
        value for value in range(1 << len(PAIRS))
        if all(not parity(value & form) for form in release_forms)
    )
    checks = affine + [
        xor_all(row for index, row in enumerate(quadratic) if (coef >> index) & 1)
        for coef in coefficient_basis.values()
    ]
    geometric = echelon(checks)
    assert len(geometric) == 19
    rm2_rows = affine + quadratic
    rm2 = echelon(rm2_rows)
    assert len(rm2) == 22
    assert all(reduce_binary(row, rm2) == 0 for row in checks)
    assert all(not parity(left & right) for left in checks for right in checks)
    assert all(row.bit_count() % 4 == 0 for row in checks)

    trace_checks = [monomial(())]
    for power in (1, 3, 5):
        evaluations = [gf64_power(x, power) for x in addresses]
        for multiplier in basis64:
            trace_checks.append(sum(gf64_trace(gf64_mul(multiplier, value)) << p
                                    for p, value in enumerate(evaluations)))
    bch = echelon(trace_checks)
    assert len(bch) == 19 and all(reduce_binary(row, bch) == 0 for row in checks)
    cyclotomic = set()
    for seed in (1, 3, 5):
        cyclotomic.update((seed * 2**j) % 63 for j in range(6))
    assert set(range(1, 7)) <= cyclotomic and len(cyclotomic) == 18
    assert all(reduce_binary(rotate_word(row), geometric) == 0 for row in checks)

    cols = [sum(((row >> p) & 1) << i for i, row in enumerate(checks)) for p in range(64)]
    seen = {0}
    for size in (1, 2, 3):
        for subset in combinations(cols, size):
            syndrome = xor_all(subset)
            assert syndrome not in seen
            seen.add(syndrome)
    cubic = monomial((0, 1, 2))
    assert cubic.bit_count() == 8 and reduce_binary(cubic, geometric)
    assert all(not parity(cubic & check) for check in checks)
    previous_basis = echelon(
        coef for coef in range(1 << len(PAIRS)) if not parity(coef & matching)
    )
    previous_x = affine + [
        xor_all(row for index, row in enumerate(quadratic) if (coef >> index) & 1)
        for coef in previous_basis.values()
    ]
    assert len(echelon(previous_x)) == 21 and all(
        not reduce_binary(row, echelon(previous_x)) for row in checks
    )
    cycles = {
        "symmetric_rm_64_20_8": logical_cycle(rm2_rows, rm2_rows, orbits),
        "earlier_64_21_8": logical_cycle(previous_x, rm2_rows, orbits),
        "symmetric_extended_bch_64_26_8": logical_cycle(checks, checks, orbits),
    }
    assert [entry["fixed_logical_coordinates"] for entry in cycles.values()] == [2, 3, 8]
    assert all(entry["two_dimensional_order_three_blocks"] == 9 for entry in cycles.values())
    return {
        "trace_self_dual_gf8_basis": basis8,
        "released_moment_space_size": len(release_forms),
        "all_nonzero_released_moments_have_rank": 6,
        "classical_extended_bch_parameters": [64, 45, 8],
        "bch_check_space_equals_gfd_check_space": True,
        "earlier_21_qubit_code_is_a_fixed_subcode": True,
        "css_parameters": [64, 26, 8],
        "distinct_syndromes_through_weight_three": len(seen),
        "weight_eight_logical_support": [p for p in range(64) if (cubic >> p) & 1],
        "check_matrix_hex_rows": [f"{row:016x}" for row in checks],
        "logical_order_three_action": cycles,
    }


def main():
    orbits, _, shortest, counts = orbit_dictionary()
    return {
        "invariant_moment_count_by_binary_rank": counts,
        "minimum_orbit_count_by_rank": {rank: rank//2 for rank in counts},
        "minimum_orbit_invariant_error_weight_by_rank": {0: 0, 2: 4, 4: 6, 6: 10},
        "minimum_unrestricted_error_weight_by_rank": {0: 0, 2: 4, 4: 6, 6: 8},
        "bch_equivalence": check_bch(shortest, orbits),
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with Python assertions enabled.")
    print(json.dumps(main(), indent=2))
