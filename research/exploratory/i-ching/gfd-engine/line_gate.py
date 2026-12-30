"""Active I Ching line gates on the signed B pattern. See LINE_GATE.md."""
import numpy as np
from reference.gfd64.model import full, chi
from mass_audit import matrices
from memory_audit import js
from reference.gfd64.model import f,c,u as child

KW = [int(q,8) for q in """
77 00 42 21 72 27 20 02 73 67 70 07 57 75 10 04
46 31 60 03 45 51 01 40 47 71 41 36 22 55 16 34
17 74 05 50 53 65 12 24 61 43 76 37 06 30 26 32
56 35 44 11 13 64 54 15 33 66 23 62 63 14 52 25
""".split()]

def tile(i):
    a,b = divmod(i,8)
    c,u,k = [2*(a>>j&1)+(b>>j&1) for j in (2,1,0)]
    return 16*(c^u^k)+4*c+u

h = full()[64:128,64:128]
b = matrices("resolved")(1,np.zeros(3)).real
u = np.linalg.eigh(b)[1][:,0]
if u[128]<0: u=-u
x = np.arange(64)
t = np.array([tile(i) for i in x])
h0=h[np.ix_(t,t)]
s=chi[t]
u0=u[64+t]

def sequence(order):
    g=x.copy()
    g[order]=np.roll(order,-1)
    return g

reverse=np.array([int(f'{j:06b}'[::-1],2) for j in x])
nuclear=((x>>2 &7)<<3)+(x>>1 &7)
# lower lines 2,3,4 and upper lines 3,4,5
maps={'idle':x,**{'flip'+str(i+1):x^(32>>i) for i in range(6)},
      'comp':63-x, 'swap':x//8+x%8*8,'rev':reverse, 'nuc':nuclear,
      'binary':sequence(x),'wen':sequence(KW)}

def info(g):
    y=np.bincount(g,weights=s,minlength=64)
    z=np.zeros(64);z[t]=y
    norm=y@y
    jumps=np.count_nonzero(h0[x,g]*(x!=g))
    par=sum(z.reshape((-1,4)).sum(axis=1)**2)/4
    return len(set(g)),jumps,int(s@y),norm,par,u0@y, y@h0@y

def atlas():
    labels = np.select([f==c,f==child,c==child],[(c!=child).astype(int),2,3],4)
    Z = np.zeros((264,64),dtype=int)
    Z[64+t,:] = s[x[:,None]^x[None,:]]
    tile_z = Z[64:128,:]
    assert np.array_equal(np.eye(5,dtype=int)[:,labels]@tile_z,
                          np.outer([4,-4,-4,-4,8],s))
    assert not tile_z.reshape(16,4,64).sum(axis=1).any()
    assert np.array_equal((tile_z*(h.astype(int)@tile_z)).sum(axis=0),np.full(64,72))
    overlap = chi@tile_z
    assert np.array_equal(overlap==8,s!=0)
    assert np.array_equal(np.unique(overlap,return_counts=True)[1],[36,24,4])
    assert np.array_equal((tile_z**2).sum(axis=0),np.full(64,24))

    H = (2*full()).astype(int)
    assert np.array_equal(2*full(),H)
    assert np.array_equal(H[128]@H@Z[:132],32*s)
    tiles = np.r_[t,64+t]
    i,j = np.nonzero(H[np.ix_(tiles,tiles)])
    assert not s[(i^j)%64].any()
    for k,count in enumerate([0,12,24],start=1):
        L=np.linalg.matrix_power(H,k)[np.ix_(64+t,64+t)]
        assert sum(np.any(L[x,x^j]) for j in x if s[j])==count
    for law in ['resolved','uniform']:
        H=matrices(law)(1,np.zeros(3)).real
        A=np.rint(36*H).astype(int)
        assert np.array_equal(A,36*H)
        assert not (A[[128,260]]@Z).any()
        assert np.array_equal(A[128]@A@Z,36**2*8*s)
        assert np.array_equal(A[260]@A@Z,(1152 if law=='resolved' else 0)*s)
        i,j=np.nonzero(A[np.ix_(tiles,132+tiles)])
        masks=(i^j)%64
        bright=masks[s[masks]!=0]
        assert sorted(set(bright))==[10,11,17,19,25,26]
        assert (len(i),len(bright))==((196,48) if law=='resolved' else (832,384))
        ev,V=np.linalg.eigh(H)
        assert ev[1]-ev[0]>.5
        g=V[:,0]*np.sign(V[128,0])
        read = g@Z/np.sqrt(24)
        assert .03<read[10]<.05 and np.max(abs(read-read[10]*s))<1e-13
        print(law,'unit overlap',read[10], 'active interface links',len(bright),'of',len(i))
        live=js("""
          const M=require('./mass'), rows=require('./circulation').pascal()
          const e=M.periodic('"""+law+"""'),{u}=M.ground(e)
          console.log(JSON.stringify(rows.map((r,m)=>rows.reduce((a,q,i)=>
            a+q.sign*u[64+rows[i^m].tile],0)*Math.sign(u[128])/Math.sqrt(24))))
        """)
        assert np.max(abs(read-live))<1e-12

def run():
    atlas()
    assert sorted(KW)==list(range(64))
    assert all(b==(reverse[a] if reverse[a]!=a else 63-a) for a,b in zip(KW[::2],KW[1::2]))
    print('gate outputs hops normalized-sign norm² parent-share Γ-amplitude energy')
    for name,m in maps.items():
        n,jumps,r,n2,par,read,E=info(m)
        print(f'{name:7} {n:2} {jumps:2} {r/np.sqrt(n2*24):+.5f} {n2:.0f} {par/n2:.6f} {read/np.sqrt(n2):+.9f} {E/n2:.6f}')
        if name in ('comp','rev','swap'):
            assert r==(-24 if name=='swap' else 24)
        if name.startswith('flip'):
            assert r==-8 and par==0 and abs(read)<1e-13
    for name,result in [('nuc',(16,2,-4,16,4)),('binary',(64,16,-4,24,4)),('wen',(64,2,12,24,3.5))]:
        assert info(maps[name])[:5]==result
    assert np.allclose([info(maps[k])[5] for k in ['nuc','binary','wen']],
                       [-.12141471374,-.01755063625,-.00877531812],atol=1e-10,rtol=0)
if __name__=='__main__':
    run()
