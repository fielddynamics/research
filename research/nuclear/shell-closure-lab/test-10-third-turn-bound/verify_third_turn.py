"""Test 10: certify a post hoc three-corner inequality with integer arithmetic."""
import csv
from fractions import Fraction as F
from itertools import product,permutations
import json
from math import isqrt,sqrt
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parent
D=10**7
SWAP=[0,2,1,3]
# hh, hp, ph. Each tuple gives the two signed mass offsets and filling fractions.
CORNERS=[(-2,-2,F(10,11),F(15,16)), (-2,2,F(10,11),F(1,22)), (2,-2,F(1,16),F(15,16))]
COEF=[-1,-2,1]  # applied to rejected probabilities
CAP=F(2973,10000)


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def scaled_root(x):
    return isqrt((D**2*x.numerator)//x.denominator)


def rounded(x,j):
    # Each component of sqrt(x) * omega^j is truncated toward zero with error < 1/D.
    j%=3
    if j==0:
        return (scaled_root(x),0)
    return (-scaled_root(x/4),(1 if j==1 else -1)*scaled_root(3*x/4))


def vector(f,g,j,k):
    weights=[(1-f)*(1-g),(1-f)*g,f*(1-g),f*g]
    powers=[0,k,j,j+k]
    exact=np.sqrt([float(w) for w in weights])*np.exp((2j*np.pi/3)*np.array(powers))
    approx=[rounded(w,p) for w,p in zip(weights,powers)]
    assert np.linalg.norm(exact-np.array([complex(*a)/D for a in approx]))<=4/D
    return exact,approx


def minor(matrix,n):
    real=imag=0
    for p in permutations(range(n)):
        sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
        det=(sign,0)
        for i,j in enumerate(p):
            det=mul(det,matrix[i][j])
        real+=det[0]
        imag+=det[1]
    assert imag==0
    return real


def certify(j,k,m):
    # Fix proton-hole phase to unity. Remaining phases label proton particle,
    # neutron hole and neutron particle. A common rephasing commutes with swap.
    proj=np.zeros((4,4),complex)
    # Q = 2 D^2 (CAP I - swap-averaged W_rounded).
    lead=2*D*D*CAP
    assert lead.denominator==1
    Q=[[(int(lead)*(a==b),0) for b in range(4)] for a in range(4)]
    for (_,_,f,g),c,(p,q) in zip(CORNERS,COEF,[(0,k),(0,m),(j,k)]):
        x,v=vector(f,g,p,q)
        proj+=c*np.outer(x,x.conj())
        for perm in (range(4),SWAP):
            for a,b in product(range(4),repeat=2):
                t=v[perm[b]]
                val=mul(v[perm[a]],(t[0],-t[1]))
                Q[a][b]=tuple(o-c*y for o,y in zip(Q[a][b],val))
    determinants=[minor(Q,n) for n in range(1,5)]
    assert min(determinants)>0
    W=(proj+proj[np.ix_(SWAP,SWAP)])/2
    eig=np.linalg.eigvalsh(W)
    assert eig[-2]<0
    return dict(proton_particle=j,neutron_hole=k,neutron_particle=m,
                positive_trace=float(np.maximum(0,eig).sum()),
                **{f"minor_{n+1}":val for n,val in enumerate(determinants)})


def read(path):
    with path.open() as fp:
        return list(csv.DictReader(fp))


def empirical():
    tin={(int(row["dZ"]),int(row["dN"])):row for row in read(
        LAB/"test-09-tetrahedral-phase"/"corners.csv") if row["Z"]=="50" and row["N"]=="82"}
    unc={(int(row["Z"]),int(row["N"])):float(row["sigma_keV"])/1000 for row in
         read(LAB/"data"/"ame2020-tin-uncertainties.csv")}
    observed=0.
    coeff={key:0. for key in unc}
    for (i,j,_,_),c in zip(CORNERS,COEF):
        scale=float(tin[i,j]["scale"])
        observed+=c*(1-float(tin[i,j]["observed"])/scale)
        for z,n,w in [(50+i,82+j,1),(50+i,82,-1),(50,82+j,-1),(50,82,1)]:
            coeff[z,n]+=c*w/scale
    terms=[coeff[k]*unc[k] for k in sorted(unc)]
    return dict(observed=observed,sigma_independent=sqrt(sum(x*x for x in terms)),
                sigma_upper=sum(map(abs,terms)),Cd132_plus_sigma=observed+coeff[48,84]*unc[48,84],
                Cd132_minus_sigma=observed-coeff[48,84]*unc[48,84])


def run():
    # Antisymmetric probability for hp is at least half the squared difference
    # of the two unequal middle amplitudes, greater than 1/4. For any product
    # vector the antisymmetric probability is at most 1/2.
    f,g=CORNERS[1][2:]
    assert f*(1-g)>F(9,10)**2 and (1-f)*g<F(1,10)**2
    rows=[certify(*args) for args in product(range(3),repeat=3)]
    err=4*(2+F(4,D))*F(4,D)
    assert CAP+err<F(29731,100000)
    with (HERE/"certificates.csv").open("w",newline="") as fp:
        writer=csv.DictWriter(fp,fieldnames=list(rows[0]),lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({**row,"positive_trace":f"{row['positive_trace']:.12f}"})
    summary=dict(assignments=len(rows),approximation_error_bound=float(err),
                 certified_upper=0.29731,numerical_max=max(r["positive_trace"] for r in rows),
                 **empirical())
    (HERE/"witness.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")
    print(summary)


if __name__=="__main__":
    run()
