"""Checks of 64-word geometry, all closed supports, and reciprocal conservation."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import unittest

import numpy as np
import sympy as sp

import hierarchy as h
import conserved as c
import conserved_proof as cp
import reciprocal as r


def near(a,b,tol=2e-12):
    np.testing.assert_allclose(a,b,atol=tol,rtol=tol)


def random_state(seed):
    q,p=np.random.default_rng(seed).normal(size=(2,36))
    return (q+1j*p)/10


class WordRead(unittest.TestCase):
    def test_cycle_geometry(self):
        signs=r.hc.T[:4,1:]
        vertices=(signs[h.DIGITS]*np.array([4,2,1])[None,:,None]).sum(axis=1)[:,None]+signs
        contact=(vertices[:,None,:,None]==vertices[None,:,None,:]).all(-1).any(axis=(2,3))
        for action in h.ACTIONS:
            near(contact[np.ix_(action,action)],contact)
        single=h.T[0,h.DIGITS[:,0]]*16+h.DIGITS[:,1]*4+h.DIGITS[:,2]
        self.assertFalse(np.array_equal(contact[np.ix_(single,single)],contact))

    def test_single_pole_average(self):
        near(h.A3@h.A3,3*h.A3)
        near(h.F12/12,r.sweep())
        near(h.F12,4*h.EYE+2*h.ONES)

    def test_old_grade_traces_unchanged(self):
        reads = h.COMMON12/12
        traces = [np.trace(reads @ np.kron(np.eye(64//m),np.ones((m,m))/m))
                  for m in [64,16,4,1]]
        near(traces,[1,2,6,22])
        near([1+4*s+16 for s in [-1,0,1]],[13,17,21])

    def test_xor_intertwines_every_common_turn(self):
        for perm,t in zip(h.ACTIONS,h.T):
            near(h.XOR[perm],t[h.XOR])

    def test_common_is_one_pass_on_all_odd_checksums(self):
        for subset in [(0,),(1,),(2,),(0,1,2)]:
            labels=np.bitwise_xor.reduce(h.DIGITS[:,subset],axis=1)
            lift=h.EYE[labels]
            near(h.COMMON12@lift,lift@h.F12)
            self.assertEqual(h.exact_gain(*h.compressed(labels,False)),Q(1,3))

    def test_independent_all_coordinate_parities(self):
        for m in (1,2,3):
            for axes in combinations(range(3),m):
                labels=np.bitwise_xor.reduce(h.DIGITS[:,axes],axis=1)
                lift=h.EYE[labels]
                near(h.INDEP1728@lift,lift@np.linalg.matrix_power(h.F12,m)*12**(3-m))
                self.assertEqual(h.exact_gain(*h.compressed(labels,True)),Q(1,3**m))

    def test_unique_linear_symmetric_checksum(self):
        # All GF(2)-linear maps from three two-bit symbols to two bits.
        bits=np.array(list(product(range(2),repeat=6))).reshape(-1,3,2)
        total=0
        for entries in product(range(2),repeat=12):
            m=np.array(entries).reshape(3,2,2)
            if not (np.array_equal(m[0],m[1]) and np.array_equal(m[0],m[2])):
                continue
            if not np.array_equal(m.sum(axis=0)%2,np.eye(2)):
                continue
            total+=1
            near(np.einsum('ijk,jkl->il',bits,m)%2,bits.sum(axis=1)%2)
        self.assertEqual(total,1)

    def test_full_histories(self):
        x,d=h.history(range(64))
        near(x,np.linalg.matrix_power(h.F12,3))
        self.assertEqual(d,1728)
        self.assertEqual(h.exact_gain(x,d),Q(1,27))

    def test_equal_marginals_are_insufficient(self):
        for group in h.GROUPS:
            for i in range(3):
                near(np.bincount(h.DIGITS[group,i]),len(group)//4)
        self.assertEqual(h.exact_gain(*h.history(h.GROUPS[0])),Q(1,3))
        self.assertEqual(h.exact_gain(*h.history(h.GROUPS[-1])),Q(-1,81))

    def test_all_closed_supports(self):
        self.assertEqual(sorted(map(len,h.GROUPS)),[4]+[12]*5)
        rows=list(h.history_rows())
        self.assertEqual(len(rows),63)
        self.assertEqual(sum(t['matches_full'] for t in rows),15)
        for t in rows:
            self.assertEqual(t['matches_full'],t['distinct']==6*t['equal'])

    def test_small_closures(self):
        rows=list(h.history_rows())
        self.assertEqual(Counter(t['gain'] for t in rows if t['size']==12),
                         {'1/27':3,'-1/81':2})
        self.assertEqual(Counter(t['gain'] for t in rows if t['size']==16),
                         {'1/9':3,'2/27':2})

    def test_empty_and_anisotropic_controls(self):
        with self.assertRaises(ValueError):
            h.history([])
        with self.assertRaises(ValueError):
            h.exact_gain(*h.history([0]))

    def test_history_kernel_matches_old_vertex(self):
        near(h.kernel(h.exact_gain(*h.history(range(64)))),r.vertex(3))


class Conserved(unittest.TestCase):
    def test_symbolic_certificate(self):
        for name,ok in cp.certify():
            with self.subTest(name=name):
                self.assertTrue(ok)

    def test_pure_winding_character(self):
        for t in h.T:
            m=cp.permutation(t)
            near(m@r.WAVE,r.WAVE*np.exp(-2j*np.pi/3))
            near(m@r.WAVE.conj(),r.WAVE.conj()*np.exp(2j*np.pi/3))

    def test_phase_and_tetrahedral_covariance(self):
        psi=random_state(2)
        k=h.kernel(c.UNIT_GAIN)
        for t in h.T:
            m=cp.permutation(t)
            for phase in np.exp(1j*np.array([.4,1.1])):
                near(c.flow(phase*m@psi,k,1.7),phase*m@c.flow(psi,k,1.7))
                near(c.energy(phase*m@psi,k,1.7),c.energy(psi,k,1.7))

    def test_energy_gradient(self):
        x,d=random_state(33),random_state(11)
        eps=1.e-5
        for gain in (Q(1),Q(1,27),Q(-1,81)):
            k=h.kernel(gain)
            diff=(c.energy(x+eps*d,k,2)-c.energy(x-eps*d,k,2))/(2*eps)
            near(diff,2*np.vdot(d,1j*c.flow(x,k,2)).real,2.e-9)

    def test_norm_and_energy_derivatives(self):
        for seed in range(12):
            x=random_state(seed)
            k=h.kernel(c.UNIT_GAIN)
            v=c.flow(x,k,2)
            near(np.vdot(x,v).real,0.)
            near((c.energy(x+v*1e-6,k,2)-c.energy(x-v*1e-6,k,2))/2e-6,0.,2e-9)

    def test_mixed_cubic_identity(self):
        for ch,ph in product([0,.15,.93,1.],[0,.4,1.8,2.5]):
            a,b=c.coefficients(ch,ph)
            v=a*r.WAVE+b*r.WAVE.conj()
            near(r.R@(abs(v)**2*v),c.cubic(a,b))

    def test_dark_cases(self):
        for ch,ph in [(1,0),(-1,.21),(0,np.pi/3)]:
            near(c.population(2,ch,ph),0)
            near(c.flow(c.state(2,ch,ph),h.kernel(1),2),0)
            with self.assertRaises(ValueError):
                c.required_gain(ch,ph)

    def test_stationary_normalized(self):
        for g,ch,ph in product([1.,2.,15.],[0,.5,.95],[0,.32,1.55]):
            x=c.state(g,ch,ph)
            near(np.linalg.norm(x),1.)
            near(abs(x[32])**2,c.population(g,ch,ph))
            for gain in (1,Q(1,27),Q(-1,81)):
                k=h.kernel(gain)
                near(c.flow(x,k,g),0)
                near(c.energy(x,k,g),0)

    def test_same_gain_different_norm_share(self):
        x=c.state(2,.5,.1)
        f=(2*r.R@(abs(x)**2*x)).reshape(2,4).sum(axis=0)
        near(abs(x[32])**2/np.linalg.norm(f)**2,1/16)
        self.assertLess(abs(x[32])**2,.0013)

    def test_bound_and_inverse(self):
        for g in (1.,2.,3.):
            p=c.population(g)
            near(p,g*g*(1-p)**3/3072)
        for ch,ph in product([0,.1,.8],[0,.5,.75]):
            g=c.required_gain(ch,ph)
            self.assertGreaterEqual(g+1e-12,512/(15*np.sqrt(5)))
            near(c.population(g,ch,ph),1/16)

    def test_rotation_phase_period_and_sign(self):
        for ph in [0,.2,.9]:
            near(c.population(2,.7,ph+2*np.pi/3),c.population(2,.7,ph))
            near(c.population(2,.7,ph),c.population(2,-.7,ph))

    def test_jacobian(self):
        # Central differences with Richardson cancellation for the cubic term.
        for x in [random_state(7),c.state(2,.2,.7)]:
            k=h.kernel(c.UNIT_GAIN)
            e=np.eye(36)
            def diff(t):
                return np.column_stack([(c.flow(x+t*d,k,2)-c.flow(x-t*d,k,2))/(2*t)
                                        for d in np.vstack([e,1j*e])])
            j=(4*diff(.05)-diff(.1))/3
            near(c.linearization(x,k,2),np.vstack([j.real,j.imag]))

    def test_inverse_instability_independent_of_average(self):
        g=c.required_gain()
        x=c.state(g)
        for n in range(6):
            j=c.linearization(x,r.vertex(n),g)
            q=r.real_frame(0)
            near(j@q,q@(q.T@j@q))
            near(np.linalg.eigvals(q.T@j@q).real.max(),.5148716422,1e-9)

    def test_spectral_scan_nonmonotone(self):
        x=c.state(2.)
        growth=[c.growth(x,r.vertex(n),2.) for n in range(4)]
        self.assertGreater(growth[0],.1)
        self.assertLess(growth[1],1e-8)
        self.assertGreater(growth[2],.005)
        self.assertLess(growth[3],1e-8)

    def test_dynamics_start_from_zero_origin(self):
        for ch in (0,.5,1):
            t,states=c.dynamic(ch,0.,end=8)
            near(np.linalg.norm(states,axis=1),1.,1e-10)
            near([c.energy(v,h.kernel(c.UNIT_GAIN),2) for v in states],0,1e-10)
            if ch==1:
                near(states[:,32],0,1e-10)
            else:
                self.assertGreater(abs(states[:,32]).max(),.03)

    def test_perturbed_state_norm_conservation(self):
        t,states=c.dynamic(.65,.38,end=12,delta=.13)
        y=[c.energy(x,h.kernel(c.UNIT_GAIN),2) for x in states]
        near(y,y[0],1e-9)
        near(np.linalg.norm(states,axis=1),1,1e-9)


if __name__=='__main__':
    unittest.main()
