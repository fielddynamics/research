from trajectories import *
from stability import U,reduce7
from pathlib import Path
import csv
def check():
    with open(Path(__file__).with_name('atlas.csv')) as src:
        words=set()
        for row in csv.DictReader(src):
            i,j,h=map(int,row['address'])
            z=index[i^j^h,i,j]
            words.add(z)
            assert chi[z]==int(row['chi'])
    assert len(words)==64
    for p in permutations(D):
        A=act(p)
        assert np.array_equal(A@chi,parity(p)*chi)
        assert all(np.array_equal(A@surface(s),surface(s)@A) for s in (1,-1))
    for s in (1,-1):
        G=port(s)
        assert np.allclose(U.T@G,0)
        assert np.linalg.matrix_rank(G)==(1 if s==1 else 3)
        assert np.array_equal(surface(s)@chi,(3-2*s)*chi)
        assert np.array_equal(surface(s,0)@chi,(2-2*s)*chi)
        z=np.r_[chi,s*chi,np.zeros(4)]/2
        assert np.allclose(rhs(0,z,1),-1j*(3-2*s+1+2)*z)
        assert np.allclose(H[:64,128:] + s*H[64:128,128:], 
                           np.sqrt(2)*(np.column_stack([G,np.zeros((64,3))]) if s==1 else np.column_stack([np.zeros(64),G])))
    assert read(chi)==0 and read((f==0)*chi)==1
    obs=np.array([sum(v[p]*int(fi==j and ci==i) for p,(i,j) in enumerate(pairs))/12 for fi,ci,ui in grid])
    for s in (1,-1):
        assert obs@((f==0)*chi)==0 and obs@surface(s)@((f==0)*chi)==-1
    print('Atlas, 24 permutations, both sign eigenstates, origin ports and reads passed.')
    # Test the nonlinear restriction against the unreduced equations.
    rng=np.random.default_rng(64)
    for s in (1,-1):
        z=.1*(rng.normal(size=7)+1j*rng.normal(size=7))
        a=U@z
        r=abs(z);r[0]=r[6]=np.hypot(r[0],r[6])/np.sqrt(2)
        r[[2,4,5]]=0
        b=-1j*U@((reduce7(surface(s))+U.T@N@U/6)@z+r/(1-r)*z)
        assert np.allclose(rhs(0,np.r_[a,s*a,np.zeros(4)],1),np.r_[b,s*b,np.zeros(4)])
def ring(z,t,h):
    l=np.array([index[tuple(a^t for a in grid[i])] for i in loop])+64
    n=np.roll(l,-1)
    return -2*np.imag(np.conj(z[l])*h[l,n]*z[n]).sum()
def test(w):
    h=H+w*clock.toarray()
    d=(1-1/(np.sqrt(8)-1))/6
    y=np.r_[np.zeros(64),standard(),np.zeros(4)].astype(complex)
    assert np.allclose(chi@rhs(0,y,w)[64:128]/24,-1j*d)
    assert abs(energy(y,w)/8-1.217139471699318-w)<1e-12
    lower=1+2*w+12*excess(1/np.sqrt(6))
    assert lower>energy(y,w)/8
    print('omega, minimum signed energy per norm, input',w,lower,energy(y,w)/8)
    for b in [0,1/8,-1/8]:
        x=y.copy()
        x[64:68]+=b
        derivative=rhs(0,x,w)
        slopes=np.array([ring(x+derivative,t,h)-ring(derivative,t,h) for t in D])
        assert np.allclose(slopes,[-24*b*d*(1+w/32),0,0,0])
        assert all(abs(ring(x-1j*h@x,t,h))<1e-13 for t in D)
        print('central bias, four current slopes',b,slopes)
        if b:
            z=y.copy();z[-4:]=-1j*b/2
            ts=[.0001,.001,.01]
            Y=solve_ivp(lambda t,a:rhs(t,a,w),(0,ts[-1]),z,t_eval=ts,rtol=1e-13,atol=1e-15,method='DOP853').y
            data=np.array([[ring(a,t,h)/dt**2 for t in D] for a,dt in zip(Y.T,ts)])
            print('origin control, J/t^2 at .0001, .001, .01',data)
            assert np.allclose(data[0],b*(1+w/32)*np.array([-24*d,2,-4,2]),atol=5e-6)
if __name__=='__main__':
    check()
    for w in [0,1]:test(w)
