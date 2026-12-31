# GFD · Hadamard Field Lab v36

Open **Hadamard-Field-Lab.html** from the release in a modern browser. It runs locally and needs no installation or internet connection. From source, open index.html alongside the scripts or run `python bundle.py` to create the standalone file.

The refined model keeps **16 subchannels × 4 faces = 64 addresses**. Two chamber amplitudes at each address plus four Field Origin components give 132 complex amplitudes per cell. The scene editor supports 17 cells and 2,244 amplitudes. The spatial solver extends to 363 cells and 47,916 amplitudes. Time, energy and currents are in dimensionless model units.

Read [MODEL.md](MODEL.md) for equations and the research sources. [AUDIT.md](AUDIT.md) summarizes the evidence, fixes, reproducibility and limits. [PHYSICS.md](PHYSICS.md) and [NUMERICS.md](NUMERICS.md) describe the independent checks.

## Opposition and reversal · Study 36

Open **Experiments → Cuo & Zong** or **GFD-Cuo-Zong.html**. Flip and reverse the six lines, inspect all 21 projective labels and compare register rotation with measured core currents. [Study 36](CLASSICAL36.md) derives the 16 + 5 selection, the three extra contrasts, the signed direction and the four-port power split.

## Three neighboring vortices · Study 35

Open **Experiments → Triad** or **GFD-Triad.html**. Follow resolved directed circuits, compare two central phase rates, remove neighbor bonds and export the measurements. This study uses the six-site corner variant with 2 × 64 chamber amplitudes plus six axial amplitudes per cell. [Study 35](TRIAD35.md) includes the six investigations, larger spatial tests and controls. [The Schur audit](SCHUR35.md) compares static, dual-chamber and driven models with the signed and symmetric Pascal inputs. See the [revised synthesis](SYNTHESIS35.md) and the [exact nonlinear reduction](PASCAL35.md).

## Rotation sectors · Study 34

Open **Experiments → Sectors** or **GFD-Sectors.html**. Compare equal phase and ±120° preparations across each of the 21 orbits. In five cells, try equal phase on A012 to see neighboring loops while the full field stays invariant. The separate gravity table compares tile and sector probes across five and seventeen cells. [Study 34](SECTORS34.md) links all six studies and reproduction commands.

## Does a TIME vortex change every clock? · Study 33

Open **Experiments → TIME** or **GFD-TIME-Lab.html**. The single-cell lab reruns the field for your chosen tile, load, coupling and core inputs. Save its time series or compare the fixed five-cell experiment below the graph. [Study 33](TIME33.md) links the six investigations, the independent tangent solver and the data.

## Octal π and the last unseen triangle · Study 32

Open **GFD-Octal-Walk.html** or the source **walk32.html**. Jump between steps 41, 99 and 332. Compare a frozen field to sequential measurements on an evolving field, then change the digit order. [Study 32](WALK32.md) gives the signed current law, the coverage proof, controls and reproduction commands. The walk only selects measurements.

## Inside the octahedron · Study 31

Open **Experiments → Core lab** or **GFD-Core-Lab.html**. The optional six-axis engine replaces the four Origin coordinates with six axial amplitudes and preserves all surface tiles. The lab can compare the original 132-coordinate field, an equivalent six-axis embedding and two candidate 134-coordinate models with active core bonds. It uses its own state. Save and restore axial snapshots inside Core lab.

[Study 31](CORE31.md) links the six investigations, the cube and void accounting, four prepared stationary fields, the Paper IV electron mass check and commands to reproduce the long runs. Use `node observe31.js oct off 8000 .01 > trial.csv` to collect one launch.

## Live triangle, TIME and Origin measurements · Study 30

Open **GFD-Monitor.html** for a continuously evolving launch. Choose **Inspect 3.28** to reproduce the six directed loops and **Run** to resume. Export CSV or save the field for import into the main lab. [Study 30](MONITOR30.md) explains the probes, cut controls and long runs. To measure a custom resolved engine, use `require('./observe30').read(engine)`.

    node observe30.js base 8000 .01 > base.csv
    node observe30.js off 8000 .01 > off.csv
    node observe30_test.js
    node window30.js
    python -B bundle.py
    python -B observe30_browser_test.py

## When does a field close? · Study 29

