"""Find a zero of the cubic potential inside a fixed share bracket."""
from scipy.optimize import brentq
from geometry import aq,save
from angular import angular_row,subspaces

def crossing(branch,tol):
    def field(m):
        return aq.conversion(m,branch,8,tol)
    root=brentq(lambda m:field(m)[4]['potential_at_r2'],.35,.5,xtol=1e-11)
    terms=field(root)
    u,v=[1.5*terms[k]['potential_at_r2'] for k in [4,6]]
    a,b,c=[angular_row(g[0]) for g in list(subspaces().values())[2:]]
    def gap(r):
        return float((r[1]-c[1])*u+(r[2]-c[2])*v)
    return dict(branch=branch,tol=tol,share=root,H4=u,H6=v,
                singlet_minus_other=gap(a),axial_minus_other=gap(b),ratio=gap(a)/gap(b))

if __name__=='__main__':
    rows=[crossing(b,tol) for b in [0,1] for tol in [1e-9,2e-10]]
    save('crossings.csv',rows)
    for row in rows:
        print(row)
