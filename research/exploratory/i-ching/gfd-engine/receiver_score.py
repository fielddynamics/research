"""Optimal resolved receiver in a two-dimensional launch family. See RECEIVER_SCORE.md."""
import numpy as np
import sympy as sp
from memory_audit import matrix, js
from reference.gfd64.model import oddbasis, chi


def reduce_pair():
    # J inverts the receiver. P carries the alternating representation
    # under permutations fixing the selected port.
    j = np.eye(132, dtype=int)[np.r_[64:128, 0:64, 128:132]]
    j[129:] *= -1
    p, _ = oddbasis()
    p = np.vstack((np.kron(np.eye(2, dtype=int), p), np.zeros((4, 14), int)))
    s = np.zeros((132, 2), int)
    s[:64] = chi[:, None]
    s[64:128] = chi[:, None]*[1, -1]
    q = p.T@s//6
    assert np.array_equal(p.T@p, 6*np.eye(14))
    assert np.array_equal(q.T@q, 8*np.eye(2))
    c = np.zeros((14, 14), int)
    c[1, 1] = 24
    a = None
    for port in range(4):
        w = p[np.r_[np.arange(128) ^ (21*port), 128:132]]
        assert np.array_equal(w@q, s)
        for law in ("uniform", "resolved"):
            raw = 36*matrix(port, law)
            h = raw.astype(int)
            assert np.array_equal(raw, h)
            d, v = h[:132, :132], h[:132, 132:]@j
            if a is None:
                a = w.T@d@w//6
            assert np.array_equal(v, v.T)
            assert np.array_equal(j@d@j, d)
            assert np.array_equal(d@w, w@a)
            assert np.array_equal(v@w, w@c*(law == "resolved"))
    return sp.Matrix(a)/36, sp.Matrix(c)/36, sp.Matrix(q)


def exact(a, c, q):
    assert c.rank() == 1
    f, b = [(a+r*c).charpoly().as_poly() for r in [1, -1]]
    assert sp.gcd(f, b).monic().as_expr() == f.gen-5
    v, = (a+c-5*sp.eye(14)).nullspace()
    assert c*v == sp.zeros(14, 1)
    assert q.T*v*v.T*q/(8*v.dot(v)) == sp.diag(0, sp.Rational(9, 13))
    print("Common factor", sp.gcd(f, b).as_expr(), "mean share = 1/2 - 9p/26")
    # Taylor expansion for unit coupling, with launch matrix q/sqrt(8).
    h = a.row_join(c).col_join(c.row_join(a))
    y = [q.col_join(sp.zeros(14, 2))]
    for i in range(1, 6):
        y.append(h*y[-1]/i)
    def gram(n):
        return sum((sp.I**j*(-sp.I)**(n-j)*y[j][14:, :].T*y[n-j][14:, :]
                    for j in range(1, n)), sp.zeros(2))/8
    assert gram(2) == sp.ones(2)/18
    assert gram(3)[0, 1] == -sp.I/9
    assert gram(4)[0, 0] == gram(4)[1, 1]
    assert gram(6)[1, 1]-gram(6)[0, 0] == sp.Rational(32, 405)
    print("First diagonal difference = (32/405)t^6")


def check(a, c, q):
    data = js("""
      const {Engine}=require('./engine'), mode=require('./action').recover()
      const times=[.5,1,2,3,10]
      const runs=[0,1,2,3].map(port=>{
        const [u,v]=[1,-1].map(sign=>{
          const e=new Engine({count:2,port,seed:'origin'})
          e.x.fill(0)
          for(let j=0;j<64;j++){
            e.x[j]=mode.profile[j]/Math.sqrt(48)
            e.x[j+64]=sign*e.x[j]
          }
          return e
        })
        return times.map(t=>{
          for(const e of [u,v])e.step(t-e.time)
          let a=0,b=0,re=0,im=0
          for(let j=132;j<264;j++){
            a+=u.x[j]**2+u.y[j]**2;b+=v.x[j]**2+v.y[j]**2
            re+=u.x[j]*v.x[j]+u.y[j]*v.y[j]
            im+=u.x[j]*v.y[j]-u.y[j]*v.x[j]
          }
          return [a,b,re,im]
        })
      })
      console.log(JSON.stringify({times,runs}))
    """)
    h = np.array(a.row_join(c).col_join(c.row_join(a)), float)
    energies, vectors = np.linalg.eigh(h)
    initial = vectors[:14].T@np.array(q, float)/np.sqrt(8)
    d = energies[:, None]-energies[None, :]
    proj = vectors[14:].T@vectors[14:]

    def optimum(g):
        vals, w = np.linalg.eigh(g)
        z = w[:, 1]
        return abs(z[1])**2, np.angle(z[1]/z[0]), vals[1], g.trace().real/2+abs(g[0, 1])

    print("time    optimal p     phase        best      balanced     mean p*")
    for j, t in enumerate(data['times']):
        g = initial.T@(proj*np.exp(1j*d*t))@initial
        average = initial.T@(proj*np.exp(1j*d*t/2)*np.sinc(d*t/(2*np.pi)))@initial
        for row in data['runs']:
            u, v, re, im = row[j]
            np.testing.assert_allclose(g, [[u, re+1j*im], [re-1j*im, v]], atol=2e-13, rtol=0)
        coeff = optimum(g)
        assert coeff[2] > coeff[3] and abs(coeff[0]-.5) > .01
        print(f"{t:4.1f}", *(f"{x:12.8f}" for x in (*coeff, optimum(average)[0])))


if __name__ == '__main__':
    args = reduce_pair()
    exact(*args)
    check(*args)