Open **GFD-Field-Closure.html**. Compare **Two rates** and **One rate** to see why even constant power on every tile can miss an evolving relative phase. Try **Join two cells** and **Fit the link** at equal total power. [Study 29](CLOSURE29.md) derives the exact test for a stationary field shape and links all six investigations.

In the main lab, open **Experiments → Field closure → Current lab state**. The graph shows each coordinate’s contribution to squared shape speed. Export JSON for the full diagnostic, including the recursive split for resolved cells. The other eight options are live experiments.

    export OPENBLAS_NUM_THREADS=1
    python -B closure29_data.py
    python -B team29_data.py
    node closure29_test.js
    python -B bundle.py
    python -B closure29_browser_test.py

## Does closure generate the determinant? · Study 28

Open **GFD-Determinant.html** to block one of 21 directions, switch bases and compare the resulting vacuum transfer and oscillator response. **Experiments → Determinant** in the Field Lab adds two live runs and six saved scans. [Study 28](DET28.md) includes the five-unit ring, controlled recovery of the determinant and links to all six investigations.

    export OPENBLAS_NUM_THREADS=1
    python -B det28_data.py
    python -B team28_data.py
    node det28_test.js
    python -B bundle.py
    python -B det28_browser_test.py
    node experiments.js determinant 1 --csv

The data checks recompute the results. Add --write to regenerate the two data files. The release also supports `python -B team28_data.py --from-runs evidence` for a faster check against saved individual studies.

## Paper 07 transmission · Study 27

Open **GFD-Transmission.html** to inspect the 21 contrast launches and the proposed cycle. **Experiments → Transmission** runs the first measurement live and includes seven saved comparisons. [Study 27](TRANSMISSION27.md) connects the six audits and the [symmetry tests](SYMMETRY26.md) to the tree-level gravity proposal.

    export OPENBLAS_NUM_THREADS=1
    python -B transmission27_data.py
    python -B team27_data.py
    node transmission27_test.js
    python -B bundle.py
    python -B transmission27_browser_test.py
    node experiments.js transmission 0 --csv

Both data scripts recompute and verify the embedded results. Pass --write to regenerate them. Rebuild the bundles after changes. The transmission scan uses the linear vacuum, with separate controls for a circulating background and a driven real oscillator.

## Hourglass core · Study 25

Open **GFD-Hourglass.html** to explore steady internal flow, the time-dependent phase source, AQUAL flux and matched accelerations. **Experiments → Hourglass core** in the Field Lab has one live release and seven saved comparisons. [CORE25.md](CORE25.md) links the six audits. The stationary vacuum vortex supports through-flow with zero net outward power. Its release on the real carrier gives a strong transient. The tests find no boundary-independent sustained source or universal acceleration.

    export OPENBLAS_NUM_THREADS=1
    python -B core25_data.py
    python -B team25_data.py
    node core25_test.js
    python -B bundle.py
    python -B core25_browser_test.py
    node experiments.js hourglass 0 --csv

The data scripts recompute the results by default, including the large balls and cross-checks. Allow several minutes. Add --write to regenerate the embedded data before bundling, or --from-runs evidence to check the stored trials in the release. The scripts use the existing native engine. The phase source and the AQUAL trial potential are separate diagnostics.

## Recursive child dynamics and gravity · Study 24

Open **GFD-Children.html** to follow the full rotating state, connect neighbors, replay the 16 recursive launches and compare six tests. **Experiments → Recursive children** adds one live run and seven saved scans. [CHILD24.md](CHILD24.md) gives the derivation and links the audits. The isolated cell sustains a prepared vortex. Its stationary profiles explain less than 7.87% of the central power at the selected recursive snapshot. A phase mode with a long-range response has zero sustained net source for bounded, localized perturbations under closed boundary conditions.

    export OPENBLAS_NUM_THREADS=1
    python -B child24_data.py
    python -B team24_data.py
    node child24_test.js --full
    python -B bundle.py
    python -B child24_browser_test.py
    node experiments.js dressing 0 --csv

The first two scripts recompute and verify the saved curves and tables. Append --write to each to update the embedded data before bundling. Run python -B capture24.py for the power-matched fits and interference terms. The archive manifest in sources23.json covers the shared sources. The spatial test also uses Proof 42 proof.tex at blob 54c0f694ee3e4abaef25871a26f520a3397be74d.

