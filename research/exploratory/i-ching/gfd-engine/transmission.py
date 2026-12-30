"""Exact short-time comparison of the two-cell interface laws at kappa=1, g=omega=0.

Uses the archived GFD64 Hamiltonian and integer area counts from interface_audit.
All coefficients are computed independently of the JavaScript integrator.
"""
from fractions import Fraction as F
from math import factorial
from itertools import product
import csv
import argparse
import numpy as np
from reference.gfd64.model import full, standard, chi
from interface_audit import W9, addresses, overlap, sections, ROOT
from audit_physics import loop

def matrix(port, law):
    # 36 clears denominators in both extensions and in the origin block.
    single = full()*36
    assert np.array_equal(single, single.astype(int))
    h = np.kron(np.eye(2,dtype=int),single.astype(int))
    if law!='off':
        m = 4*overlap(sections(port)) if law=='resolved' else np.kron(W9,np.ones((4,4),int))
        left,right = addresses(port,0),132+addresses(port,1)
        h[np.ix_(left,right)] = -m
        h[np.ix_(right,left)] = -m.T
    return h

def input_state(port, seed, quarter):
    # Store integer real and imaginary parts with a common squared denominator d.
    x=np.zeros(264,dtype=int)
    y=x.copy()
    if seed=='bridge':
        x[64+21*port]=1
        x[64+20*port+(port^1)]=-1
        return x,y,2
    if seed=='opposite':
        x[:64]=chi
        x[64:128]=-chi
        return x,y,4
    if seed=='origin':
        x[128]=1
        return x,y,1
    assert seed=='pulse'
    x[64:128]=2*standard()
    for _ in range(quarter):
        x[64:80],y[64:80]=-y[64:80],x[64:80].copy()
    return x,y,4

def expansion(port,law,seed,quarter=0,degree=9):
    h=matrix(port,law)
    x,y,d=input_state(port,seed,quarter)
    # Object vectors and Python ints avoid overflow in high powers.
    v,w=[x.astype(object)],[y.astype(object)]
    edges=[(i,j,int(h[i,j])) for i,j in zip(*np.nonzero(h))]
    for _ in range(degree):
        a=np.zeros(264,object)
        b=a.copy()
        for i,j,m in edges:
            a[i]+=m*w[-1][j]
            b[i]-=m*v[-1][j]
        v.append(a)
        w.append(b)
    def coefficient(fn,k):
        return sum(F(int(fn(p,k-p)),d*36**k*factorial(p)*factorial(k-p)) for p in range(k+1))
    def power(p,q):
        return sum(v[p][132:]*v[q][132:]+w[p][132:]*w[q][132:])
    def ring(p,q):
        return sum(weight*(v[p][i]*w[q][j]-w[p][i]*v[q][j]))
    terms=range(degree+1)
    out={'power':[coefficient(power,k) for k in terms]}
    for side,f in product(range(2),range(4)):
        i=132+64*side+(loop^(21*f))
        j=np.roll(i,-1)
        assert not (h[i,j]%36).any()
        weight=-2*(h[i,j]//36)
        out['AB'[side]+str(f)]=[coefficient(ring,k) for k in terms]
    return out

def check_tables():
    # The release table comes from the engine. Regenerate each name and
    # numerator independently using the geometric count in the Python audit.
    with (ROOT/'interface_weights.csv').open() as stream:
        observed=list(csv.reader(stream))[1:]
    expected=[]
    for port in range(4):
        r=overlap(sections(port))
        def names(side):
            return ['AB'[n//64]+str(n//16%4)+str(n//4%4)+str(n%4) for n in addresses(port,side)]
        for i,source in enumerate(names(0)):
            for j,target in enumerate(names(1)):
                expected.append([str(port),source,target,str(r[i,j]),str(W9[i//4,j//4])])
    assert expected==observed
    print('PASS 1,024 tile pairs and both interface weight tables')

def check():
    records=[]
    def case(port,law,seed,quarter=0):
        out=expansion(port,law,seed,quarter)
        for name,series in out.items():
            records.append([port,law,seed,(0,90,180,-90)[quarter],name,*series])
        return out
    def leading(series,n,target):
        assert not any(series[:n]) and series[n]==target,series
    for port in range(4):
        r=case(port,'resolved','bridge')
        u=case(port,'uniform','bridge')
        leading(r['power'],2,F(17,81))
        leading(u['power'],4,F(7,162))
        for law in ('resolved','uniform'):
            o=case(port,law,'origin')
            assert not any(any(v) for k,v in o.items() if k!='power')
            signed=case(port,law,'opposite')
            if law=='uniform':
                assert not any(signed['power'])
            else:
                leading(signed['power'],2,F(2,3))
        pulse=[case(port,'resolved','pulse',q) for q in range(4)]
        for q,result in enumerate(pulse):
            leading(result['power'],4,F(37,54))
            # At every order the observable is a constant plus cos(phi) and sin(phi).
            for key in result:
                for a,b,c,d in zip(*(run[key] for run in pulse)):
                    assert a+c==b+d
            co,si=(1,0,-1,0)[q],(0,1,0,-1)[q]
            if port==0:
                leading(result['B1'],5,F(134-72*co,243))
                assert result['B1'][6]==F(391*si,1458)
                assert result['B3']==[-x for x in result['B1']]
            if port==1:
                leading(result['B3'],6,F(2*si,27))
        if port==0:
            uniform=case(0,'uniform','pulse')
            leading(uniform['B1'],5,F(1,243))
            leading(uniform['power'],4,F(2,81))
            assert pulse[0]['B0']==pulse[0]['B2']==[0]*10
        if port==1:
            leading(pulse[0]['B0'],5,F(62,243))
    print('PASS exact power series through degree 9, four ports, signed input, TIME phase and receiver loops')
    return records

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',help='Write exact coefficients as rational numbers')
    args=parser.parse_args()
    check_tables()
    records=check()
    if args.csv:
        with open(args.csv,'w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['port','law','seed','phase_deg','cell_1_observable',*[f't^{k}' for k in range(10)]])
            w.writerows(records)
    else:
        with (ROOT/'transmission.csv').open() as stream:
            assert list(csv.reader(stream))[1:]==[list(map(str,row)) for row in records]
