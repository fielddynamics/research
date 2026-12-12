"""Test 17. Nested, element-blocked transfer with disjoint training support."""
from pathlib import Path
import sys
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "test-16-interaction-map"))
import verify_map as m

f = m.f

BANDS = [(1,20), (21,40), (41,60), (61,80), (81,120)]


def graded(p, q):
    # Simultaneous cyclic permutation of nonzero digits, as in Tests 03 and 15.
    idx = np.arange(64)
    powers = 4**np.arange(3)
    digit = (idx[:,None]//powers)%4
    I = np.eye(64)
    R = I[((digit%3+1)*(digit>0))@powers]
    Q = (I+R+R@R)/3
    E = [np.kron(np.eye(64//k),np.ones((k,k))/k) for k in (64,16,4,1)]
    D = [Q@(v-u) for u,v in zip(E,E[1:])]
    def overlap(block):
        cumulative = np.pad(block.cumsum(0).cumsum(1), ((1,0),(1,0)))
        return cumulative[p%64,q%64]
    parts = [overlap(block) for block in D]
    total = overlap(Q-E[0])
    np.testing.assert_allclose(total, sum(parts), atol=1e-12)
    return dict(ledger=total, grade1=parts[0], grade2=parts[1], grade3=parts[2])


def mechanisms(z, n):
    p, q = z//2, n//2
    ends = f.fill.P
    def distance(x):
        return abs(x[:,None]-ends).min(axis=1)
    u, v = distance(p), distance(q)
    def periodic(x):
        return x%4*(4-x%4)/4
    return dict(parabolic=f.fill.share(f.fill.variance(p), f.fill.variance(q)),
                valence=f.fill.share(u,v), product=u*v,
                **graded(p,q), periodic=f.fill.share(periodic(p),periodic(q)))


def coefficient(y, x):
    # LAD through the origin is the |x|-weighted median of y/x.
    valid = abs(x)>1e-9
    if not valid.any():
        return 0.
    ratios = y[valid]/x[valid]
    order = ratios.argsort()
    weight = abs(x[valid])[order].cumsum()
    return ratios[order[np.searchsorted(weight, weight[-1]/2-1e-10)]]


class Trial:
    def __init__(self):
        (self.keys, self.z, self.n, self.names, self.obs, self.base,
         self.corr, self.sigma) = m.grid()
        self.D, self.U, self.sites = m.system(self.keys)
        self.y = self.D @ (self.obs-self.base)
        self.shapes = mechanisms(self.z,self.n)
        np.testing.assert_allclose(self.shapes['parabolic']*.75*f.fill.XI,
                                   self.corr['constant'],atol=1e-9)
        self.x = {k:self.D@v for k,v in {**self.corr, **self.shapes}.items()}
        self.x = {k:np.where(abs(x)<1e-9,0.,x) for k,x in self.x.items()}
        self.bad = (self.z==self.n) | (np.isin(self.z,[48,50,52]) & np.isin(self.n,[80,82,84]))
        self.primary = (self.sites[:,2]==2) & ~self.D[:,self.bad].any(axis=1)
        assert self.primary.sum()==357
        low, high = self.sites[:,0]-self.sites[:,2], self.sites[:,0]+self.sites[:,2]
        self.fold = np.empty(len(self.sites),int)
        self.safe = []
        for j,(a,b) in enumerate(BANDS):
            self.fold[(self.sites[:,0]>=a)&(self.sites[:,0]<=b)] = j
            self.safe.append((high<a-2)|(low>b+2))
        self.near = np.isin(self.sites[:,:2], 2*f.fill.P[1:]).any(axis=1)

    def fit(self, train):
        return {k:coefficient(self.y[train], x[train]) if k in self.shapes else 1.
                for k,x in self.x.items()}

    def support(self, rows):
        return set(self.z[self.D[rows].any(axis=0)])

    def select(self, j):
        # Only training residuals enter fitting or selection.
        train = self.primary & self.safe[j]
        scores = {k:0. for k in self.x}
        a,b = BANDS[j]
        assert not (self.support(train) & set(range(a-2,b+3)))
        for h in range(len(BANDS)):
            valid = train & (self.fold==h)
            if not valid.any():
                continue
            inner = train & self.safe[h]
            assert inner.any() and not (self.support(inner) & self.support(valid))
            coef = self.fit(inner)
            for k,x in self.x.items():
                scores[k] += abs(self.y[valid]-coef[k]*x[valid]).sum()/train.sum()
        # Ties within numerical precision favor the earlier, fixed control.
        choice = min(scores,key=lambda k:round(scores[k],10))
        return choice, self.fit(train), scores, train


def support_check(t):
    # Diagnostic after scoring. The six-point difference of two prefixes
    # is the difference of two individual kernel entries.
    idx = np.arange(64)
    powers = 4**np.arange(3)
    digit = (idx[:,None]//powers)%4
    rot = ((digit%3+1)*(digit>0))@powers
    def orbit(i,j):
        i,j = i%64,j%64
        return ((i==j).astype(int)+(rot[i]==j)+(rot[rot[i]]==j))/3
    p,q = (t.sites[:400,:2]//2).T
    difference = orbit(p,q-1)-orbit(p-1,q)
    np.testing.assert_allclose(t.x['ledger'][:400],difference,atol=1e-10)
    assert np.allclose(t.x['grade1']+t.x['grade2']+t.x['grade3'],t.x['ledger'])
    out = {}
    methods = {k:(v!=0) for k,v in t.x.items()}
    methods['any_grade'] = np.logical_or.reduce([methods['grade'+str(j)] for j in (1,2,3)])
    for k,active in methods.items():
        out[k] = dict(active=sum(active&t.primary),
                      floor_MAE=abs(t.y[t.primary & ~active]).sum()/t.primary.sum())
    return out


def run():
    t = Trial()
    y = t.y
    predicted = {k:np.zeros_like(y) for k in [*t.x,'selected']}
    models, fits, bands = [], [], []
    wins = 0
    for j,(lo,hi) in enumerate(BANDS):
        chosen, coef, inner, train = t.select(j)
        test = t.fold==j
        main = t.primary & test
        assert not (t.support(train) & t.support(main))
        models.append(chosen)
        for k,x in t.x.items():
            predicted[k][test] = coef[k]*x[test]
            fits.append(dict(lower_Z=lo,upper_Z=hi,model=k,coefficient=coef[k],
                        inner_MAE=inner[k],selected=int(k==chosen),
                        training_rows=train.sum(),nonzero_rows=sum(train & (x!=0))))
        predicted['selected'][test] = predicted[chosen][test]
        mae = {k:abs(x[main]-y[main]).mean() for k,x in predicted.items()}
        wins += int(mae['selected']<min(mae['constant'],mae['zero'])-1e-10)
        bands.append(dict(lower_Z=lo,upper_Z=hi,train=train.sum(),test=main.sum(),
                          choice=chosen,**mae))
    f.write(HERE/'bands.csv',bands)
    f.write(HERE/'fits.csv',fits)
    rows = [dict(Z=z,N=n,width=w,transfer=int(t.primary[i]),closure=int(t.near[i]),
                 observed_residual=y[i],choice=models[t.fold[i]],
                 **{k:x[i] for k,x in predicted.items()}) for i,(z,n,w) in enumerate(t.sites)]
    f.write(HERE/'contrasts.csv',rows)
    masks = dict(primary=t.primary, closure=t.primary&t.near, interior=t.primary&~t.near,
                 excluded=(t.sites[:,2]==2)&~t.primary,wide=t.sites[:,2]>2)
    result = {g:dict(count=mask.sum(),MAE={k:abs(x[mask]-y[mask]).mean()
                           for k,x in predicted.items()}) for g,mask in masks.items()}
    pooled = result['primary']['MAE']
    passed = wins > len(BANDS)/2 and pooled['selected'] < min(pooled['zero'],pooled['constant'])-1e-10
    f.record(HERE,dict(scores=result,wins=wins,passed=passed,choices=models, support=support_check(t)))
    print(f.clean(result['primary']),wins,models)


if __name__ == '__main__':
    run()
