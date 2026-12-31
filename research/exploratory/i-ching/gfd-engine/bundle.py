"""Bundle into an offline file containing no external dependencies."""
from pathlib import Path
root=Path(__file__).parent.resolve()
html=(root/'index.html').read_text(encoding='utf-8')
html=html.replace('<link rel="stylesheet" href="style.css">','<style>\n'+(root/'style.css').read_text(encoding='utf-8')+'\n</style>')
for f in ('engine.js','render.js','diagnostics.js','interface_view.js','timeline.js','mass.js','probe.js','fields.js','spectral.js','memory.js','circulation.js','inertia.js','autonomy.js','feedback.js','reduction.js','effective.js','quotient.js','folded.js','core_lab.js','core_clock.js','native_flow.js','native_lab.js','action.js','action_lab.js','gravity_pole.js','selection.js','selection_lab.js','source.js','source_lab.js','packet.js','range_study.js','range_lab.js','collective.js','collective_data.js','collective_lab.js','geometry16.js','geometry16_data.js','geometry16_lab.js','persistent_data.js','persistent.js','persistent_lab.js','closure18.js','clock18_data.js','clock18_lab.js','records19_data.js','records19.js','records19_lab.js','hold20_data.js','hold20.js','hold20_lab.js','tree21_data.js','tree21.js','tree21_lab.js','square22_data.js','square22.js','square22_lab.js','child24_data.js','child24.js','child24_lab.js','core25_data.js','core25.js','core25_lab.js','transmission27_data.js','transmission27.js','transmission27_lab.js','det28_data.js','det28.js','det28_lab.js','closure29.js','closure29_lab.js','experiments.js','app.js','research.js'):
    tag='<script data-compute>' if f in ('engine.js','mass.js','probe.js','fields.js','memory.js','circulation.js','inertia.js','autonomy.js','feedback.js','reduction.js','effective.js','quotient.js','folded.js','core_lab.js','core_clock.js','native_flow.js','native_lab.js','action.js','action_lab.js','gravity_pole.js','selection.js','selection_lab.js','source.js','source_lab.js','packet.js','range_study.js','range_lab.js','collective.js','collective_data.js','collective_lab.js','geometry16.js','geometry16_data.js','geometry16_lab.js','persistent_data.js','persistent.js','persistent_lab.js','closure18.js','clock18_data.js','clock18_lab.js','records19_data.js','records19.js','records19_lab.js','hold20_data.js','hold20.js','hold20_lab.js','tree21_data.js','tree21.js','tree21_lab.js','square22_data.js','square22.js','square22_lab.js','child24_data.js','child24.js','child24_lab.js','core25_data.js','core25.js','core25_lab.js','transmission27_data.js','transmission27.js','transmission27_lab.js','det28_data.js','det28.js','det28_lab.js','closure29.js','closure29_lab.js','experiments.js','spectral.js') else '<script>'
    html=html.replace(f'<script src="{f}"></script>',tag+'\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert html.count('<!DOCTYPE html>')==1 and '<script src=' not in html
assert '<link rel="stylesheet"' not in html


# A standalone companion for the signed-shell derivation.
bridge=(root/'bridge.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','bridge_pair.js'):
    bridge=bridge.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in bridge
(root/'GFD-Unification.html').write_text(bridge, encoding='utf-8')

notebook=(root/'octahedron.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','core_lab.js','core_clock.js','octahedron.js'):
    notebook=notebook.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in notebook
(root/'GFD-Octahedron.html').write_text(notebook,encoding='utf-8')

vertex=(root/'vertex.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','core_lab.js','core_clock.js','vertex.js'):
    vertex=vertex.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in vertex
(root/'GFD-Vertex-Read.html').write_text(vertex,encoding='utf-8')

native=(root/'native.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','core_lab.js','core_clock.js','native_flow.js','native_trial.js','native_view.js'):
    native=native.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in native
(root/'GFD-Native-Clock.html').write_text(native,encoding='utf-8')

action=(root/'action.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','action.js','action_view.js'):
    action=action.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in action
(root/'GFD-Action.html').write_text(action,encoding='utf-8')

vortex=(root/'vortex.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','action.js','mass.js','probe.js','gravity_pole.js','selection.js','vortex_view.js'):
    vortex=vortex.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in vortex
(root/'GFD-Vortex.html').write_text(vortex,encoding='utf-8')

source=(root/'source.html').read_text(encoding='utf-8')
for f in ('engine.js','memory.js','circulation.js','mass.js','source.js','source_view.js'):
    source=source.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text(encoding='utf-8')+'\n</script>')
assert '<script src=' not in source
(root/'GFD-Source.html').write_text(source,encoding='utf-8')