## AQUAL geometry and the oscillator · Study 23

Open **GFD-AQUAL.html** for the static annulus, two oscillator laws, and three snapshots of the resolved field. This companion experiment uses the Python engine behind Study 22. [AQUAL23.md](AQUAL23.md) explains the boundary conditions, the exact failure of the uniform oscillator lift, and the limits on interpreting the response as gravity. Study 23 retained all 159 earlier main lab cases.

    OPENBLAS_NUM_THREADS=1 python -B study23.py
    python -B bundle.py
    python -B study23_browser_test.py

Append `--write` to the first command to refresh the curves before bundling. Source identifiers are in `sources23.json`.

## Core circulation · Study 22

Open **GFD-Square.html** to follow the four currents at the negative x tip of the central octahedron. Reflect the inputs, compare the early and strong pulses, offset the second branch and inspect the clocks. The main **Experiments → Core circulation** track adds a live run and seven saved comparisons. [SQUARE22.md](SQUARE22.md) derives the result and links the six audits.

    node square22_test.js --full
    node experiments.js square 0 --csv
    export OPENBLAS_NUM_THREADS=1
    python -B square22_data.py
    python -B timing22_data.py
    python -B bundle.py
    python -B square22_browser_test.py

The two data commands recompute all tables and compare them with the saved traces. Add `--write` to regenerate each data file. The research controls change the input phase, disable contact forces or remove four center bonds. The regular model is unchanged.

## Recursive relay · Study 21

Open **GFD-Relay.html** to trace all sixteen four-bit launches, swap two branches to reverse the central TIME current, and compare phase, link and lattice controls. **Hadamard-Field-Lab.html → Experiments → Recursive relay** adds a live four-sender run and seven saved comparisons. [RELAY21.md](RELAY21.md) derives the fifth-order signal and links the six tests of registration, transmission, synchronization, circulation, clocks and gravity.

    node tree21_test.js --full
    node experiments.js relay 0 --csv
    export OPENBLAS_NUM_THREADS=1
    python -B tree21_audit.py
    python -B read21.py
    python -B tree21_data.py
    python -B currents21.py
    python -B team21_data.py
    python -B bundle.py
    python -B relay21_browser_test.py

The three data checks recompute the traces. Append `--write` to each of those commands to refresh the saved arrays before bundling. The full check in `verify.py --browser` includes each chapter's numerical audit.

## Record retention · Study 20

Open **GFD-Retention.html** to compare clearing the surroundings with clearing the receiver. Switch to the two-sender experiment and change the relative launch phase. **Hadamard-Field-Lab.html → Experiments → Record retention** adds a live replay and seven saved scans. [HOLD20.md](HOLD20.md) gives the derivation, assumptions, phase and energy controls and the exterior clock results.

    node hold20_test.js --full
    node experiments.js retention 0 --csv
    OPENBLAS_NUM_THREADS=1 python -B hold20_data.py
    OPENBLAS_NUM_THREADS=1 python -B linear20.py
    python -B hold20_browser_test.py

The data command reruns the spatial, symmetry, pulse and retention checks. It uses four worker processes by default. Set GFD_WORKERS=1 for lower memory use. Append `--write` to refresh hold20_data.js. Run `python -B bundle.py` before testing the offline viewer.

## Record transfer · Study 19

Open **GFD-Records.html** to see which messages each neighbor can distinguish. Change the three-bit message, receiver error or snapshot count. Section 05 compares two physical paths meeting in a single receiver. **Hadamard-Field-Lab.html → Experiments → Record transfer** adds one live experiment and seven saved scans. See [RECORDS19.md](RECORDS19.md) for the symmetry argument, clock ordering test and limitations.

    export OPENBLAS_NUM_THREADS=1
    node records19_test.js
    node experiments.js records 2 --csv
    python -B records19.py
    python -B audit19.py
    python -B junction19.py join
    python -B junction19.py depth
    python -B records19_browser_test.py

To regenerate the three data files, append `--write` to the records19.py and both junction19.py commands. Run `python -B bundle.py` after changing the application or the data.

## Closure clocks and gravity · Study 18

