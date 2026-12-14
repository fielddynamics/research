from common import *
from scipy.linalg import eigh
from itertools import product
# Tree of 1 + 4 + 16 + 64 voids. All masses and bond strengths are unity.
edges=[((i-1)//4,i) for i in range(1,85)]
T=np.array([np.eye(85)[i]-np.eye(85)[j] for i,j in edges])
S=T.T@T
S[21:,21:]+=L
def modes(q):
    means=np.concatenate([q.reshape(4**j,-1).mean(axis=1) for j in range(4)])
    K=S+np.diag((1-means)**-2)
    omega2,V=eigh(K,driver='evd')
    assert omega2[0]>=1-1e-8
    # Unit force on the root, transfer measured at the 64 newest voids.
    drive=np.r_[np.zeros(21),q]
    med=(V.T@drive)/omega2**.5
    work=med@med/2
    np.testing.assert_allclose(work,drive@np.linalg.solve(K,drive)/2,rtol=1e-8,atol=1e-10)
    # Degenerate subspaces contribute as a group to root weights.
    weight=V[0]**2
    assert abs(weight.sum()-1)<1e-10
    return np.sqrt(omega2),weight,work,np.sum(V[0]*(med/np.sqrt(omega2)))
states=np.load('02-packing/state.npz')
rows=[]; spectral=[]
for model in ('base','flat','reverse','local'):
    for A,q in enumerate(states[model]):
        f,w,work,root=modes(q)
        rows.append(dict(model=model,A=A,frequency_min=f.min(),frequency_max=f.max(),root_static_response=sum(w/f**2),
                         work=work,root_under_load=root,root_weight_lowest=w[0]))
        if model=='base':
            for i,(x,y) in enumerate(zip(f,w)):
                spectral.append(dict(A=A,mode=i+1,frequency=x,root_weight=y))
    rows.append(dict(model=model,A=256,frequency_min='inf',frequency_max='inf',root_static_response=0,work=0,root_under_load=0,root_weight_lowest=''))
save('04-resonance/modes.csv',spectral)
save('04-resonance/summary.csv',rows)
# Orthogonal read, including the fourth internal digit for 256 subslots.
H=np.array([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])/2
def read(x):
    parts=[]
    while len(x)>1:
        B=x.reshape(-1,4)@H
        x=B[:,0]
        parts.append(B[:,1:].ravel())
    return np.concatenate([x]+parts[::-1])
T=np.column_stack([read(x) for x in np.eye(256)])
assert np.allclose(T@T.T,np.eye(256))
for x in (np.repeat(low,4),np.tile([1,1,1,0],64),np.repeat(states['base'][192],4)):
    y=read(x)
    print('powers at 192: common, coarse, middle, fine, last',np.round([t@t for t in np.split(y,[1,4,16,64])],6))
assert np.isclose(rows[0]['frequency_min'],1)
assert np.all(np.diff([r['frequency_min'] for r in rows[:256]])>=-1e-8)
print('first work maximum',np.argmax([r['work'] for r in rows[:256]]))
