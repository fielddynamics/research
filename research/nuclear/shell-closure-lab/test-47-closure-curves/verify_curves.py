"""Certified octal walk and three distinct full-coverage periods."""
from fractions import Fraction as F
from itertools import permutations
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent/'test-45-hexagram-return'))
from verify_return import save, word

if not __debug__:
    raise RuntimeError("Run without -O to check identities.")


def octal_pi(n=900):
    # First omitted BBP term and geometric tail give a rational enclosure.
    terms = n * 3 // 4 + 10
    lo = sum((4*F(1,8*k+1)-2*F(1,8*k+4)-F(1,8*k+5)-F(1,8*k+6))
             / 16**k for k in range(terms))
    hi = lo + F(64,15*(8*terms+1)*16**terms)
    assert int(lo*8**n) == int(hi*8**n)
    return format(int(lo*8**n), 'o')


def walk():
    digits = octal_pi()
    prev = int(digits[0])
    rows, periods = [], []
    for period in range(1,4):
        start = len(rows)
        seen = [set() for _ in range(3)]
        visits = []
        while len(seen[2]) < 64:
            t = len(rows)+1
            digit = int(digits[t])
            nxt = (prev + digit) % 8
            address = word((prev,nxt))
            new = address not in seen[2]
            for depth,bank in enumerate(seen,1):
                bank.add(address[:depth])
            a,b,h = map(len,seen)
            mu = F(h,64)
            s = 2*mu-1
            assert 17+4*s == 13+8*mu
            row = dict(period=period,step=t,local=t-start,digit=digit,
                       lower=prev,upper=nxt,cell=''.join(map(str,address)),
                       new=int(new),faces=a,channels=b,cells=h,
                       mu=float(mu),s=float(s),coupling=float(17+4*s))
            rows.append(row)
            visits.append(row)
            prev = nxt
        def first(name,k):
            return next(r['step'] for r in visits if r[name]==k)
        periods.append(dict(period=period,start_anchor=start,transitions=len(visits),
                            face_end=first('faces',4),channel_end=first('channels',16),
                            midpoint=first('cells',32),last_wait=visits[-1]['step']-first('cells',63),
                            end=visits[-1]['step'],final_cell=visits[-1]['cell']))
    return rows,periods


def run():
    rows,periods = walk()
    assert [r['end'] for r in periods] == [332,635,885]
    assert [r['midpoint'] for r in periods] == [54,374,681]
    assignments = []
    for order in permutations(['face_end','channel_end','end']):
        early = [p['end']-p[key] for p,key in zip(periods,order)]
        assignments.append(dict(order=' '.join(k.split('_')[0] if k!='end' else 'cell' for k in order),
                                early1=early[0],early2=early[1],early3=early[2],
                                exact=sum(t==0 for t in early)))
    assert max(a['exact'] for a in assignments)==1
    weights = []
    for p in periods:
        these = [r for r in rows if r['period']==p['period']]
        for key,subset in [('all',these),('discoveries',[r for r in these if r['new']])]:
            u = [F(r['cells'],64) for r in subset]
            mean = sum(u)/len(u)
            second = sum(x*x for x in u)/len(u)
            if key=='discoveries':
                assert mean==F(65,128) and second==F(65*129,6*64**2)
            weights.append(dict(period=p['period'],sampling=key,count=len(u),
                                mean_mu=float(mean),mean_mu_squared=float(second),
                                mean_s_squared=float(4*second-4*mean+1)))
    save(HERE/'weights.csv',weights)
    save(HERE/'curves.csv',rows)
    save(HERE/'periods.csv',periods)
    save(HERE/'assignments.csv',assignments)
    for p in periods:
        print(p)


if __name__=='__main__':
    run()
