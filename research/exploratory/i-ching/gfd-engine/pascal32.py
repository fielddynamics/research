"""Independent integer proof of the signed octahedral current and walk controls."""
from pathlib import Path
from math import factorial
import json,sys
import numpy as np
from transfer31 import S,W,J,axes
from clock_audit import atan_bracket
from native_walk import address
from reference.gfd64.model import chi,grid

labels=[4,2,1,3,5,6]
edges=[(i,j) for i in range(6) for j in range(i+1,6) if j-i!=3]
idx={tuple(sorted((labels[i],labels[j]))):k for k,(i,j) in enumerate(edges)}

def prove():
    # Use surface, projected 3+1, and remaining six-vector (rank 2) coordinates.
    # Six times the matrix is integral in this redundant representation.
    Q6=6*np.eye(6,dtype=int)-1-3*axes@axes.T
    D6=Q6@J
    H6=np.rint(np.block([[6*S,6*W.T,D6.T],[6*W,np.diag([-6,6,6,6]),np.zeros((4,6))],
                          [D6,np.zeros((6,4)),12*np.eye(6)]])).astype(np.int64)
    assert np.array_equal(H6[:128,:128],6*S) and np.array_equal(H6[128:132,:128],6*W)
    assert np.array_equal(Q6@Q6,6*Q6)
    signs=np.tile(chi.astype(int),2)
    C=np.array([[chi[address(a,b)] for b in labels] for a in labels],dtype=np.int64)
    assert np.array_equal(C,-C.T) and np.array_equal(Q6@C@Q6,36*C)
    assert np.array_equal(C,np.tile([[0,-1,1],[1,0,-1],[-1,1,0]],(2,2)))
    # Columns are the integer numerators of the first 5 dark moments for each tile.
    R=np.eye(138,dtype=np.int64)[:,:128]
    M=[]
    for k in range(6):
        M.append(R[-6:].copy())
        if k<5:
            assert abs(R).max()*abs(H6).sum(axis=1).max().item()<2**62
            R=H6@R
    # On shell d1=0, so products involving the sixth or higher moment vanish through order 7.
    on=signs!=0
    assert on.sum()==48 and not M[1][:,on].any()
    for k in [1,3,5,7]:
        accum=np.zeros(128,dtype=np.int64)
        for a in range(2,k-1,2):
            b=k-a
            if b<2:continue
            assert int(abs(M[a]).max())*int(abs(M[b]).max())*36*factorial(k)<2**62
            accum+=(-1)**(a//2+(b+1)//2)*(factorial(k)//(factorial(a)*factorial(b)))*(M[a]*(C@M[b])).sum(axis=0)
        if k<7:assert not accum[on].any()
        else:assert np.array_equal(9*accum[on],-4*signs[on]*factorial(k)*6**k)
    # Odd transpositions of missing labels fix each repeated-label tile.
    assert all((len(set(v))==3)==bool(chi[i]) for i,v in enumerate(grid))
    return {'linearCoefficient':'-4 chi / 9 per unit launch power','signedTiles':int(on.sum()),'zeroByReflection':int((~on).sum())}

def digits():
    u,v=atan_bracket(5,360)
    a,b=atan_bracket(239,110)
    lo=int((16*u-4*b)*8**332)
    assert lo==int((16*v-4*a)*8**332)
    return np.array(list(format(lo,'o')[1:]),dtype=np.int16)

def rank(mask):
    # The possible unseen circulations are cycles on the unseen edges.
    adj=np.array([np.eye(6)[i]-np.eye(6)[j] for i,j in edges])
    R=np.eye(12)-adj@np.linalg.pinv(adj)
    return int(np.linalg.matrix_rank(R[np.array(mask,dtype=bool)],tol=1e-10)) if any(mask) else 0

def walk(ds):
    x=3
    seen=set();directed=set();mask=[False]*12
    out={}
    for n,d in enumerate(ds,1):
        y=(x+int(d))%8
        seen.add((x,y))
        pair=tuple(sorted((x,y)))
        assert bool(chi[address(x,y)])==(pair in idx)
        if pair in idx:
            directed.add((x,y))
            mask[idx[pair]]=True
            if 'rank7' not in out and rank(mask)==7:out['rank7']=n
            if all(mask):out.setdefault('bonds',n)
            if len(directed)==24:out.setdefault('directions',n)
        if len(seen)==64:out.setdefault('addresses',n)
        x=y
    return dict(out,distinct=len(seen),end=x)

def controls(ds,count=20000):
    rng=np.random.default_rng(32031)
    # Components of unseen graph. A 12-bit mask marks observed bonds.
    complete=np.array([rank([(m>>k)&1 for k in range(12)])==7 for m in range(4096)])
    bits=np.zeros(64,dtype=np.int64);dbits=bits.copy()
    for (a,b),k in idx.items():
        bits[8*a+b]=bits[8*b+a]=1<<k
        dbits[8*a+b]=1<<(2*k);dbits[8*b+a]=1<<(2*k+1)
    def run(shuffle):
        r=np.full((count,4),333,dtype=int)
        for first in range(0,count,500):
            part=r[first:first+500];sh=(len(part),332)
            inc=rng.permuted(np.broadcast_to(ds,sh),axis=1) if shuffle else rng.integers(0,8,size=sh)
            pos=(3+np.cumsum(inc,axis=1))%8
            ids=(pos-inc)%8*8+pos
            covered=np.bitwise_or.accumulate(bits[ids],axis=1)
            for k,hit in enumerate([complete[covered],covered==4095,
                 np.bitwise_or.accumulate(dbits[ids],axis=1)==(1<<24)-1,
                 np.bitwise_or.accumulate(np.uint64(1)<<ids.astype(np.uint64),axis=1)==np.iinfo(np.uint64).max]):
                part[:,k]=np.where(hit.any(axis=1),hit.argmax(axis=1)+1,333)
        return dict(byPiStep=(r<=[41,99,332,332]).mean(axis=0).tolist(),
                    medianCensored333=np.median(r,axis=0).tolist(),
                    bothAt332=float(np.mean((r[:,2]==332)&(r[:,3]==332))))
    return dict(count=count,keys=['rank7','bonds','directions','addresses'],permuted=run(True),random=run(False))

if __name__=='__main__':
    ds=digits()
    result=dict(proof=prove(),digits=''.join(map(str,ds)),pi=walk(ds),reverse=walk(ds[::-1]),sorted=walk(sorted(ds)),controls=controls(ds))
    assert list(result['pi'].values())==[41,99,332,332,64,2]
    if '--check' in sys.argv:
        assert result==json.loads(Path(__file__).with_name('pi32.json').read_text())
        print('PASS exact current, octal digits, walk ranks and randomized controls')
    else:
        print(json.dumps(result,indent=2))
