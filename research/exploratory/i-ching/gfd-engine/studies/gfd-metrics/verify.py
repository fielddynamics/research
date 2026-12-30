"""Cross-check released data, phase controls, preparation and power bounds."""
from lattice import *
from checks import symmetries
import csv
def rows(file):
    with (ROOT/(file+'.csv')).open() as f:return list(csv.DictReader(f))
def check():
    U,P=symmetries()
    Z=np.diag(np.repeat([1,-1],132))
    R=U@Z
    for law in ['resolved','uniform']:
        q=Model(law)
        # Coefficient-level identities, independent of k, in integer units.
        H0=np.kron(np.eye(2),36*q.h)
        C=np.zeros((4,264,264))
        C[:,:132,132:]=36*q.m
        assert np.all(C==np.round(C)) and np.all(H0==np.round(H0))
        assert np.array_equal(H0,P@H0@P) and np.array_equal(H0,U@H0@U)
        assert np.array_equal(P@C@P,C.transpose(0,2,1))
        assert np.array_equal(R@C@R,C[np.arange(4)^2])
        assert np.array_equal(Z@C@Z,-C)
        assert np.array_equal(U@U,np.eye(264)) and np.array_equal(U@P,-P@U)
        print(law,'PASS exact coefficient symmetries')
        # Direct long wavelength Hessian check, independent of 3 test rays.
        E0,_,D,u=q.gamma()
        k=np.array([.002,-.003,.001])
        assert abs((q.bottom(k)[0]-E0)/(k@k)-D)<4e-7
        # Save a reproducible two-sublattice eigenpattern for a general envelope.
        with (ROOT/('gamma_'+law+'.csv')).open('w',newline='') as f:
            w=csv.writer(f,lineterminator='\n')
            w.writerow(['sublattice','local_index','amplitude'])
            w.writerows(('AB'[i//132],i%132,float(x)) for i,x in enumerate(u*np.sign(u[128])))
        spectrum=[r for r in rows('spectrum') if r['law']==law]
        for p in points:
            assert sum(int(r['multiplicity']) for r in spectrum if r['point']==p)==264
        assert all(int(r['split_rank'])<3 for r in spectrum)
        assert all(int(r['split_rank'])==0 for r in spectrum if r['point']=='G')
        assert max(float(r['pair_error']) for r in rows('line'))<1e-12
        assert all(abs(float(r['abs_phase_over_pi'])-int(float(r['shift_x'])==0))<1e-8 for r in rows('loops'))
        launch=[r for r in rows('launch') if r['law']==law]
        assert len(launch)==100
        previous={float(r['time']):float(r['width']) for r in rows('previous_packets')
                  if r['law']==law and float(r['sigma'])==8 and float(r['k0'])==0}
        box={}
        for r in launch:
            if r['input']=='exact_band':
                assert abs(float(r['width'])-previous[float(r['t'])])<1e-9
            if r['input']=='fixed_gamma':assert float(r['lowest_band_share'])>.999
            key=r['t'],r['input']
            if key in box:assert abs(float(r['width'])-box[key])<1e-8
            box[key]=float(r['width'])
        print(law,'PASS spectra, line, phase, packet repeat, preparation and box convergence')
    ctrl=rows('controls')
    assert abs(float(ctrl[0]['D'])-float(ctrl[-1]['D']))<1e-12
    assert max(float(r['D_finite_difference_error']) for r in ctrl)<1e-8
    # Independent exponentiation of the two-cell signed preparation in all ports.
    power=[]
    for r in ctrl:
        q=Model(r['law'],float(r['kappa']))
        v=np.r_[np.array(q.seeds['opposite'][0]),np.zeros(132)]
        v/=np.linalg.norm(v)
        for m in q.m:
            h=np.block([[q.h,m],[m.T,q.h]])
            e,u=eigh(h)
            y=u@(np.exp(-1j*e)*(u.T@v))
            power.append(np.linalg.norm(y[132:])**2)
            assert abs(100*power[-1]-float(r['signed_pct']))<1e-10
            if q.law=='uniform':
                assert np.linalg.norm(h@v-5*v)<1e-13
    print('PASS matched D and signed-power transfer vs independent exponentiation, all four ports')
    p=power[0]
    bound=lambda a:max(0,np.sqrt(p*(1-a))-np.sqrt(a))**2
    for a in [0,.001,.0025,.005,.008,.01]:
        print('contamination fraction',a,'resolved lower bound',bound(a),'uniform upper bound',a)
    print('Strict separation for contamination less than',p/(4+p))
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run with assertions enabled.')
    check()
