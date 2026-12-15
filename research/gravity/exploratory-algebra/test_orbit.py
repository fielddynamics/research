import unittest
import sympy as s
from orbit_read import (f,permutations,pairs,labels,diag,components,average,R,F,h,
                        shear,matrix,Q,P,U,T,w)


class TestOrbit(unittest.TestCase):
    def test_grid(self):
        self.assertEqual({(a%7,min(a%9,b%9)) for a,b in pairs},
                         {(i,j) for i in range(7) for j in range(1,5)})
        self.assertEqual([len(o) for o in components(R)],[7]*4)

    def test_diagonal(self):
        self.assertEqual(components(R,F)[0],diag)
        self.assertEqual(diag,{i for i,(a,b) in enumerate(pairs) if a%21==b%21})
        self.assertEqual((len(diag),sum(w[i] for i in diag),sum(w)),(7,36,126))

    def test_binary_shear(self):
        # Conjugate the signed shift matrices by an actual CNOT permutation.
        gates=[s.eye(8)[:,[x^(2 if x&1 else 0) for x in range(8)]]]
        W=s.Matrix([[1,1],[1,-1]])/s.sqrt(2)
        gates.append(s.kronecker_product(s.eye(4),W))
        operators=[s.Matrix(8,8,lambda i,j:int(i==(j^d))*(-1)**(k&int(j)).bit_count()) for d,k in labels]
        for gate,act in zip(gates,[shear(),h(1)]):
            for a,i in zip(operators,act):
                val=gate*a*gate.T
                self.assertIn(val,(operators[i],-operators[i]))

    def test_hadamard(self):
        self.assertEqual(components(R,F,*[h(i) for i in range(1,8)]),components(R,F))

    def test_all_shears(self):
        for i,j in permutations((1,2,4),2):
            g=shear(i,j)
            self.assertEqual(len(components(R,g)),1)
            self.assertEqual(len({g[l] for l in diag}&diag),1)
            self.assertEqual(Q*matrix(g)*Q-P,-(Q-P)/7)

    def test_excess(self):
        self.assertEqual((T-P).T*(T-P),(Q-P)/49)
        self.assertEqual((Q+7*T)/8,P)
        v=Q*w/sum(w)
        self.assertEqual(v.dot(v)-s.Rational(1,28),s.Rational(1,4116))

    def test_extra_gate(self):
        cube=s.Matrix(8,8,lambda i,j:int(int(i^j).bit_count()==1))
        gate=s.eye(8)[:,[x^(2 if x&1 else 0) for x in range(8)]]
        self.assertNotEqual(gate*cube*gate.T,cube)


if __name__=='__main__':
    unittest.main()
