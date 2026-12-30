"""Rebuild the retention study, or package independently checked trajectories."""
import sys,json,tempfile
from pathlib import Path
import numpy as np
from hold20 import run,summarize,flip
from mirror20 import even,frozen,phases
from audit20 import check,parity
import long20,repeat20,pulse20
from clock18_data import compare

def pulses(root,depth):
    (root/f'pulse{depth}.json').write_text(json.dumps(pulse20.sample(depth,str(root))))

def repeat(root):
    obj=dict(native=repeat20.run(str(root)),linear=repeat20.run(str(root),g=0),larger=repeat20.run(str(root),depth=3))
    (root/'repeat.json').write_text(json.dumps(obj))

def generate(root):
    import os
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max_workers=int(os.environ.get('GFD_WORKERS','4'))) as pool:
        tasks={}
        for depth in (4,3):
            for kind in ['pair','single']:
                sub=root/(kind+str(depth))
                sub.mkdir(exist_ok=True)
                tasks[kind,depth]=pool.submit(run,depth,kind,str(sub))
        # All phase, clock and release controls need the captured receiver.
        tasks['pair',4].result()
        pending=[pool.submit(phases,root)]
        pending.extend([pool.submit(pulses,root,4),pool.submit(long20.run,root,4),
                        pool.submit(repeat,root),pool.submit(pulses,root,2)])
        tasks['pair',3].result()
        pending.append(pool.submit(long20.run,root,3))
        for task in tasks.values():
            task.result()
        pending.append(pool.submit(check,root))
        for task in pending:
            task.result()

def data(root):
    out={name:json.loads((root/(name+'.json')).read_text()) for name in ['pulse4','pulse2','linear','repeat','phases']}
    for k in ['pair3','pair4','single3','single4']:
        out[k]={}
        for b in ['capture','free','empty','held']:
            with np.load(root/k/(b+'.npz')) as a:
                obj=summarize(a)
                obj.pop('mid',None)
                if k.startswith('pair'):
                    obj['mixed']=parity(a['q'])
                    obj['mirror']=even(a['q'])
                    obj['frozen']=frozen(a['q'])
                if b=='capture':
                    obj['storedPower']=a['power'][-1]
                    obj['storedEnergy']=a['internal'][-1]
                    obj['storedCost']=a['cost'][-1]
                    if k=='pair4':
                        x=flip(a['q'][-1])
                        out['state']=np.stack([x.T.real,x.T.imag],axis=1)
                for tag in ['power','energy','internal','cost','drive','flow']:
                    obj[tag]=obj[tag].mean(axis=1)
                out[k][b]=obj
        if k.startswith('pair'):
            a=dict(np.load(root/k/'long.npz'))
            a['power']=a['power'].mean(axis=1)
            out[k]['long']=a
            assert min(a['child'])>.02 and a['bound']>.02
    return json.loads(json.dumps(out,allow_nan=False,default=lambda x:x.round(12).tolist()))

def pack(root):
    d=data(root)
    path=Path('hold20_data.js')
    prefix='const HoldData20='
    if '--write' in sys.argv:
        path.write_text(prefix+json.dumps(d,separators=(',',':'))+"\nif(typeof module!=='undefined')module.exports=HoldData20\n")
    compare(d,json.loads(path.read_text().splitlines()[0][len(prefix):]))
    print('PASS retention data')

if __name__=='__main__':
    if '--from-runs' in sys.argv:
        pack(Path(sys.argv[sys.argv.index('--from-runs')+1]))
    else:
        with tempfile.TemporaryDirectory() as directory:
            root=Path(directory)
            generate(root)
            pack(root)
