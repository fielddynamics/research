"""Does the isolated or filtered Stage IX graph supply the three odd phases?"""
import unittest
import sympy as s
import native_cell as n
import paired as p

A = s.Matrix(n.H)


def embedding(offset):
    table = s.zeros(36,16)
    for i in p.F:
        # n.F orders the three off-diagonal labels first, then the base.
        for r,j in enumerate([x for x in p.F if x != i]+[i]):
            table[:,4*i+j] = s.Matrix(n.F[offset+i][:,r])
    return table*p.unpack()[2].T*p.CYC


CA, CB = embedding(0),embedding(4)
V = CA.row_join(CB)
U = (CA+CB)/s.sqrt(2)
D = (CA-CB)/s.sqrt(2)


class Native(unittest.TestCase):
    def test_six_cycle_modes(self):
        self.assertEqual(V.T*V,s.eye(6))
        self.assertEqual(V.extract(n.O,range(6)),s.zeros(4,6))
        self.assertEqual(V.extract(n.base,range(6)),s.zeros(8,6))

    def test_restricted_hamiltonian(self):
        self.assertEqual(A*V,V*p.kron(s.ones(2),s.eye(3)))

    def test_parity_energies(self):
        self.assertEqual(A*U,2*U)
        self.assertEqual(A*D,s.zeros(36,3))

    def test_exhaust_axial_sector(self):
        # Real character inner product over common permutations. 24 ordered
        # off-diagonal slots, 8 base slots, origin scalar and polar vector.
        total = 0
        for pi in p.permutations(p.F):
            sign = p.perm(p.F,lambda x:pi[x]).det()
            fixed = sum(x==pi[x] for x in p.F)
            chi_cell = 2*fixed*(fixed-1)+2*fixed+fixed
            chi_axial = sign*(fixed-1)
            total += chi_cell*chi_axial
        self.assertEqual(total,2*24)

    def test_filtered_ports(self):
        self.assertEqual(s.Matrix(n.C)*V,s.zeros(8,6))
        w = s.Matrix([1,1,1,6])
        for i in p.F:
            port = s.Matrix(n.F[i])*w*w.T*s.Matrix(n.F[i+4]).T/54
            self.assertEqual(port*V,s.zeros(36,6))
            self.assertEqual(port.T*V,s.zeros(36,6))

    def test_half_and_full_time(self):
        for t in (s.pi/2,s.pi):
            evolve = s.exp(-2*s.I*t)*U*U.T + D*D.T
            self.assertEqual(evolve*CA, -CB if t==s.pi/2 else CA)
            self.assertEqual(evolve*CB, -CA if t==s.pi/2 else CB)

    def test_clock_error(self):
        E = p.encoder()
        wrong = E.T*s.diag(p.RETURN,s.eye(3))*E-p.paired_return()
        self.assertEqual(wrong,2*E[15:,:].T*E[15:,:])
        self.assertEqual(wrong*wrong,2*wrong)
        self.assertEqual(wrong.rank(),3)

    def test_conditional_half_rate(self):
        # Solely a change of time unit for H36 relative to H31.
        self.assertEqual(A*U/2,U)
        E = p.encoder()
        full = E[:15,:].col_join(U*E[15:,:])
        self.assertEqual(full.T*full,s.eye(16))
        self.assertEqual(s.diag(p.RETURN,-U*U.T)*full,full*p.paired_return())

    def test_all_possible_odd_integer_modes(self):
        t = s.symbols('t')
        poly = A.charpoly(t).as_expr()
        # A real eigenvalue contributes phase -1 at pi iff it is odd integral.
        roots = s.polys.polytools.ground_roots(poly,t)
        self.assertEqual({r:n for r,n in roots.items() if r.is_Integer and r%2},
                         {-1:1,3:1})
        self.assertEqual(s.degree(poly,t),36)
