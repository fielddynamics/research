"""Reflection cycle, its exact compression, and the 885-step orientation test."""
from pathlib import Path
import sys
import math
import sympy as sp

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'test-49-reset-symmetry'))
from verify_symmetry import LAB, h, budget, loads, odd, save, table

if not __debug__:
    raise RuntimeError('Verification requires assertions.')


def resolve():
    K,M,B = odd()
    S = 2*h.P-h.I
    C = S*h.W*S*h.W
    assert C**3 == h.I and C.T*C == h.I and C*h.T == h.T*C
    L = (2*h.I-C-C.T)*h.T/3
    A = (C-C.T)*h.T  # sqrt(3) times the normalized skew generator
    assert L==L.T==L*L==B*L and L.trace()==4
    assert A.T==-A and A*A==-3*L and L*A==A
    assert K*L==L*K==M and M*A==A*(L-M)
    assert M*(h.I-2*L)==-M and (h.I-2*L)**2==h.I
    vdata = table(LAB/'test-48-mode-routing/modes.csv')
    def mode(tag):
        return sp.Matrix([int(r['integer']) for r in vdata if r['mode']==tag])
    u,v = mode('responsive'),mode('partner')
    assert M*u==L*u==u and K*v==sp.zeros(64,1)
    assert u.dot(u)==v.dot(v)==12
    assert v.dot(L*v)==4 and A*v==u and L*v==-A*u/3
    return K,M,L,A


def run():
    K,M,L,A = resolve()
    scale,target = budget()
    slots = []
    for i,j,y in loads():
        gain = y.dot(M*y)/y.dot(K*y)
        assert M*A*y == -M*y
        assert 3*y.dot(L*y)==4*y.dot(M*y)
        slots.append(dict(parent=i,omitted='none' if j==4 else j,
                          mixed_norm2=str(y.dot(M*y)),rotating_norm2=str(y.dot(L*y)),
                          endpoint=str(gain),continuous_cap=str(4*gain/3)))
    save(HERE/'loads.csv',slots)
    cap = sp.Rational(5,47)
    assert max(sp.Rational(r['continuous_cap']) for r in slots)==4*cap/3<target
    # Numerical propagation at each step. Columns carry a visible coordinate
    # and the oriented hidden coordinate of the rotating plane.
    rows = []
    for direction in [1,-1]:
        for active_reset in [False,True]:
            a,b = 1., 1/math.sqrt(3)
            last = math.pi
            for r in table(LAB/'test-47-closure-curves/curves.csv'):
                if int(r['local'])==1 and int(r['period'])>1:
                    if active_reset:
                        a,b = -a,-b
                    last = math.pi
                s = float(r['s'])
                theta = math.acos(s)
                delta = direction*(theta-last)
                a,b = math.cos(delta)*a-math.sin(delta)*b, math.sin(delta)*a+math.cos(delta)*b
                last = theta
                predicted = (s-direction*math.sqrt((1-s*s)/3))**2
                assert abs(a*a-predicted)<1e-12 and abs(a*a+b*b-4/3)<1e-12
                if r['cells']=='64':
                    assert abs(a-(-1 if active_reset else (-1)**int(r['period'])))<1e-12
                rows.append(dict(direction=direction,active_reset=int(active_reset),
                                 period=int(r['period']),step=int(r['step']),cells=int(r['cells']),
                                 amplitude=a,hidden=b,contribution_keV=float(scale*cap)*predicted))
    save(HERE/'trajectory.csv',rows)
    report=[]
    for d in [1,-1]:
        for j in range(1,4):
            sample = [r for r in rows if r['direction']==d and r['period']==j and not r['active_reset']]
            zero = [r for r in sample if r['contribution_keV']<1e-18]
            assert zero and all(r['cells']==32+16*d for r in zero)
            report.append(dict(direction=d,period=j,zero_h=32+16*d,first_zero=zero[0]['step'],
                               last_zero=zero[-1]['step'],peak_keV=max(r['contribution_keV'] for r in sample),
                               mean_keV=sum(r['contribution_keV'] for r in sample)/len(sample),
                               end_keV=sample[-1]['contribution_keV']))
    save(HERE/'landmarks.csv',report)
    print('Continuous cap (keV)',float(scale*cap*4/3))


if __name__=='__main__':
    run()
