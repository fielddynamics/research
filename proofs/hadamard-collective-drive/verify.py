"""Run with python3 verify.py. All computations are exact."""
import sympy as s

checks = []


def check(name, ok):
    if not ok:
        raise AssertionError('FAIL ' + name)
    checks.append(name)
    print('PASS', name)


T = s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]]) / 2
J = s.ones(4)/4
I = s.eye(4)
P = I-J
K = s.kronecker_product
U = K(I, s.ones(16,1)/4)
L = T.T*U.T
D1 = K(P,J,J)
D2 = K(I,P,J)
D3 = K(I,I,P)
S = I[:, [0,2,3,1]]
G = K(S,S,S)
Q = (s.eye(64)+G+G**2)/3
V = Q-s.ones(64)/64
N = s.ones(3)/3
check('column products', T.T*T == s.eye(3))
check('face projector', T*T.T == P)
check('lift', U.T*U == I)
check('reconstruction', L*L.T == s.eye(3))
check('depth one', L.T*L == D1)
check('kernel dimension', 64-L.to_DM().rank() == 61)
check('face contrasts', T*L == P*U.T)
check('energy split', L.T*L+(s.eye(64)-D1)**2 == s.eye(64))
check('turn order', G**3 == s.eye(64))
check('average projector', Q == Q.T == Q**2)
check('centred rank', V.to_DM().rank() == 21)
check('grades', [(V*d).to_DM().rank() for d in (D1,D2,D3)] == [1,4,16])
check('face equivariance', U.T*G == S*U.T)
check('axis projection', L*Q == N*L)
check('read rank', (L*V).to_DM().rank() == 1)
check('magnitude invariant', G.T*D1*G == D1)
check('loss', D1-Q*D1*Q == L.T*(s.eye(3)-N)*L)
r = L.T*s.Matrix([1,-1,0])
check('invisible drive', Q*r == s.zeros(64,1))
check('lost square', (L*r).dot(L*r) == 2)
x = s.symbols('x', nonnegative=True)
b = x/(1+x)
check('balance', s.cancel(b-(1-b)*x) == 0)
check('trace', s.cancel((V*(s.eye(64)-2*(1-b)*D2)).trace()-(13+21*x)/(1+x)) == 0)
print(len(checks), 'checks passed')
