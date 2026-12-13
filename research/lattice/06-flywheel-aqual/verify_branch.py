"""Stationary branches of the existing t=1 constitutive vertex, positive overlap."""
from pathlib import Path
import csv
import sys
import numpy as np
import sympy as sp
from scipy.linalg import eigh

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]/'hadamard-null-cone-vortex-flywheel'/'closure-audit'))
import stage_vii as m


def certify():
    g, l = sp.symbols('g l')
    G, C, A = (sp.Matrix(x).applyfunc(lambda a: sp.Rational(str(a)))
               for x in (m.G, m.C, m.A))
    M = A+g*C
    assert G*M == M.T*G and all(G[:i,:i].det()>0 for i in range(1,4))
    # Prove the reduction on the full 33x9 embedding, all polarizations.
    H0, V = (sp.Matrix(x).applyfunc(lambda a: sp.Rational(str(a))) for x in (m.H0,m.V))
    S = sp.Matrix(m.S)
    blocks = []
    for i in range(3):
        E = sp.zeros(33,3)
        for (_,j,k),row in m.outer.items():
            E[row,0], E[row,1] = S[j,i], S[k,i]
        for (_,j),row in m.inner.items():
            E[row,2] = S[j,i]
        assert E.T*E == 8*G
        assert all(E.T*other == sp.zeros(3) for other in blocks)
        blocks.append(E)
        assert H0*E == E*A and V*E == E*C
    p = sp.expand(40*(l*sp.eye(3)-M).det())
    disc = sp.Poly(sp.discriminant(p,l),g)
    res = sp.Poly(sp.resultant(p,p.diff(g),l),g)
    lo,hi = sp.Rational(324122394753,10**12), sp.Rational(324122394754,10**12)
    assert disc.count_roots(0,2) == 0
    assert res.count_roots(0,2) == res.count_roots(lo,hi) == 1
    assert res.eval(lo)*res.eval(hi)<0
    print('40 det(l I-M) =',p)
    print('Resultant / 2560 =',res.as_expr().expand()/2560)
    print('One derivative zero in [0,2]. Gain bracket', float(lo),float(hi))
    print('Read bracket',float(lo/(2-lo)),float(hi/(2-hi)))
    for gain,signs in [(0,[1,-1,-1]),(1,[1,-1,1]),(2,[1,-1,1])]:
        assert len(sp.real_roots(p.subs(g,gain))) == 3
        slope = -p.diff(g)/(2*p.diff(l))
        for idx,sign in enumerate(signs):
            # Exact rational isolating intervals for p and derivatives.
            a,b = sp.Poly(p.subs(g,gain),l).intervals(eps=sp.Rational(1,100000))[idx][0]
            for d in [p.diff(g),p.diff(l)]:
                assert sp.Poly(d.subs(g,gain),l).count_roots(a,b)==0
            assert sp.sign(slope.subs({l:a,g:gain})) == sign
    for i,expected in [(1,g**2*(10*g-31)/20),(2,4*g*(g**2-2*g+8))]:
        e = sp.eye(3)[i,:]
        assert sp.factor(e.col_join(e*M).col_join(e*M**2).det()-expected)==0
    print('Certified signs, nonzero ring and core coefficients on (0,2).')


def spin(n):
    e = np.eye(3)[np.argmin(abs(n))]
    e -= n*(n@e)
    e /= np.linalg.norm(e)
    return (e+1j*np.cross(n,e))/np.sqrt(2.)


