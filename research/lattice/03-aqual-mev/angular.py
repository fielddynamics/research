"""Recover angular components of a tetrahedrally driven quadratic AQUAL response."""
from collections import Counter
import numpy as np
import sympy as sp
from geometry import aq, save, XYZ
from recovery import displacements, diff, words

x,y,z=XYZ
r2=x*x+y*y+z*z
H4=x**4+y**4+z**4-sp.Rational(3,5)*r2**2
H6=x*x*y*y*z*z+r2*H4/22-r2**3/105
H8=sum(sp.legendre(8,u) for u in XYZ)  # restricted to the unit sphere
BASIS=[sp.Integer(1),H4,H6]
ORDER=['axes','face diagonals','body diagonals']
DIRECTIONS=[[d for d in displacements if sum(i*i for i in d)==k] for k in (1,2,3)]


def value(f,d):
    return f.subs(dict(zip(XYZ,sp.Matrix(d)/sp.sqrt(sum(t*t for t in d)))))


def samples(f):
    return sp.Matrix([sum(value(f,d) for d in group)/len(group) for group in DIRECTIONS])


M=sp.Matrix.hstack(*map(samples,BASIS))
INVERSE=M.inv()
WEIGHTS=[INVERSE[0,i]/len(d) for i,d in enumerate(DIRECTIONS)]


def subspaces():
    return {
        'd_doublet':[3*z*z-r2,x*x-y*y],
        'd_triplet':[x*y,y*z,z*x],
        'f_singlet':[x*y*z],
        'f_axial':[u*(5*u**2-3*r2) for u in XYZ],
        'f_other':[x*(y*y-z*z),y*(z*z-x*x),z*(x*x-y*y)]
    }


def avg(f):
    return aq.sphere_average(f,XYZ)


def angular_row(mode):
    return sp.Matrix([[avg(h*mode**2)/avg(mode**2) for h in BASIS]])


def main():
    print('Directions',list(map(len,DIRECTIONS)))
    counts=Counter(map(diff,words))
    print('Pair counts',[sum(counts[d] for d in group) for group in DIRECTIONS])
    print('M',M,'inverse',INVERSE,'weights per ray',WEIGHTS)
    print('H8 alias',INVERSE*samples(H8))
    rows=[]
    for name,group in subspaces().items():
        coefficients=angular_row(group[0])
        row=coefficients*INVERSE
        print(name,coefficients,row)
        rows.append(dict(group=name,dimension=len(group),H4=coefficients[1],H6=coefficients[2],
                         axes=row[0],face=row[1],body=row[2]))
    save('angular.csv',rows)
    rows=[]
    for b in [0,1]:
        for share in [.35,.45,.5,.75]:
            data=aq.conversion(share,b,8)
            a=np.array([1.5*data[j]['potential_at_r2'] for j in [0,4,6]])
            # Evaluate independently on every normalized displacement.
            signal=a[0]+a[1]*H4+a[2]*H6
            rings=np.array(samples(signal),float).ravel()
            recovered=np.array(INVERSE,float)@rings
            np.testing.assert_allclose(recovered,a,atol=1e-13,rtol=1e-10)
            levels={k:float((np.array(angular_row(g[0])*INVERSE,float)@rings).item())
                    for k,g in subspaces().items()}
            rows.append(dict(branch=b,share=share,axis=rings[0],face=rings[1],body=rings[2],
                H4=a[1],H6=a[2],d_difference=levels['d_doublet']-levels['d_triplet'],
                **levels))
    save('responses.csv',rows)


if __name__=='__main__':
    main()
