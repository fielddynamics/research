"""Exact symmetry and recurrence tests for the resolved isolated cell. Run with assertions enabled."""
from itertools import permutations, product
import numpy as np
from reference.gfd64.model import full, T, chi, contacts, c, u, k, L, B, act
from records19 import force, lattice


def units():
    # Twice each vertex. The eight distinct nonzero rows are extended by
    # antipodes and the signed coordinate axes as in the 24-cell check.
    W = (2*full()[:128, 128:]).astype(int)
    rows = set(map(tuple, W[W.any(axis=1)]))
    assert len(rows)==8
    V = set(map(tuple, 2*np.eye(4, dtype=int))) | rows
    V |= {tuple(-x for x in v) for v in V}
    assert len(V)==24
    return np.array(sorted(V))


def geometry(V):
    # An orthogonal action is fixed by its images of the four coordinate axes.
    all_frames = []
    vertices = set(map(tuple, V))
    def extend(rows):
        if len(rows)==4:
            M = np.array(rows)
            assert {tuple(v) for v in V@M}=={tuple(2*x for x in v) for v in V}
            all_frames.append(M)
            return
        for v in V:
            if all(r@v==0 for r in rows):
                extend(rows+[v])
    extend([])
    assert len(all_frames)==1152
    return all_frames


def origin():
    H = full()
    A = np.rint(2*H).astype(int)
    assert np.array_equal(A,2*H)
    D = A[:128,128:]
    same = np.kron(np.eye(2,dtype=int),B[:64,:64])
    assert not (D.T@L@D).any() and not (D.T@same@D).any()
    M = np.diag([-24,-8,-8,-8])
    assert np.array_equal(D.T@(B-same)@D,4*M)
    assert np.array_equal(np.linalg.matrix_power(A,3)[128:,128:],8*M)
    assert np.array_equal(D.T@D,32*np.eye(4))
    print("Third Origin moment: within-parent and same-chamber terms vanish.")
    print("Cross-chamber contribution:",M.diagonal().tolist())
    return A,M


def extension(A,M,frames):
    # A symmetry preserving the Origin subspace must commute with the third
    # return moment. Construct an explicit full-cell lift for every survivor.
    possible=[m for m in frames if np.array_equal(m@M,M@m)]
    assert len(possible)==96
    _,_,h,pairs=lattice(0)
    matched=set()
    rng=np.random.default_rng(26)
    v=.07*(rng.normal(size=(132,2))+1j*rng.normal(size=(132,2)))
    y=force(v,h,pairs)
    err=0
    for m in possible:
        assert not (m%2).any()
        sign=m[0,0]//2
        U=sign*m[1:,1:]//2
        flip=int(np.prod(U.sum(axis=0))<0)
        perm=(T@U.T@T.T*(-1)**flip).argmax(axis=1)
        assert np.array_equal(T@U.T,(-1)**flip*T[perm])
        dest=act(perm).argmax(axis=0)
        ids=np.r_[dest+64*flip,dest+64*(1-flip)]
        S=np.zeros_like(A)
        S[ids,np.arange(128)]=sign
        S[128:,128:]=m//2
        assert np.array_equal(S@A,A@S)
        assert {tuple(sorted(ids[b])) for b in pairs}=={tuple(sorted(b)) for b in pairs}
        err=max(err,float(np.max(abs(force(S@v,h,pairs)-S@y))))
        matched.add(tuple(m.ravel()))
    assert len(matched)==96 and err<1e-12
    print('24-cell symmetries:',len(frames),'survive as isolated-cell Origin actions:',len(matched))
    print('Including both global signs. Nonlinear force covariance max error:',err)
    return matched