Open **GFD-Clocks.html** to compare a signed handoff and an independent beat in the same cell at fixed power and energy. Try radii 0.92566 and 0.92568, then slow both clocks together. **Hadamard-Field-Lab.html → Experiments → Closure clocks** adds four live calculations and eight saved scans. [CLOCKS18.md](CLOCKS18.md) connects the six studies and explains the controls, including what the local clock delay can tell us about gravity.

    node clock18_test.js
    node experiments.js timing 0 --csv
    OPENBLAS_NUM_THREADS=1 python -B dualclock18.py
    OPENBLAS_NUM_THREADS=1 python -B clock18_data.py
    python -B clock18_browser_test.py

Run the data script with `--write` to refresh the saved scans and run `python -B bundle.py` to rebuild the offline files.

## Persistent closure · Study 17

Open **GFD-Persistent.html** to play a freely circulating TIME loop, reverse its orientation, test the trapping inequality for the 24 signed words, compare energy and phase response, and average matched probe motions over complete cycles. **Hadamard-Field-Lab.html → Experiments → Persistent closure** adds four live calculations and eight saved scans. See [PERSISTENT.md](PERSISTENT.md) for the derivation, six research chapters, assumptions, audit and physical interpretation.

    node persistent_test.js
    node experiments.js persistent 11 --csv
    OPENBLAS_NUM_THREADS=1 python -B trapping17.py
    OPENBLAS_NUM_THREADS=1 python -B persistent_data.py
    python -B persistent_browser_test.py

Add `--write` to the data script to refresh the saved scans and stationary preparations. Run `python -B bundle.py` after editing any application script.

## External geometry · Study 16

Open **GFD-Geometry.html** to play the unforced standing wave, vary the background power, rotate the signed Pascal orbit and inspect the distance dependence of the static response. **Hadamard-Field-Lab.html → Experiments → External geometry** adds six live calculations and four saved scans. [GEOMETRY.md](GEOMETRY.md) derives the acoustic metric and tests whether it can explain gravity. A separate sparse calculation reaches 4,493 cells for selected linear powers.

    node geometry16_test.js
    node geometry16_test.js --full
    node experiments.js geometry 8 --csv
    OPENBLAS_NUM_THREADS=1 python -B acoustic_geometry.py
    OPENBLAS_NUM_THREADS=1 python -B geometry16_data.py
    python -B geometry16_browser_test.py

The full JavaScript test compares 33 nonlinear samples against Python. Add `--write` to the data script to regenerate the saved scans, then run `python -B bundle.py`.

## Collective closure · Study 15

Open **GFD-Collective.html** for the static response, acoustic wave, six TIME sign patterns and two continuous line angles. Compare the signed contact with the deliberately rotated phase control. Change the probe width and inspect the stability and normalization tables. **Hadamard-Field-Lab.html → Experiments → Collective closure** adds eight live calculations and three Python scans. [COLLECTIVE.md](COLLECTIVE.md) explains their assumptions, proofs and reproduction.

    node collective_test.js
    node experiments.js collective 1 --csv
    OPENBLAS_NUM_THREADS=1 python -B acoustic.py
    OPENBLAS_NUM_THREADS=1 python -B collective_data.py
    python -B collective_browser_test.py

## Spatial response · Study 14

Start with **GFD-Range.html**. At time 2 select **Show scalar** to see the 24 opposing signals on the fifth layer. Change the lattice size, rotate the graph or export the trajectory. Compare two matched moving probes in the separate 17-cell experiment. **Hadamard-Field-Lab.html → Experiments → Spatial response** includes eight calculations. Read [RANGE.md](RANGE.md) for the six tests and the first nonzero spatial moment.

    node range_test.js
    node range_test.js --depth
    node packet_test.js
    node experiments.js range 7 --csv
    OPENBLAS_NUM_THREADS=1 python -B scalar_moments.py
    python -B range_browser_test.py

## Closure source · Study 13

Open **GFD-Source.html** to select one of 64 line changes and follow its signal across 17 cells. Compare a signed field alone with the same field plus a weak probe. **Hadamard-Field-Lab.html → Experiments → Closure source** adds seven calculations with data export. See [SOURCE.md](SOURCE.md) for the mask law, zero-frequency test and limits of a gravitational interpretation.

    node source_test.js
    node experiments.js source 0 --csv
    python -B shell_read.py
    python -B source_browser_test.py

