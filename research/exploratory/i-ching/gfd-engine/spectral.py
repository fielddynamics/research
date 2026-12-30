"""Two spectral experiments for Field Lab. By default audit the shipped results.
Use --write to update spectral.js. See SPECTRAL.md for assumptions and conventions.
"""
import os
os.environ['OPENBLAS_NUM_THREADS'] = '1'
os.environ['OMP_NUM_THREADS'] = '1'
import argparse
import json
import subprocess
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from interface_audit import A, ROOT, W9, addresses, overlap, sections
from reference.gfd64.model import full

# Build from the actual finite engine. Translations are the neighbors of cell 0.
DRIVER = """
const {Engine}=require('./engine')
const e=new Engine({count:5,interface:process.argv[1],mode:'fine',omega:0,g:0,kappa:1})
const {v,j,ptr}=e.H
console.log(JSON.stringify([e.cells.sites.slice(1),[...v],[...j],[...ptr]]))
"""
ZERO = np.zeros(3)
X = np.array([np.pi/2,0.,0.])
LINE = X + [0,.36,0]
BOX = np.eye(3)
Z = np.diag(np.repeat([1.,-1.],132))
I = np.eye(264)

def check(a,b,tol=1e-10):
    np.testing.assert_allclose(a,b,rtol=0,atol=tol)

def pair_ops():
    inv,rot = np.eye(132),np.eye(132)
    inv[:128] = inv[np.arange(128)^64]
    inv[129:] *= -1
    rot[:128] = rot[np.arange(128)^42]   # XOR 2 in all three digits
    rot[[129,131]] *= -1
    return np.kron([[0,1],[1,0]],inv),np.kron(np.eye(2),rot)

P,R = pair_ops()
U = Z@R

class Lattice:
    def __init__(self,law):
        args=['node','-e',DRIVER,law]
        t,v,j,p=json.loads(subprocess.check_output(args,cwd=ROOT))
        a=csr_matrix((v,j,p),shape=(660,660)).toarray()
        self.name=law.capitalize()
        self.h=np.kron(np.eye(2),a[:132,:132])
        self.C=np.zeros((4,264,264))
        self.C[:,:132,132:]=a[:132,132:].reshape(132,4,132).transpose(1,0,2)
        # Independent GFD64 reference and integer area audit for every block.
        check(t,A,0)
        check(self.h,np.kron(np.eye(2),full()),0)
        for port in range(4):
            w=overlap(sections(port))/9 if law=='resolved' else np.kron(W9,np.ones((4,4)))/36
            m=np.zeros((264,264))
            m[np.ix_(addresses(port,0),132+addresses(port,1))]=-w
            check(m,self.C[port],0)
        # Entries after scaling are exact integers, and the symmetries signed permutations.
        scaled=36*self.C
        check(scaled,scaled.round(),0)
        check(P@scaled@P,scaled.transpose(0,2,1),0)
        check(R@scaled@R,scaled[np.arange(4)^2],0)
        check(Z@scaled@Z,-scaled,0)
        for op in (R,P,Z):
            check(op@self.h@op,self.h,0)
            check(op@op,I,0)
        check(U@P,-P@U,0)
        self.m=self.C[:,:132,132:]

    def mat(self,k,axis=None,offset=0.):
        phase=np.exp(1j*(A@k))
        if axis is not None:phase*=1j*A[:,axis]
        z=np.einsum('i,ijk->jk',phase,self.m)
        H=self.h.astype(complex) if axis is None else np.zeros_like(self.h,dtype=complex)
        H[:132,132:]=z
        H[132:,:132]=z.conj().T
        if offset: H+=offset*Z
        return H

    def energies(self,k,offset=0.):
        return eigh(self.mat(k,offset=offset),subset_by_index=(0,1),eigvals_only=True)

def split_rank(m):
    # Remove the common tilt, then find real dimension of the three splitting matrices.
    d=len(m[0])
    centered=m-np.trace(m,axis1=1,axis2=2)[:,None,None]*np.eye(d)/d
    basis=centered.reshape(3,-1)
    return np.linalg.matrix_rank(np.hstack([basis.real,basis.imag]),tol=1e-8)

