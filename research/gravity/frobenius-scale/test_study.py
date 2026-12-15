"""Regression and falsification checks for the two Frobenius maps and costs."""
from itertools import product
import unittest
from study import (V, NZ, L, J, tau, add, mul, power, F8, F8_STAR, tr, norm, bits,
                   basis, channel, skew, PAIRS, POINTS, M, N, H, GEOM, B, S, P, F, grades,
                   Q, lap, lam, sigma, middle, source, cycle_cost, local_cost,
                   character_rows, Counter, gcd, s)


class Field(unittest.TestCase):
    def test_generator_and_field(self):
        self.assertEqual(len(set(V)), 64)
        self.assertEqual(V[21], (2, 0, 0))
        self.assertEqual(L(V[62]), V[0])
        for a,b in product(range(-1,63), repeat=2):
            self.assertEqual(mul(1,add(a,b)),add(mul(1,a),mul(1,b)))

    def test_involutions(self):
        self.assertFalse(any((2*i)%63 == 0 for i in range(1,63)))
        fixes = {m: gcd(m-1,63) for m in range(2,63) if m*m%63 == 1}
        self.assertEqual(fixes, {8:7,55:9,62:1})
        self.assertEqual([i for i in NZ if tau(i)==i], F8_STAR)
        self.assertEqual(set(sum(([a,b] for a,b in PAIRS), [])),set(NZ)-set(F8_STAR))
        self.assertEqual(len(PAIRS),28)

    def test_positions(self):
        self.assertEqual([i for i in POINTS if J(i)%21==i], [0,1,2,7,14,15,20])
        self.assertEqual([i for i in POINTS if tau(i)%21==i], list(range(0,21,3)))
        self.assertNotEqual(J(mul(1,2)), mul(J(1),J(2)))
        self.assertTrue(all(tau(mul(i,j))==mul(tau(i),tau(j)) for i,j in product(NZ,repeat=2)))

    def test_multiplicative_stabilizer(self):
        self.assertEqual([c for c in NZ if all(tau(mul(c,i))==mul(c,j)
                                               for i,j in PAIRS)], F8_STAR)

    def test_basis(self):
        self.assertEqual([[tr(mul(a,b)) for b in basis] for a in basis],s.eye(3).tolist())
        self.assertEqual(set(map(bits,F8)),set(range(8)))
        self.assertEqual(bits(0),7)

    def test_trigram_edges(self):
        pairs = set()
        for i,j in PAIRS:
            d = add(i,j)
            a = add(i,mul(21,d))
            self.assertIn(a,F8)
            self.assertEqual(add(j,mul(21,d)),add(a,d))
            pairs.add(tuple(sorted((bits(a),bits(add(a,d))))))
        self.assertEqual(pairs,{(a,b) for a in range(8) for b in range(a+1,8)})

    def test_skew_bijection(self):
        labels = {channel(i) for i,j in PAIRS}
        self.assertEqual(labels,{(d,k) for d,k in product(F8,repeat=2) if tr(mul(d,k))==1})
        for i,j in PAIRS:
            self.assertEqual(channel(i),channel(j))
            d,k = channel(i)
            self.assertEqual((i-j)%21==0, mul(d,k)==0)  # exponent 0 represents unity
            self.assertEqual(channel(power(i,2)), (power(d,2),power(k,2)))
            for c in F8_STAR:
                self.assertEqual(channel(mul(c,i)),(mul(c,d),mul(power(c,-1),k)))

    def test_operators(self):
        rows = []
        for i,j in PAIRS:
            a = skew(*channel(i))
            self.assertEqual(a.T,-a)
            self.assertEqual(a*a,-s.eye(8))
            rows.append(list(a))
        X = s.Matrix(rows)
        self.assertEqual(X*X.T,8*s.eye(28))

    def test_two_orbits_under_scaling_and_squaring(self):
        orbits = {frozenset(min(y,tau(y)) for c,n in product(F8_STAR,(1,2,4))
                            for y in [mul(c,power(i,n))]) for i,j in PAIRS}
        self.assertEqual(sorted(map(len,orbits)),[7,21])

    def test_transitive_affine_extension_moves_zero(self):
        i,j = PAIRS[0]
        images = {tuple(sorted((add(mul(c,i),a),add(mul(c,j),a))))
                  for c,a in product(F8_STAR,F8)}
        self.assertEqual(images,set(PAIRS))
        self.assertTrue(all(add(-1,a)!=-1 for a in F8_STAR))

    def test_rotation_obstruction(self):
        rotate = lambda d: (d>>1) | ((d&1)<<2)
        fixed_geom = [g for g,d in GEOM if rotate(d)==d]
        self.assertEqual(len(fixed_geom),4)
        self.assertTrue(all('111' in g or '000' in g for g in fixed_geom))
        self.assertEqual(sum(set((i,j))==set((power(i,2),power(j,2))) for i,j in PAIRS),1)


