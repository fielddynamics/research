# Reference data for Proof 28

[ame2020-common-a208.csv](ame2020-common-a208.csv) contains one row per distinct \((Z,N)\), sorted by those two fields. The mass excess is the unrounded evaluated atomic mass excess in keV, transcribed from AME2020 entries whose mass excess carries neither an extrapolation mark nor a missing-value mark. The file's SHA-256 is `7e8cc35b870ff962cc802737f0683ac1c1fd042e7e6f38dccb3b020e8b04c57b`. [AME2020 mass table](https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt) · [Evaluation and table reference](https://doi.org/10.1088/1674-1137/abddaf)

The sample matches the common coverage of FRDM(2012) and HFB-14 through \(A=208\) used in the comparative model benchmark. A row must have a calculated value in both theory tables. Their predictions and experimental flags do not enter the theorem evaluation. The `paper_xiii` flag selects the 75 matches among the 81 isotope choices with positive reported binding in the original comparison. [FRDM(2012) table](https://arxiv.org/pdf/1508.06294) · [HFB-14 table](https://www-nds.iaea.org/RIPL-3/masses/mass-hfb14.dat) · [HFB-14 column definitions](https://www-nds.iaea.org/RIPL-3/masses/mass-hfb14.readme) · [Paper XIII comparison pipeline](../../../papers/13-nuclear-binding-bidirectional-sst/Supplementary/pipelines/nuclear_binding_pipeline.py)

AME2020 supplies the free hydrogen atom and neutron mass excesses of \(7288.971064\) keV and \(8071.31806\) keV. For mass excess \(M_{\rm ex}\), the conventional evaluated total binding used here is \(Z M_{\rm ex}({}^{1}{\rm H})+N M_{\rm ex}(n)-M_{\rm ex}(Z,N)\). The verifier uses the atomic-mass convention consistently for both models and evaluated values.

To form a two-neutron gap, the even-even center and both neighbors at fixed \(Z\), with neutron numbers \(N-2\) and \(N+2\), must be in the common mass sample. The mixed subset retains all triplets at each mass number with both a magic and a nonmagic neutron count represented. The conventional neutron magic counts relevant to this sample are \(8,20,28,50,82,126\).

## Rebuilding the reference sample

[prepare_sample.py](../prepare_sample.py) takes the directory of normalized source CSVs from the comparative mass-model benchmark and an output path. It joins on \((Z,N)\), applies the \(A\) cutoff, and marks the Paper XIII overlap. The bundled output is sufficient to reproduce every calculation in the proof.

| Normalized benchmark input | Required fields | SHA-256 of the input used |
| --- | --- | --- |
| `ame2020_mass_excess.csv` | `Z,N,mass_excess_keV` | `7829d2003c758a549d940d3e4d2495d8d4c2af345cf5cd048051b7aa93de35e2` |
| `FRDM2012.csv` | `Z,N` | `8b98432e76267e09e7a4d65e85ef5a0fe0020ab60907b5fee61fedf0244526a1` |
| `HFB14.csv` | `Z,N` | `7f8adb06f9383eba75f3e128cbdba1b5565a3926e5fa15b087bca75ec358d14d` |
| `paper_xiii_benchmark.csv` | `Z,A` | `ca648148cf1fa7d3249f3b5fa76348155c6a4db1c74c821065c145d56014b6e4` |

The upstream mass-table SHA-256 values are `e8599c6d7f724fac91934e59f1b9de8fb8f63e820f4b39456b790665ed2a3307` (AME2020), `99ce7ece6830b0904f68d9a6342b9e66d0ebf0d235c2eb6c4de78716768c10e4` (FRDM PDF), and `4f026c7a770b9d862884e52ba696fccf0c77e4452b707d9a988263fbbb052b18` (HFB-14).