def quaternions(V,matched):
    group=set(map(tuple,V))
    def left(v):
        a,b,c,d=v
        return np.array([[a,-b,-c,-d],[b,a,-d,c],[c,d,a,-b],[d,-c,b,a]])
    keep=[]
    rotations=set()
    for v in V:
        m=left(v)
        assert not ((V@m.T)%2).any()
        assert set(map(tuple,V@m.T//2))==group
        if tuple(m.ravel()) in matched:
            keep.append(tuple(v))
        conjugation=m@np.array([left(w)@np.r_[v[0],-v[1:]] for w in np.eye(4,dtype=int)]).T
        assert not (conjugation%2).any()
        assert tuple((conjugation//2).ravel()) in matched
        rotations.add(tuple(conjugation.ravel()))
    assert set(keep)=={(2,0,0,0),(-2,0,0,0)} and len(rotations)==12
    print('Left quaternion actions surviving:',len(keep),'of 24. Conjugation rotations:',len(rotations),'of 12.')
    # Half-turn test on native signed contact records and on spin lifts.
    P=act([1,0,3,2])
    assert np.array_equal(P@P,np.eye(64)) and np.array_equal(P@chi,chi)
    assert all(np.array_equal(left(v)@left(v),-4*np.eye(4)) for v in V if v[0]==0)
    shell=set(np.flatnonzero(chi))
    assert shell==set(contacts.ravel())
    even=[act(p) for p in permutations(range(4)) if sum(p[i]>p[j] for i in range(4) for j in range(i+1,4))%2==0]
    orbits=[{int(R[:,np.flatnonzero(chi==s)[0]].argmax()) for R in even} for s in [-1,1]]
    assert all(len(o)==12 for o in orbits) and orbits[0]|orbits[1]==shell and not orbits[0]&orbits[1]
    print('Native rotation orbits on signed tiles: 12 + 12. Twice a half-turn: +I on tiles, -I on spin lifts.')


def recurrence(A):
    # The order-three element from NORM_AUDIT.md. Check on all six-bit addresses.
    a=4*(c>>1)+2*(u>>1)+(k>>1)
    b=4*(c&1)+2*(u&1)+(k&1)
    dest=np.argsort(8*a+b)[8*b+(a^b)]
    P=act([0,3,1,2])
    assert np.array_equal(dest,P.argmax(axis=0))
    assert np.array_equal(dest[dest[dest]],np.arange(64))
    assert np.count_nonzero(dest==np.arange(64))==1
    assert np.array_equal(P@chi,chi)
    S=np.zeros_like(A)
    S[:64,:64]=S[64:128,64:128]=P
    S[128:,128:]=np.eye(4,dtype=int)[:,[0,3,1,2]]
    assert np.array_equal(S@A,A@S) and not np.array_equal(S,S.T)
    # Projection ranks for the prefix levels in the coupling-polynomial audit.
    cycle=np.eye(64,dtype=int)+P+P@P
    ranks=[]
    for m in (1,4,16,64):
        Q=np.kron(np.eye(m,dtype=int),np.ones((64//m,64//m),int))*m
        assert np.array_equal(Q@cycle,cycle@Q)
        ranks.append(int(np.trace(Q@cycle)//192))
    assert ranks==[1,2,6,22]
    print('XOR Fibonacci address action: 1 fixed + 21 cycles of length 3. Prefix ranks:',ranks)
    print('Commutes with H but is asymmetric. It cannot be the full linear propagator of a real symmetric H.')
    periods={}
    for modulus in (2,5,9,10,16,64):
        out=[]
        for init in [(0,1),(2%modulus,1)]:
            x,y=init
            for n in range(1,modulus**2+1):
                x,y=y,(x+y)%modulus
                if (x,y)==init:break
            assert (x,y)==init
            out.append(n)
        periods[modulus]=out
    assert periods=={2:[3,3],5:[20,4],9:[24,24],10:[60,12],16:[24,24],64:[96,96]}
    print('Arithmetic controls by modulus [Fibonacci, Lucas]:',periods)


def nonlinear():
    from scipy.integrate import solve_ivp
    _,_,h,p=lattice(0)
    # Compare directions related by the Hadamard action, not just by spatial rotation.
    x=np.zeros((132,5),complex)
    x[128:,:4]=np.eye(4)
    x[128:,4]=.5
    def trial(tol):
        r=solve_ivp(lambda t,y:-1j*force(y.reshape(x.shape),h,p).ravel(),
                    (0,1),x.ravel(),method='DOP853',rtol=tol,atol=tol*1e-3,t_eval=[.1,.5,1.])
        assert r.success
        states=r.y.T.reshape(-1,*x.shape)
        assert np.max(abs((abs(states)**2).sum(axis=1)-1))<1e-8
        return np.sum(abs(states[:,128:])**2,axis=1)
    power=trial(1e-10)
    np.testing.assert_allclose(power,trial(1e-12),atol=2e-9,rtol=0)
    assert np.max(np.ptp(power[:,1:4],axis=1))<1e-10
    assert abs(power[-1,0]-power[-1,4])>.001
    for t,row in zip([.1,.5,1.],power):
        print(f'Unit launch, t={t:g}. Origin power [scalar, x, y, z, Hadamard]:',row.round(9).tolist())


if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled')
    V=units()
    A,M=origin()
    matched=extension(A,M,geometry(V))
    quaternions(V,matched)
    recurrence(A)
    nonlinear()
