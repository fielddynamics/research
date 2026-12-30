"""Joint route observation, geometry and coverage tests, using certified octal digits."""
from itertools import permutations, combinations
import json
import subprocess
from pathlib import Path
import sympy as s
import numpy as np
from seven_read import route_map
from octal_traffic import word, signed

def point(a):
    return s.Matrix([1 if a&j else -1 for j in [4,2,1]])

def cube():
    axes={j:s.eye(3)[:,i] for i,j in enumerate([4,2,1])}
    axes.update({7-j:-v for j,v in list(axes.items())})
    bonds=[(x,x^d) for x in range(8) for d in (1,2,4) if x&d]
    def dual(a,b):
        i,j=[i for i,v in axes.items() if point(a).dot(v)==point(b).dot(v)==1]
        return (i,j) if (point(b)-point(a)).dot(axes[i].cross(axes[j]))>0 else (j,i)
    # The six columns are consistently oriented face boundaries.
    J=s.Matrix.vstack(*[s.eye(6)[i-1,:]-s.eye(6)[j-1,:] for i,j in map(lambda e: dual(*e),bonds)])
    D=s.Matrix(8,12,lambda i,j:int(i==bonds[j][0])-int(i==bonds[j][1]))
    assert D*J==s.zeros(8,6) and D.rank()==7 and J.rank()==5
    assert J.nullspace()==[s.ones(6,1)]
    paths=[(7,a+b,b,0) for a,b,c in permutations((1,2,4))]
    F=s.Matrix(12,6,lambda i,j:int(bonds[i] in zip(paths[j],paths[j][1:])))
    V,sign=route_map()
    R=(F.T*F).inv()*F.T*J
    assert F*R==J and s.ones(1,6)*R==s.zeros(1,6)
    assert R*V[:,1]==s.Matrix([0,-1,4,1,-5,1])
    assert (J*V).rank()==5 and J*V*sign==s.zeros(12,1)
    p=s.Matrix([1,1,-1,1,-1,-1])
    assert J*p==-2*F*sign
    print('PASS cube current lifting, BBP path coordinates',list(R*V[:,1]))

def recover():
    V,sign=route_map()
    assert V*sign==s.zeros(6,1)
    A=V.col_join(sign.T)
    assert A.rank()==6 and abs(A[:-2,:].col_join(sign.T).det())==192
    # Each first edge of a route is a separate calibration run.
    ports=[word(a,b) for a,b,c in permutations((1,2,4))]
    assert list(sign)==[signed(a,b) for a,b,c in permutations((1,2,4))]
    driver="""
    const clock=require('./core_clock')
    const runs=JSON.parse(process.argv[1]).map(w=>clock.chain(w))
    console.log(JSON.stringify({runs,walk:clock.walk().steps}))
    """
    data=json.loads(subprocess.check_output(['node','-e',driver,json.dumps(ports)],
                                           cwd=Path(__file__).resolve().parent))
    z=np.array([[v['x']+1j*v['y'] for v in row] for row in data['runs']])
    chi=np.array(sign,dtype=float).ravel()
    assert np.max(abs(z-chi[:,None]*z[0]))<1e-13 and abs(z[0,80])>9e-4
    inverse=np.array((A.T*A).inv()*A.T,dtype=float)
    mask=np.array(V,dtype=float)
    rng=np.random.default_rng(9)
    x=rng.normal(size=(6,256))+1j*rng.normal(size=(6,256))
    measured=np.vstack((mask@x,(z[:,80]@x)/z[0,80]))
    error=np.max(abs(inverse@measured-x))
    assert error<1e-10
    print('PASS 6 observed engine traces, |reference| at t=4',abs(z[0,80]),
          'max complex recovery error',error)
    # For 1456, chi^T e = -1. A change of chi/3 gives +1.
    e=s.eye(6)[:,1]
    twin=e+sign/3
    assert V*twin==V*e and (sign.T*twin)[0]==-(sign.T*e)[0]
    print('PASS 1456 and 1456 + one third of the alternating column are indistinguishable in vertex weights and endpoint magnitude')
    return data['walk']

