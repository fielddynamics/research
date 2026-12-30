"""Model audits. Run with Python assertions enabled."""
from lattice import *
from scipy.optimize import brentq
import reference, csv
def write(name,headers,rows):
    with (ROOT/(name+'.csv')).open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(headers.split());w.writerows(rows)

def reference_check(q):
    nod=lambda x:64*(x[0]=='B')+16*int(x[1])+4*int(x[2])+int(x[3])
    m=np.zeros_like(q.m)
    with (ROOT/'interface_weights.csv').open() as f:
        for bond,a,b,r,u in list(csv.reader(f))[1:]:
            m[int(bond),nod(a),nod(b)]=-q.kappa*(int(r)/9 if q.law=='resolved' else int(u)/36)
    assert np.max(abs(q.m-m))<2e-15
    assert np.array_equal(q.h,reference.full())
    assert np.array_equal(q.t,reference.T)
    for k in [np.zeros(3),[.2,.35,-.7]]:
        direct=q.mat(k)
        assert np.max(abs(direct-direct.conj().T))<2e-14
        # Independent primitive-cell gauge. B cell sits at s_0.
        z=sum(a*np.exp(1j*np.dot(s-q.t[0],k)) for a,s in zip(m,q.t))
        h=np.block([[q.h,z],[z.conj().T,q.h]])
        assert np.max(abs(np.linalg.eigvalsh(h)-np.linalg.eigvalsh(direct)))<2e-12

def matched():
    target=Model().gamma()[2]
    fit=brentq(lambda k:Model('uniform',k).gamma()[2]-target,1.,1.5,xtol=1e-12)
    sweep=[];control=[];curves=[]
    rays=np.array([[1.,0,0],[1,1,0],[1,1,1]])
    rays/=np.linalg.norm(rays,axis=1)[:,None]
    for law in ['resolved','uniform']:
        for kappa in [.25,.5,.75,.95,1.,1.05,1.25,1.5,2.,3.]:
            base,gap,D,_=Model(law,kappa).gamma()
            sweep.append([law,kappa,base,gap,D,1/(2*D)])
    write('coupling','law kappa E0 gap_Gamma D band_mass',sweep)
    for law,kappa in [('resolved',1.),('uniform',1.),('uniform',fit)]:
        q=Model(law,kappa)
        reference_check(q)
        base,gap,D,_=q.gamma()
        for r in [.005,.01,.02,.05,.1,.2,.25,.3,.35,.4,.5,.6,.7,.8]:
            v=[(q.bottom(r*x)[0]-base)/r**2 for x in rays]
            curves.append([law,kappa,r,*v,100*max(abs(np.array(v)/D-1))])
            if r==.005:c1=np.array(v)
            if r==.01:c2=np.array(v)
            if r==.8:spread=v[0]-v[2]
        err=max(abs((4*c1-c2)/3-D))
        assert err<1e-8
        ex=q.bottom(points['X'])
        ew=q.bottom(points['W'])
        code="""const {Engine}=require('./engine')
        console.log(JSON.stringify(['bridge','opposite','origin'].map(seed=>{
            const e=new Engine({seed,count:2,kappa:+process.argv[2],interface:process.argv[1]})
            e.step(1)
            return 100*e.measure().cells[1]/e.measure().norm
        })))"""
        transfer=json.loads(subprocess.check_output(['node','-e',code,law,str(kappa)],cwd=ROOT))
        control.append([law,kappa,D,err,gap,ew[0]-ex[0],spread,*transfer])
        print('Comparison',control[-1],flush=True)
    assert abs(control[0][2]-control[-1][2])<1e-12
    write('controls','law kappa D D_finite_difference_error gap_Gamma E_W_minus_X edge_minus_body_at_0.8 bridge_pct signed_pct origin_pct',control)
    write('directions','law kappa k edge_D face_D body_D max_relative_error_pct',curves)

