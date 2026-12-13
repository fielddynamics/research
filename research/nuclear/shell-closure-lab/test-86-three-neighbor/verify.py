"""Recompute and check Test 86. Requires Python 3.10+, SymPy, NumPy and SciPy."""
import sympy as s
import numpy as np
import gate as g
from integration import integrate


def verify():
    M,d,h,a=s.symbols('M delta h a',positive=True)
    sym=-a*(d**2/(M+h)-(d+h)**2/M-(d-h)**2/M+d**2/(M-h))
    assert s.cancel(sym-2*a*h**2/M*(1-d**2/(M**2-h**2)))==0
    print('PASS exact finite symmetry term')
    for step in range(1,10):
        for diff in range(-20,21):
            assert abs(diff+step)+abs(diff-step)-2*abs(diff)==2*max(step-abs(diff),0)
    print('PASS Wigner triangular support')
    K=g.projector()
    np.testing.assert_allclose(K.T,K,atol=1e-12)
    np.testing.assert_allclose(K@K,K,atol=1e-12)
    assert np.linalg.matrix_rank(K)==4
    np.testing.assert_allclose(K@np.ones(64),0,atol=1e-12)
    print('PASS four middle directions and null total')
    cells,names,h2,h1,vals,x,y,pred,fits=g.setup()
    assert (len(cells),h2.sum(),h1.sum())==(1957,1732,115)
    assert (cells[:,0,:].sum(1)[:,None]>cells[:,1:,:].sum(2)).all()
    assert (cells[:,0,:]+cells[:,3,:]==cells[:,1,:]+cells[:,2,:]).all()
    assert all(len(set(map(tuple,cell)))==4 for cell in cells)
    z,n=cells.transpose(2,0,1)
    np.testing.assert_allclose(x['sym'][h2],g.midpoint(z[h2,0],n[h2,0],2),atol=1e-11)
    np.testing.assert_allclose(x['wig'][h2],2*np.maximum(2-abs(z[h2,0]-n[h2,0]),0))
    np.testing.assert_allclose(((z**3-7*n**2)@g.SIGNS)[h2],0)
    print('PASS distinct lighter inputs, all 1957 cells and 1732 step-two identities')
    # Mixed prefix increments are single kernel entries for complete pairs.
    even=h2&(z[:,0]%2==0)&(n[:,0]%2==0)
    p,q=(z[even,0]//2-1)%64,(n[even,0]//2-1)%64
    np.testing.assert_allclose(x['mid'][even],K[p,q],atol=1e-12)
    print('PASS direct projector entries for',even.sum(),'even-even squares')
    for lo,tr,te in g.folds(cells,h2):
        assert not set(map(tuple,cells[tr].reshape(-1,2))).intersection(
                map(tuple,cells[te].reshape(-1,2)))
    # Change every test response. Fitted contributions must stay fixed within its fold.
    truemodel=pred['basic_both']
    bands=z[:,0]//10
    for band in (1,5,9):
        changed=y.copy()
        changed[bands==band]+=1000
        new,_=g.fit(cells,h2,x,changed)
        for k in pred:
            np.testing.assert_allclose(new[k][bands==band],pred[k][bands==band],atol=1e-10)
    print('PASS disjoint element supports in all folds and perturbation checks')
    # Check both the direct residual and the exported three-neighbor forecast.
    for k,v in pred.items():
        np.testing.assert_allclose(v-y,vals[:,1]+vals[:,2]-vals[:,3]+v-vals[:,0],atol=1e-10)
    f=g.read(g.HERE/'forecasts.csv')
    assert len(f)==1957
    np.testing.assert_allclose([float(t['basic_both']) for t in f],truemodel-y+vals[:,0])
    neon=next(t for t in f if t['isotope']=='Ne20')
    calcium=next(t for t in f if t['isotope']=='Ca40')
    for row in [neon,calcium]:
        np.testing.assert_allclose([float(row[k]) for k in ['D_wigner_per_W','D_share','D_middle']],
                                   [4,5/12,1/48])
    print('PASS three-neighbor reconstruction and common Ne20/Ca40 features')
    prior=g.LAB/'test-85-walsh-forecast'/'local_forecasts.csv'
    old={r['isotope']:r for r in g.read(prior) if r['sample']=='overall'}
    assert set(old)=={r['isotope'] for r in f}
    np.testing.assert_allclose([float(old[r['isotope']]['observed']) for r in f],vals[:,0])
    print('PASS Test 85 endpoint match')
    integrate()
    print('PASS integration and matched endpoints')
    print('All checks passed')


if __name__=='__main__':
    g.run()
    verify()
