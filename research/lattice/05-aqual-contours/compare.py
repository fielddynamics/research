"""Check nonlinear level radii against the highest modes, then match two rays."""
import numpy as np
from scipy.optimize import brentq
from radial import load_from_ratio,save
from fourth import hierarchy
from nonlinear import Solver

def opposed_chi(rho):
    # Solve in units of 1-rho to avoid cancellation in the small-gap limit.
    d=1-rho
    h=load_from_ratio(rho)
    def B(v):
        y=1-d*v
        return v*(1+y)*(2-h*h*(1+y*y))/y**6
    mid=brentq(lambda v:B(v)-B(1)/2,0.,1.,xtol=5e-15)
    return h,(.5-mid)/d

def measure(s,eps,psi,R=2.):
    stats=s.solve(eps,psi).read(R)
    angle=psi/3+np.pi/12
    quarter=(s.radius(angle,R)+s.radius(angle+np.pi,R))/2
    lo=(stats['positive']+stats['negative'])/2
    hi=(stats['node1']+stats['node2'])/2
    if hi<=lo:
        raise ValueError('Peak/nodal ordering reversed')
    chi=hi*(quarter-(lo+hi)/2)/(hi-lo)**2
    h,alt=opposed_chi(lo/hi)
    return dict(**stats,quarter=quarter,chi=chi,h_matched=h,channel_chi=alt,
                contrast=1-lo/hi,quarter_residual=quarter-(lo+hi)/2)

def main():
    data=[]
    for b in [0,1]:
        for m in [.25,.5,.75]:
            ref=hierarchy(m,b)(2.)
            inner=m/(1-m)**(b+1)
            for n,L in [(32,12),(46,18)]:
                solver=Solver(m,b,n=n,L=L)
                for psi,tag in [(0.,'tetra'),(np.pi/4,'mixed'),(np.pi/2,'circulation')]:
                    for f in [.4,.2,.1]:
                        eps=f*inner
                        result=measure(solver,eps,psi)
                        data.append(dict(branch=b,share=m,drive=tag,relative=f,eps=eps,n=n,L=L,
                                         kappa0=ref['kappa'],chi0=ref['chi'],**result))
    save('nonlinear.csv',data)
    small=[]
    for a in data:
        if a['relative']!=.1 or a['L']!=18:
            continue
        def match(f,L):
            return next(r for r in data if r['drive']==a['drive'] and r['share']==a['share']
                        and r['branch']==a['branch'] and r['relative']==f and r['L']==L)
        coarse=match(.1,12)
        medium=match(.2,18)
        # Even drive expansion: remove the first finite-amplitude term.
        row=dict(branch=a['branch'],share=a['share'],drive=a['drive'])
        for k in ['kappa','chi']:
            extrap=(4*a[k]-medium[k])/3
            row.update({k+'_limit':a[k+'0'],k+'_extrap':extrap,k+'_error':abs(extrap-a[k+'0']),
                        k+'_mesh_change':abs(coarse[k]-a[k])})
        small.append(row)
    save('convergence.csv',small)
    for key in ['chi','channel_chi','flux_spread','trace_error','min_radial','quarter_residual']:
        print(key,min(r[key] for r in data),max(r[key] for r in data))
    for k in ['kappa','chi']:
        print(k,'max extrapolation error',max(r[k+'_error'] for r in small),
                'max grid change',max(r[k+'_mesh_change'] for r in small))

if __name__=='__main__':
    main()
