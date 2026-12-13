"""Exact ranks, structural failure controls and reconstruction of every basis input."""
import unittest
import random
from recovery import *

class Labels(unittest.TestCase):
    def test_pair_action(self):
        for w in words:
            a,b = decode(w)
            self.assertEqual(decode(rotate(w)),(tuple(i^j for i,j in zip(a,b)),a))
            self.assertEqual(decode(reverse(w)),(b,a))
        self.assertEqual(J*R*J,R**2)
        self.assertEqual(R**3,I)

    def test_orbit_averaging(self):
        self.assertEqual(O.T*O,s.diag(1,*([3]*21)))
        self.assertEqual(O*(O.T*O).inv()*O.T,Q)
        self.assertEqual(s.ones(1,64)*contrasts,s.zeros(1,21))

    def test_prefix_dimensions(self):
        counts=[len(set(orbit(w)[:i] for w in words)) for i in range(4)]
        self.assertEqual(counts,[1,2,6,22])

    def test_mirror_classes(self):
        self.assertEqual(rank(even),15)
        self.assertEqual(rank(odd),7)
        self.assertEqual(J*odd,-odd)
        self.assertEqual(J*even,even)
        self.assertEqual(odd.T*odd,6*s.eye(7))
        self.assertEqual(odd.T*even,s.zeros(7,15))

    def test_walsh_commutes(self):
        self.assertEqual(W*R,R*W)
        self.assertEqual(W*J,J*W)
        self.assertEqual(W*eps,T)

    def test_fano(self):
        normals=[]
        for v in odd.T.tolist():
            pairs=[decode(words[i]) for i,t in enumerate(v) if t]
            a,b=pairs[0]
            n=tuple(int(x)%2 for x in s.Matrix(a).cross(s.Matrix(b)))
            normals.append(n)
            line={x for x in product((0,1),repeat=3) if any(x) and sum(u*v for u,v in zip(n,x))%2==0}
            self.assertEqual(set(pairs),{(u,v) for u in line for v in line if u!=v})
        self.assertEqual(len(set(normals)),7)
        twice=odd.T*W*odd/3
        self.assertEqual(odd*twice,2*W*odd)
        self.assertEqual(twice**2,4*s.eye(7))
        self.assertEqual(twice.applyfunc(abs),s.Matrix([[sum(i*j for i,j in zip(a,b))%2 for a in normals] for b in normals]))

class SignedRead(unittest.TestCase):
    def test_unweighted(self):
        self.assertEqual([rank(P*b) for b in (O,contrasts,even,odd)],[16,15,10,6])

    def test_hidden_tensor(self):
        self.assertEqual(Q*T,T)
        self.assertEqual(J*T,-T)
        self.assertEqual(P*T,s.zeros(19,1))
        self.assertEqual(rank((P*odd).nullspace()[0].row_join(odd.T*T)),1)
        self.assertEqual([abs(x) for x in D*T],[int(length2(u)==3) for u in locations])

    def test_contrast_alone_ambiguous(self):
        # The weighted data alone cannot determine the coefficient along T.
        unseen=odd*(D*odd).nullspace()[0]
        self.assertTrue((D*unseen).is_zero_matrix)
        self.assertNotEqual(T.dot(unseen),0)
        self.assertFalse((P*unseen).is_zero_matrix)

    def test_all_displacements(self):
        physical=s.Matrix([[int(diff(w)==d) for w in words] for d in sorted(set(map(diff,words)))])
        views=s.Matrix.vstack(*(bins(n) for n in range(4)))
        self.assertEqual(rank(views.col_join(physical)),27)
        for h in [physical,views]:
            self.assertEqual(rank(h*O),20)
            self.assertEqual(rank(h*odd),6)
            self.assertTrue((h*T).is_zero_matrix)

    def test_source_masks(self):
        valid=isolate()
        self.assertEqual(len(valid),8)
        for u in valid:
            self.assertEqual(u[1],u[2])
            self.assertEqual(u[2],u[4])
            self.assertEqual(u[3],u[5])
            self.assertEqual(u[5],u[6])
            self.assertEqual(u[1],-u[3])
        self.assertEqual(rank(source_map()[shell(1),:]),4)

    def test_walsh_character_controls(self):
        for i in range(8):
            pair=P.col_join(bins(0,i))
            self.assertEqual((rank(pair*O),rank(phases(pair))),[(16,52),(22,64),(20,60),(22,64)][i.bit_count()])

    def test_extra_information(self):
        kernel=O*s.Matrix.hstack(*(P*O).nullspace())
        self.assertEqual(rank(kernel),6)
        self.assertEqual([rank(D[shell(j),:]*kernel) for j in (0,1,3,4)],[1,4,2,0])
        self.assertEqual(abs((D[extra,:]*kernel).det()),128)

