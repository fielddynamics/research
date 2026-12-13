# GP-10 · Sources and input provenance

- W. M. F. Petrie, *The Pyramids and Temples of Gizeh* (1883): ch. VII §§47–52 (passages, Antechamber, King's Chamber), §64 (levels), ch. XXI §150, §154–155. [Survey transcription](https://www.ronaldbirdsall.com/gizeh/petrie/c7.html). Verified rows are quoted verbatim in [`metrics/dataset.py`](../../metrics/dataset.py) and listed in [`metrics/METRICS.md`](../../metrics/METRICS.md).
- Repository summary of Petrie §154: [`99_appendices/E_petrie_measurements.md`](../../pyramid_portal_research/99_appendices/E_petrie_measurements.md).
- GP-4, GP-5, GP-7, GP-8 and GP-9 in this folder supply the character, coupling-budget, chamber-spectrum, mediator and junction results reused here. The mathematics in this proof is self-contained.

## A. Verified rows (metrics/METRICS.md, Tier P)

| Input | Symbol | Value | SI | Source |
|---|---|---:|---:|---|
| Royal cubit (King's Chamber base) | a | 20.632 ± 0.004 in | 0.5240528 m | Petrie §52 |
| Antechamber length (N–S) | L_AC | 116.3 in | 2.95402 m | Petrie §48 |
| Antechamber breadth above wainscots (E–W) | W₂ | 65.0 in | 1.65100 m | Petrie §48 |
| Antechamber height | H_AC | 149.35 in | 3.79349 m | Petrie §48 |
| Antechamber granite floor (E side) | L_gran | 103.2 in | 2.62128 m | Petrie §154 |
| Antechamber N-end floor level | z_AC | 1692.6 ± 0.6 in | 42.99204 m | Petrie §64 |
| Passage heights, range over all passages | H_p | 46.2–48.6 in | 1.1735–1.2344 m | Petrie §150 |
| King's Chamber length (E–W) | L_KC | 412.24 ± 0.12 in | 10.47090 m | Petrie §155 |
| King's Chamber width (N–S) | W_KC | 206.12 ± 0.12 in | 5.23545 m | Petrie §155 |
| King's Chamber height above floor | H_KC | 230.09 ± 0.15 in | 5.84429 m | Petrie §155 |
| Grand Gallery ideal length, area | ℓ_GG, A_GG | 88a, (318/7)a² | 46.11665 m, 12.4761 m² | GP-9 model |

## B. Appendix E rows (queued for metrics/dataset.py) and illustrative defaults

| Input | Value | Status |
|---|---|---|
| Breadth between wainscots (E–W) | 41.2–41.45 in; midpoint 41.325 in = 1.04966 m used | Appendix E (Petrie §154); promote once quoted verbatim |
| East wainscot height | 103.01 in = 2.61645 m | Appendix E (Petrie §154); promote once quoted verbatim |
| Height above east wainscot | 46.32 in (sum 149.33 against 149.35) | Appendix E; the west wainscot height is not transcribed |
| North low passage (gallery → Antechamber) | 52.0 × 41.5 × 43.0 in | illustrative until §47 is transcribed |
| South low passage (Antechamber → King's Chamber) | 100.5 × 41.5 × 42.0 in | illustrative until §§47, 51 are transcribed |
| Groove pairs (3, in the wainscots) | 21.6 in wide (N–S), 4.0 in deep into each wainscot, 103.01 in high (the wainscot height); pitch 26.8 in. Modelled as open-faced widened segments, added area 0.5317 m² | illustrative until §49 is transcribed |
| King's Chamber doorway | north wall, 10.0 to 51.5 in from the east wall | illustrative until §§51–52 are transcribed |
| Air sound speed | 343.0 m/s | nominal, as GP-7 and GP-9 |

## Axis correction

[04.6](../../pyramid_portal_research/04_apparatus_engineering/04.6_antechamber_Z3_filter.md) lists the Antechamber as ~2.85 m E–W and ~1.04 m N–S. Petrie and Appendix E give the length N–S (116.3 in = 2.954 m) and the breadth E–W (65.0 in above the wainscots, 41.2–41.45 in between them). The correction is recorded in [`CORE_FRAMEWORK.md`](../../CORE_FRAMEWORK.md) ("Corrections to the existing notes"); the note itself is left unchanged, as for the other corrections there.

All calculations use stationary, linear, homogeneous air and rigid walls. No hidden coupling constants, fitted frequencies, GFD-specific transduction or historical devices.
