"""Certify the single-frequency chamber read in SWING.md and check the live engine."""
import itertools
import numpy as np
import sympy as sp

from ranks import integer_matrix, kernel
from reference.gfd64.model import full
from memory_audit import js


def certify_spectrum():
    h = (2 * full()).astype(np.int64)
    assert np.array_equal(2 * full(), h)
    char = sp.Poly.from_list(integer_matrix(h).charpoly(), sp.Symbol('t'))
    factors = char.factor_list()[1]
    rational = {-int(f.nth(0)): m for f, m in factors if f.degree() == 1}
    assert rational == {2: 1, 4: 6, 10: 6, 12: 1}
    polys = [f for f, m in factors if f.degree() > 1]
    degrees = [f.degree() for f in polys]
    assert degrees == [3, 3, 5, 5, 6, 6, 9, 11]

    # Dedekind cycle types for one polynomial or a coprime pair.
    pairs = set(itertools.combinations_with_replacement(range(len(polys)), 2))
    witnesses = {}
    for p in sp.primerange(3, 100):
        reduced = [f.set_modulus(p) for f in polys]
        cycles = []
        for f in reduced:
            factors = f.factor_list()[1]
            cycles.append(sorted(g.degree() for g, m in factors)
                          if all(m == 1 for g, m in factors) else [])
        for i, j in sorted(pairs):
            if i == j:
                valid = cycles[i] == [1, degrees[i]-1]
            else:
                valid = reduced[i].gcd(reduced[j]).degree() == 0 and (
                    (len(cycles[i]) == 1 and 1 in cycles[j]) or
                    (len(cycles[j]) == 1 and 1 in cycles[i]))
            if valid:
                witnesses[i, j] = p
                pairs.remove((i, j))
        if not pairs:
            break
    assert not pairs, pairs
    print('Factor degrees of the nonrational part:', degrees)
    print('Prime witnesses, upper triangular including diagonal')
    for i in range(len(polys)):
        print(' '.join(str(witnesses[i, j]) for j in range(i, len(polys))))

    subspaces = {}
    for a, m in sorted(rational.items()):
        q = kernel(integer_matrix(h - a*np.eye(len(h), dtype=int)))
        assert q.shape[1] == m
        subspaces[a//2] = q.to_Matrix()
    ranks = {(i, j): (a[:64, :].T * b[:64, :]).rank()
             for (i, a), (j, b) in itertools.combinations(subspaces.items(), 2)}
    assert ranks == {(1, 2): 0, (1, 5): 1, (1, 6): 0,
                     (2, 5): 0, (2, 6): 0, (5, 6): 0}
    print('Chamber A cross ranks', ranks)


def native_read():
    # The power trace is taken before computing its range. No target period.
    rows = js("""
      const {Engine}=require('./engine'),a=require('./action')
      const b=a.recover(),T=a.trip().end
      const rows=[.01,.1,.25,.5,.75,.99].map(p=>{
        const e=new Engine({seed:'origin'})
        e.x.fill(0)
        for(let i=0;i<64;i++){
          const n=b.profile[i]/Math.sqrt(2*b.size)
          e.x[i]=n*(Math.sqrt(1-p)-Math.sqrt(p))
          e.x[i+64]=n*(Math.sqrt(1-p)+Math.sqrt(p))
        }
        const data=[]
        for(let j=0;j<128;j++){
          const q=a.inspect(e)
          let current=0
          for(let i=0;i<64;i++)for(let k=64;k<132;k++)
            current-=e.current(i,k)
          data.push([q.power[0]/q.norm,current/q.norm,q.speed,q.energy])
          e.step(T/128)
        }
        return [p,T,data]
      })
      console.log(JSON.stringify(rows))
    """)
    print('odd fraction    8 Var(a)      D²         mean J²/2   L / 8 Var(a)')
    for p, t, data in rows:
        a, current, speed, energy = np.array(data).T
        power = 8*a.var()
        swing2 = np.ptp(a)**2
        flux = np.mean(current**2)/2
        length = t*speed.mean()
        print(f'{p:10.3f} {power:12.8f} {swing2:12.8f} {flux:12.8f} {length/power:12.8f}')
        assert np.max(abs(energy - (1 + 4*p))) < 1e-11
        assert np.max(abs(speed - 2*np.sqrt(power))) < 1e-11
        assert max(abs(power-swing2), abs(4*p*(1-p)-power), abs(flux-power)) < 1e-11
        assert abs(length/np.sqrt(power) - np.pi) < 1e-10


if __name__ == '__main__':
    certify_spectrum()
    native_read()
