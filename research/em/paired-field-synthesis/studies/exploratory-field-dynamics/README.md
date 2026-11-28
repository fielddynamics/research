# Exploratory field dynamics

**Field Dynamics Research · 50 computational experiments · November 2026**

This suite is a laboratory, not an acceptance specification for nature. Take the existing mathematical models, vary their initial states or explicitly labelled model parameters, and record whatever behaviour results. The earlier discovery and critical suites remain useful regression and conditional-model checks; they are not laws the field is required to obey.

![Native spectral support](figures/01-origin-spectral-support.svg)

## Research programme

| Block | Questions | Experiments |
|---|---|---|
| I. Native spectrum | Which modes couple to the scalar, directional and tile coordinates? | [E01–E10](EXPERIMENT_REGISTER.md#i-native-spectrum) |
| II. Neighbourhood | How do four adjacent cells select collective response through amplitude and phase? | [E11–E20](EXPERIMENT_REGISTER.md#ii-neighbourhood) |
| III. Nonlinear vortex | How do circulation and energy change with coherent trial loading? | [E21–E30](EXPERIMENT_REGISTER.md#iii-nonlinear-vortex) |
| IV. Spectral ledger | What organisation, compressibility and temporal structure do port-energy records exhibit? | [E31–E40](EXPERIMENT_REGISTER.md#iv-spectral-ledger) |
| V. Lattice spectrum | Which modes remain local, and which disperse? | [E41–E50](EXPERIMENT_REGISTER.md#v-lattice-spectrum) |

Read the [findings](FINDINGS.md), [individual experiment register](EXPERIMENT_REGISTER.md), [source register](SOURCES.md) and [quality record](QUALITY.md).

## Model boundaries

- **Stage IX H36:** unchanged native geometry and full and filtered overlap matrices from the previous tests' `native` fixture. The five-cell star is an open patch with four reciprocal links, not a full spatial universe or nonlinear H36 model.
- **Stage VII H33:** separate weighted nonlinear graph; `stage_vii.py` transcribes the inherited source. Its gain law is already built into its Hamiltonian. Its 33 coordinates are not merged with H36. Coherent loads are dimensionless trial amplitudes, not physical nuclear inventories or electron configurations.
- **Ledger:** 64 real half-owned interaction-energy records indexed by local face, local tile and remote tile. Walsh and nested averages analyse the records; they do not drive time evolution. Equal cardinality does not identify this ledger with the geometric 64-subchannel read. No controller, clock mapping, G normalization or physical attenuation is inserted.
- **Bloch model:** two-cell, 72-coordinate periodic linear model; dimensionless eigenenergy and momentum have no physical unit assignment here. The sampled cube is not an exact Brillouin-zone integral.

## Reproduce

From this study directory (a local copy of the original parent fixture is included):

```sh
python -m pip install numpy scipy pytest
python -m pytest -q
GFD_EXPLORATION_OUTPUT=results python -m pytest -q
```

By default tests do not write tracked results. Set `GFD_EXPLORATION_OUTPUT` to regenerate the raw tables. To rebuild the atlas (optional dependencies):

```sh
python -m pip install matplotlib pandas
python plot_findings.py
```

A passing case means the calculation was finite, returned a valid observation table and satisfied applicable numerical integrity checks. It does **not** mean a hypothesis was confirmed. Plots and CSVs record zero, negative, unexpected and ordinary outcomes as well as interesting patterns.
