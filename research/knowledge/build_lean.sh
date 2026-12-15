#!/usr/bin/env bash
# Run at the repository root with the pinned Lean binaries on PATH.
set -euo pipefail
root=$PWD
stage=$(mktemp -d)
printf 'Lean build and logs in %s\n' "$stage"
cd proofs/forced-tetrahedral-frame/lean
lake exe cache get
paths=$(lake env printenv LEAN_PATH)
export LEAN_PATH="$stage:$paths"
cd "$root"
cp proofs/*/lean/*.lean "$stage/"
python - <<'PY' > "$stage/order"
import json
from graphlib import TopologicalSorter
from pathlib import Path
graph = {n['lean_module']: n['lean_imports']
         for n in json.load(open('proofs/dag_manifest.json'))['nodes'] if n.get('lean')}
graph['TetrahedralAngle'] = ['ForcedTetrahedralFrame']
assert set(graph) == {f.stem for f in Path('proofs').glob('*/lean/*.lean')}
print(*TopologicalSorter(graph).static_order(),sep='\n')
PY
(
    cd "$stage"
    while read -r mod; do
        lean -j2 -o "$mod.olean" "$mod.lean" | tee "$mod.log"
    done <order
)
lean research/knowledge/Export.lean > "$stage/raw.jsonl"
python research/knowledge/formal.py "$stage/raw.jsonl"
