"""Energy and power across the four prefix resolutions. See REGISTRATION.md."""
import numpy as np
from memory_audit import js
from reference.gfd64.model import full, contacts, chi


H = full()
PAIRS = np.vstack([contacts, contacts + 64])


def close(x, y, tol=2e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def groups(v, n):
    return np.r_[v[:128].reshape(-1, n).sum(axis=1), v[128:]]


def project(z, n):
    w = groups(z, n)
    return np.r_[np.repeat(w[:-4]/n, n), w[-4:]]


def ledger(z, g):
    q = abs(z)**2
    hz = H @ z
    energy = (z.conj()*hz).real
    r = np.sqrt(q[PAIRS].mean(axis=1))
    assert r.max() < 1
    energy[PAIRS] += 2*g*(-np.log1p(-r)-r-r*r/2)[:, None]
    d = g*r/(1-r)
    v = hz.copy()
    v[PAIRS] += d[:, None]*z[PAIRS]
    qdot = 2*(z.conj()*v).imag
    edot = (1j*(v.conj()*hz-z.conj()*(H@v))).real
    edot[PAIRS] += d[:, None]*qdot[PAIRS].mean(axis=1)[:, None]
    current = -2*H*np.outer(z.conj(), z).imag
    heat = -H*(np.outer(v.conj(), z)+np.outer(z.conj(), v)).imag
    i, j = PAIRS.T
    delta = d*(qdot[i]-qdot[j])/2
    heat[i, j] += delta
    heat[j, i] -= delta
    for flux, rate in [(current, qdot), (heat, edot)]:
        close(flux, -flux.T)
        close(flux.sum(axis=1), -rate)
        for n in [1, 4, 16, 64]:
            coarse = np.stack([groups(row, n) for row in flux.T])
            coarse = np.stack([groups(row, n) for row in coarse.T])
            close(coarse.sum(axis=1), -groups(rate, n))
    return energy, current, heat, -1j*v


def check():
    assert np.array_equal(chi.reshape(-1, 4).sum(1), np.zeros(16))
    w = np.r_[chi, np.zeros(68)]
    b = np.r_[np.zeros(64), chi, np.zeros(4)]
    close(H@w, 3*w-2*b)
    close(H@b, 3*b-2*w)
    for g in [0, 1]:
        for sign in [-1, 1]:
            z = (w+1j*sign*b)/np.sqrt(48)
            en, _, _, dz = ledger(z, g)
            close(2*np.vdot(z[:64], dz[:64]).real, -2*sign)
            close(project(dz, 4), 0)
    records = js("""
    const {Engine}=require('./engine')
    const rows=[]
    for (const seed of ['whirl','reverseWhirl','standingX','standingY','hidden','tile102','transfer']){
      const e=new Engine({seed:seed.startsWith('standing')?'whirl':seed})
      if(seed.startsWith('standing')){
        e.x.set((seed==='standingX'?e.x:e.y).map(q=>q*Math.SQRT2));e.y.fill(0)
      }
      rows.push({seed,x:[...e.x],y:[...e.y],energy:e.measure().energy})
    }
    for(const g of [0,1])for(const sign of [-1,1]){
      const e=new Engine({seed:'transfer',g})
      for(let j=0;j<64;j++)e.y[j]=sign*e.x[j+64]/2
      e.x.fill(0);e.x.fill(.25,4,8);e.x.fill(.25,52,56)
      const power=()=>['x','y'].reduce((s,k)=>s+e[k].slice(4,8).reduce((a,b)=>a+b,0)**2/4,0)
      const row={seed:'mixed',g,sign,x:[...e.x],y:[...e.y],energy:e.measure().energy}
      const h=.00001
      e.step(h);const plus=power()
      e.step(-2*h);row.slope=(plus-power())/(2*h)
      rows.push(row)
    }
    console.log(JSON.stringify(rows))
    """)
    for row in records:
        z = np.array(row['x'])+1j*np.array(row['y'])
        g = row.get('g', 0)
        en, current, heat, dz = ledger(z, g)
        close(en.sum(), row['energy'])
        if row['seed']=='mixed':
            t = h = .25
            d = lambda r: g*r/(1-r)
            gap = d(np.hypot(h,t))-d(np.hypot(h,t/np.sqrt(2)))
            slope = row['sign']*2*t*h*chi[6]*gap
            close(slope, 2*np.vdot(project(z,4)[4:8],project(dz,4)[4:8]).real)
            close(row['slope'], slope, 2e-9)
            if row['sign']==-1:
                e0,z0 = en,z
            else:
                close(en,e0)
                close(abs(z),abs(z0))
                close(project(z,4),project(z0,4))
            print('Mixed, g, sign, slope',g,row['sign'],slope)
            continue
        if row['seed'] in ('whirl','reverseWhirl','standingX','standingY','hidden'):
            close(heat,row['energy']*current)
        data = []
        for n in [1,4,16,64]:
            v = project(z,n)
            close(groups(en,n).sum(),row['energy'])
            close(groups(abs(z)**2,n),groups(abs(z-v)**2+abs(v)**2,n))
            close(groups(en,n),groups((v.conj()*(H@v)).real,n)+groups(
                ((z-v).conj()*(H@z)+v.conj()*(H@(z-v))).real,n))
            data.append([np.vdot(v,v).real,np.vdot(v,H@v).real])
        if row['seed'] in ('whirl','reverseWhirl','standingX','standingY'):
            close(data[1][0],.80963878,1e-8)
            close(data[1][1],2*data[1][0])
            close(data[2:],0)
        print(row['seed'],np.round(data,8).tolist())
    rng = np.random.default_rng(360)
    for g in [0.,.5,1.,2.]:
        z = .09*(rng.normal(size=132)+1j*rng.normal(size=132))
        ledger(z,g)
    print('Site, group and total continuity passed')


if __name__ == '__main__':
    check()