## Flow and gravity · Study 12

Open **GFD-Vortex.html** for the animated TIME face. Choose **One tile · 102** and press Play to watch a transient unwind. Compare the two persistent orientations, then try the chamber, receiver and gravity tests below the animation. **Hadamard-Field-Lab.html → Experiments → Flow & gravity** contains seven solver cases with export. The first replay goes to time 7.6. For scope, assumptions and six independent checks read [SELECTION.md](SELECTION.md).

    node selection_test.js
    node experiments.js selection 0 --csv
    python -B vortex_browser_test.py

Optional movie export uses Playwright, Chromium and ffmpeg. Run `python -B vortex_movie.py` after building the offline files.

## Optimal closure · Study 11

Start with **GFD-Action.html** to compare the stationary action, energy descent, shortest exchange and cost per swing. Adjust contact strength, mix the recovered modes, or compare all six I Ching routes. The engine computes the launch direction from the matrix before comparing it with the Yang Hui signs. In **Hadamard-Field-Lab.html** choose **Experiments → Optimal closure** for four live charts with CSV and JSON export. Read [the joint study](ACTION.md) for the exact scope and tests.

    node action_test.js
    node experiments.js action 0 --csv
    python -B action_browser_test.py

## Native dynamics · Study 10

Open **GFD-Native-Clock.html** to run the one-tile clock, line interaction test and free traversal comparison. In **Hadamard-Field-Lab.html** choose **Experiments → Native dynamics** for four solver cases with exports. The [joint report](NATIVE.md) explains the input assumptions, proof and measurement limits.

    node native_test.js
    node native_test.js --csv > occupancy.csv
    node experiments.js native 3

## Vertex study 09

Start with **GFD-Vertex-Read.html**. Follow the octal digits of π, compare the 32 face activations with 64 ordered pairs, and vary the route amplitudes in six four-cell trials. The [joint report](VERTEX_READ.md) explains which variables can be recovered, the effect of three independent entrance ports and the remaining physical questions.

    python -B vertex_read.py
    python -B port_read.py
    python -B vertex_browser_test.py

## The octahedral core, the I Ching and BBP

Start with **GFD-Octahedron.html**. Toggle the two paths, trigger samples at measured power extrema, swap the ports of a four-cell chain, extract hexadecimal digits and replay the 332 transitions. [The joint study](CORE_TEAM.md) gives the six-path closure theorem, detector derivation and limitations.

In **Hadamard-Field-Lab.html**, open **Experiments → Octahedral core**. Compare a single cell with a resolved neighbor and a nonlinear control. Replay the first experiment to inspect the three-mode preparation. The source has three additional commands.

    python -B core_team.py
    node experiments.js octa 0 --csv
    node -e "console.log(require('./core_clock').hex(1000,16))"

## Four hidden cube modes

Start with **Experiments → Folded cube**. The six live cases cover the four-axis return, circulation reversal, the Pascal base correction, transmission into a second cell, nonlinear departure and four-port transfer. The session replacement button on five of the cases loads the corresponding field into the 3D engine at model time 1. Two new fine-cell preparations, **Folded cube · axis** and **Folded cube · circulation**, are available on their own in the main lab. Preset comparisons assume zero phase and bias.

Read [the joint study](FOLDED.md) for the exact 1 + 3 decomposition, its relation to the earlier energy shift, six research threads and the limitations. Run `node experiments.js folded 3 --csv` to export the single-bond test. The deeper meshes are research calculations in Python, independent of the 132-coordinate interactive cell.

## From the hexagram register to a cubic current

Open **GFD-Unification.html** from the archive or build it with `python bundle.py`. Choose a hexagram, change the base angle and switch between an isolated cell and two types of interface. The address grid is an inspector. The simulation uses all 24 signed records.

Read [the signed Walsh and trigram cube derivation](UNIFICATION.md). It connects the 24 Pascal records, twelve contact midpoints and eight loop signals, with a sharp bound for a single sign reversal. Run `python -B trigram_bridge.py --csv signal.csv` to reproduce the predicted and measured curves from the engine. The companion checks are included in `verify.py`.

## Minimal propagation and circulation