class HiddenModes(unittest.TestCase):
    def test_generating_function(self):
        from lattice import H
        t = s.Symbol("t")
        f = s.Matrix([[1,t,1/t,1]])*H
        self.assertEqual(f[1],-f[2])
        self.assertEqual(f[1]+f[2]+f[3],f[3])
        self.assertEqual(rank(A*W*O),20)

    def test_support_blocks(self):
        sizes=[]
        for k in range(4):
            cols=[i for i,w in enumerate(reps) if 3-w.count(0)==k]
            sizes.append((len(cols),rank(A*W*O[:,cols])))
        self.assertEqual(sizes,[(1,1),(3,3),(9,9),(9,7)])

    def test_hidden_plane(self):
        self.assertEqual(Q*hidden,hidden)
        self.assertEqual(J*hidden,hidden*s.diag(1,-1))
        self.assertEqual(hidden.T*hidden,s.diag(24,6))
        self.assertEqual(A*hidden,s.zeros(27,2))
        self.assertEqual(rank(A*O)+rank(hidden),22)

    def test_alternating_pair(self):
        # Every adjacent pair on this shell works after visible subtraction.
        x,y=1,2
        for _ in range(6):
            i,j=map(locations.index,[(x,y),(x-y,x)])
            pair=D[[i,j],:]*hidden
            self.assertEqual(pair[:,0],-s.ones(2,1))
            self.assertEqual(abs(pair.det()),2)
            x,y=x-y,x
        self.assertEqual(D[extra[-2:],:]*hidden,s.Matrix([[-1,-1],[-1,1]]))

    def test_two_site_inverse(self):
        left,right=two_site_decoder()
        self.assertEqual((left*A+right*D[extra[-2:],:])*Q,Q)
        self.assertEqual(rank(A.col_join(D[extra[-2:],:])*O),22)

    def test_flywheel(self):
        import ring
        self.assertEqual(ring.K*ring.X,s.zeros(8,3))
        twist=ring.D*ring.K*ring.D*ring.X
        self.assertEqual(twist,ring.X*ring.N)
        self.assertEqual(rank(twist),2)
        self.assertEqual(twist*s.ones(3,1),s.zeros(8,1))

class Decoder(unittest.TestCase):
    def test_layout(self):
        h=read()
        self.assertEqual(len(keep),16)
        self.assertEqual(len(extra),6)
        self.assertEqual(set(h),{0,1})
        for j,i in enumerate(extra):
            self.assertEqual(h[keep.index(i),:]+h[16+j,:],P[i,:])
            self.assertEqual(h[keep.index(i),:]-h[16+j,:],D[i,:])

    def test_one_pass(self):
        for label,det in [('split',2),('parity',128),('walsh',-75)]:
            h=read(label)
            self.assertEqual((h*O).det(method='domain-ge'),det)
            self.assertEqual(rank(h*contrasts),21)
            self.assertEqual(O*(h*O).inv()*h*Q,Q)

    def test_raw_mixing(self):
        h=read()
        self.assertEqual(stats(h)['observable'],0)
        self.assertEqual(stats(P.col_join(D))['observable'],3)
        witness=I[:,0]-I[:,21]
        self.assertTrue((h*witness).is_zero_matrix)
        self.assertFalse((Q*witness).is_zero_matrix)

    def test_three_phase(self):
        for kind in ('split','parity','walsh'):
            h=read(kind)
            self.assertEqual([rank(phases(h)[:n,:]) for n in (22,44,66)],[22,44,64])
            self.assertEqual(O*(h*O).inv()*h*(I+R+R**2)/3,Q)
        self.assertEqual(rank(phases(P)),52)

    def test_binary_ambiguity(self):
        a=decoder_matrix()
        null=sum((I[:,i] for i in (0,21,42,63)),s.zeros(64,1))
        self.assertTrue(all(x%2==0 for x in phases(read())*null))
        self.assertEqual(a.to_DM().convert_to(s.GF(2)).rank(),63)
        self.assertEqual([i for i,row in enumerate(inverse().tolist()) if any(z.q==2 for z in row)],[0,21,42,63])

    def test_exact_roundtrip(self):
        for pin,det in [(False,-2),(True,-1)]:
            a=decoder_matrix(pin)
            self.assertEqual(a.det(method='domain-ge'),det)
            self.assertEqual(inverse(pin)*a,I)
            self.assertEqual(a*inverse(pin),I)
            self.assertEqual(a.to_DM().convert_to(s.GF(2)).rank(),63+int(pin))

    def test_integral_variant(self):
        self.assertTrue(all(i.is_integer for i in inverse(True)))
        rng=random.Random(171321)
        for n in [2,3,4,8,17,64,256]:
            a=s.Matrix([rng.randrange(n) for _ in words])
            self.assertEqual((inverse(True)*(decoder_matrix(True)*a%n))%n,a)

    def test_noise_bound(self):
        for pin,bound in [(False,40),(True,47)]:
            b=inverse(pin)
            worst=max(b.tolist(),key=lambda row:sum(map(abs,row)))
            self.assertEqual(sum(map(abs,worst)),bound)
            self.assertEqual(max(map(abs,b*s.Matrix(list(map(s.sign,worst))))),bound)

if __name__=='__main__':
    unittest.main(verbosity=2)
