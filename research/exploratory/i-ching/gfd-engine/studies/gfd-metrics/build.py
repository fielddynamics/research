import json, csv
from pathlib import Path
root=Path(__file__).resolve().parent
def read(name):
    with (root/(name+'.csv')).open() as f:return list(csv.DictReader(f))
data={k:read(k) for k in ['controls','cuts','line','loops','launch','directions','coupling']}
out=(root/'template.html').read_text().replace('/*ENGINE*/',(root/'engine.js').read_text()).replace('/*DATA*/',json.dumps(data,separators=(',',':')))
(root/'GFD-Metrics.html').write_text(out)
