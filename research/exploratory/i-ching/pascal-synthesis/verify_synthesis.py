"""Rebuild the 64-address concordance and check the two synthesis identities.

Run with -B. By default the CSV must agree byte for byte. Use --write to
refresh it after reviewing any changes to the studies. No network access.
"""
import argparse
import csv
from fractions import Fraction
import io
from math import factorial, prod
from pathlib import Path
import sys

import verify_pascal_iching as first

HERE = Path(__file__).resolve().parent
GRAVITY = HERE.parents[2] / 'gravity'
sys.path.insert(0, str(GRAVITY / 'aperture-source'))
import source as last
import numpy as np
import sympy as sp


def rows(name):
    with (GRAVITY / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def digits(w):
    return ''.join(map(str, w))


def concordance(z, wz, plus, minus):
    records = rows('hexagram-controls/hexagrams.csv')
    study20 = {r['word']: r for r in rows('pascal-selection/words.csv')}
    study21 = {r['word']: r for r in rows('tetrad-comparisons/apertures.csv')}
    contacts = rows('tetb-transfer/contacts.csv')
    pair = {r[a]: r[b] for r in contacts for a, b in
            [('cell', 'partner'), ('partner', 'cell')]}
    assert len(records) == len(study20) == 64
    assert len(contacts) == 12 and set(pair) == set(study21) == set(map(digits, first.INNER))
    text = io.StringIO()
    table = csv.writer(text, lineterminator='\n')
    table.writerow(['lines_bottom_up', 'lower', 'upper', 'solid_lines', 'word',
                    'e0', 'e1', 'e2', 'e3', 'multinomial', '64r2', 'odd_mask_hits',
                    'shared_111', 'turn_representative', 'field_sector', 'chi',
                    'W_chi', 'chi_plus', 'chi_minus', 'contact_partner', 'opposite_word'])
    for r in sorted(records, key=lambda v: v['lines_bottom_up']):
        bits = r['lines_bottom_up']
        a, b = int(bits[:3], 2), int(bits[3:], 2)
        w = first.word(a, b)
        label = digits(w)
        e = [sum(p for k, p in zip(w, (4, 2, 1)) if k == j) for j in range(4)]
        coef = factorial(7) // prod(map(factorial, e))
        rr = 4*sum(k*k for k in e)-49
        row = study20[label]
        assert tuple(int(row[k]) for k in ('multinomial', '64r2', 'chi', 'W_chi')) == (
            coef, rr, z[w], wz[w])
        partner = opposite = ''
        if label in study21:
            ap = study21[label]
            partner, opposite = digits(first.contact(w)), label[::-1]
            assert partner == pair[label] == ap['partner']
            assert ap['face_omits'] == str(6-sum(w))
            assert z[w] == int(ap['chi']) == -z[w[::-1]] == -z[first.contact(w)]
            assert tuple(Fraction(ap[k]) for k in ('px','py','pz')) == tuple(
                Fraction(study21[partner][k]) for k in ('px','py','pz'))
            i, j, k = w
            ell = 6-sum(w)
            assert last.m.point((i, j, k, ell)) == (
                -2*last.V[:, ell]/3 - last.m.point((k, j, i, ell)))
        table.writerow([bits, r['lower'], r['upper'], bits.count('1'), label,
                        *e, coef, rr, first.mask(a, b), r['shared_111'],
                        digits(first.orbit(w)), r['sector'], z[w], wz[w],
                        plus[w], minus[w], partner, opposite])
    print('64 matching addresses, 12 physical contacts and 24 opposite-side registrations.')
    return text.getvalue().encode()


def split():
    z = {w: first.chi(w) for w in first.WORDS}
    wz = first.walsh(z)
    plus = {w: (z[w]+wz[w])/2 for w in z}
    minus = {w: (z[w]-wz[w])/2 for w in z}
    assert first.walsh(plus) == plus
    assert first.walsh(minus) == {w: -v for w, v in minus.items()}
    assert sum(z[w]*wz[w] for w in z) == -12
    assert sum(plus[w]*minus[w] for w in z) == 0
    assert [sum(v*v for v in signal.values()) for signal in (plus, minus)] == [6, 18]
    # Study 19 constructs the triangle directly from its own tile order.
    native = last.m.previous.st19
    v = {k: int(t) for k, t in zip(native.PAIRS, native.TRI)}
    assert first.load(plus) == v
    assert first.load(minus) == {k: -t for k, t in v.items()}
    assert first.load(wz) == {k: 2*t for k, t in v.items()}
    assert sum(t*t for t in v.values()) == 6
    print('Walsh components have squared norms 6 and 18. Contact signals are +v and -v.')
    print('The Walsh-first signal equals twice the independent Study 19 triangle.')
    return z, wz, plus, minus


def vacancy():
    # Hold the same small amplitude at both records. Remove the known
    # quadratic energy before comparing the local costs for equal/opposite signs.
    t, h = sp.symbols('t h', positive=True)
    r = t*h
    extra = 2*(-2*r-2*sp.log(1-r)-r*r)
    assert sp.limit(extra/t**3, t, 0, dir='+') == 4*h**3/3
    assert last.rate4((1, 0, -1), contrast=h**2) == sp.I*h**2/24
    for eta in (0., .25, .5, 1.):
        equal = np.zeros(60, complex)
        equal[:2] = .001
        opposite = equal.copy()
        opposite[1] *= -1
        observed = (last.potential(opposite, 'pair', contrast=eta) /
                    last.potential(equal, 'pair', contrast=eta))
        assert abs(observed - eta**1.5) < .00015
        times = np.array([.01, .02])
        scaled = last.amplitude(last.evolve(times, contrast=eta))/times**4
        assert abs(2*scaled[0]-scaled[1]-1j*eta/24) < 1.e-5
    print('Local extra-energy ratio tends to eta^(3/2). Fourth-order gain ratio is eta.')
    print('Independent numerical checks at eta = 0, 1/4, 1/2 and 1 passed.')


def main():
    if not __debug__:
        raise RuntimeError('Assertions are required. Run without -O.')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    first.register()
    first.polynomial()
    first.uniqueness()
    first.transfer()
    first.compare(GRAVITY/'hexagram-controls/hexagrams.csv',
                  GRAVITY/'trigram-routes/schedule.csv', first.routes())
    table = concordance(*split())
    vacancy()
    out = HERE/'concordance.csv'
    if args.write:
        out.write_bytes(table)
    assert out.read_bytes() == table
    print('PASS')


if __name__ == '__main__':
    main()
