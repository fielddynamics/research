import numpy as np
from pathlib import Path
def read(tag):
    return np.loadtxt(Path(__file__).with_name(tag+'.csv'),delimiter=',',skiprows=1).T
p,m=read('long_plus'),read('long_minus')
np.testing.assert_allclose(p[1:5],m[1:5],atol=1e-10,rtol=0)
np.testing.assert_allclose(p[5:9],-m[5:9],atol=1e-10,rtol=0)
np.testing.assert_allclose(read('plus'),p[:,:400],atol=2e-9,rtol=0)
for tag in ['long_plus','long_minus','long_linear','wide_plus','wide_linear','long_outer','long_incoming_shift']:
    y=read(tag)
    if 'outer' in tag or 'incoming' in tag:
        assert np.nanmax(abs(y[8]))==0 and not y[5].any()
    else:
        assert np.nanmax(abs(y[8]+(-1 if tag=='long_minus' else 1))%3)==0
        assert max(y[2])<1e-24
    print(tag,'peak waist',abs(y[4]).max(),'mean center',y[1].mean())
    for eps in (1e-10,1e-8):
        d=(y[9:].min(axis=0)>eps)*1-(y[9:].max(axis=0)<-eps)*1
        if eps==1e-10:assert np.array_equal(d,y[7])
        ok=(d!=0)
        print('threshold',eps,'forward',sum(d==1),'back',sum(d==-1),'also inward',sum(ok&(y[3]>1e-8)),'also inward and positive waist',sum(ok&(y[3]>1e-8)&(y[4]>1e-8)),'first',min(y[0,ok],default=None))
