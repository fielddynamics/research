"""Test 53. Reproduce 100,000 consecutive complete octal-pi periods."""
import argparse
import csv
from hashlib import sha256
from itertools import islice
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

import numpy as np

ROOT = Path(__file__).resolve().parent
LAB = ROOT.parent
sys.path.insert(0, str(LAB / 'test-52-midpoint-controls'))
import verify_midpoints as old
from mpfr_digits import digits

N = 100_000
FRACTIONAL = 31_000_000
COLUMNS = ['period','start','end','length','step16','mid','step48','step63',
           'last_wait','active','last_lower','last_upper','sum_distinct']
if not __debug__:
    raise RuntimeError('Verification requires assertions.')


def certified_prefix(recheck):
    # If a previously computed prefix is supplied, still check its full digest.
    cache = os.getenv('GFD_PI_PREFIX')
    data = Path(cache).read_bytes() if cache else digits(FRACTIONAL)
    assert len(data)==FRACTIONAL+1 and data[:1]==b'3'
    if recheck:
        with tempfile.TemporaryDirectory() as tmp:
            binpath = Path(tmp)/'pi_check'
            subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'chudnovsky.cpp'),
                            '-lgmpxx','-lgmp','-o',str(binpath)],check=True)
            independent = subprocess.check_output([str(binpath),str(FRACTIONAL)])
            assert independent==data
    assert data.startswith(old.pi_digits().encode('ascii'))
    assert sha256(data).hexdigest() == '05f38d9a9bce666dc08575204a61e074fbd0bf6cf4036926c6437095abf500b1'
    return data


