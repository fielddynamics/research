"""Exact integer verification on the terminal-cell contact graph."""
from itertools import product, combinations
import numpy as np
import csv

def write(name,rows):
    with open(name+'.csv','w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader();w.writerows(rows)

def words(n):
    return list(product(range(4),repeat=n))
def word(p):
    return ''.join(map(str,p)) or 'root'
def offset(p,d):
    return sum((2**(d-j-1)*np.eye(4,dtype=int)[a] for j,a in enumerate(p)),np.zeros(4,int))
# Ordered as three opposite pairs. Row k reads (0,k) minus its opposite.
pairs=[(0,1),(2,3),(0,2),(1,3),(0,3),(1,2)]
A=np.array([[int(i in pair) for i in range(4)] for pair in pairs])
D=np.kron(np.eye(3,dtype=int),np.array([1,-1]))
H=np.vstack([np.ones(4,int),D@A])
J=np.diag([-1,1,1,1])
assert np.array_equal(H,-J@(np.ones((4,4),int)-2*np.eye(4,dtype=int))@J)
assert np.array_equal(H@H.T,4*np.eye(4))
L=8*np.eye(6,dtype=int)-A@A.T
assert np.array_equal(L@D.T,6*D.T)
assert np.array_equal(L@np.ones(6),2*np.ones(6))
K=np.array([[1,1,-1,-1,0,0],[1,1,0,0,-1,-1]])
assert not (K@A).any() and np.array_equal(K@L,8*K)
assert abs(round(np.linalg.det(np.vstack([np.ones(6),D,K]))))>0

def build(d):
    leaves=words(d); count=4**d
    nodes=[p for h in range(d) for p in words(h)]
    lookup={p:i for i,p in enumerate(leaves)}
    tips={}
    for idx,u in enumerate(leaves):
        for v in offset(u,d)+np.eye(4,dtype=int):
            tips.setdefault(tuple(v),[]).append(idx)
    assert len(tips)==2*count+2
    found=set()
    rows=[]; contacts=[]; hlist=[np.ones(count,int)]; mlist=[]; order=[0]
    for node,p in enumerate(nodes):
        r=d-len(p)-1
        S=np.zeros((6,count),int)
        for a,(i,j) in enumerate(pairs):
            site=offset(p,d)+2**r*A[a]
            ids=tips[tuple(site)]
            expected=sorted([lookup[p+(i,)+(j,)*r],lookup[p+(j,)+(i,)*r]])
            assert ids==expected and tuple(site) not in found
            found.add(tuple(site)); S[a,ids]=1
            contacts.append(dict(depth=d,node=word(p),pair=str(i)+str(j),left=word(leaves[ids[0]]),right=word(leaves[ids[1]]),
                                 barycentric_numerator=' '.join(map(str,site)),denominator=2**d))
        if not p:
            mlist.append(S.sum(0))
        mlist.extend(D@S)
        proj=np.zeros((4,count),int)
        for k,u in enumerate(leaves):
            if u[:len(p)]==p:proj[u[len(p)],k]=1
        hlist.extend(H[1:]@proj)
        order.extend([len(p)+1]*3)
        rows.append(S)
    assert found=={k for k,v in tips.items() if len(v)==2}
    assert len(found)==6*len(nodes) and len(mlist)==count
    return nodes,np.stack(rows),np.array(mlist),np.array(hlist),np.array(order),contacts

def verify(d):
    nodes,S,M,B,level,contacts=build(d)
    n=len(B); ix=np.arange(n)
    scale=2**np.array([d]+[d-len(p) for p in nodes for k in range(3)])
    # M contains six times the raw common row and twice each raw detail.
    # B / scale is the orthonormal coarse-to-fine tree transform.
    assert np.array_equal(B@B.T,np.diag(scale**2))
    raw=M@B.T
    assert not np.tril(raw,-1).any()
    assert np.array_equal(np.diag(raw),[12]+[4]*(n-1))
    det_power=(d-1)+3*sum(d-len(p)-1 for p in nodes)
    assert det_power==len(nodes)-1
    # Exact reverse substitution on all n unit inputs evaluated simultaneously.
    estimates=np.zeros_like(B)
    for i in range(n-1,-1,-1):
        rhs=M[i]*n-(raw[i,i+1:]*(n//(scale[i+1:]**2)))@estimates[i+1:]
        divisor=raw[i,i]*(n//scale[i]**2)
        assert not (rhs%divisor).any()
        estimates[i]=rhs//divisor
    assert np.array_equal(estimates,B)
    # Convert the tree basis to normalized Walsh by mixing prefixes within each grade.
    # All rows are scaled by 2**d, so these equalities use only integers.
    wh=np.array([[1]],int)
    blocks=[B[0:1]]
    for j in range(1,d+1):
        block=estimates[level==j].reshape(4**(j-1),3,n)
        blocks.append(np.einsum('ab,bki->aki',wh,block).reshape(-1,n))
        wh=np.kron(wh,H)
    modes=[(0,)*d]+[p+(a,)+(0,)*(d-j) for j in range(1,d+1) for p in words(j-1) for a in (1,2,3)]
    ids=np.array(modes)@4**np.arange(d-1,-1,-1)
    assert np.array_equal(np.vstack(blocks),wh[ids])
    # Digit rotation cycles the three contrasts AND moves their parent.
    rot=np.array([0,3,1,2])
    col=rot[np.array(words(d))]@4**np.arange(d-1,-1,-1)
    row=np.array([0]+[1+3*nodes.index(tuple(rot[list(p)]))+rot[k]-1 for p in nodes for k in (1,2,3)])
    for h in [M,B]:
        assert np.array_equal(h[row][:,col],h)
        P=h+h[:,col]+h[:,col[col]]
        assert np.array_equal(P[row],P)
        first=np.arange(1,n,3)
        assert len(set(row[first])|set(first)|set(row[row[first]]))==n-1
        assert (P[first]==P[row[first]]).all()
    # A constructive obstruction. Even all six readings at the root
    # cannot see this occupied leaf or distinguish it from an empty array.
    if d>=2:
        blind=np.flatnonzero(S[0].sum(0)==0)
        assert len(blind)==n-12 and not S[0,:,blind[0]].any()
        assert M[:,blind[0]].any()
        assert (B[1:4,blind[0]]!=0).all()
    # Assess amplification with unit absolute errors in raw common and detail channels.
    normalized=M.astype(float)/2
    normalized[0]/=3
    singular=np.linalg.svd(normalized,compute_uv=False)
    diag=np.diag( (normalized@B.T)/scale )
    assert np.allclose(diag,2.**np.array([1-d]+[1+len(p)-d for p in nodes for _ in range(3)]))
    return dict(depth=d,cells=n,voids=len(nodes),distinct_midpoints=len(nodes)*6,root_visible=int((S[0].sum(0)>0).sum()),
                scalar_plus_details=len(M),invariant_contrasts=len(first),det_exponent=-det_power,condition=singular[0]/singular[-1],
                inverse_norm=1/singular[-1]),contacts
if __name__=='__main__':
    records=[]; all_sites=[]
    for d in range(1,5):
        r,sites=verify(d)
        print(r);records.append(r);all_sites+=sites
    write('levels',records);write('contacts',all_sites)
    print('Exact recovery and full Walsh conversion passed on every basis input for depths 1 through 4.')