class Projection(unittest.TestCase):
    def test_endpoint_projection(self):
        self.assertEqual(M.rank(),14)
        self.assertEqual(list(M*s.ones(28,1)),[2 if i%3==0 else 3 for i in POINTS])
        weights = s.Matrix([s.Rational(1,21) if (i-j)%21==0 else s.Rational(2,63)
                            for i,j in PAIRS])
        self.assertEqual(M*weights/2,s.ones(21,1)/21)

    def test_norm_and_geometric_projection(self):
        self.assertEqual(len(set(GEOM)),28)
        self.assertEqual(Counter(g.split('_')[1] for g,d in GEOM),
                         {'edge':12, 'vertex':8, 'opposite':8})
        for A in (H,N):
            self.assertEqual(A*s.ones(28,1),4*s.ones(21,1))
            self.assertEqual(A.T*s.ones(21,1),3*s.ones(28,1))
            self.assertEqual(A*A.T,4*P.T*P)
            self.assertEqual(A.rank(),7)
        self.assertEqual(P.T*P*M,2*N)

    def test_three_fano_classes(self):
        self.assertEqual(P*F,s.ones(7,3))
        self.assertEqual(P*P.T,3*s.eye(7))
        self.assertEqual(P.T.row_join(F).rank(),9)
        self.assertEqual(sum(P[:,i] != P[:,(i+7)%21] for i in POINTS),0)

    def test_grade_recovery(self):
        counts = P*grades
        self.assertEqual(counts.tolist(),[[1,1,1],[0,1,2],[0,1,2],[0,0,3],
                                          [0,1,2],[0,0,3],[0,0,3]])
        self.assertEqual(counts[[0,1,3],:].det(),3)
        self.assertEqual((lap*counts).nullspace(),[s.ones(3,1)])
        # Counterexample without the grade premise.
        v = 2*s.ones(21,1)+s.eye(21)[:,0]-s.eye(21)[:,7]
        self.assertEqual(P*v,6*s.ones(7,1))
        self.assertNotEqual(s.prod(v),2**21)

    def test_norm_cost_source(self):
        # Any triple of normalized Fano totals yields exactly uniform group loads.
        a,b = s.symbols("a b")
        q = F*s.Matrix([a,b,1-a-b])/7
        self.assertEqual((P*q).applyfunc(s.expand), s.ones(7,1)/7)
        self.assertEqual((H.T*q/4).applyfunc(s.expand),s.ones(28,1)/28)
        self.assertEqual((H.T*q/4).dot(H.T*q/4).expand(), s.Rational(1,28))

    def test_scaffold_weight_alternative(self):
        # Preserve permutations within each feature type and exchange of chambers.
        for vertex_cost,expected in [(1,s.Rational(1,28)),(2,s.Rational(11,196))]:
            conductance = s.Matrix([1 if "edge" in g else s.Rational(1,vertex_cost)
                                    for g,d in GEOM])
            group_conductance = P*H*conductance/3
            self.assertEqual(sum(1/x for x in group_conductance)/49,expected)

    def test_projective_characters(self):
        rows = list(character_rows())
        self.assertEqual([r[0] for r in rows],list(range(0,63,3)))
        self.assertEqual(Counter(r[2] for r in rows),{1:1,3:2,7:6,21:12})
        self.assertEqual(sum(r[3] for r in rows),7)
        for m,j,order,fixed,phase,intensity in rows:
            self.assertEqual(len({m*i%63 for i in POINTS}),order)
            self.assertEqual(phase,0)
            self.assertTrue(all((m*i + (-m*i))%63==0 for i in POINTS))
            self.assertEqual(fixed,all(m*(i-tau(i))%63==0 for i in POINTS))

    def test_scan(self):
        self.assertEqual({i for i in POINTS if V[i][2]==0 and V[i][1]!=0},S)
        self.assertEqual(B*F,F*s.Matrix([[0,3,1],[1,0,3],[3,1,0]]))
        self.assertEqual(B.T*s.ones(21,1),4*s.ones(21,1))
        self.assertEqual((B-4*s.eye(21)).rank(),20)

    def test_scale_counterexample(self):
        e = s.symbols('e')
        products = []
        for c in (s.Rational(1,4),s.Rational(1,8)):
            v = c*s.ones(21,1)
            self.assertEqual(B*v,4*v)
            self.assertEqual(v,F*(c*s.ones(3,1)))
            U = s.Matrix([[s.sqrt(c),-s.sqrt(1-c)],[s.sqrt(1-c),s.sqrt(c)]])
            self.assertEqual(U.T*U,s.eye(2))
            products.append(s.prod(v))
            for sign in (0,-1):
                f = s.prod(c*(1+e*(sign if i in S else 1)) for i in POINTS)
                self.assertEqual(s.diff(s.log(f),e,2).subs(e,0),-17-4*sign**2)
        self.assertEqual(products[0]/products[1],2**21)


