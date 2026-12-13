"""Static closed-shell l=1 response with Hartree and local kernel feedback."""
import csv
import numpy as np
from scipy.linalg import solve_banded
from scipy.sparse.linalg import gmres, LinearOperator
from radial import Grid, solve, fill, xc, BOHR, MODELS
from angular import shell_strengths


def response(grid, state, model, weights):
    r = grid.r
    if state is None:   # exact Coulomb one-electron control, no self-field
        es,u = grid.levels(0.,0,1)
        occ,spin,vs = [(0,es[0],u[:,0])],1,0.
    else:
        if not np.allclose(state.rho[0],state.rho[1]):
            raise ValueError("closed shells only")
        occ = [(l,e,u) for (s,n,l),(e,u) in state.levels.items() if s==0]
        spin,vs = 2,state.v[0]
    systems = []
    for l,e,u in occ:
        for j in (l-1,l+1):
            if j<0:
                continue
            diag = grid.diag + j*(j+1)/(2*r*r)+vs-e
            h = np.array([np.r_[0.,grid.off],diag,np.r_[grid.off,0.]])
            filled = np.array([q for k,_,q in occ if k==j]).reshape(-1,len(r))
            systems.append((u,h,filled,6*spin*float(weights[l,j])))

    def density(v):
        # Angular coefficient of cos(theta) in 4 pi r^2 dr delta_n.
        q = np.zeros_like(r)
        for u,h,filled,factor in systems:
            b = -v*u
            b -= filled.T@(filled@b)
            du = solve_banded((1,1),h,b,check_finite=False)
            du -= filled.T@(filled@du)
            q += factor*u*du
        return q

    bare = -(r@density(r))/3
    if state is None:
        return bare
    rho = state.rho
    step = 1e-5
    dv = xc(rho*(1+step),model)[1][0]-xc(rho*(1-step),model)[1][0]
    charge = rho.sum(axis=0)*grid.vol
    kernel = np.divide(dv,2*step*charge,out=np.zeros_like(r),where=rho[0]>1e-16)

    def dielectric(v):
        q = density(v)
        return v-grid.multipole(q,1)/3-kernel*q

    field,code = gmres(LinearOperator((len(r),len(r)),matvec=dielectric,dtype=float),
                       r,rtol=2e-11,atol=1e-12)
    if code or np.linalg.norm(dielectric(field)-r)>1e-7:
        raise RuntimeError("response solve")
    return bare,-(r@density(field))/3


if __name__ == "__main__":
    a = shell_strengths()
    with open('response.csv','w',newline='') as f:
        writer=csv.writer(f,lineterminator='\n')
        writer.writerow(['Z','model','points','bare_a03','screened_a03','screened_A3'])
        for points in (800,1400):
            h = response(Grid(1,points),None,None,a)
            print("H Coulomb",points,h)
            if abs(h-4.5)>1e-3:
                raise AssertionError(h)
            writer.writerow([1,'Coulomb',points,h,h,h*BOHR**3])
            for z in (2,4,10,12,18):
                for model in MODELS:
                    grid=Grid(z,points)
                    st=solve(grid,fill(z),model)
                    base,alpha = response(grid,st,model,a)
                    writer.writerow([z,model,points,base,alpha,alpha*BOHR**3])
