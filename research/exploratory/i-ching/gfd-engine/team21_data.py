"""Assemble registration, transport, phase, vortex, clock and gravity diagnostics."""
import json
from importlib import import_module
from tree21_data import freeze,options

if __name__=='__main__':
    args=options()
    data={}
    for key in ('registration','transport','phase','vortex','clock','gravity'):
        name=key+'21'
        obj=json.loads((args.from_runs/(name+'.json')).read_text()) if args.from_runs else import_module(name).metadata()
        data[key]=json.loads(json.dumps(obj,allow_nan=False))
        print('checked',name,flush=True)
    freeze('TeamData21',data,args.write)
