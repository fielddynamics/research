# Galaxy Catalog API

> **Visual research edition** · DOC-30 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/02-api-galaxy-catalog.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Galaxy Catalog API — explanatory diagram](../diagrams/05-api-reference/02-api-galaxy-catalog.svg)

## Discover a galaxy, then retrieve its record

The source documents `GET /v1/sparc/catalog` for metadata and `GET /v1/sparc/{name}` for a named galaxy's full data. The catalog describes 175 SPARC objects. Documented filters include `quality` and `hubble_type`; do not assume the service supports undocumented filter values or pagination.

```python
import requests
base = "https://api.fielddynamics.org/v1/sparc"
response = requests.get(f"{base}/catalog", params={"quality": 1}, timeout=30)
response.raise_for_status()
catalog = response.json()
response = requests.get(f"{base}/NGC3198", timeout=30)
response.raise_for_status()
galaxy = response.json()
```

A reproducible record stores the galaxy identifier, distance (Mpc), inclination (degrees), luminosity and gas mass with their documented units, quality flag and the full radius, velocity, error, gas, disk and bulge contribution arrays. Check that the `points` field agrees with array lengths and that radii are valid; missing bulge contributions should be interpreted according to the actual schema rather than silently replaced. SPARC tabulated components are velocity contributions, not independent observed total velocities.

Capture the source dataset version and filters used in every scientific comparison. This contract was not live-tested during the documentation upgrade; it may describe an offline service.

## Formal proof foundations — November 2026

The catalogue is the observational input to the proved conditional forward and inverse relations. Preserve distance, inclination, signed gas contribution conventions and source provenance; a successful response is not physical verification. The service availability and schema are historical, not newly validated.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Under the stated SST reading, quasi-static AQUAL, forward and inverse spherical equations, BTFR, TetB share and gamma=1 follow. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | Drainless/ drained law separation, equivalence of four no-drain conditions, host/free-fall split, shell and wide-binary predictions. |

## Research continuity

Related engine synthesis: **SPARC provenance; reproducible data selection**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/02-api-galaxy-catalog.md) · Git blob `09c5d89bd9abf4c0c3e15325a2b37cd021ab79bc`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/02-api-galaxy-catalog.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

> **Note:** this page documents the separate Field Dynamics web API at `api.fielddynamics.org`. It is kept for reference; the service may be offline, and it is not part of the documentation app.

The SPARC data endpoints provide access to the full catalog of 175 galaxies from the Spitzer Photometry and Accurate Rotation Curves database (Lelli, McGaugh, Schombert 2016).

### Single Galaxy

**GET** `/v1/sparc/{name}`

Returns the full rotation curve data and metadata for a single galaxy. This is the primary data retrieval endpoint: pass a galaxy name and receive all tabulated columns from the SPARC database.

```python
import requests

resp = requests.get(
    "https://api.fielddynamics.org/v1/sparc/NGC3198"
)
galaxy = resp.json()

# galaxy["name"]                    -> "NGC3198"
# galaxy["distance_mpc"]            -> 13.8
# galaxy["luminosity_3_6um"]        -> 38.279
# galaxy["disk_scale_length_kpc"]   -> 3.14
# galaxy["data"]["radius_kpc"]      -> [0.32, 0.64, ...]
# galaxy["data"]["v_obs_km_s"]      -> [51.0, 84.0, ...]
```

#### Response fields

| Field | Description |
|-------|-------------|
| `name` | Galaxy identifier |
| `distance_mpc` | Distance in megaparsecs |
| `inclination_deg` | Disk inclination angle |
| `luminosity_3_6um` | Spitzer 3.6 micron luminosity (10^9 L_sun) |
| `disk_scale_length_kpc` | Exponential disk scale length |
| `hi_mass_1e9_msun` | Neutral hydrogen mass (10^9 M_sun) |
| `quality` | Data quality flag (1 = best) |
| `points` | Number of rotation curve measurements |
| `data.radius_kpc` | Galactocentric radii |
| `data.v_obs_km_s` | Observed circular velocities |
| `data.e_v_obs_km_s` | Velocity measurement errors |
| `data.v_gas_km_s` | Gas contribution to rotation curve |
| `data.v_disk_km_s` | Disk contribution to rotation curve |
| `data.v_bul_km_s` | Bulge contribution to rotation curve |

### Catalog

**GET** `/v1/sparc/catalog`

Returns summary metadata for all 175 galaxies. Use this to browse the database or filter by quality or Hubble type before fetching individual galaxies.

```python
import requests

resp = requests.get(
    "https://api.fielddynamics.org/v1/sparc/catalog"
)
catalog = resp.json()

# catalog["galaxies"]  -> list of 175 galaxy metadata objects
# catalog["count"]     -> 175
```

#### Optional query parameters

| Parameter | Description |
|-----------|-------------|
| `quality` | Filter by quality flag (1, 2, or 3) |
| `hubble_type` | Filter by Hubble type code |
