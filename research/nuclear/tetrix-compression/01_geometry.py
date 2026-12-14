from common import *
from scipy.sparse.csgraph import shortest_path
from collections import Counter
rows=[]
for d in range(1,9):
    n=2**d
    w=digits(d)
    graph_d=graph(d)
    assert graph_d.nnz==4*(4**d-1)
    for tip in range(4):
        k=(w==tip)@(2**np.arange(d-1,-1,-1))
        # Center = mean of subcell vertices. Use integer units of 1/(4n).
        y4n=np.ones(len(w),dtype=int)
        for j in range(d-1,-1,-1):
            y4n+=4*(w[:,j]==tip)*2**(d-j-1)
        assert np.array_equal(y4n,4*k+1)
        start=tip*(4**d-1)//3
        np.testing.assert_array_equal(shortest_path(graph_d,indices=start,unweighted=True),n-1-k)
        counts=np.bincount(k)
        np.testing.assert_array_equal(counts,[3**(n-1-i).bit_count() for i in range(n)])
        assert counts[:n//2].sum()==3*4**(d-1)
        rows.append(dict(depth=d,tip=tip,centers=len(w),layers=n,contacts=graph_d.nnz//2,
                         below_half=counts[:n//2].sum(),coupling_step=8/n))
    if d==3:
        # Derive contacts a second way by gluing coincident vertices.
        offsets=(np.eye(4,dtype=int)[w]*np.array([4,2,1])[None,:,None]).sum(1)
        vertices=[set(map(tuple,p+np.eye(4,dtype=int))) for p in offsets]
        assert {(i,j) for i in range(64) for j in range(i+1,64) if vertices[i]&vertices[j]}==set(zip(a,b))
save('01-height/axes.csv',rows)
r=[]
for j,m in enumerate(np.bincount(layer)):
    center=(j+.25)/8
    r.append(dict(layer=j+1,count=m,height=center,cumulative=int(sum(layer<=j)),slots=int(4*sum(layer<=j)),
                  lower=13+j,upper=14+j,center_f=13+8*center,nonlinear_f=17+4*(2*center-1)**3))
save('01-height/layers.csv',r)
save('01-height/addresses.csv',[dict(address=''.join(map(str,w)),layer=i+1,x=x,y=y,z=z) for w,i,(x,y,z) in zip(words,layer,offsets@np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/8)])
print('Depths 1..8, all tips,',sum(t['centers'] for t in rows),'distances. 3D center trace values:',[t['center_f'] for t in r])