class Response(unittest.TestCase):
    def test_flat_input(self):
        self.assertEqual(Q*s.ones(7,1),4*s.ones(7,1))
        self.assertEqual(cycle_cost(s.ones(7,1)/7),s.Rational(1,28))

    def test_local_source(self):
        r = local_cost()
        self.assertEqual(r.subs(lam,0),s.Rational(1,4))
        self.assertEqual(s.limit(r,lam,s.oo),s.Rational(1,28))
        self.assertEqual(s.factor(r-1/s.Integer(28)-
                         (14*lam**2+14*lam+3)/(14*(7*lam**3+14*lam**2+7*lam+1))),0)

    def test_difference_set(self):
        t = P*middle
        self.assertEqual([i for i in range(7) if t[i]],[0,1,2,4])
        self.assertEqual([sum(t[i]*t[(i+k)%7] for i in range(7))
                          for k in range(7)],[4]+[2]*6)

    def test_full_source_law(self):
        w = s.Rational(1,28)
        self.assertEqual(s.cancel(sum(source(sigma))-1),0)
        # Check the entire quadratic numerator using an unnormalized source.
        u = P*(s.ones(21,1)+(sigma-1)*middle)
        self.assertEqual(s.cancel(cycle_cost(u)-w*(17+4*sigma)**2
                                   -2*(1-sigma)**2*(local_cost()-w)),0)

    def test_the_three_states(self):
        w = s.Rational(1,28)
        ratios = [s.cancel((cycle_cost(source(z))-w)/(local_cost()-w)) for z in (-1,0,1)]
        self.assertEqual(ratios,[s.Rational(8,169),s.Rational(2,289),0])

    def test_rescaling_all_unit_costs(self):
        u = s.ones(7,1)/7
        for r in (1,2):
            y = (Q.subs(lam,1)/r).inv()*u
            self.assertEqual(u.dot(y),s.Rational(r,28))
            self.assertEqual(1/(137*r+u.dot(y)),s.Rational(28,3837*r))


if __name__ == '__main__':
    unittest.main()