def scan(q):
    sx=np.array([[0,1],[1,0]])
    sy=np.array([[0,-1j],[1j,0]])
    sz=np.diag([1,-1])
    assert split_rank(np.array([sx,sy,sz]))==3  # synthetic positive control
    assert split_rank(np.array([sx,0*sy,sz]))==2
    check((-1j*sy)@(-1j*sy),-np.eye(2),0)
    rng=np.random.default_rng(73)
    kset=[ZERO,X,np.full(3,np.pi/4),X+[0,np.pi/4,0],LINE]
    kset.extend(rng.uniform(-np.pi/2,np.pi/2,size=(24,3)))
    counts=[0]*4
    for idx,k in enumerate(kset):
        H=q.mat(k)
        check(P@H.conj()@P,H)
        e,u=eigh(H)
        V=np.array([q.mat(k,a) for a in range(3)])
        groups=np.split(np.arange(len(e)),np.where(np.diff(e)>1e-8)[0]+1)
        for g in groups:
            if len(g)==1:continue
            a=u[:,g]
            rank=split_rank(a.conj().T@V@a)
            if len(g)==2:assert rank<=2
            if idx==0:assert rank==0
            counts[rank]+=1
        if idx in (1,3,4):
            check(e[::2],e[1::2])
            check(U@H@U,H)
    print(f'{q.name} • {len(kset)} momenta × 264 bands. Degenerate groups by splitting rank 0–3 {counts}',flush=True)
    assert counts[3]==0
    return counts

def case(label,x,xlabel,ylabel,series,stats,finding,setup,limit):
    def clean(a):
        x=np.asarray(a).round(11)
        assert x.ndim==1 and np.isfinite(x).all()
        return x.tolist()
    assert np.min(np.diff(x))>0 and all(len(y)==len(x) for y in series.values())
    return dict(label=label,x=clean(x),xlabel=xlabel,ylabel=ylabel,
                series=[dict(name=k,values=clean(y)) for k,y in series.items()],
                stats=stats,finding=finding,setup=setup,limit=limit)

def light(q):
    counts=scan(q)
    ks=np.linspace(-.08,.08,33)
    gaps=np.array([[np.diff(q.energies(LINE+t*d))[0] for t in ks] for d in BOX])
    e,u=eigh(q.mat(LINE),subset_by_index=(0,2))
    assert e[2]-e[1]>.1
    a=u[:,:2]
    deriv=np.array([a.conj().T@q.mat(LINE,axis=i)@a for i in range(3)])
    slopes=np.ptp(np.linalg.eigvalsh(deriv),axis=1)
    for d,s in zip(BOX,slopes):
        check(np.diff(q.energies(LINE+.0001*d))[0]/.0001,s,1e-6)
    check(gaps[1],0)
    assert slopes[0]>slopes[2]>0.1
    print(f'{q.name} • doublet gap slopes x,y,z {slopes}',flush=True)
    yield case(q.name+' · crossing',ks,'Wave-vector displacement','Lowest pair gap',
        dict(zip(['Across x','Along y','Across z'],gaps)),
        [['x slope',f'{slopes[0]:.5f}'],['y slope','0'],['z slope',f'{slopes[2]:.5f}']],
        'Two bands split across the line but stay paired along y. The transverse slopes differ.',
        'Cuts through k = (π/2, 0.36, 0) on the periodic lattice. Unit hopping. Both optional terms off.',
        'These slopes measure an energy difference. They do not measure a speed of light.')
    r=np.linspace(0,.35,22)
    dirs=np.array([[1.,0,0],[1,1,0],[1,1,1]])
    dirs/=np.linalg.norm(dirs,axis=1)[:,None]
    e0=q.energies(ZERO)[0]
    shift=np.array([[q.energies(t*d)[0]-e0 for t in r] for d in dirs])
    order=np.log2(shift[:,2]/shift[:,1])
    check(order,2,3e-4)
    # The line is a convergence control. A linear shift matched at one end is very different.
    linear=shift[0,-1]*r/r[-1]
    yield case(q.name+' · near Γ',r,'Wave number |k|','Lowest energy shift',
        {'Edge':shift[0],'Body diagonal':shift[2],'Linear guide':linear},
        [['Power in |k|',f'{order[0]:.4f}'],['Momenta scanned','29'],['Rank 3 groups',str(counts[3])]],
        'Doubling a small wave number nearly quadruples the lowest energy shift. A linear branch would double it.',
        'Lowest band near zero momentum. The straight guide matches the edge endpoint. The rank test examines all 264 bands at 29 momenta.',
        'A real symmetry excludes full three-axis linear splitting for isolated doublets. The finite scan cannot exclude higher crossings elsewhere.')