Start with [the effective field and measured results](EFFECTIVE.md). The [exact proof](RANKS.md) distinguishes arbitrary fields from preparations with no initially returning detail. The [Pascal derivation](QUOTIENT.md) identifies the two omitted signs. The [nonlinear extension](CONTACT.md) explains why contact forces make both signs relevant to parent dynamics.

1. Open **Experiments → Minimal field**. Choose the single cell or either port law. The reference and history-plus-hidden curves overlap. History alone omits the hidden interference. The counts 43, 78 and 86 measure initial data for these launches. Response matrices and history require additional storage.
2. **Model comparison** studies arbitrary fields. Use the three spectral cases or choose **Current lab state** to compare reductions from the paused 3D lab. This option requires a refined cell or pair with κ = 1 and g = ω = 0. JSON includes the source snapshot. The fourth preset studies g = 1 separately.
3. **Pascal currents** tests five coordinates against eight currents on an isolated invisible field. The second case reverses a sign in a mixed field while preserving all site powers. Compare with **I Ching & Pascal** to inspect the address map.

### Effective solver API

    const {Engine} = require('./engine')
    const Effective = require('./effective')
    const Reduction = require('./reduction')
    const input = new Engine({seed:'hidden'})
    const bank = Effective.compact({},60,.05)
    const code = bank.encode(input)
    const rows = bank.solve(code)
    console.log(bank.dimension, rows[60].loops[4])

    const model = Reduction.build({},'instant')
    const z = model.encode(input)
    model.step(z,3)
    console.log(model.dimension, model.read(z).loops, model.mean(z))

The compact solver accepts 'parent', 'mean' or 'instant' as its fourth argument. It checks the launch family before encoding. All three targets return rows with p and time. The mean target also returns means, while instant returns loops and the control without hidden amplitudes. The general linear solver uses the same three targets as its second argument. The read method always evaluates the projected state's loops. Only the instant target guarantees them for arbitrary inputs. Both mean and instant preserve the infinite-time averages. For positive contact strength use Reduction.contact for the parent trajectory, or the full Engine for every loop.

## Child dynamics and experiments

Read [the effective law and four predictions](MEMORY.md) first. Under **Experiments**, areas 4–9 cover child memory, inertia, persistent current, TIME selection, source response and the I Ching / Chinese Pascal triangle. The remaining six cover the [v4 studies](EXPERIMENTS.md). For the geometry and port tests see the [v3 audit](AUDIT.md).

* Start with **Child memory**. The cyan direct measurement and orange history prediction overlap. Compare both with the five-lag and parent-only curves.
* Choose **Persistent current** to test a pattern invisible to the parent averages. The explicit replacement button loads the positive orientation into the 3D lab at time 1. Save an existing session before using it. The regular preparation dropdown also includes **Hidden current**.
* Choose **I Ching & Pascal** and toggle any line. The tile number follows the existing bottom-first XOR atlas. The signed pattern is tested in the second Child memory case.

Opening Experiments suspends the current simulation. Close the dialog to return. Drag the chart, use the sample slider, inspect the method and table, or export CSV and JSON. The 199 presets include 112 live calculations, one interactive register and 86 saved scans. The bundle uses a worker when available. Opening the unbundled index runs calculations on the main thread. **Reload** reads saved light, topology, inertia, collective, geometry, persistent closure, closure clock, record transfer or retention data. To recompute the scans use `python -B spectral.py` and `python -B inertia.py` or `python -B collective_data.py`. Add `--write` to regenerate their embedded data, then run `python bundle.py`. Case numbers start at zero.

    node experiments.js --list
    node experiments.js effective 1
    node experiments.js realization 3
    node experiments.js quotient 1 --csv
    node experiments.js memory 1
    node experiments.js circulation 1 --csv
    node experiments.js --check

The linear impulse solver is also available directly in Node. It takes any initial field on the same geometry, computes the drive once and reuses the same kernel for distinct inputs.

    const {Engine} = require('./engine')
    const Memory = require('./memory')
    const config = {count:2, port:0, interface:'resolved'}
    const bank = Memory.kernel(config, 60, .05)
    const input = bank.prepare(new Engine({...config, seed:'hidden'}))
    const full = bank.solve(input)
    const cut = bank.solve(input, 5)
    console.log(Memory.error(full[60],cut[60]))

