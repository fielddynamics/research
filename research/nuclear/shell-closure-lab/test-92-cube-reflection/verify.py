"""Proof 32 follow-up. Compare the cube response with Test 86, on identical folds."""
from pathlib import Path
import csv
from fractions import Fraction as F
from itertools import permutations
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
LAB = HERE.parent
ROOT = LAB.parents[2]
sys.path[:0] = [str(LAB/'test-86-three-neighbor'),str(ROOT/'proofs/shell-reflection-obstruction'),
                str(ROOT/'research/hadamard-null-cone-vortex-flywheel/closure-audit/electron-hadamard')]
import gate
import verify_shell_reflection_obstruction as proof
import cube_read as cube
import cube_timing as timing


def save(name,rows):
    with (HERE/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def check(ok):
    if not ok:
        raise AssertionError('Certificate mismatch')


def matrices():
    rot=cube.base.h.PERMS[0]
    q=(np.eye(64)+rot+rot.T)/3
    y=(cube.SWEEP*cube.gains())@cube.SWEEP.T
    p=q-1/64
    return {'flat':p,'raw':y.T@y,'invariant':y.T@p@y}


def certificate(kernels):
    proof.compare_source()
    obs,_=proof.observations()
    a=F('23.29')
    g=[F(4,z-1) for z in range(10,21,2)]
    d,r=proof.pair(obs),proof.pair(g)
    t=proof.pair(proof.diag(lambda i,j:(F(i+j,6)-1)*proof.H(i,j)))
    w=[r[1]*t[2]-r[2]*t[1],r[2]*t[0]-r[0]*t[2],r[0]*t[1]-r[1]*t[0]]
    fixed=[(u-a*v)/2 for u,v in zip(d,r)]
    print('Fixed symmetry, reflected pair half-differences (MeV)',[float(x) for x in fixed])
    # Independently enumerate the six label permutations fixing zero.
    ix=np.arange(4,10)
    orbits=[set() for _ in ix]
    for perm in permutations((1,2,3)):
        pi=np.array([0,*perm])
        move=pi[cube.WORDS]@np.array([16,4,1])
        for i,y in enumerate(move[ix]):
            orbits[i].add(int(y))
        for k in kernels.values():
            np.testing.assert_allclose(k,k[np.ix_(move,move)],rtol=0,atol=1e-13)
    check([orbits.index(u) for u in orbits]==[0,1,2,2,0,2])
    # Exact integer diagonal coefficients of the four frequency class masks.
    h=cube.base.H64
    rot=cube.base.h.PERMS[0]
    rows=[]
    for label in ('one type','two and zero','two with repeat','all distinct'):
        match=np.array([cube.kind(q)==label for q in cube.WORDS])
        m=(np.eye(64,dtype=int)+rot+rot.T)@h[:,match]@h[match]
        rows.append(m.diagonal()[ix])
    coeff=np.array(rows)
    np.testing.assert_array_equal(coeff,[[31,31,15,15,31,15],[22,6,14,14,22,14],
                                         [6,22,22,22,6,22],[2,2,10,10,2,10]])
    values=np.square(cube.gains()[[1,6,22,27]])
    diag=coeff.T@values/192
    np.testing.assert_allclose(diag,kernels['invariant'].diagonal()[ix],atol=1.e-14,rtol=0)
    # Floor for fixed symmetry, one free cube slope and arbitrary reflected pair means.
    vec=diag[:3]-diag[3:][::-1]
    beta=50.0  # Feasibility witness within the allowed interval. No forecast uses it.
    remaining=np.array(list(map(float,fixed)))-beta*vec/2
    check(abs(remaining[1])<float(fixed[2]))
    np.testing.assert_allclose(max(abs(remaining)),float(fixed[2]),atol=1.e-12)
    print('Raw, projected signatures',np.round(kernels['raw'].diagonal()[ix],10),diag)
    print('Paired direction',vec,'Section 6 dot product',np.dot(np.array(w,float),vec))
    print('Exact fixed-a minimax floor with projected cube',fixed[2],float(fixed[2]))
    print('Witness slope (MeV per unit projected response)',beta,'half errors',remaining)
    print('If no Si/S split, target 0.2 MeV requires a in',
          [float((d[2]+sign*F(2,5))/r[2]) for sign in [-1,1]])
    check(fixed[2]==F('3.05470986')/2-a*F(4,195))
    check(abs(np.dot(np.array(w,float),vec))>1.e-6)
    # a is fixed here. With a free and signed term included this is interpolation only.
    enclosure(coeff,w,fixed)
    return vec


def enclosure(coeff,w,fixed):
    # Integer diagonal multiplicities and rational Taylor bounds from the cube study.
    timing.constants()
    weights=timing.approximations(3)
    approx=[F(round(x*10**12),10**12)**2 for x in weights]
    gap=coeff[:,:3]-coeff[:,3:][:,::-1]
    u=[sum(F(int(x),192)*b for x,b in zip(col,approx)) for col in gap.T]
    # Each gain has error below 1e-12, each squared gain below 3e-12.
    # Both columns have nonnegative entries summing to 61, so 1e-11 is conservative.
    check(all(min(col)>=0 and sum(col)==61 for col in coeff.T))
    tol=F(1,10**11)
    check(abs(proof.dot(w,u))>tol*sum(map(abs,w)))
    check(all(abs(fixed[i]-25*u[i])+25*tol<fixed[2] for i in [0,1]))
    check(all(x==0 for x in gap[:,2]))
    print('Rational bounds passed for Section 6 and sharpness')


def first_visits(projected):
    path=Path(cube.__file__).with_name('pi_ledger.csv')
    ids=[]
    for row in gate.read(path):
        k=cube.index(f"{int(row['a']):03b}/{int(row['b']):03b}")
        if k not in ids:
            ids.append(k)
    check(sorted(ids)==list(range(64)))
    check(ids[4:10]==[42,53,18,11,47,23])
    # Addresses 18=(1,0,2) and 11=(0,2,3) are related by a digit swap and symbol cycle.
    move=np.array([0,2,3,1])[cube.WORDS[:,[1,0,2]]]@np.array([16,4,1])
    check(move[18]==11)
    np.testing.assert_allclose(projected,projected[np.ix_(move,move)],atol=1e-13,rtol=0)
    k=projected[np.ix_(ids,ids)]
    print('Pi first-visit diagonal',k.diagonal()[4:10])
    return k


def benchmark(kernels):
    cells,names,h2,h1,values,x,y,_,_=gate.setup()
    z,n=cells[:,0,:].T
    rows=gate.read(LAB/'test-86-three-neighbor/forecasts.csv')
    isotopes=[names[tuple(u)] for u in cells[:,0]]
    check(isotopes==[r['isotope'] for r in rows])
    features={k:gate.geom(*cells.transpose(2,0,1),m)[1]@gate.SIGNS for k,m in kernels.items()}
    features['middle']=x['mid']
    subset=np.array([isotopes.index(name) for name in proof.LINES])
    for key,m in kernels.items():
        np.testing.assert_allclose(features[key][subset],m.diagonal()[4:10],atol=1.e-13,rtol=0)
    models={'shell':['share'],**{label:['share',label] for label in features}}
    pred={k:np.full(len(z),np.nan) for k in models}
    fits=[]
    for lo,tr,te in gate.folds(cells,h2):
        check(not set(cells[tr,:,0].flat).intersection(cells[te,:,0].flat))
        w=gate.lad(x['wig'][tr,None],(y-x['sym'])[tr])[0]
        ref=x['sym']+w*x['wig']
        for label,cols in models.items():
            mat=np.column_stack([({**x,**features})[k] for k in cols])
            coefs=gate.lad(mat[tr],(y-ref)[tr])
            pred[label][te]=ref[te]+mat[te]@coefs
            fits.append(dict(band=lo,model=label,wigner=w,sharing=coefs[0],
                             extra=coefs[1] if len(cols)>1 else 0))
    for label,old in [('shell','basic_shell'),('middle','basic_both')]:
        np.testing.assert_allclose(pred[label]-y,[float(r[old])-float(r['observed']) for r in rows],
                                   atol=2e-8,rtol=0)
    records=[dict(isotope=name,Z=z[i],N=n[i],stencil=rows[i]['stencil'],
                  **{model:float(f[i]-y[i]) for model,f in pred.items()})
             for i,name in enumerate(isotopes)]
    scores=[]
    for sample,mask in [('step2',h2),('step2_A192',h2&(z+n<=192)),('all',z>0),
                        ('six',np.isin(isotopes,proof.LINES))]:
        for label,p in pred.items():
            err=abs(p[mask]-y[mask])
            scores.append(dict(sample=sample,model=label,n=len(err),mae=err.mean(),
                               worst=err.max(),within1=int((err<=1).sum())))
            print(sample,label,len(err),round(err.mean(),7),round(err.max(),7))
    save('scores.csv',scores)
    save('fits.csv',fits)
    save('errors.csv',records)
    save('six.csv',[records[i] for i in subset])


if __name__=='__main__':
    m=matrices()
    certificate(m)
    m['pi_first']=first_visits(m['invariant'])
    benchmark(m)
