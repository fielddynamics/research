"""Proof 46. Reproduce all checks with Python 3 and SymPy, using exact arithmetic."""
from itertools import permutations, combinations
import sympy as s

checks = []


def check(name, ok):
    if not ok:
        raise AssertionError('FAIL ' + name)
    checks.append(name)
    print('PASS', name)


# Assemble the planar kernel from ordered sectors and same-tile tip return.
I = s.eye(4)
e = s.ones(4, 1)
G = s.Matrix([[2, 1], [1, 4]]) / 18
select = {j: I[[0, j], :] for j in (1, 2, 3)}
F = s.diag(0, 4, 4, 4) / 9
for i, j in permutations(select, 2):
    F += select[i].T * G * select[j]
check('Proof 41 planar transfer', F == s.Matrix([
    [6,1,1,1], [1,4,2,2], [1,2,4,2], [1,2,2,4]]) / 9)
check('flat double stochasticity', F*e == e and F.T*e == e)
omega = s.Matrix([s.pi/2] + [s.pi/6]*3)
check('solid angle of a face', sum(omega) == s.pi)
a = omega / sum(omega)
D = s.diag(*a)
check('normalized angular weights', a == s.Matrix([3,1,1,1])/6)
check('planar angular response', a.T*F == s.Matrix([[21,11,11,11]])/54)
d = a.T*(I-F)
check('mean defect', d == s.Matrix([[3,-1,-1,-1]])/27)
check('centre-only change', (d*I[:,0])[0] == s.Rational(1,9))

# Independent construction by solving for three differences and the mean.
L = s.Matrix.vstack(*(I[i,:] - I[0,:] for i in range(1,4)))
A = L.col_join(a.T)
check('unique reconstruction', A.rank() == 4)
K = A.inv() * (L*F).col_join(a.T)
check('rank-one correction', K == F+e*d and (K-F).rank() == 1)
check('explicit transfer', K == s.Matrix([
    [21,2,2,2], [6,11,5,5], [6,5,11,5], [6,5,5,11]]) / 27)
check('angular conservation', a.T*K == a.T)
check('constant transmission', K*e == e)
check('positive entries', min(K) > 0)
check('all pair contrasts', all((I[i,:]-I[j,:])*(K-F) == s.zeros(1,4)
                               for i,j in combinations(range(4),2)))
check('all lateral permutations', all(K*I[[0,*p],:] == I[[0,*p],:]*K
                                       for p in permutations((1,2,3))))
check('weighted reciprocity', D*K == K.T*D)
Q = I[:,0].row_join(e-I[:,0])
check('central and lateral reduction', K*Q == Q*s.Matrix([[7,2],[2,7]])/9)
check('pooled weights', a.T*Q == s.ones(1,2)/2)

# General lateral-permutation-invariant row-stochastic family.
p, q, z = s.symbols('p q z')
B = s.Matrix([[1-p,p/3,p/3,p/3], [q,1-q-2*z,z,z],
              [q,z,1-q-2*z,z], [q,z,z,1-q-2*z]])
check('general row sums', B*e == e)
check('pooled imbalance', (a.T*(B-I)).applyfunc(s.expand)
      == (s.Matrix([[-3,1,1,1]])*(p-q)/6).applyfunc(s.expand))
C = B.subs(q,p)
check('stationarity enforces detailed balance', D*C == C.T*D)
rotation = I[[0,2,3,1],:]
check('rotation alone insufficient', a.T*rotation == a.T
      and D*rotation != rotation.T*D)

# Coordinates, spectrum, inverse, and joint face recovery.
M = s.Matrix([[1,1,0,0], [1,-1,1,1], [1,-1,-1,1], [1,-1,0,-2]])
H = s.diag(9,5,2,2)/9
check('weighted mode Gram matrix', M.T*D*M == s.diag(1,1,s.Rational(1,3),1))
check('exact gains', K*M == M*H)
check('spectrum matches flat spectrum', K.charpoly().all_coeffs()
      == F.charpoly().all_coeffs() == H.charpoly().all_coeffs())
coordinates = s.Matrix.vstack(a.T, I[0,:]-a.T, (I[1,:]-I[2,:])/2,
                              (I[1,:]+I[2,:]-2*I[3,:])/6)
check('analysis and synthesis', coordinates*M == I)
inv = M*H.inv()*coordinates
check('two-sided inverse', inv*K == K*inv == I)
check('sharp inverse norm', max(H.inv().diagonal()) == s.Rational(9,2))
check('four face inverse', s.kronecker_product(I,inv)*s.kronecker_product(I,K)
      == s.eye(16))
print(len(checks), 'checks passed')
