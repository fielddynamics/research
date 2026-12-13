"""One 64-address projection diagnostic and a conditional Coulomb exchange test."""
from pathlib import Path
from itertools import permutations
import numpy as np
from scipy.constants import physical_constants,c,h,e
from scipy.optimize import minimize
from scipy.special import roots_laguerre, roots_legendre
from math import factorial
from fractions import Fraction as F

EV=physical_constants['Hartree energy in eV'][0]
def check(x,y):
    np.testing.assert_allclose(x,y,rtol=1e-11,atol=1e-11)

# Four tetrahedral directions, the three non-DC Hadamard columns.
S=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]],float)
s=np.ones(64)/8
p=np.repeat(S,16,axis=0)/8
rho=s[:,None]*p
check(p.T@p,np.eye(3))
check(s@p,0)
# Rotate all three base-4 digits together. Average the four possible fixed labels.
P=[]
for pole in range(4):
    other=[a for a in range(4) if a!=pole]
    cyc=np.arange(4)
    cyc[other]=np.roll(other,-1)
    T=np.eye(4)[:,cyc]
    C=np.kron(T,np.kron(T,T))
    Q=(np.eye(64)+C+C.T)/3
    Pi=Q-np.outer(s,s)
    check(Pi@Pi,Pi)
    check(np.trace(Pi),21)
    check(s@Pi@p,0)
    # Raw exchange divided by the square norm of a transition density
    K=64*rho.T@Pi@rho
    check(K,np.outer(S[pole],S[pole])/3)
    P.append(Pi)
check(64*rho.T@np.mean(P,axis=0)@rho,np.eye(3)/3)
# Exact finite-group decomposition. Klein four fixes the constant and 15 contrasts.
GA=np.zeros((64,64),dtype=int)
GV=np.zeros_like(GA)
for perm in permutations(range(4)):
    M=np.eye(4,dtype=int)[:,perm]
    if round(np.linalg.det(M))==-1:continue
    R=np.kron(M,np.kron(M,M))
    GA+=R
    if np.array_equal(M@M,np.eye(4)): GV+=R
assert np.array_equal(GA@GA,12*GA) and np.array_equal(GV@GV,4*GV)
assert np.array_equal(GA@GV,4*GA)
assert np.trace(GA)==12*6 and np.trace(GV)==4*16
# Integer certificate for the full spectrum, A = 192 times the mean.
A=np.rint(np.mean(P,axis=0)*192).astype(np.int64)
check(A/192,np.mean(P,axis=0))
I=np.eye(64,dtype=np.int64)
assert np.array_equal(A,16*GA-3*np.ones_like(A)+64*I-16*GV)
assert np.array_equal(A@(A-64*I)@(A-192*I),np.zeros_like(A))
assert np.trace(A)==21*192 and np.trace(A@A)==5*192**2+48*64**2
print("Mean operator spectrum (eigenvalue, multiplicity): (1,5), (1/3,48), (0,11)")
print('Single fixed pole, eigenvalues of normalized exchange: 0, 0, 1')
print('Equal average over four poles: 1/3, 1/3, 1/3')
print('Rank of averaged 64-address operator:',np.linalg.matrix_rank(np.mean(P,axis=0),tol=1e-10))

# Angular quadrature: s=1 and p=sqrt(3)*unit_direction, using spherical mean.
# Monopole contributes to direct J. Dipole contributes to exchange K.
dip=S@S.T/3
check(S.T@dip@S/16,np.eye(3)/3)
check(np.ones(4)@dip@(S**2),0)
check(np.ones(4)@np.ones((4,4))@(S**2)/16,np.ones(3))
# Alias: p_x p_y samples as p_z. Therefore this is not an exact p-p rule.
check(S[:,0]*S[:,1],S[:,2])
# 16 radial samples times 4 angles. Direct product quadrature sees a kink.
# For exchange only, x=(a+b)r. Remove prefactor and (a+b)^-7.
x,w=roots_laguerre(16)
v=w*x**3
kernel=np.minimum.outer(x,x)/np.maximum.outer(x,x)**2
product=v@kernel@v
# Split at r=s and integrate radial scale analytically. t=smaller/larger.
# 2 int_0^1 t^4 dt int_0^infty R^6 exp(-(1+t)R) dR
t,weights=roots_legendre(16)
t=(t+1)/2
split=factorial(6)*sum(weights*t**4/(1+t)**7)
exact=2*(F(factorial(5),2**6)+F(factorial(4),2**5))
check(split,float(exact))
assert F(16,9)*exact==F(28,3)
print('Exchange integral bias with 16 direct radial nodes: %.4f%%'%(100*(product/float(exact)-1)))
print('After analytic split, 16 ratio nodes: relative error %.3g'%abs(split/float(exact)-1))
# Normalized orbitals R_s=2 a^(3/2) exp(-a r), R_p=2 b^(5/2) r exp(-b r)/sqrt(3)
def terms(z,a,b):
    J=b/2-a*(b/(a+b))**5-b/2*(b/(a+b))**4
    K=(28/3)*a**3*b**5/(a+b)**7
    return (a*a+b*b)/2-z*(a+b/2)+J,K

def optimum(z,sign):
    def energy(logs):
        main,K=terms(z,*np.exp(logs))
        return main+sign*K
    cuts=[]
    for scale in [0.7,1.,1.4]:
        result=minimize(energy,np.log([z,scale*(z-1)/2]),method='Nelder-Mead',
                        options=dict(xatol=1e-9,fatol=1e-12))
        assert result.success
        cuts.append(result)
    check([r.fun for r in cuts],cuts[0].fun)
    return cuts[0].fun,np.exp(cuts[0].x)

# Same triplet centroid convention and NIST values as verify_helium_radiation.py.
for z,sing,trip in [(2,171134.894441,[169087.82825101,169086.84033581,169086.76391031]),
                    (8,4629308.169,[4586332.527,4586391.327,4586942.885])]:
    target=(sing-np.average(trip,weights=[1,3,5]))*100*h*c/e
    frozen=2*terms(z,z,z/2)[1]*EV
    check(frozen,2*z*112/6561*EV)
    _,ab=optimum(z,0)
    shared=2*terms(z,*ab)[1]*EV
    es,ss=optimum(z,1)
    et,tt=optimum(z,-1)
    gap=(es-et)*EV
    assert es< -z*z/2 and et<es
    print('Z=%i  frozen %.6f  common relaxation %.6f  separate %.6f  NIST %.6f eV  error %+.2f%%'%(
        z,frozen,shared,gap,target,100*(gap/target-1)))
    print('s,p exponents for singlet and triplet',ss,tt)
