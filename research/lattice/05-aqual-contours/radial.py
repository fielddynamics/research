"""Second variation of an AQUAL annulus and its level surface."""
from pathlib import Path
from functools import partial
import csv
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[1]/'aqual/tetrahedral-mode-conversion'))
import tetrahedral_response as aq

def save(filename,rows):
    with (HERE/filename).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)

def profiles(m,b,S=8.,tol=1e-9):
    material=partial(aq.material,share=m,branch=b)
    grid=np.geomspace(1,S,145)
    drive=aq.solve_mode(grid,material,3,1.,tol)
    def force(r):
        _,A,mx,C=material(r)
        U,F=drive(r)
        Up=F/(r**2*A)
        return C*Up**2-4.5*mx*(U/r)**2, mx*U*Up/(2*r)
    V=aq.solve_mode(grid,material,6,0.,tol,force)
    def read(r):
        mu,A,_,_=material(r)
        x=mu/(1-mu)**(b+1)
        U,F=drive(r)
        j=-F/(r*A*U)
        v=V(r)[0]
        kappa=-j+mu/A-r*x*v/U**2
        odd=-U/(np.sqrt(54)*r*x)
        return dict(mu=mu,x=x,U=U,j=j,V6=v,odd_per_eps=odd,kappa=kappa,
                    gap_per_eps2=kappa*odd**2,averaged_field_gap_per_eps2=-v/(54*r*x))
    return read

def load_from_ratio(rho):
    """Study 04 opposed-channel h, normalized midpoint over main radius."""
    if not np.sqrt(3)/2<=rho<=1:
        raise ValueError('Radius ratio lies outside the opposed-channel family')
    if rho==1:
        return 0.
    d=1-rho*rho
    return np.sqrt(4*d/(d*(1+rho*rho)+np.sqrt(d*d*(1+rho*rho)**2+32*d*rho**6/27)))

if __name__=='__main__':
    rows=[]
    for S in [3.,8.,16.]:
        for b in [0,1]:
            for m in [.1,.25,.35,.45,.5,.65,.75,.9]:
                f=profiles(m,b,S)
                for r in np.unique(np.r_[np.geomspace(1.001,S*.999,60),2.]):
                    rows.append(dict(S=S,branch=b,share=m,r=r,**f(r)))
    save('profiles.csv',rows)
    small=[row for row in rows if row['r']==2 and row['S']==8]
    save('at_radius_two.csv',small)
    for row in small:
        if row['share']==.5:
            print(row)
    print('Samples',len(rows))
    for name in ['j','V6','kappa']:
        print(name,min(row[name] for row in rows),max(row[name] for row in rows))
