"""Independent audit of four proposed GFD identities and the vector dual."""

import json
from itertools import product
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import sympy as sp


def equal(actual, expected=0):
    assert sp.simplify(actual-expected) == 0, (actual, expected)


def regime_duals():
    r, t, z, x = sp.symbols("r t z x", positive=True)
    mu = r/(1+r)
    f = 17+4*(2*mu-1)
    recovered_odds = (f-13)/(21-f)
    equal(recovered_odds,r)
    results = []
    for beta in (0,1):
        drive = r+beta*r*r
        induction = drive*mu
        equal((f-13)*((21-f)+beta*(f-13))/(21-f)**2,drive)
        s = r if beta==0 else sp.sqrt(z)
        x_of_z = (z+sp.sqrt(z*z+4*z))/2 if beta==0 else z+sp.sqrt(z)
        if beta==1:
            equal(induction,r*r)
            equal(drive.subs(r,s),x_of_z)
        else:
            equal(x_of_z*x_of_z/(1+x_of_z),z)
        # V'(mu)=x(mu)^2, and L'(x)=x*mu(x).
        potential = sp.simplify(sp.integrate((drive*drive*sp.diff(mu,r)).subs(r,t),(t,0,r)))
        lagrangian = sp.simplify(sp.integrate((induction*sp.diff(drive,r)).subs(r,t),(t,0,r)))
        equal(sp.diff(potential,r)/sp.diff(mu,r),drive*drive)
        equal(2*lagrangian, sp.expand(mu*drive*drive)-potential)
        assert sp.limit(potential,r,sp.oo) == sp.oo
        second_mu = sp.factor(sp.diff(drive*drive,r)/sp.diff(mu,r))
        assert second_mu.is_positive
        dual = sp.simplify(induction*drive-lagrangian)
        expected = r*r/2+mu-sp.log(1+r) if beta==0 else r**4/2+2*r**3/3
        equal(dual,expected)
        equal(sp.diff(dual,r)/sp.diff(induction,r),drive)
        results.append({"regime": beta,"x_of_induction": str(x_of_z),"V_of_mu_parameterized_by_r": str(potential),
                        "L_of_x_parameterized_by_r":str(lagrangian),"L_dual_parameterized_by_r":str(dual)})
    return results