## Two cubes first

The browser starts with two complete cells and the resolved port law. For the mathematics, see [the five results](INTERFACE.md), [the unfolding derivation](UNFOLDING.md) and [the independent audit](INTERFACE_AUDIT.md).

1. Choose Session → Advance to 1. The default Port contrast transfers **10.626%** of total power into cell 1. Switch Interface law to Uniform and repeat to see **1.622%**. A change of law resets the preparation.
2. In 3D the white mesh marks the two physical cross-sections of the selected bond. The mesh is hidden if the cells are separated visually. The pair's section overlay includes a net flow arrow. Open Interface and use the selector below the matrix to choose a bond in a larger cluster.
3. Matrix rows belong to the first cell and columns to the second. Each address lists chamber, face, channel and child. The groups combine three lateral patches with one base from the other chamber. The face opposite tip 0 carries the TIME label. The port direction and face are separate controls.
4. Switch from Weight to Current. Cyan denotes positive current from row to column, orange denotes reverse flow. Hover or tap for a pair, click to inspect the row tile or Shift-click for the column tile. The current scale changes with the field. The phase is the column phase minus the row phase, hidden near zero amplitude. Session → Export interfaces saves the full instantaneous table for all bonds, including zero overlaps.
5. Use the chart to compare Cell power and Cell 1 · TetB loops. The chart's cell 1 traces always refer to that cell, even if you switch the matrix to a different bond. The Inspector can read any selected cell.

## Replay experiments

**Benchmarks** runs ten tests without changing the live field. Replay loads a representative preparation and replaces the current state. Save a snapshot first to preserve your work.

1. **Hadamard return.** Replay a corner pulse to π. Inspect amplitudes A0 through A3. Their real parts should be −0.5, +0.5, +0.5, +0.5. For core inversion, prepare Core inversion and use Session → Advance to π. A pulse at +X arrives at −X. This timing belongs to the tuned 15-site graph.
2. **Signed transfer.** Replay to π/4. The signed TetB load transfers completely to TetA in the single refined cell with both optional terms off.
3. **Recursive read.** Replay to open Walsh. Choose the last digit transformed. Each sweep is a cumulative orthogonal basis change. Switch to Faces and select B · 012. Face 0 is TIME. The Inspector should show Pascal word 123 and bottom-first trigrams 011 / 101. These labels follow the GFD64 XOR extension. The threefold read reports projected powers separately from the invariant ranks 1, 4, 16 and the signed polynomial values 13, 17, 21.
4. **Four-port transport.** Replay the Stage IX star. Enable Separate cells visually and Bond currents, then select different cells in the Inspector. Re-run with zero intercell coupling to suppress transfer. Separation affects the drawing only.
5. **Signed excitation.** Replay to 18.93 with g = ω = 1. Signed power reaches about 8.24845%. Choose TetB loop currents in the chart. They remain near numerical zero. Each loop measures a particular 12-edge cycle. Other local currents may coexist.
6. **TIME current.** Replay with a +0.125 TIME bias. At onset, the ratio of TetB TIME current to elapsed time approaches −0.23362032. Reset and reverse the bias to reverse the slope. The benchmark uses a smaller time step than the visible replay.

7. **Resolved transfer.** The two opposite child amplitudes sum to zero on the outgoing base. Early receiving power grows as 17t²/81. Uniform averaging gives 7t⁴/162.
8. **Signed channel.** The prepared opposite chambers transfer 3.51281% of total power at time 1. Uniform averaging blocks this signed pattern entirely.
9. **Received circulation.** At port 0, unphased TetB contrast drives opposite loop sums on the receiver’s TetB faces 1 and 3, even with both optional interactions off. Compare with an origin pulse.
10. **TIME phase reversal.** Port 1 gives a phase-sensitive signal in the receiver’s TetB face 3 loop. The benchmark compares +90° with −90° near time zero. Replay shows the +90° experiment over a longer time.

## Inspect, intervene and repeat