def minimum_controls():
    """Check the nonlinear energy inequality and its sector restriction."""
    rng = np.random.default_rng(771)
    collective = np.hstack([m.embed(e) for e in np.eye(3)])
    for r in (.001,.1,1.,10.,1000.):
        g = 2*r/(1+r)
        eig, modes = eigh(m.G@(m.A+g*m.C),m.G)
        d = modes[:,0]
        h = d@m.G@m.C@d/2
        mass = m.CHI*r/h
        state = np.sqrt(mass)*m.embed()@d
        minimum = m.energy(state)
        # Zero-current polarization has the same energy.
        real_state = np.sqrt(mass)*m.embed(np.eye(3)[0])@d
        assert not m.current(real_state,g).any()
        np.testing.assert_allclose(m.energy(real_state),minimum,rtol=1e-13)
        for _ in range(100):
            v = collective@(rng.normal(size=9)+1j*rng.normal(size=9))
            v *= np.sqrt(mass)/np.linalg.norm(v)
            U = np.vdot(v,m.V@v).real/2
            gap = np.vdot(v,(m.H0+g*m.V)@v).real-eig[0]*mass
            def F(u):
                s = abs(u)/m.CHI
                return 4*m.CHI*(s-np.log1p(s))
            slack = F(U)-F(r*m.CHI)-2*g*(U-r*m.CHI)
            assert min(gap,slack)>-1e-12*mass
            np.testing.assert_allclose(m.energy(v)-minimum,gap+slack,atol=1e-11*mass)
        # The Rayleigh bound cannot be used beyond the balanced sector.
        assert np.linalg.eigvalsh(m.H0+g*m.V)[0] < eig[0]
    print('500 energy comparisons, five zero-circulation minima and full-space controls.')


def run():
    rows = []
    for r in np.unique(np.r_[np.logspace(-3,3,61),.1934,.19341]):
        gain = 2*r/(1+r)
        eig, modes = eigh(m.G@(m.A+gain*m.C),m.G)
        for k,name in enumerate(('lower','middle','upper')):
            mode = modes[:,k]
            h = mode@m.G@m.C@mode/2
            possible = k==0 or (k==2 and r>.19340457426)
            assert (h>0) == possible
            if not possible:
                continue
            mass = m.CHI*r/h
            for direction in ([1,1,1],[-1,-1,-1],[0,0,1],[1,2,3]):
                n = np.array(direction)/np.linalg.norm(direction)
                state = np.sqrt(mass)*m.embed(spin(n))@mode
                u = np.vdot(state,m.V@state).real/2
                err = np.linalg.norm(m.rhs(state)+1j*eig[k]*state)/np.sqrt(mass)
                assert err < 1e-8
                np.testing.assert_allclose(u/m.CHI,r,rtol=2e-9,atol=1e-14)
                current = m.current(state,m.gain(u))
                J = current[24:28,28:32]
                nc = np.vdot(state[24:32],state[24:32]).real
                assert nc>0
                np.testing.assert_allclose(-m.S.T@J@m.S/(2*nc*m.gain(u)),
                    np.cross(n,np.eye(3)).T,atol=1e-11)
                j = []
                for i in range(4):
                    ports = [m.outer[0,i,b] for b in range(4) if i!=b]
                    if i%2: ports.reverse()
                    j.append(np.mean([current[a,b] for a,b in zip(ports,ports[1:]+ports[:1])]))
                axis = m.S.T@j
                axis /= np.linalg.norm(axis)
                np.testing.assert_allclose(axis,n,atol=1e-10)
                flux = (u/m.CHI)*m.gain(u)*axis/2
                rel = np.linalg.norm(flux-r*r*n/(1+r))/(r*r/(1+r))
                assert rel<1e-8
                rows.append([name,r,str(direction),gain,h,mass,eig[k],nc/mass,err,rel])
    with open(HERE/'branches.csv','w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['branch','r','direction','gain','overlap_per_norm','squared_norm',
                         'frequency','core_fraction','stationarity_error','relative_flux_error'])
        writer.writerows(rows)
    for name in ('lower','upper'):
        selected = [q for q in rows if q[0]==name]
        print(name,len(selected),'states, max normalized residual',max(q[-2] for q in selected),
              'max relative conditional flux error',max(q[-1] for q in selected))


if __name__ == '__main__':
    certify()
    minimum_controls()
    run()
