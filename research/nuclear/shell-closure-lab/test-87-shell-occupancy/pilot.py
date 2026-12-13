"""Exploratory diagnostics, using Test 86 and the atomic-properties reference.
Usage: python pilot.py <path-to-repository>
Requirements: NumPy, SciPy, repo Test 86 and lab data. No network calls.
"""
from pathlib import Path
import sys,csv
import numpy as np
from itertools import product
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parents[4]
lab=root/'research/nuclear/shell-closure-lab/test-86-three-neighbor'
sys.path.insert(0,str(lab))
import gate as g

def nuclear(refit=False):
    b,targets,names=g.source()
    cells=g.corners(targets,set(b))
    z,n=cells.transpose(2,0,1)
    h2=np.all(cells[:,0,:]-cells[:,3,:]==[2,2],axis=1)&(cells[:,1,1]==n[:,0])&(cells[:,2,0]==z[:,0])
    assert h2.sum()==1732
    values=np.array([[b[tuple(i)] for i in row] for row in cells])
    y=values@g.SIGNS
    x=g.inputs(cells)
    def loads(p):
        j=np.maximum(1,np.searchsorted(g.EDGES,p))
        k=p-g.EDGES[j-1]
        length=g.EDGES[j]-g.EDGES[j-1]
        return k*(1-k/length), 2*k/length-1, np.minimum(k,length-k)
    def H(u,v):
        return u*v/np.where(u+v==0,1,u+v)
    signed=np.zeros_like(z,dtype=float)
    cusp=signed.copy()
    controls={c:signed.copy() for c in [1/3,2/3]}
    for i,j in product([0,1],repeat=2):
        u,s,c=loads((z+i)//2)
        v,t,d=loads((n+j)//2)
        signed+=H(u,v)*(s+t)/8
        cusp+=H(c,d)/4
        for pivot in controls:
            # Piecewise linear, with the maximum shifted away from half filling.
            def shade(p):
                j=np.maximum(1,np.searchsorted(g.EDGES,p))
                k=p-g.EDGES[j-1]
                return np.minimum(k/pivot,(g.EDGES[j]-p)/(1-pivot))/2
            controls[pivot]+=H(shade((z+i)//2),shade((n+j)//2))/4
    sign_feature=signed@g.SIGNS
    cusp_feature=cusp@g.SIGNS
    shell=x['share']
    variants={'shell':[shell],'plus_signed':[shell,sign_feature],
              'plus_half_cusp':[shell,cusp_feature],'plus_both':[shell,sign_feature,cusp_feature]}
    variants.update({'distance':[cusp_feature],'peak_1_3':[controls[1/3]@g.SIGNS],'peak_2_3':[controls[2/3]@g.SIGNS]})
    err={k:np.zeros(len(y)) for k in variants}
    for lo,tr,te in g.folds(cells,h2):
        w=g.lad(x['wig'][tr,None],(y-x['sym'])[tr])[0]
        ref=x['sym']+w*x['wig']
        if refit:
            base=np.column_stack([x['sym']/g.AA,x['wig']])
            ref=base@g.lad(base[tr],y[tr])
        for tag,cols in variants.items():
            X=np.column_stack(cols)
            beta=g.lad(X[tr],(y-ref)[tr])
            err[tag][te]=ref[te]+X[te]@beta-y[te]
    a=z[:,0]+n[:,0]
    six=(z[:,0]==n[:,0]) & np.isin(a,[20,24,28,32,36,40])
    np.testing.assert_allclose(sign_feature[six],[-5/18,1/78,2/153,-2/153,-1/78,5/18],atol=1e-10)
    with (lab/'forecasts.csv').open() as file:
        known=list(csv.DictReader(file))
    if refit:
        assert abs(np.mean(abs(err['shell'][h2]))-.28676702707)<1e-8
    else:
        np.testing.assert_allclose(err['shell'],[float(r['basic_shell'])-float(r['observed']) for r in known],atol=1e-8)
    print('Nuclear sample, number, MAE in MeV. Refit symmetry and Wigner:',refit)
    print('subset n',' '.join(variants.keys()))
    for label,mask in [('standard',h2),('through192',h2&(a<=192)),('light',h2&(a<=40)),('heavy',h2&(a>40)),('even-even',h2&(z[:,0]%2==0)&(n[:,0]%2==0)),('Proof32',h2&six)]:
        print(label,mask.sum(),*[round(np.mean(abs(e[mask])),6) for e in err.values()])
    for tag,e in err.items():
        signs=[np.mean(abs(err['shell'][te&h2]))-np.mean(abs(e[te&h2])) for lo,tr,te in g.folds(cells,h2) if np.any(h2&te)]
        print(tag,'improved bands',sum(d>1e-9 for d in signs),'of',len(signs),'mean band gain',round(np.mean(signs),6),'max error six',round(max(abs(e[six])),6))
    print('Signed errors',*variants)
    for i in np.where(six)[0]:
        print(names[tuple(cells[i,0])],*[round(e[i],6) for e in err.values()])

def electrons():
    file=root/'research/atomic-properties/data/atomic_reference.csv'
    assert file.exists()
    with file.open() as f: rows={int(r['Z']):r for r in csv.DictReader(f)}
    # Neutral p-block atoms. Transfer one dimensionless change of slope across periods,
    # using only the first and last observed ionization energies in the target period.
    t=np.arange(6)/5
    k=np.arange(7)
    m=np.minimum(k,6-k)
    branch=np.diff(m)
    # Same-spin unordered pair count in a maximum-spin determinant.
    up=np.minimum(k,3)
    down=k-up
    same=up*(up-1)//2+down*(down-1)//2
    np.testing.assert_array_equal(4*same,k*k-2*k+m*m)
    np.testing.assert_array_equal(np.diff(same),k[1:]-1-3*(k[1:]>3))
    h=branch-(1-2*t)
    def read(z):
        return np.array([float(rows[k]['ie_eV']) for k in range(z,z+6)])
    print('First ionization energy, eV. Four interior atoms per direction.')
    templates=[]
    for source,target in [(5,13),(13,5)]:
        u,v=read(source),read(target)
        span=np.ptp(u)
        assert np.isclose(span,u[-1]-u[0])
        normalized=(u-u[0])/span
        eta=np.dot(h,normalized-t)/np.dot(h,h)
        templates.append(normalized)
        print('train',rows[source]['symbol'],'test',rows[target]['symbol'],'eta',eta)
        for label,shape in [('straight',t),('half-step',t+eta*h),('copy row',normalized)]:
            pred=v[0]+(v[-1]-v[0])*shape
            print(label,'MAE',round(np.mean(abs(pred[1:5]-v[1:5])),6),'p4-p3 predicted',round(pred[3]-pred[2],6),'actual',round(v[3]-v[2],6))
    avg=np.mean(templates,axis=0)
    print('4p proposal only, no 4p labels read. Normalized profiles from p1 through p6:')
    for label,shape in [('linear',t),('half-step',t+h*np.dot(h,avg-t)/np.dot(h,h)),('copy mean',avg)]:
        print(label, np.round(shape,6))
if __name__=='__main__':
    electrons()
    nuclear()
    nuclear(True)
