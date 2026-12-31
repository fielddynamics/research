"""Build the bundle and run the reproducible release checks from the source folder."""
import argparse
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--research', type=Path, help='Trusted fielddynamics/research checkout')
parser.add_argument('--browser', action='store_true', help='Also run Playwright with Chromium')
args = parser.parse_args()
os.environ['OPENBLAS_NUM_THREADS'] = '1'

def run(*command):
    subprocess.run(command, cwd=root, check=True)

if not __debug__:
    raise SystemExit('Run with assertions enabled')
py = [sys.executable, '-B']
print('Building offline app and running solver, renderer and integration tests', flush=True)
run(*py, 'bundle.py')
run(*py,'audit36.py')
run('node','audit36.js')
run('node','audit35.js','--tracks')
run(*py,'audit35.py')
run('node','audit34.js','--tracks')
for name in ('gate34','cycle34','weights34','gravity34'):
    run(*py, name+'.py')
run('node','audit33.js')
run(*py,'tangent33.py')
run(*py, 'pascal32.py', '--check')
run('node', 'walk32_test.js')
for name in ('transfer31','void31','paper31','force31'):
    run(*py, name+'.py')
for name in ('core31_test','throat31','pair31'):
    run('node', name+'.js')
run(*py, 'window31.py')
run('node', 'convergence31.js')
run(*py, 'closure29_data.py')
run(*py, 'team29_data.py')
run('node', 'closure29_test.js')
run('node', 'observe30_test.js')
run('node', 'window30.js')
run(*py, 'det28_data.py')
run(*py, 'team28_data.py')
run('node', 'det28_test.js')
run(*py, 'transmission27_data.py')
run(*py, 'team27_data.py')
run('node', 'transmission27_test.js')
run(*py, 'study23.py')
run(*py, 'child24_data.py')
run(*py, 'team24_data.py')
run(*py, 'core25_data.py')
run(*py, 'team25_data.py')
run('node', 'core25_test.js')
run('node', 'child24_test.js', '--full')
for test in ['test.js', 'solver_test.js', 'renderer_test.js', 'interface_test.js', 'interface_view_test.js', 'integration_test.js']:
    run('node', test)
run('node', 'simulate.js', '--check')
for test in ['probe_test.js','fields_test.js','autonomy_test.js','feedback_test.js','quotient_test.js','effective_test.js','bridge_pair.js','folded_test.js','core_ports.js','native_test.js','action_test.js','selection_test.js','source_test.js','range_test.js','packet_test.js','collective_test.js','geometry16_test.js','persistent_test.js','clock18_test.js','records19_test.js']:
    run('node',test)
run('node','hold20_test.js','--full')
run('node','tree21_test.js','--full')
run('node','square22_test.js','--full')
run('node','experiments.js','--check')
for test in ['ranks.py','reduction_audit.py','contact_audit.py','mass_audit.py','probe_audit.py','inertia.py','feedback.py','spectral.py']:
    run(*py,test)
for test in ['trigram_bridge.py', 'contact_frame.py', 'sharp_bound.py', 'bridge_controls.py']:
    run(*py, test)