spatial=(root/'range.html').read_text()
for f in ('engine.js','mass.js','probe.js','memory.js','circulation.js','source.js','packet.js','range_study.js','range_view.js'):
    tag='<script>' if f=='range_view.js' else '<script data-solver>'
    spatial=spatial.replace(f'<script src="{f}"></script>',tag+'\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in spatial
(root/'GFD-Range.html').write_text(spatial, encoding='utf-8')

collective=(root/'collective.html').read_text()
for f in ('engine.js','mass.js','collective.js','collective_data.js','collective_view.js'):
    collective=collective.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in collective
(root/'GFD-Collective.html').write_text(collective, encoding='utf-8')

geometry=(root/'geometry16.html').read_text()
for f in ('engine.js','mass.js','collective.js','geometry16.js','geometry16_data.js','geometry16_view.js'):
    geometry=geometry.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in geometry
(root/'GFD-Geometry.html').write_text(geometry, encoding='utf-8')

persistent=(root/'persistent.html').read_text()
for f in ('engine.js','mass.js','persistent_data.js','persistent.js','persistent_view.js'):
    persistent=persistent.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in persistent
(root/'GFD-Persistent.html').write_text(persistent, encoding='utf-8')

clock18=(root/'clock18.html').read_text()
for f in ('engine.js','closure18.js','clock18_data.js','orientation18.js','clock18_view.js'):
    clock18=clock18.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in clock18
(root/'GFD-Clocks.html').write_text(clock18, encoding='utf-8')

records=(root/'records19.html').read_text()
for f in ('engine.js','records19_data.js','records19.js','junction19_data.js','junction19_large.js','records19_view.js'):
    records=records.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in records
(root/'GFD-Records.html').write_text(records,encoding='utf-8')

hold=(root/'hold20.html').read_text()
for f in ('hold20_data.js','hold20_view.js'):
    hold=hold.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in hold
(root/'GFD-Retention.html').write_text(hold,encoding='utf-8')

relay=(root/'relay21.html').read_text()
for f in ('tree21_data.js','team21_data.js','current21_data.js','relay21_view.js'):
    relay=relay.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in relay
(root/'GFD-Relay.html').write_text(relay,encoding='utf-8')

square=(root/'square22.html').read_text()
for f in ('square22_data.js','timing22_data.js','square22_view.js'):
    square=square.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in square
(root/'GFD-Square.html').write_text(square,encoding='utf-8')

aqual=(root/'study23.html').read_text()
for f in ('study23_data.js','study23_view.js'):
    aqual=aqual.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in aqual
(root/'GFD-AQUAL.html').write_text(aqual,encoding='utf-8')

child=(root/'child24.html').read_text()
for f in ('child24_data.js','team24_data.js','child24_view.js'):
    child=child.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in child
(root/'GFD-Children.html').write_text(child,encoding='utf-8')

hourglass=(root/'core25.html').read_text()
for f in ('core25_data.js','team25_data.js','core25_view.js'):
    hourglass=hourglass.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in hourglass
(root/'GFD-Hourglass.html').write_text(hourglass,encoding='utf-8')

transmission=(root/'transmission27.html').read_text()
for f in ('transmission27_data.js','team27_data.js','transmission27_view.js'):
    transmission=transmission.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in transmission
(root/'GFD-Transmission.html').write_text(transmission,encoding='utf-8')

det=(root/'det28.html').read_text()
for f in ('det28_data.js','team28_data.js','det28_view.js'):
    det=det.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in det
(root/'GFD-Determinant.html').write_text(det,encoding='utf-8')

closure=(root/'closure29.html').read_text()
for f in ('engine.js','mass.js','closure29.js','team29_data.js','closure29_view.js'):
    closure=closure.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in closure
(root/'GFD-Field-Closure.html').write_text(closure,encoding='utf-8')

monitor=(root/'observe30.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','observe30_view.js'):
    monitor=monitor.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in monitor
(root/'GFD-Monitor.html').write_text(monitor,encoding='utf-8')

axial=(root/'core31.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','stationary31.js','observe31.js','core31_view.js'):
    axial=axial.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in axial
(root/'GFD-Core-Lab.html').write_text(axial,encoding='utf-8')

from html import escape
classic_lab=(root/'register36.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','observe31.js','walk32.js','lapse33.js','time33.js','sectors34.js','register36.js','register36_view.js'):
    classic_lab=classic_lab.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in classic_lab
(root/'GFD-Cuo-Zong.html').write_text(classic_lab,encoding='utf-8')
html=html.replace('<dialog id="axialLab"', '<template id="classicSource">'+escape(classic_lab)+'</template>\n<dialog id="axialLab"')
triad_lab=(root/'triad35.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','observe31.js','walk32.js','lapse33.js','time33.js','sectors34.js','range_study.js','cluster35.js','triad35.js','bench35.js','triad35_view.js'):
    triad_lab=triad_lab.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in triad_lab
(root/'GFD-Triad.html').write_text(triad_lab,encoding='utf-8')
html=html.replace('<dialog id="axialLab"', '<template id="triadSource">'+escape(triad_lab)+'</template>\n<dialog id="axialLab"')
sector_lab=(root/'sectors34.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','observe31.js','walk32.js','lapse33.js','time33.js','sectors34.js','bench34.js','sectors34_view.js'):
    sector_lab=sector_lab.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in sector_lab
(root/'GFD-Sectors.html').write_text(sector_lab,encoding='utf-8')
html=html.replace('<dialog id="axialLab"', '<template id="sectorsSource">'+escape(sector_lab)+'</template>\n<dialog id="axialLab"')
time_lab=(root/'time33.html').read_text()
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','observe31.js','walk32.js','lapse33.js','time33.js','bench33.js','time33_view.js'):
    time_lab=time_lab.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in time_lab
(root/'GFD-TIME-Lab.html').write_text(time_lab,encoding='utf-8')
html=html.replace('<dialog id="axialLab"', '<template id="timeSource">'+escape(time_lab)+'</template>\n<dialog id="axialLab"')
html=html.replace('<dialog id="axialLab"', '<template id="axialSource">'+escape(axial)+'</template>\n<dialog id="axialLab"')
(root/'Hadamard-Field-Lab.html').write_text(html,encoding='utf-8')

walk=(root/'walk32.html').read_text()
import json
assert json.loads((root/'pi32.json').read_text())['digits'] in walk
for f in ('engine.js','closure29.js','surface30.js','observe30.js','core31.js','observe31.js','walk32.js','walk32_view.js'):
    walk=walk.replace(f'<script src="{f}"></script>', '<script>\n'+(root/f).read_text()+'\n</script>')
assert '<script src=' not in walk
(root/'GFD-Octal-Walk.html').write_text(walk,encoding='utf-8')
