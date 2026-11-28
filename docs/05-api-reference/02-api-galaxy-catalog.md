# Galaxy Catalog API

> **Visual research edition** · DOC-30 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/02-api-galaxy-catalog.md)
> The sections down to *Original treatment* are an editorial reading of the source. The original reference, with every field table, is preserved unchanged below.

![Galaxy Catalog API — explanatory diagram](../diagrams/05-api-reference/02-api-galaxy-catalog.svg)

**In one paragraph.** The catalogue endpoints serve the SPARC database (Lelli, McGaugh & Schombert 2016): 175 rotationally supported galaxies with Spitzer 3.6 μm photometry and tabulated rotation curves. These are the observational inputs to every GFD galactic result. Browse with the catalogue route, then fetch one galaxy's full record. The service may be offline; this contract was not live-tested for this edition. For the published SPARC test, the bundled table [`sparc_rar.csv`](../../papers/letter-radial-acceleration-relation-sparc/supplementary/sparc_rar.csv) reproduces the result without the API.

## Routes

| Route | Returns |
|---|---|
| `GET /v1/sparc/catalog` | summary metadata for all 175 galaxies; documented filters `quality`, `hubble_type` |
| `GET /v1/sparc/{name}` | the full record for one galaxy |

```python
import requests

base = "https://api.fielddynamics.org/v1/sparc"
r = requests.get(f"{base}/catalog", params={"quality": 1}, timeout=30)
r.raise_for_status()
catalog = r.json()

r = requests.get(f"{base}/NGC3198", timeout=30)
r.raise_for_status()
galaxy = r.json()
```

Use only the documented filters. Pagination and other filter values are not documented.

## What a record contains

- **Metadata:** identifier, distance (Mpc), inclination (deg), 3.6 μm luminosity ($10^9L_\odot$), disk scale length (kpc), HI mass ($10^9M_\odot$), quality flag (1 = best), and point count.
- **Arrays:** radius, observed velocity and its error, and the gas, disk and bulge velocity *contributions*.

The contributions are not independent observed velocities. They combine as $v_{\rm bar}^2=v_{\rm gas}|v_{\rm gas}|+\Upsilon_{\rm disk}v_{\rm disk}^2+\Upsilon_{\rm bul}v_{\rm bul}^2$; the gas term is signed. Check that `points` matches the array lengths and that radii are positive. Interpret a missing bulge as the schema defines it, and do not silently substitute zero.

## Using it for science

The SPARC RAR test uses galaxies with quality Q ≤ 2: 164 galaxies, 3,284 points, $\Upsilon_{\rm disk}=0.5$, $\Upsilon_{\rm bul}=0.7$. On that sample the GFD relation has 0.181 dex scatter with nothing fitted per galaxy, and the $a_0$-free slope test favours GFD over the standard MOND law in 200/200 resamplings ([RAR](../04-galactic-dynamics/03-radial-acceleration-relation.md)). For any comparison, record:

- the dataset version and the filters used;
- the distance and inclination conventions, and the signed-gas convention;
- the mass-to-light ratios.

A successful response is data delivery, not physical verification.

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | The forward and inverse spherical equations that these records feed. |
| [net field rule](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/net-field-rule/) | 122 + Lean | $\mu$ applies to the galaxy's drained field. The $a_0$-free RAR slope test on SPARC. |

## Research continuity

Related engine synthesis: **SPARC provenance; reproducible data selection**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/02-api-galaxy-catalog.md) · Git blob `09c5d89bd9abf4c0c3e15325a2b37cd021ab79bc`.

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
