"""Full matrix controls and an optional Hermitian weak-probe experiment."""
import csv
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
import sympy as sp
from theorem import ROOT, e, matrix, D, h, basis, pairs, edges, read

def graph(gA=1,gB=1,ea=0,eb=0,df=0,edge=.5):
    return np.array(matrix(gA,gB,ea,eb).subs({D:df,h:edge}),float)

b=e[0]+sp.I*e[1]
L=np.array(basis(b),complex)
start=L@np.ones(3)
end=L@np.array([-1,-1,1])
base=graph()
left=np.zeros((12,15))
right=np.zeros_like(left)
row=np.zeros((4,12))
C=read(b)
for k,(i,j) in enumerate(pairs):
    left[k,[7+i,11+i,7+j,11+j]]=.5
    right[k,1+np.array(edges[i,j])]=1
    row[i,k]=1
first=row*np.array([int(C[p]==2) for p in pairs])
last=row*np.array([int(C[p]==-2) for p in pairs])

def gate(state):
    q,v=left@state,right@state
    return row*(q.conj()*(q+1j*v)/2)

def power(v):
    return float(np.vdot(v,v).real)

def save(name,records):
    with (ROOT/name).open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(records[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(records)

def exchange():
    records=[]
    worst=0.
    assert abs(power(start)-12)<1.e-12
    for t in np.linspace(0,np.pi,241):
        z=np.exp(-2j*t)
        U=expm(-1j*base*t)
        state=U@start
        err=np.linalg.norm(state-L@np.array([z,z,1]))
        worst=max(worst,err)
        assert abs(state[0])<1.e-12 and abs(power(state)-12)<1.e-11
        assert abs(np.vdot(state,base@state).real-16)<1.e-10
        assert abs(power(state[1:7])-4)<1.e-11
        pa=power(state[7:11])/8
        pb=power(state[11:])/8
        assert abs(pa-np.cos(t)**2)<1.e-12 and abs(pb-np.sin(t)**2)<1.e-12
        T=gate(state)
        assert np.linalg.norm(T-(first*(1+z)+last*(1-z))/2)<1.e-11
        assert np.linalg.norm(T@T.conj().T-np.eye(4))<1.e-11
        assert np.linalg.norm(gate(state*np.exp(.637j))-T)<1.e-11
        # Previous state-independent perturbation at fixed Hamiltonian.
        delta=right.T/np.sqrt(2)
        assert np.max(abs((U@(start[:,None]+delta)-state[:,None])-U@delta))<1.e-11
        J=2*np.imag(state[:,None]*base*state.conj()[None,:])
        score=[]
        for i,j in pairs:
            cols=1+np.array(edges[i,j])
            score.append(J[[7+i,11+j]][:,cols].sum())
        assert np.max(abs(np.array(score)-np.cos(2*t)*np.array([float(C[p]) for p in pairs])))<1.e-10
        records.append(dict(time=t,core_share=power(state[1:7])/12,TetA_share=pa*2/3,
            TetB_share=pb*2/3,corner_B_fraction=pb,combined_read_02=score[pairs.index((0,2))],
            initial_quartet_weight=power(T*first)/4,inverse_quartet_weight=power(T*last)/4,
            nonzero_individual_columns=int(np.count_nonzero(np.linalg.norm(T,axis=0)>1.e-10))))
    assert worst<1.e-11
    assert np.linalg.norm(expm(-1j*base*np.pi/2)@start-end)<1.e-11
    assert np.linalg.matrix_rank(np.vstack((first,last)))==8
    save("cycle.csv",records)
    print("241 full 15-site steps, maximum state error",worst)

def unloaded():
    # All three polarization vectors can be chosen independently.
    from theorem import sites
    W=np.array(sp.Matrix.hstack(*(basis(axis) for axis in e)),complex)/np.sqrt(2)
    inv=np.array([[int(a==-b) for b in sites] for a in sites])
    U=expm(-1j*base*np.pi/2)
    assert np.linalg.norm((U-inv)@W)<1.e-12
    assert np.linalg.norm(U-inv)>1.
    initial=L@np.array([0,1,1])/np.sqrt(8)
    rows=[]
    for t in np.linspace(0,np.pi,121):
        state=expm(-1j*base*t)@initial
        shares=[power(state[7:11]),power(state[1:7]),power(state[11:])]
        assert np.allclose(shares,[np.cos(t)**4,.5*np.sin(2*t)**2,np.sin(t)**4],atol=1.e-12,rtol=0)
        rows.append(dict(time=t,TetA_share=shares[0],core_share=shares[1],TetB_share=shares[2]))
    save("unloaded.csv",rows)
    print("Unloaded-core check passed. Inversion residual on nine columns",np.linalg.norm((U-inv)@W))
    # At an unmatched common core energy the two dressed branches need
    # commensurate odd frequency multiples for universal transfer.
    # D=4/sqrt(3) gives shifts 2sqrt(3), -2/sqrt(3), ratio -3.
    U3=expm(-1j*graph(df=4/np.sqrt(3))*(np.pi*np.sqrt(3)/2))
    assert np.linalg.norm((U3-inv)@W)<1.e-12
    print("Odd 3:1 detuning example verified")

def controls():
    rng=np.random.default_rng(177)
    worst=0.
    for _ in range(120):
        gA,gB=rng.uniform(.5,1.5,2)
        eps,df,edge=rng.uniform(-1,1,3)
        M=graph(gA,gB,eps,eps,df,edge)
        G=np.hypot(gA,gB)
        delta=(df-eps+np.sqrt((df-eps)**2+8*G**2))/2
        # With A coefficient 1 in q.b units, the initial bright component
        # along (gA,gB)/G is gA/G. Load only one bright eigenfrequency.
        initial=L@np.array([gA*delta/G**2,1,1])
        state=expm(-1j*M*np.pi/delta)@initial
        f=power(state[11:])/8
        worst=max(worst,abs(f-4*(gA*gB/G**2)**2))
        assert abs(power(state[1:7])-power(initial[1:7]))<1.e-10
    assert worst<1.e-11
    print("120 matched-branch random Hamiltonians, maximum B-fraction error",worst)
    rows=[]
    for ratio in (.5,.8,.9,1.,1.1,1.2,1.5,2.):
        # With equal couplings and energies vary the initial core loading instead.
        a0=L@np.array([ratio,1,1])
        # At pi/2 both bright eigenmodes acquire -1 at zero detuning.
        state=expm(-1j*base*np.pi/2)@a0
        assert abs(power(state[11:])/8-1)<1.e-11
        T=gate(a0)
        desired=power(T*first)
        undesired=power(T*last)
        assert abs(undesired/desired-((1-ratio)/(1+ratio))**2)<1.e-11
        rows.append(dict(ratio=ratio,transfer_with_unequal_bonds=4*ratio**2/(1+ratio**2)**2,
                         leakage_with_unequal_read_amplitudes=undesired/desired))
    save("mismatch.csv",rows)
    detuned=graph(ea=.3,eb=-.3)
    y=expm(-1j*detuned*np.pi/2)@start
    print("Opposite corner detunings +/-0.3, B norm relative to initial corners at nominal exchange",power(y[11:])/8)
    print("Matched amplitude condition: leakage vanishes only at ratio 1 on positive scan")

def probes():
    # Conditional Hermitian hopping for infinitesimal probes. The pump is the
    # exact unperturbed solution. A finite probe can backreact on the pump.
    shifts=np.array([0.,np.pi/4,np.pi/2])
    for t in shifts:
        T=gate(expm(-1j*base*t)@start)
        K=np.block([[np.zeros((12,12)),T.conj().T],[T,np.zeros((4,4))]])
        U=expm(-1j*K*np.pi/2)
        assert np.linalg.norm(U[12:,:12]+1j*T)<1.e-11
        assert np.linalg.norm(U.conj().T@U-np.eye(16))<1.e-11
    r=1/np.sqrt(2)
    check=[]
    for kappa in (.25,1.,4.,16.,64.):
        # One row, basis of first label, inverse label, output.
        def step(t,x):
            T=gate(expm(-1j*base*t)@start)
            coeff=np.array([T[0]@first[0],T[0]@last[0]])
            H3=np.zeros((3,3),complex)
            H3[2,:2]=kappa*coeff
            H3[:2,2]=kappa*coeff.conj()
            return (-1j*H3@x.reshape(3,3)).ravel()
        duration=np.pi/(2*kappa)
        sol=solve_ivp(step,(0,duration),np.eye(3,dtype=complex).ravel(),method='DOP853',
                      rtol=1.e-11,atol=1.e-13)
        assert sol.success
        num=sol.y[:,-1].reshape((3,3))
        # In symmetric and phase-rotated antisymmetric input coordinates
        # the pump phase becomes a constant detuning of 2.
        W=np.array([[r,r,0],[r,-r,0],[0,0,1]])
        H3=np.array([[0,0,kappa*r],[0,2,kappa*r],[kappa*r,kappa*r,0]])
        exact=expm(-1j*H3*duration)@W
        assert np.linalg.norm(num[2]-exact[2])<1.e-9
        assert np.linalg.norm(num.conj().T@num-np.eye(3))<1.e-9
        check.append(dict(probe_strength=kappa,duration=duration,
                          initial_to_output=abs(num[2,0])**2,inverse_to_output=abs(num[2,1])**2,
                          output_survival=abs(num[2,2])**2))
    save('probes.csv',check)
    print("Frozen 16-channel transfers and 5 evolving probes agree with exact reductions")

if __name__=="__main__":
    exchange()
    unloaded()
    controls()
    probes()
    print("All numerical checks passed")