def symmetries():
    p=np.eye(132)
    p[:128]=p[np.arange(128)^64]
    p[129:]*=-1
    r=np.eye(132)
    r[:128]=r[np.arange(128)^42] # apply XOR 2 on all three digits
    r[[129,131]]*=-1
    U=np.kron(np.diag([1,-1]),r)
    P=np.kron([[0,1],[1,0]],p)
    assert np.array_equal(U@P,-P@U)
    assert np.array_equal(U@U,np.eye(264)) and np.array_equal(P@P,np.eye(264))
    return U,P

def loop(q,radius,shift,n,mid=.36):
    k0=np.array([np.pi/2+shift,mid,0])
    modes=[];gaps=[]
    for a in np.arange(n)*(2*np.pi/n):
        e,v=eigh(q.mat(k0+radius*np.array([np.cos(a),0.,np.sin(a)])),subset_by_index=(0,1))
        modes.append(v[:,0]);gaps.append(e[1]-e[0])
    links=np.array([np.vdot(a,b) for a,b in zip(modes,modes[1:]+modes[:1])])
    prod=np.prod(links/abs(links))
    assert abs(prod-(-1 if shift==0 else 1))<1e-8
    return abs(np.angle(prod))/np.pi,min(gaps),min(abs(links))

def nodal():
    U,P=symmetries()
    detune=np.diag(np.repeat([1.,-1.],132))
    scans=[];lines=[];loops=[];cuts=[]
    for law in ['resolved','uniform']:
        q=Model(law)
        for name,k in points.items():
            h=q.mat(k)
            e,u=eigh(h)
            v=np.array([q.mat(k,[i]) for i in range(3)])
            for g in groups(e):
                # Testing splitting only, subtract any common velocity (tilt).
                a=u[:,g]
                V=a.conj().T@v@a
                V-=np.trace(V,axis1=1,axis2=2)[:,None,None]*np.eye(len(g))/len(g)
                s=np.linalg.svd(V.reshape(3,-1),compute_uv=False)
                rank=int((s>1e-8).sum())
                scans.append([law,name,int(g[0])+1,len(g),e[g[0]],rank,*np.pad(s,(0,3-len(s)))])
                if name=='G':assert rank==0
        for y in [*np.linspace(0,np.pi/4,17),.36]:
            k=np.array([np.pi/2,y,0])
            h=q.mat(k)
            comm=max(np.max(abs(U@h-h@U)),np.max(abs(P@h.conj()-h@P)))
            e,u=eigh(h)
            err=max(abs(e[::2]-e[1::2]))
            assert comm<1e-13 and err<1e-12
            v=np.array([q.mat(k,[i]) for i in range(3)])
            a=u[:,:2]
            slope=np.ptp(np.linalg.eigvalsh(a.conj().T@v@a),axis=1)
            assert slope[1]<1e-10
            gap=np.diff(eigh(h+.01*detune,subset_by_index=(0,1),eigvals_only=True))[0]
            assert gap>1e-5
            lines.append([law,y,e[0],e[2]-e[0],err,comm,*slope,gap])
            if y==.36:
                print('Line',lines[-1],flush=True)
                for axis in range(3):
                    for d in [-.05,-.01,-.001,-.0001,0,.0001,.001,.01,.05]:
                        b=q.bottom(k+d*np.eye(3)[axis])
                        cuts.append([law,'xyz'[axis],d,*b,b[1]-b[0]])
                        if d==.0001:assert abs((b[1]-b[0])/d-slope[axis])<1e-6
        for r,count in [(.05,32),(.05,64),(.025,64)]:
            for shift in [0.,3*r]:
                loops.append([law,r,shift,count,*loop(q,r,shift,count)])
                print('Berry',loops[-1],flush=True)
    write('spectrum','law point first_band multiplicity energy split_rank s1 s2 s3',scans)
    write('line','law ky E_low next_gap pair_error symmetry_error split_x split_y split_z staggered_gap',lines)
    write('cuts','law axis displacement lower upper gap',cuts)
    write('loops','law radius shift_x samples abs_phase_over_pi min_gap min_neighbor_overlap',loops)
if __name__=='__main__':
    assert __debug__
    matched()
    nodal()
