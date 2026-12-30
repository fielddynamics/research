"""Check the line-change response on the full open cluster. See SOURCE.md."""
import numpy as np
from scipy.sparse.linalg import expm_multiply
from scipy.integrate import solve_ivp
from line_gate import s, t
from probe_audit import linear_matrix, pairs, n, sites
from memory_audit import js
from spatial_source import symmetry_basis
from action_audit import rank_mod


def mean(z):
    v = z.reshape(17,132)[5:]
    return np.array([v[:,128].mean(), (v[:,129:]*sites[5:]).sum()/(12*np.sqrt(8))])


def run():
    h = linear_matrix()
    z = np.zeros((n,64), dtype=np.int64)
    mask = np.arange(64)
    z[64+t] = s[mask[:,None]^mask].astype(np.int64)
    h36 = (36*h).rint().astype(np.int64)
    assert np.array_equal(h36.data, (36*h).data)
    # All invariant linear amplitudes have zero time mean at g=0.
    b,weights = symmetry_basis(h36, alternating=False)
    compressed = (b.T@h36@b).toarray()
    assert compressed.shape == (118,118) and rank_mod(compressed)==118
    probes = np.zeros((17,132,2),dtype=int)
    probes[5:,128,0] = 1
    probes[5:,129:,1] = sites[5:]
    probes = probes.reshape(n,2)
    assert np.array_equal(b@((b.T@probes)//weights[:,None]),probes)
    E = np.linalg.eigvalsh(compressed/36/np.sqrt(np.outer(weights,weights)))
    print('Invariant sector rank 118 of 118 modulo 1009. Smallest absolute frequency',min(abs(E)))
    w = z
    for j in range(1,6):
        assert int(abs(w).max())*int(abs(h36).sum(axis=1).max()) < 2**63
        w = h36@w
        c = w.reshape(17,132,64)[5:]
        coef = 0 if j<5 else (12*36**5*16//81)
        assert np.array_equal(c[:,128].sum(axis=0),coef*s)
        assert np.array_equal((c[:,129:]*sites[5:,:,None]).sum(axis=(0,1)),-4*coef*s)
    print('All 64 masks: zero shell means through fourth order, H^5 scalar 16/81, radial -64/(81 sqrt(8)) before normalization')
    data=js("""
      const S=require('./source')
      console.log(JSON.stringify([0,1].map(g=>[0,8,10,12].map(k=>{
        const r=S.cluster(k,g,8).at(-1)
        return [r.sr,r.si,r.pr,r.pi,r.scalar,r.radial,r.outer]
      }))))
    """)
    for g,records in enumerate(data):
        waves=np.array(records)[:,:4]
        measured=waves[:,::2]+1j*waves[:,1::2]
        assert np.max(abs(measured[:2]))<1e-13
        assert min(records[1][4:6])>1e-5
        assert np.max(abs(measured[2]+measured[3]))<1e-13
        unit=z[:,10].astype(complex)/np.sqrt(24)
        if not g:
            end=expm_multiply(-1j*h,unit)
        else:
            def rhs(_,v):
                hv=h@v
                a=v[pairs]
                r=np.sqrt(np.mean(abs(a)**2,axis=1))
                assert r.max()<1
                hv[pairs]+=a*(r/(1-r))[:,None]
                return -1j*hv
            sol=solve_ivp(rhs,(0,1),unit,method='DOP853',rtol=1e-11,atol=1e-13)
            assert sol.success
            end=sol.y[:,-1]
        assert np.max(abs(mean(end)-measured[2]))<2e-11
        print('g',g,'mask 10 at time 1, scalar and radial',mean(end),'magnitudes',abs(mean(end)))


if __name__=='__main__':
    run()
