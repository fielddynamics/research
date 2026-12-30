"""Compare the proposed phase potential on nested cuts under all three launches."""
import json
import numpy as np
from aqual25 import release
from fall28 import launches


def metadata():
    out={}
    for name,x in launches().items():
        small,large=release(3,x),release(4,x)
        out[name]={}
        for law in ('linear','aqual'):
            f=np.asarray(large[law]['flux'])[:,:3]
            g=np.asarray(small[law]['flux'])[:,:3]
            averages=np.asarray(large[law]['meanFlux'])[:3]
            diff=np.max(abs(f-g))
            if law=="aqual":
                assert f[-1,1]*f[-1,2]<0 and averages[1]*averages[2]<0
                assert small[law]["meanFlux"][1]*small[law]["meanFlux"][2]<0
            assert abs(f[-1,1]-f[-1,2])>10*diff
            out[name][law]=dict(final=f[-1].tolist(),mean=averages.tolist(),
                               boundary=diff,control=large[law]['control']['flux'][:3])
    return out


if __name__=='__main__':
    print(json.dumps(metadata(),indent=2))
