"""Orientation averaging and instantaneous clock calibration on the four-leaf relay."""
import numpy as np
from clock21 import SITE, START, snapshot
from observer19 import clocks, probe, contacts
from reference.gfd64.model import act
from tree21 import run, lattice
from tree21_audit import swap

FLIPS=tuple(range(-1,12))
CONFIGS=tuple((SITE,i) for i in FLIPS)
PERM=[1,0,2,3]
REVERSE=[0]+[1+3*PERM[c]+PERM[u]-int(PERM[u]>PERM[c])
             for c in range(4) for u in range(4) if c!=u]
WORDS=tuple(w for w in range(16) if w<=swap(w,1))

def observe(field=None, **kwargs):
    q=clocks(None,depth=2,configs=CONFIGS,
             background=None if field is None else field.ravel(),**kwargs)
    return np.array([row['t'] for row in q])

def initial_coefficients():
    """Compute the h² coefficients using integer-scaled local hopping."""
    _,_,h,pairs=lattice(2)
    assert np.all(pairs[:,0]//132==pairs[:,1]//132)
    assert np.all((pairs[:,0]%132)//64==(pairs[:,1]%132)//64)
    st=SITE*132
    h_ab=h[st:st+64,st+64:st+128].toarray()
    m=np.rint(18*h_ab).astype(int)
    assert np.max(abs(m-18*h_ab))<1e-12
    v=np.array([probe(i) for i in FLIPS])
    y=np.rint(v*np.sqrt(24)).astype(int)
    assert np.array_equal(np.sum(y*y,axis=1),[24]*13)
    assert np.array_equal(y@act(PERM).T,-y[REVERSE])
    assert np.array_equal(contacts[:,0]%16,[4*c+u for c in range(4) for u in range(4) if c!=u])
    coeff=np.sum((y@m)*y,axis=1)
    assert np.array_equal(coeff,[-864]+[-576]*12)
    return (coeff/(18*24))**2

def summary(w,ppm):
    return dict(word=w,ppm=ppm.tolist(),mean=float(ppm[1:].mean()),
                sd=float(ppm[1:].std()),floor=float(np.ptp(ppm)/2))

def variance_parts(rows):
    # Uniform independent bits. Conditional mean on the two inputs at 11 and 12.
    x=np.array([[r['ppm'][0],r['mean']] for r in rows])
    h=np.array([[(-1)**((k&w).bit_count()) for w in range(16)] for k in range(16)])/16
    y=h@x
    var=x.var(axis=0)
    np.testing.assert_allclose((y[1:]**2).sum(axis=0),var)
    local=(y[1:4]**2).sum(axis=0)
    np.testing.assert_allclose(local,x.reshape(4,4,2).mean(axis=0).var(axis=0))
    return dict(nearFraction=(local/var).tolist(),parityFraction=(y[15]**2/var).tolist())

def metadata():
    curvature=initial_coefficients()
    vac=observe()
    field=snapshot(*run(words=WORDS,duration=START)).copy()
    rows=[None]*16
    for j,w in enumerate(WORDS):
        ppm=(1-vac/observe(field[:,:,j]))*1e6
        rows[w]=summary(w,ppm)
        r=swap(w,1)
        if r==w:
            assert np.max(abs(ppm-ppm[REVERSE]))<1e-4
        else:
            rows[r]=summary(r,ppm[REVERSE])
    weight=np.array([1 if w.bit_count()%2 else -1 for w in range(16)])/8
    contrast=weight@np.array([[r['ppm'][0],r['mean']] for r in rows])
    return dict(site=SITE,start=START,flips=list(FLIPS),vac=vac.tolist(),
                curvature=curvature.tolist(),rows=rows,contrast=contrast.tolist(),**variance_parts(rows))

def control():
    q=snapshot(*run(words=(2,),duration=START,rtol=2e-11))[:,:,0]
    return dict(vac=observe(),res=observe(q*np.exp(.41j),rtol=1e-11),null=observe(q,g=0.))

def audit(data,checks):
    from tree21_audit import audit as geometry
    geometry(2)
    rows=data['rows']
    assert [r['word'] for r in rows]==list(range(16))
    vac=np.array(data['vac'])
    assert np.max(abs(vac-vac[REVERSE]))<1e-10
    assert len(np.unique(np.round(vac[1:],8)))==3
    assert np.max(abs(vac-checks['vac']))<1e-10
    assert np.max(abs(1-vac/checks['null']))*1e6<.001
    reflected=1e6*(1-vac/checks['res'])
    assert np.max(abs(reflected-rows[2]['ppm']))<.001
    np.testing.assert_allclose(np.array(rows[1]['ppm'])[[0,1,4]],
                               [61.0262,-452.6825,990.9581],rtol=0,atol=.001)
    assert min(data['nearFraction'])>.99 and max(data['parityFraction'])<1e-7
    print('near fractions',data['nearFraction'],'parity fractions',data['parityFraction'])
    for r in rows:
        assert min(r['ppm'][1:])<0<max(r['ppm'][1:])
        assert r['mean']-r['ppm'][0]>249
        print(format(r['word'],'04b'),'signed, mean, sd, floor',
              np.round([r['ppm'][0],r['mean'],r['sd'],r['floor']],4))
    print('odd minus even',data['contrast'])
    print('PASS instantaneous coefficients, contact reflection, gauge, tolerance and zero-contact controls')

if __name__=='__main__':
    audit(metadata(),control())
