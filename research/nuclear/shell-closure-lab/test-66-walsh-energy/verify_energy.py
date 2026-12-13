"""Full signed Walsh-gain distributions for the two Test 49 preparations."""
from pathlib import Path
import sys
from collections import Counter
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'test-49-reset-symmetry'))
from verify_symmetry import LAB, h, budget, loads, odd, save, table

if not __debug__:
    raise RuntimeError("Assertions must be enabled.")


def weight(a, b):
    return 3*a*a+b*b


def count(signals):
    """Count all signs reaching every pair of output coordinates, including null keys."""
    states = Counter({(0, 0): 1})
    for a, b in signals:
        updated = Counter()
        for (u, v), n in states.items():
            updated[u+a, v+b] += n
            updated[u-a, v-b] += n
        states = updated
    histogram = Counter()
    for (a, b), n in states.items():
        histogram[weight(a, b)] += n
    assert sum(histogram.values()) == 2**64
    assert sum(k*n for k, n in histogram.items()) == 2**64 * sum(weight(*s) for s in signals)
    return histogram


def run():
    K, M, _ = odd()
    scale, target = budget()
    modes = table(LAB/'test-48-mode-routing/modes.csv')
    u, w = [sp.Matrix([int(r['integer']) for r in modes if r['mode'] == t])
            for t in ('responsive', 'fixed')]
    assert u*u.T/12 + w*w.T/36 == M
    keys = table(LAB/'test-65-walsh-keys/chords.csv')
    chords = {r['code']: [1 if c == '+' else -1 for c in r['signs']] for r in keys}
    four = [k['code'] for k in keys if k['exchange'] == k['anti_self_dual'] == '1']
    product = [int(sp.prod(chords[c][i] for c in four)) for i in range(64)]
    assert len(four) == 4 and sp.diag(*product) == 2*h.Q-h.I
    wu, ww = h.W*u, h.W*w
    results, hist = [], []
    for parent, skip, y in loads():
        den = y.dot(K*y)
        for name, x in [('raw', y), ('stored', K*y)]:
            wx = h.W*x
            signals = [(24*a*c, 24*b*c) for a,b,c in zip(wu, ww, wx)]
            assert all(a.is_Integer and b.is_Integer for a,b in signals)
            signals = [(int(a), int(b)) for a, b in signals]
            def score(mask):
                a = sum(v*t[0] for v, t in zip(mask, signals, strict=True))
                b = sum(v*t[1] for v, t in zip(mask, signals, strict=True))
                return weight(a, b)
            unit = 1/(36*24**2*den)
            assert score([1]*64)*unit == x.dot(M*x)/den
            dist = count(signals)
            if skip == 4:
                assert dist == {0: 2**64} and not any(a or b for a, b in signals)
                if name == "raw":
                    support = [h.words[i] for i, t in enumerate(wx) if t != 0]
                    assert support == [(i, 0, 0) for i in range(4)]
                    assert all(not (wu[i] or ww[i]) for i,t in enumerate(wx) if t != 0)
            elif name == "raw":
                assert sorted((abs(a), abs(b)) for a,b in signals) == [(0,0)]*58+[(12,0)]*6
                assert dist == {3*(12*n)**2: m*2**58 for n,m in zip((0,2,4,6),(20,30,12,2))}
            flat = {c: score(mask) for c,mask in chords.items()}
            assert set(flat.values()) <= set(dist)
            peak = max(dist)
            key = dict(parent=parent, omitted=skip if skip < 4 else "none",
                       load="C" if skip < 4 else "O", preparation=name)
            results.append(dict(**key, denominator=str(den),
                                active=sum(bool(a or b) for a,b in signals),
                                distinct=len(dist), max_masks=dist[peak],
                                peak_fraction=str(peak*unit), max_keV=float(peak*unit*scale),
                                reaches=int(bool(peak*unit >= target)),
                                flat_max_keV=float(max(flat.values())*unit*scale),
                                four_max_keV=float(max(flat[c] for c in four)*unit*scale),
                                separable_keV=float(flat["111000000"]*unit*scale),
                                product_keV=float(score(product)*unit*scale)))
            for val, num in sorted(dist.items()):
                hist.append(dict(**key, fraction=str(val*unit), keV=float(val*unit*scale),
                                 sign_masks=num))
    assert len(results) == 40
    save(HERE/'bounds.csv',results)
    save(HERE/'distribution.csv',hist)
    for label in ('raw','stored'):
        for elem in ('C','O'):
            subset = [r for r in results if r['preparation']==label and r['load']==elem]
            print(label, elem, {k:max(r[k] for r in subset) for k in
                                  ('active','distinct','max_keV','flat_max_keV','four_max_keV',
                                   'separable_keV','product_keV','reaches')})
    print("Conditional target (keV)",float(scale*target))


if __name__ == '__main__':
    run()
