"""Test the selected 8.25 read across phase offsets with the same physical edges."""
from tree21 import run
from tree21_audit import swap
from square22 import observe
import numpy as np
import json,sys
from pathlib import Path

def metadata():
    # S-fixed inputs have B223=B332=0 for every offset. S partners reverse the loop.
    words=[i for i in range(16) if i<swap(i,1)]
    assert len(words)==6
    rows=[]
    for angle in range(0,181,15):
        t,z=run(words=words,phase=np.deg2rad(angle),duration=8.35,rtol=3e-11)
        series=observe(t,z[:,0],words)
        turns=np.array(series['turns'])
        odd=np.array([w.bit_count()%2 for w in words])
        ok=(turns!=0)==odd
        count=4+2*ok.sum(axis=1)
        row=dict(angle=angle,correct=int(count[165]),times=count[163:168].tolist(),
                 falsePositive=int(2*np.count_nonzero(~ok[165]&~odd)),margin=series['weakest'][165])
        print(row,flush=True)
        rows.append(row)
    assert rows[0]['correct']==rows[6]['correct']==16
    return rows

if __name__=='__main__':
    result=metadata()
    if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(result))