def coverage(walk):
    C=s.Matrix(8,8,lambda a,d: signed(int(a),int((a+d)%8)))
    first={}
    for i,row in enumerate(walk,1):
        a,d=row['a'],row['digit']
        assert row['b']==(a+d)%8
        first.setdefault((a,d),i)
    assert len(first)==64
    # A single traversal, three interleaved first-visit banks.
    visits={}
    for (a,d),n in first.items():
        b=(a+d)%8
        if a or b:
            key=min((a,b),(b,a^b),(a^b,a))
            visits.setdefault(key,[]).append(n)
    assert len(visits)==21 and all(len(v)==3 for v in visits.values())
    assert [max(sorted(v)[j] for v in visits.values()) for j in range(3)]==[156,192,332]
    assert walk[208]['size']==61
    print('PASS interleaved orbit milestones 156, 192, 332')
    faces=[set(t) for group in ((1,2,4,7),(0,3,5,6)) for t in combinations(group,3)]
    ends=[]
    seen={3}
    for n,rec in enumerate(walk,1):
        seen.add(rec['b'])
        lights=sum(len(f&seen)+int(f<=seen) for f in faces)
        if lights==32:
            assert len(seen)==8
            ends.append(n)
            seen.clear()
    assert ends==[15,43,63,74,88,108,137,168,198,222,239,270]
    assert walk[14]['size']==15 and lights==26 and seen==set(range(8))-{1}
    print('PASS 32 activations at steps',ends,'26/32 on step 332')
    for mask in [False,True]:
        times=[max([first[a,d] for a in range(8) if not mask or C[a,d]] or [0]) for d in range(8)]
        def rank(t):
            ready=[d for d,n in enumerate(times) if n<=t]
            return C[:,ready].rank()
        assert rank(208)==4 and rank(209)==5
        assert times==([0,99,52,82,116,209,74,332] if mask else [311,172,219,192,141,209,159,332])
        print('PASS column times',times,'rank five at step 209, known support',mask)
    ready=[1,3,4,5,6]
    target=s.Matrix([0,4,0,0,-2,-1,-1,0])
    g=C[:,ready].gauss_jordan_solve(4*target)[0]
    assert min(g)<0
    assert list(g)==[5,-6,5,3,6]
    print('Signed synthesis of 4b at 209',ready,list(g))
    # Full columns comprising the unique minimum nonnegative integer solution.
    assert max(max(first[a,d] for a in range(8)) for d in (1,4,5,6,7))==332
    hit=np.zeros(8,int)
    for (a,d),n in first.items():
        hit[a]+=int(C[a,d])
    assert not np.any(hit)
    print('PASS the first-visit sign sum cancels at coverage')
def export(rows,path):
    import csv
    visited={3}
    pairs=set()
    starts=[set() for _ in range(8)]
    C=s.Matrix(8,8,lambda a,d:signed(int(a),int((a+d)%8)))
    cycles=0
    groups=[set(t) for g in ((1,2,4,7),(0,3,5,6)) for t in combinations(g,3)]
    with open(path,'w',newline='') as output:
        writer=csv.writer(output)
        writer.writerow(['step','digit','start','end','port_word','sign','distinct_pairs',
                         'lights','cycles_complete','complete_digit_columns','column_rank'])
        for j,item in enumerate(rows,1):
            a,b,d=[item[k] for k in ('a','b','digit')]
            starts[d].add(a)
            pairs.add((a,b))
            visited.add(b)
            lights=sum(len(group&visited)+int(group<=visited) for group in groups)
            if lights==32:
                cycles+=1
                visited.clear()
            ready=[i for i,col in enumerate(starts) if len(col)==8]
            writer.writerow([j,d,a,b,''.join(map(str,word(a,b))),signed(a,b),len(pairs),
                             lights,cycles,len(ready),C[:,ready].rank()])

if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv',type=Path)
    args=parser.parse_args()
    cube()
    rows=recover()
    coverage(rows)
    if args.csv:
        export(rows,args.csv)