for test in ['folded.py','child_depth.py','signed_suffix.py','port_spectrum.py',
             'folded_transport.py','folded_star.py','folded_nonlinear.py','lineage.py','core_read.py','line_orbits.py','bbp_filter.py',
             'mirror_test.py','pole_audit.py','core_dynamics.py','core_team.py','core_chain.py',
             'seven_read.py','octal_traffic.py','exposure.py','chain_phase.py',
             'port_read.py','orbit_engine.py','vertex_read.py',
             'native_lines.py','adjacency_audit.py','native_clock.py','clock_audit.py',
             'native_walk.py','event_occupancy.py','stationary.py','ground.py',
             'transfer_opt.py','action_audit.py','route_action.py','exchange_ports.py',
             'swing.py','swing_review.py','receiver_score.py','response_law.py','gravity_pole.py','swirl.py',
             'vortex_energy.py','rectify.py','registration.py','spatial_source.py','norm_audit.py','line_gate.py','shell_read.py',
             'potential.py','lattice_scale.py','equivalence.py','change_test.py','collective_read.py','scalar_moments.py',
             'energy_register.py','phase_algebra.py','massless.py','metric_test.py','acoustic.py',
             'wide_packet.py','gravity_units.py','collective_data.py',
             'time16.py','dual16.py','vacancy16.py','acoustic_geometry.py','metric16.py',
             'invariant16.py','phase_projection.py','equalize16.py','geometry16_data.py',
             'trapping17.py','localized17.py','vortex17.py','pattern17.py','modes17.py','energy17.py',
             'directions17.py','scale17.py','probe17.py','cycles17.py','persistent_data.py',
             'ticks18.py','work18.py','throat18.py','dualclock18.py','open18.py',
             'lapse18.py','orientation18.py','motion18.py','gravity18.py','clock18_data.py',
             'records19.py','audit19.py']:
    run(*py, test)
option = ['--research', args.research.resolve()] if args.research else []
run(*py,'junction19.py','join')
run(*py,'junction19.py','depth')
run(*py,'hold20_data.py')
for test in ['onset22.py','ports22.py','receiver22.py','ablation22.py','clock22.py','gravity22.py',
             'square22_data.py','timing22_data.py']:
    run(*py,test)
for test in ['tree21_audit.py','read21.py','registration21.py','transport21.py','phase21.py',
             'vortex21.py','clock21.py','gravity21.py','tree21_data.py','currents21.py','team21_data.py']:
    run(*py,test)
run(*py,'linear20.py')
run(*py,'memory_audit.py',*option)
run(*py, 'audit_physics.py', '--gfd64', 'reference/gfd64', *option)
run(*py, 'interface_audit.py')
run(*py, 'transmission.py')
if args.research:
    run(*py, 'compare.py', args.research.resolve())
    run(*py, 'mesh_compare.py', args.research.resolve())
    run(*py, args.research.resolve()/'research/exploratory/i-ching/pascal-synthesis/verify_synthesis.py')
else:
    print('Skipped external research checkout comparisons', flush=True)
if args.browser:
    run(*py,'register36_browser_test.py')
    run(*py, 'triad35_browser_test.py')
    run(*py, 'sectors34_browser_test.py')
    run(*py, 'time33_browser_test.py')
    run(*py, 'walk32_browser_test.py')
    run(*py, 'core31_browser_test.py')
    run(*py, 'axial31_browser_test.py')
    run(*py, 'observe30_browser_test.py')
    run(*py, 'closure29_browser_test.py')
    run(*py, 'browser_test.py')
    run(*py, 'research_browser_test.py')
    run(*py, 'bridge_browser_test.py')
    run(*py, 'octahedron_test.py')
    run(*py, 'vertex_browser_test.py')
    run(*py, 'native_browser_test.py')
    run(*py, 'action_browser_test.py')
    run(*py, 'vortex_browser_test.py')
    run(*py, 'source_browser_test.py')
    run(*py, 'range_browser_test.py')
    run(*py, 'collective_browser_test.py')
    run(*py, 'geometry16_browser_test.py')
    run(*py, 'persistent_browser_test.py')
    run(*py, 'clock18_browser_test.py')
    run(*py, 'records19_browser_test.py')
    run(*py, 'hold20_browser_test.py')
    run(*py, 'relay21_browser_test.py')
    run(*py, 'square22_browser_test.py')
    run(*py, 'study23_browser_test.py')
    run(*py, 'child24_browser_test.py')
    run(*py, 'det28_browser_test.py')
    run(*py, 'transmission27_browser_test.py')
    run(*py, 'core25_browser_test.py')
else:
    print('Skipped Chromium test', flush=True)
print('All requested checks passed')