def random_digits():
    rng = np.random.Generator(np.random.PCG64(4817))
    # Same byte order, dtype, seed and block size as Test 52.
    return b''.join(rng.integers(0,8,size=262144,dtype=np.uint8).tobytes()
                    for _ in range(1+FRACTIONAL//262144))


def scan(stream,support):
    # Implementation A is the unchanged, online Test 52 bit-mask recurrence.
    first = list(islice(old.periods(stream,support),N))
    assert len(first)==N
    # Implementation B computes the entire vertex path independently.
    # Overflow modulo 256 in uint8 does not affect the three low bits.
    v = np.empty(len(stream)+1,dtype=np.uint8)
    v[0]=3
    v[1:]=np.frombuffer(stream,dtype=np.uint8)
    assert int(v.max())<=7
    np.cumsum(v,dtype=np.uint8,out=v)
    v &= 7
    pairs = (8*v[:-1]+v[1:]).tobytes()
    # Rebuild the support independently from the paired-bit rule of Test 48.
    active=set()
    for key in range(64):
        x,y = divmod(key,8)
        a,b,c = (2*((x>>i)&1)+((y>>i)&1) for i in [2,1,0])
        if a and b and a!=b and c in (a,b):
            active.add(key)
    assert sum(1<<k for k in active)==support
    records=[]
    start=0
    for j,(mid,end,count) in enumerate(first,1):
        # Tuple of unique ordered pairs, in first-arrival order. If the
        # last pair appeared earlier, this period would not be minimal.
        segment=pairs[start:end]
        order=list(dict.fromkeys(segment))
        assert len(order)==64 and segment.index(segment[-1])==len(segment)-1
        arrivals=[start+1+segment.index(k) for k in order]
        assert arrivals[31]==mid and len(active.intersection(order[:32]))==count
        # Each discovery contributes 1 to the cumulative count through end.
        integral=64*(end+1)-sum(arrivals)
        records.append((j,start+1,end,end-start,arrivals[15],mid,arrivals[47],
                        arrivals[62],end-arrivals[62],count,*divmod(segment[-1],8),integral))
        start=end
    assert start==sum(row[3] for row in records)
    return np.asarray(records,dtype=np.int64)


def describe(rows):
    length=rows[:,3]
    active=rows[:,9]
    a,b,c=active[:len(active)//3*3].reshape(-1,3).T
    return dict(periods=len(rows),transitions=int(length.sum()),
                mean_length=round(float(length.mean()),6),median_length=float(np.median(length)),
                min_length=int(length.min()),max_length=int(length.max()),
                shortest_period=int(rows[length.argmin(),0]),longest_period=int(rows[length.argmax(),0]),
                mean_active=round(float(active.mean()),8),
                mean_last_wait=round(float(rows[:,8].mean()),6),
                mean_mu_per_transition=round(float(rows[:,12].sum()/(64*length.sum())),9),
                triples=int(len(a)),exact345=int(((a==3)&(b==4)&(c==5)).sum()),
                ascending_unit=int(((a+1==b)&(b+1==c)).sum()),
                ascending=int(((a<b)&(b<c)).sum()))


def run(args):
    prefix=certified_prefix(args.independent)
    support=sum(1 << (8*int(r['lower'])+int(r['upper'])) for r in
                old.table(LAB/'test-48-mode-routing/modes.csv')
                if r['mode']=='responsive' and int(r['integer']))
    pi=scan(bytes(x-48 for x in prefix[1:]),support)
    prev=old.table(LAB/'test-52-midpoint-controls/continuation.csv')
    assert len(prev)==93
    assert pi[:93,[0,5,2,9]].tolist()==[[int(r[k]) for k in ('period','mid','end','active')] for r in prev]
    random=scan(random_digits(),support)
    used=int(pi[-1,2])
    report=dict(fractional_generated=FRACTIONAL,sha256_with_integer=sha256(prefix).hexdigest(),
                sha256_consumed_fractional=sha256(prefix[1:used+1]).hexdigest(),
                pi=describe(pi),control=describe(random),
                pi_after_93=describe(pi[93:]),control_after_93=describe(random[93:]))
    print(json.dumps(report,indent=2),flush=True)
    (ROOT/'results.json').write_text(json.dumps(report,indent=2)+'\n')
    with (ROOT/'pi-periods.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(COLUMNS)
        w.writerows(pi.tolist())
    with (ROOT/'distribution.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['active','pi','control'])
        w.writerows(zip(range(13),np.bincount(pi[:,9],minlength=13),np.bincount(random[:,9],minlength=13)))
    if args.plot:
        plot(pi,random,report)

def plot(pi,control,report):
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle
    from matplotlib.ticker import PercentFormatter
    ink,gray,teal,blue='#102c45','#466374','#00756a','#465baf'
    fig=plt.figure(figsize=(9.6,11.8))
    def text(x,y,s,sz=11,c=ink,b=False,align='left'):
        fig.text(x,y,s,fontsize=sz,color=c,va='center',ha=align,weight='bold' if b else 'normal')
    def band(y,height):
        fig.add_artist(Rectangle((.065,y),.87,height,color='#eef4f6',zorder=-1))
    def axes(x,y,w,h):
        ax=fig.add_axes([x,y,w,h])
        ax.set_axisbelow(True)
        ax.grid(axis='y',color='#dce6e9')
        ax.tick_params(length=0,pad=6,labelcolor=gray,labelsize=9)
        ax.yaxis.set_major_formatter(PercentFormatter(xmax=1,decimals=0))
        for spine in ax.spines.values():
            spine.set_visible(False)
        return ax
    a,b=report['pi'],report['control']
    text(.065,.956,'FIELD DYNAMICS     /     NUCLEAR SHELL CLOSURE LAB                                       TEST  53',10,teal,True)
    text(.065,.906,'100,000 complete periods of the π walk',23,ink,True)
    text(.065,.864,'Each period ends when the octal walk has visited all 64 ordered pairs of trigrams.',11,gray)
    band(.753,.079)
    for x,k,v in [(.085,'π transitions',f"{a['transitions']:,}"),(.405,'Median length',str(a['median_length']).split('.')[0]),
                  (.675,'Shortest to longest',f"{a['min_length']} to {a['max_length']:,}")]:
        text(x,.809,k,10,gray,True)
        text(x,.777,v,16,teal,True)
    text(.065,.709,'How closely do the two walks agree?',15,ink,True)
    text(.066,.676,'Octal digits of π',11,teal,True)
    text(.31,.676,'Seeded random digits',11,blue,True)
    text(.93,.676,'100,000 periods each',10,gray,False,'right')
    left=axes(.118,.46,.345,.17)
    right=axes(.577,.46,.347,.17)
    for data,c,ls,off in [(pi,teal,'-',-.19),(control,blue,'--',.19)]:
        lengths,edges=np.histogram(data[:,3],bins=np.arange(100,1101,25))
        left.plot((edges[1:]+edges[:-1])/2,lengths/N,ls=ls,color=c,lw=2)
        right.bar(np.arange(13)+off,np.bincount(data[:,9],minlength=13)/N,width=.37,color=c)
    left.set(xlim=(95,1100),xticks=[100,300,500,700,900,1100],ylim=(0,.16))
    right.set(xticks=range(0,13,2),xlim=(-.65,12.65),ylim=(0,.25))
    text(.29,.415,'Period length in steps • bins of 25',10,gray,False,'center')
    text(.75,.415,'Active addresses at the midpoint',10,gray,False,'center')
    text(.066,.372,'The midpoint is the 32nd distinct pair. We count how many of those pairs lie in the 12 addresses',10,gray)
    text(.066,.352,'of the responsive mode from Test 48. The percentages above use all periods in each sample.',10,gray)
    for x,s in [(.067,'Measure'),(.708,'π'),(.92,'Control')]:
        text(x,.309,s,11,ink,True,'left' if x<.2 else 'right')
    for i,(lab,key,fmt) in enumerate([('Mean length in steps','mean_length',',.3f'),
                                      ('Mean active addresses','mean_active',',.5f'),
                                      ('Mean wait for the last pair','mean_last_wait',',.3f'),
                                      ('3, 4, 5 in 33,333 disjoint triples','exact345',',d')]):
        y=.275-i*.032
        if i%2==0:
            band(y-.014,.028)
        text(.072,y,lab,10.6)
        for x,stats,c in [(.708,a,teal),(.92,b,blue)]:
            text(x,y,format(stats[key],fmt),11,c,True,'right')
    text(.066,.129,'Verification',11,teal,True)
    text(.066,.099,'MPFR and an integer Chudnovsky calculation agreed on 31 million fractional octal digits.',10.4)
    text(.066,.075,'Two scans confirmed every endpoint and midpoint. All 93 earlier records matched.',10.4)
    text(.066,.037,'The comparison describes a finite sequence. It establishes no nuclear energy scale or proof of π normality.',9,gray)
    for ext in ('png','pdf'):
        fig.savefig(ROOT/('pi-100k.'+ext),dpi=180)
    plt.close(fig)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--independent',action='store_true',help='Also rebuild the integer enclosure with GMP.')
    parser.add_argument('--plot',action='store_true')
    run(parser.parse_args())