def holonomy(q,offset,radius,shift=0.,samples=32):
    vectors=[];gaps=[]
    for theta in np.arange(samples)*(2*np.pi/samples):
        k=LINE+[shift+radius*np.cos(theta),0,radius*np.sin(theta)]
        e,v=eigh(q.mat(k,offset=offset),subset_by_index=(0,1))
        gaps.append(e[1]-e[0]);vectors.append(v[:,0])
    def product(x):
        overlaps=np.sum(x.conj()*np.roll(x,-1,axis=0),axis=1)
        assert min(abs(overlaps))>.9
        return np.prod(overlaps/abs(overlaps))
    v=np.array(vectors)
    z=product(v)
    assert min(gaps)>1e-4
    # Check invariance under arbitrary eigenvector phases and path reversal.
    check(product(v*np.exp(1j*np.arange(samples)[:,None]**2)),z)
    check(product(v[::-1]),z.conjugate())
    if offset==0.:
        check(z,-1 if shift==0 else 1,1e-9)
        check(z*z,1,1e-9)
    return abs(np.angle(z))/np.pi

def spin(q):
    # Offset is added to sublattice 0 and subtracted from sublattice 1.
    levels=np.array([0.,.001,.002,.003,.004,.005,.006,.008,.01,.012,.015,.02])
    linked,small,control=np.array([[holonomy(q,v,r,d) for v in levels]
                            for r,d in [(.05,0),(.025,0),(.05,.15)]])
    for i in (0,5,8):
        finer=holonomy(q,levels[i],.05,samples=64)
        check(finer,linked[i],.005)
    assert np.all(np.diff(linked)<0) and np.all(np.diff(small)<0)
    gap=np.diff(q.energies(LINE,.01))[0]
    assert gap>.01
    print(f'{q.name} • Berry / π at δ=0,.01 {linked[0]:.6f}, {linked[8]:.6f}. Gap at .01 {gap:.8f}',flush=True)
    return case(q.name+' · Berry phase',levels,'Sublattice offset δ','Absolute phase / π',
        {'Radius 0.05':linked,'Radius 0.025':small,'Offset loop':control},
        [['Linked at δ = 0','π'],['Offset at δ = 0','0'],['2π rotation','+I']],
        'A linked loop changes the sign of a transported eigenvector. Two lattice half-turns restore the original state.',
        'Lowest-band loops around (π/2, 0.36, 0), sampled at 32 points. The control shifts the larger loop by 0.15 along x. The two sublattices receive ±δ.',
        'The offset is an imposed symmetry test. The loop phase depends on the path once symmetry is broken. A π phase alone cannot identify spin ½.')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='regenerate spectral.js after validation')
    args=parser.parse_args()
    if not __debug__:raise SystemExit('Run with assertions enabled.')
    result={'light':[],'spin':[]}
    for law in ['resolved','uniform']:
        q=Lattice(law)
        result['light'].extend(light(q))
        result['spin'].append(spin(q))
    target=ROOT/'spectral.js'
    if args.write:
        text='// Generated and checked by spectral.py --write\nconst Spectral='+json.dumps(result,ensure_ascii=False,separators=(',',':'))
        target.write_text(text+"\nif(typeof module!=='undefined')module.exports=Spectral\n",encoding='utf8')
    else:
        saved=json.loads(subprocess.check_output(['node','-e',"console.log(JSON.stringify(require('./spectral')))"],cwd=ROOT))
        assert saved.keys()==result.keys()
        for track,items in result.items():
            for a,b in zip(items,saved[track],strict=True):
                check(a['x'],b['x'],1e-10)
                for v,w in zip(a['series'],b['series'],strict=True):
                    check(v['values'],w['values'],1e-8)
                for k in ('series','x'):
                    del a[k];del b[k]
                assert a==b
    print('PASS spectral scan, exact symmetry checks, doublet slopes, physical rotation and Berry controls')

if __name__=='__main__':main()
