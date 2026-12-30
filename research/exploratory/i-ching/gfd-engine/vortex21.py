"""TIME circulation and polar Origin exchange in the freely evolving relay."""
import numpy as np
from relay21 import simulate,lattice
from swirl import loop,tail,H
from reference.gfd64.model import act

FLOOR=1e-10
SITES=(0,3,13)

def ring(q,offset):
    i,j=loop+offset,tail+offset
    c=q[:,i].conj()*q[:,j]
    flow=-2*H[i,j][None,:,None]*c.imag
    winding=np.angle(c).sum(axis=1)/(2*np.pi)
    resolved=np.min(abs(flow),axis=1)>FLOOR
    assert np.max(abs(winding-np.rint(winding))[resolved],initial=0)<1e-10
    whole=resolved&((flow.min(axis=1)>0)|(flow.max(axis=1)<0))
    return flow.sum(axis=1),winding,resolved,whole,np.min(abs(flow),axis=1)

def polar(q):
    o=q[:,129:132]
    flux=[]
    for k in (0,64):
        c=np.einsum('ij,tjm->tim',H[k:k+64,129:],o)
        flux.append(-2*(q[:,k:k+64].conj()*c).sum(axis=1).imag)
    dz=-1j*np.einsum('ij,tjm->tim',H[129:],q)
    dP=2*(o.conj()*dz).sum(axis=1).real
    return (flux[0]-flux[1])/2,flux[0],flux[1],float(np.max(abs(sum(flux)-dP)))

def score(t,q,site,angle):
    current,a,b,res=polar(q)
    assert res<1e-11
    seq=np.sign(current[:,1])
    seq=seq[abs(current[:,1])>FLOOR]
    reversals=int(np.sum(seq[1:]!=seq[:-1]))
    events=[]
    peak=0.
    winding=0
    for chamber,offset in [('A',-64),('B',0)]:
        net,w,ok,whole,weak=ring(q,offset)
        peak=max(peak,float(np.max(abs(net))))
        winding+=int(np.sum(ok&(abs(w)>.5)))
        for j,k in zip(*np.where(whole)):
            events.append(dict(angle=angle,site=site,word=int(k),chamber=chamber,
                 t=float(t[j]),winding=int(round(w[j,k])),weakest=float(weak[j,k]),ring=float(net[j,k])))
    row=dict(angle=angle,site=site,peakRing=peak,peakThroat=float(abs(current).max()),
        coherent=len(events),winding=winding,reversals=reversals,continuity=res,
        opposed=int(np.sum((a[:,1]*b[:,1]<0)&(np.minimum(abs(a[:,1]),abs(b[:,1]))>FLOOR))),
        snapshots=[[float(y[j,1]) for y in (current,a,b)] for j in (np.argmin(abs(t-10)),-1)])
    return row,events

def tree(rt):
    from tree21 import run
    t,z=run(words=range(16),rtol=rt)
    q=z[:,0]
    row,events=score(t,q,0,0)
    exchange=[(w>>2)+4*(w%4) for w in range(16)]
    for off in (-64,0):
        net,*_=ring(q,off)
        assert np.max(abs(net+net[:,exchange]))<1e-10
    assert len(events)==20
    return dict(row=row,events=events,step=.05)

def metadata(step=.01,rtol=3e-11):
    rows=[]; events=[]
    for angle in (0,90):
        t,z=simulate(phase=np.deg2rad(angle),step=step,rtol=rtol)
        for site in SITES:
            q=z[:,site]
            row,ev=score(t,q,site,angle)
            if site==0:
                assert row['peakRing']<1e-11 and row['winding']==0
                assert np.max(abs(q[:,128:130]))<1e-11
                assert np.max(abs(q[:,130]+q[:,131]))<1e-11
            rows.append(row)
            events+=ev
    return dict(rows=rows,events=events,step=step,tree=tree(rtol))

def audit():
    from registration21 import check_symmetry
    from vortex17 import carrier
    check_symmetry(2)
    h=lattice(2)[2]
    for site in SITES:
        i=132*site
        a=h[i+128:i+132].toarray()
        assert np.array_equal(a[:,i:i+132],H[128:])
        assert not np.any(a[:,:i]) and not np.any(a[:,i+132:])
    p=act([0,1,3,2]).argmax(axis=0)
    for offset in (-64,0):
        i=loop+offset
        assert np.array_equal(p[loop-64]+64+offset,np.roll(i[::-1],1))
        assert (H[i,np.roll(i,-1)]<0).all()
    z=carrier(10.)[:132][None,:,None]
    for q,k in [(z,-5),(z.conj(),5)]:
        net,w,ok,whole,_=ring(q,0)
        assert whole.item() and round(w.item())==k
        assert abs(net.item())>.08 and np.sign(net.item())==np.sign(k)
        j,a,b,res=polar(q)
        assert abs((a+b).item())<1e-12 and abs(j.item())>2e-5
    data=metadata(rtol=2e-10)
    for row in data['rows']: print(row,flush=True)
    for e in data['events']: print(e,flush=True)
    fine=metadata()
    assert [r["coherent"] for r in fine["rows"]]==[0,2,2,0,21,3]
    print('fine samples',[(row['angle'],row['site'],row['coherent']) for row in fine['rows']])
    for e in data['events']:
        f=next(y for y in fine['events'] if y['word']==e['word'] and y['site']==e['site']
               and y['chamber']==e['chamber'] and y['angle']==e['angle'] and abs(y['t']-e['t'])<1e-8)
        assert f['winding']==e['winding'] and abs(f['ring']-e['ring'])<1e-10
    for e,f in zip(data['tree']['events'],fine['tree']['events'],strict=True):
        assert e['word']==f['word'] and e['winding']==f['winding']
        assert abs(e['ring']-f['ring'])<1e-9 and e['weakest']>1e-7
        print('tree',e)
    print('PASS reflection, polar continuity, signed controls and refined hits')

if __name__=='__main__':
    audit()