def projective_determinants():
    # Proof 26 order-three action on ((F2)^2)^3. Three times the group
    # projector and 64 times each mean projector are integer matrices.
    points = list(product(range(4),repeat=3))
    index = {p:i for i,p in enumerate(points)}

    def rotate(v):
        a, b = v>>1, v&1
        return 2*b+(a^b)

    P = np.zeros((64,64),dtype=np.int64)
    for i, point in enumerate(points):
        P[index[tuple(rotate(v) for v in point)],i] = 1
    I = np.eye(64,dtype=np.int64)
    assert np.array_equal(P@P@P,I)
    Q3 = I+P+P@P
    means = [np.array([[4**k*(p[:k]==q[:k]) for p in points] for q in points],dtype=np.int64)
             for k in range(4)]
    assert all(np.array_equal(Q3@m,m@Q3) for m in means)
    detail = [Q3@(means[j+1]-means[j]) for j in range(3)]
    assert all(np.array_equal(d@d,192*d) for d in detail)
    assert all(not np.any(a@b) for i,a in enumerate(detail) for j,b in enumerate(detail) if i!=j)
    ranks = [int(np.trace(d))//192 for d in detail]
    assert ranks == [1,4,16]
    alpha, N = sp.symbols("alpha N",positive=True)
    f = {s: sp.prod(alpha**(power*rank) for power,rank in zip((1,s,1),ranks)) for s in (-1,0,1)}
    equal(sp.sqrt(f[-1]*f[1]),f[0])
    equal(f[1]/f[-1],alpha**8)
    equal(sp.limit(N*sp.log(1-2/(sp.pi*N)),N,sp.oo),-2/sp.pi)
    return {"invariant_detail_ranks":ranks,"squared_determinants":{str(s):str(p) for s,p in f.items()},
            "compounding_limit":str(sp.exp(-2/sp.pi))}


def clock_normalizations():
    H, omega, epsilon, eta = sp.symbols("H omega epsilon eta", positive=True)
    dlog_H_dt = -epsilon*H
    count_per_log_scale_factor = omega/H
    count_per_absolute_log_H = sp.simplify(-omega/dlog_H_dt)
    equal(count_per_absolute_log_H/count_per_log_scale_factor,1/epsilon)
    log_update_per_unit_time = -2*eta*H
    equal(sp.simplify(log_update_per_unit_time/dlog_H_dt),2*eta/epsilon)
    equal((-2*eta*dlog_H_dt)/H, 2*eta*epsilon)
    return {"cycles_per_absolute_log_H_over_cycles_per_log_scale_factor":str(1/epsilon),
            "future_attenuation_log_slope_per_log_H":str(2*eta/epsilon),
            "published_log_H_law_time_slope_per_log_scale_factor":str(2*eta*epsilon)}


def characteristic_cones():
    r = sp.symbols("r",positive=True)
    mu = r/(1+r)
    results = []
    for beta in (0,1):
        x = r+beta*r*r
        A = sp.factor(mu+x*sp.diff(mu,r)/sp.diff(x,r))
        inverse_ratio = sp.factor(A/mu-1)
        equal(inverse_ratio, (1-mu)*(1+beta*r)/(1+2*beta*r))
        if beta==0:
            equal(mu/A,(r+1)/(r+2))
            equal(1-mu/A,(1-mu)/(2-mu))
        equal(sp.limit(mu/A,r,0,dir="+"),sp.Rational(1,2))
        equal(sp.limit(A,r,0,dir="+"),0)
        equal(sp.limit(mu/A,r,sp.oo),1)
        assert inverse_ratio.is_positive and A.is_positive
        results.append({"regime":beta,"inverse_speed_squared_excess":str(inverse_ratio),
                        "kinetic_coefficient_zero_background":"zero"})
    return results


def clock_and_settlement():
    b = sp.symbols("b",nonnegative=True)
    x, w, q, r = sp.symbols("x w q r",positive=True)
    W = -b-sp.log(1-b)
    J = -x*x/w-w+1/w+2*sp.log(w)
    equal(W.subs(b,1-1/w),1/w-1+sp.log(w))
    delta = -x*x*(1-b) + 2*W - b*b/(1-b) - (2*W-2*x*b)
    equal(delta,-(x*(1-b)-b)**2/(1-b))
    equal(sp.diff(J,w),(x*x-(w-1)**2)/w**2)
    equal(sp.diff(J,w,2).subs(w,1+x),-2*x/(1+x)**2)
    equal(J.subs(w,1+x),-2*x+2*sp.log(1+x))
    # Extend the vector work representation to the other regime.
    # For beta=1 the correction magnitude is the odds r, not the share mu.
    x_bound = r*(1+r)
    mu_bound = r/(1+r)
    equal(x_bound*(1-mu_bound),r)
    W_bound = q*q/2+q**3/3
    equal(sp.diff(W_bound,q).subs(q,r),x_bound)
    equal((x*x/2-x*q+W_bound).subs({x:x_bound,q:r}),r**3/3+r**4/2)
    equal(1/sp.diff(x_bound,r),1/(1+2*r))
    equal(r/x_bound,1/(1+r))
    J_bound = -x*x/w-(w-1)**3/3
    equal(sp.diff(J_bound,w).subs({x:x_bound,w:1+r}),0)
    assert sp.factor(-sp.diff(J_bound,w,2).subs({x:x_bound,w:1+r})).is_positive
    q_bound = w-1
    equal(J_bound-(2*W_bound.subs(q,q_bound)-2*x*q_bound),-(x-w*q_bound)**2/w)

    # Invert the isotropic clipped-response mixture for the nuclear correction.
    correction = (sp.sqrt(1+4*x)-1)/2
    mean_clip = (2*correction+x*sp.diff(correction,x))/3
    survival = sp.factor(sp.diff(mean_clip,x))
    density = sp.factor(-sp.diff(survival,x))
    equal(density,(8+20*x)/(3*(1+4*x)**sp.Rational(5,2)))
    equal(sp.integrate(density,(x,0,sp.oo)),1)
    equal(sp.limit(x**sp.Rational(3,2)*density,x,sp.oo),sp.Rational(5,24))
    equal(density.subs(x,0),sp.Rational(8,3))
    assert sp.limit(sp.integrate(x*density, (x, 0, r)), r, sp.oo) == sp.oo
    equal(sp.limit(sp.integrate(survival, (x, 0, r))/sp.sqrt(r), r, sp.oo), sp.Rational(5,6))

    exterior_correction = x/(1+x)
    exterior_clip = (2*exterior_correction+x*sp.diff(exterior_correction,x))/3
    exterior_density = sp.factor(-sp.diff(exterior_clip,x,2))
    equal(exterior_density,2*(x+4)/(3*(x+1)**4))
    equal(sp.integrate(exterior_density,(x,0,sp.oo)),1)
    equal(sp.integrate(x*exterior_density,(x,0,sp.oo)),sp.Rational(2,3))
    return {"clock_minus_proof_27_off_shell":"-(x*(1-b)-b)^2/(1-b)",
            "nuclear_auxiliary_clock_functional":str(J_bound),
            "nuclear_clock_minus_twice_reduced_vector_work":"-(x-w*(w-1))^2/w",
            "nuclear_vector_work_cost":str(W_bound),"nuclear_threshold_density":str(density),
            "nuclear_threshold_density_at_zero":str(density.subs(x,0)),"nuclear_mean_threshold":"infinite",
            "capped_nuclear_threshold_mean_asymptotic":"(5/6)*sqrt(cap)",
            "exterior_threshold_density":str(exterior_density),"exterior_mean_threshold":"2/3"}


def numerical_duals():
    trials = 0
    for beta in (0,1):
        for z in np.geomspace(1e-4,100,16):
            drive = lambda r:r+beta*r*r
            flux = lambda r: drive(r)*r/(1+r)
            r_star = brentq(lambda r:flux(r)-z,0,2+2*z+np.sqrt(z),xtol=1e-15)
            L = quad(lambda r:flux(r)*(1+2*beta*r),0,r_star,epsabs=2e-12)[0]
            dual = z*drive(r_star)-L
            if beta == 0:
                expected = r_star*r_star/2+r_star/(1+r_star)-np.log1p(r_star)
            else:
                expected = z*z/2+2*z**1.5/3
            np.testing.assert_allclose(dual,expected,rtol=5e-11,atol=1e-14)
            trials += 1
    return trials


if __name__ == "__main__":
    output = {"regime_duals":regime_duals(),"determinants":projective_determinants(),
              "compton_clock_normalizations":clock_normalizations(),
              "fixed_foliation_cones":characteristic_cones(),"clock_and_vector_cost":clock_and_settlement(),
              "independent_numerical_dual_points":numerical_duals()}
    Path(__file__).with_name("results.json").write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(output,indent=2))