- Drag to orbit, scroll to zoom or use the camera buttons. Hover for exact readings. In 3D, click a marker or an exposed part of a triangle. The four origin components share one marker. Click it for the scalar and select a polar component from the Inspector. In Faces, click a tile. In Walsh, a click reports the mode power. The Inspector and interventions always use coordinates in the physical basis.
- Color encodes chamber. Power percentages use the entire system as denominator. Brightness is compressed for visibility. Grid brightness scales with the fourth root of power fraction. Phase hands point right for positive real and up for positive imaginary. Very weak components are suppressed. Select an individual origin component to see its phase.
- Arrows show instantaneous current direction. Local arrows use the selected cell’s full Hamiltonian, including depth terms. Currents to coincident origin components are summed. Very short or weak arrows are omitted. At low zoom, local detail follows hover or selection. Intercell arrows aggregate port currents. Use the chart, Inspector or CSV for quantitative analysis.
- Space plays or pauses, period steps by 1/120 and R resets and pauses. Shortcuts pause while a dialog is open and give way to focused controls. Large nonlinear runs can advance slower than the speed setting. Display changes preserve the trajectory. Parameter changes start a new preparation.
- Drag the chart or use arrow keys to seek real recorded states from the last 12 time units. Home and End select the endpoints. Jump to latest restores the newest sample. Playing or stepping from an older sample discards future history. The chart decimates samples and connects them visually. Seeking never interpolates amplitudes.
- Phase +π/2 rotates a single coordinate. Localize replaces the field with a unit pulse there. Both interventions reset time and the conservation reference. Session saves and loads full-precision version 2 JSON. A version 1 snapshot is restored with the original uniform coupling and port 0. A loaded state becomes the new reset and drift reference. Landmark advances restart from that reference. Snapshots exclude the camera and timeline.
- TIME phase rotates all face-zero tiles of both chambers in cell 0. TIME bias adds a real offset to central-channel tiles of TetB face zero before rotation. Origin and Port contrast preparations bypass these controls. Other cells start empty. Opposite chambers is an explicitly prepared signed state.

## Command line

Use Node 20+ from this directory. No npm dependencies are needed.

    node simulate.js --check
    node simulate.js pair.json > pair-trace.csv
    node simulate.js experiment.json final.json > trace.csv
    node simulate.js final.json resumed.json > continuation.csv

pair.json runs the default two-cell experiment. experiment.json runs TIME current. The CLI writes the initial row and then `samples` equally spaced rows. A saved state can be passed directly, or put the saved object under `snapshot` in place of `config` with custom `samples` and `interval`. Defaults are 240 and 1/60. The final snapshot path must be new. The shell handles CSV redirection separately.

CSV is shared with Session → Export trace. Version 3 adds the eight cell 1 face loops for refined multi-cell runs. Read by header when migrating older scripts. Both exports record raw squared norms, energy, signed projection power, maximum pair radius, cell powers and directed interface fluxes. Empty fields mean the observable is unavailable for that graph. Browser export covers the entire retained window, including samples after the cursor. The chart shows percentage powers, raw currents and reference-scaled drift.

    const {Engine} = require('./engine')
    const e = new Engine({mode:'fine', count:5, seed:'origin'})
    e.step(0.25)
    console.log(e.measure(), e.ring(0,1,0))

Modes are fine, coarse and return. Counts are 1, 2, 5 or 17, with return restricted to one cell. Fine seeds include bridge (requires a pair with zero bias and phase), pulse, vortex, transfer, opposite, origin, beam and tile. Coarse omits transfer and opposite. Return uses corner, core, origin or vortex. Set interface to resolved (default) or uniform for refined cells. port is the direction index 0 to 3 in a pair. Rates g and omega default to zero. kappa controls intercell coupling. phase is in degrees.

## Reproduce the audit

    node test.js
    node solver_test.js
    node interface_test.js
    node interface_view_test.js
    node renderer_test.js
    node integration_test.js

For all local checks including the independent reference solver install Python 3.10+, NumPy, SciPy and SymPy and run `python verify.py`. The release includes the existing GFD64 model, atlas and power traces under reference/gfd64 for offline comparison. For the complete release audit add Playwright and Chromium and use a trusted checkout of fielddynamics/research at e686fec. Set CHROMIUM if your executable differs from /usr/bin/chromium.

    python verify.py --browser --research /path/to/research

The browser test loads the generated file in memory. For research runs monitor both drift measures, repeat with different time steps and review [NUMERICS.md](NUMERICS.md) before approaching the singular boundary.
