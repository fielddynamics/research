"""Three contrast axes, tetrahedral symmetry and the two-shell functional."""
import csv
import sys
from itertools import product
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1] / "nuclear/shell-closure-lab"
sys.path[:0] = [str(HERE.parent / "02-cube-recovery"),
                str(HERE.parents[1] / "aqual/tetrahedral-mode-conversion")]
from recovery import A, Q, S, T, W, eps, mixed, words, D, locations
import tetrahedral_response as aq

Y = W*eps.applyfunc(abs)
V = Y-S/4  # projection off the two-dimensional hidden space
XYZ = sp.symbols("x y z")
PAIRS = [(0,5),(1,4),(2,3),(6,9),(7,8)]
NORMAL = sp.Matrix([-1,-2,4,2,1])


def save(filename, rows):
    with (HERE/filename).open('w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)


def projector(v):
    return v*v.T/v.dot(v)


def rotations():
    # Signed cyclic permutations have determinant +1 for an even sign flip.
    for k in range(3):
        for sign in product((-1,1),repeat=3):
            if sp.prod(sign)==1:
                yield sp.diag(*sign)*sp.eye(3)[:,[(j+k)%3 for j in range(3)]]


def reynolds():
    mats = [sp.kronecker_product(r,r,r) for r in rotations()]
    return sum(mats,sp.zeros(27))/12


def tensor(v):
    return sp.Matrix([c for w,c in zip(words,W*v) if 0 not in w])


def contract(t, a=XYZ, b=XYZ, c=XYZ):
    return sp.expand(sum(v*a[i]*b[j]*c[k]
                         for v,(i,j,k) in zip(t,product(range(3),repeat=3))))


def kernels():
    a,b,c=map(projector,(S,T,Y))
    return {'S':a,'T':b,'Y':c,'hidden':a+b,'tetra':c+b}


def differences(K, cubic):
    seq = [sum(K[i,:i]) if cubic else K[i,i] for i in range(4,14)]
    return sp.Matrix([seq[i]-seq[j] for i,j in PAIRS])


def measured():
    with (LAB/'data/ame2020_mass_excess.csv').open() as f:
        m={(int(r['Z']),int(r['N'])):sp.Rational(r['mass_excess_keV'])/1000
           for r in csv.DictReader(f)}
    d=[]
    for z in range(10,30,2):
        obs = -m[z,z]+m[z-2,z]+m[z,z-2]-m[z-2,z-2]
        d.append(obs-sp.Rational('23.29')*4/(z-1))
    return sp.Matrix([d[i]-d[j] for i,j in PAIRS])


def main():
    G=reynolds()
    print('Proper tetrahedral projector rank',G.rank())
    for name,v in [('S',S),('T',T),('Y',Y)]:
        print(name,'raw scalar',contract(tensor(v)),'projected',contract(G*tensor(v)))
    d=measured()
    print('Pair residuals',list(map(float,d)))
    print('Weighted residual',NORMAL.dot(d),float(NORMAL.dot(d)))
    rows=[]
    for tag,K in kernels().items():
        for cubic in [False,True]:
            u=differences(K,cubic)
            scale=NORMAL.dot(u)
            rows.append(dict(model=('occupied_' if cubic else 'bilinear_')+tag,
                **dict(zip(('Ne_Ca','Mg_Ar','Si_S','Ti_Ni','Cr_Fe'),u)),
                weighted=scale,oxygen=sum(K[3,:3]) if cubic else K[3,3],
                slope_to_cancel_MeV=float(NORMAL.dot(d)/scale) if scale else 'impossible'))
    save('directions.csv',rows)
    rows=[]
    for branch in [0,1]:
        for share in [0.35,0.45,0.5,0.75]:
            result=aq.conversion(share,branch,8)
            # Unit S projects to 6 xyz / sqrt(24). Currents are quadratic.
            for degree,r in result.items():
                rows.append(dict(branch=branch,inner_share=share,degree=degree,
                    xyz_flux=r['boundary_flux'],unit_S_flux=1.5*r['boundary_flux'],
                    unit_S_field_r2=1.5*r['potential_at_r2'],
                    green_error=r['green_identity_error']))
    save('aqual.csv',rows)

if __name__=='__main__':
    main()
