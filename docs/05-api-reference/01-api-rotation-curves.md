# Rotation Curves API

> **Visual research edition** · DOC-29 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/01-api-rotation-curves.md)
> This page is an expanded editorial reading of the source. The original page, with its full derivations, citations, HTML widgets and figures, is preserved unchanged below under [Original treatment](#original-treatment).

![Rotation Curves API — explanatory diagram](../diagrams/05-api-reference/01-api-rotation-curves.svg)

## Contract and data flow

The separate Field Dynamics API was documented with two POST routes: `/v1/analysis/rotation-curve/photometric` and `/v1/analysis/rotation-curve/parametric`. The first evaluates at observed radii; the second returns a parametric model and a fine radial grid. Both include the inverse decode. The service may be offline; this is a historical contract, not a live availability guarantee.

```python
import requests
url = "https://api.fielddynamics.org/v1/analysis/rotation-curve/photometric"
r = requests.post(url, json={"galaxy_name": "NGC3198", "frameworks": ["gfd"]}, timeout=30)
r.raise_for_status()
data = r.json()
```

| Block | Validation |
|---|---|
| `observed` | Radius, velocity and uncertainty arrays have the same length; radii are positive |
| `results[]` | Match by `framework` rather than assuming ordering; predicted velocities align to their own radii |
| `residuals` | Clarify residual sign, RMS definition and interpolation before comparing |
| `decode` | Preserve smoothing metadata, raw/smoothed velocity and decoded mass units |
| `baryonic.mass_model` | Parametric route only as documented; retain assumptions and model parameters |

Velocities are km/s, radii kpc and decoded masses solar masses in the documented fields. Convert explicitly to SI before applying physical equations. For production clients, handle timeouts, non-2xx status, invalid JSON and schema mismatch; cache only with source/version metadata. Do not invent an error schema without live verification.

## Formal proof foundations — November 2026

The mathematical contract behind the GFD response is the exact spherical forward/decoder relation from the quasi-static proof. Use it to construct a local deterministic response oracle; compare API outputs at stated units and radii. The service itself has not been contacted or tested in this editorial pass.

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | Under the stated SST reading, quasi-static AQUAL, forward and inverse spherical equations, BTFR, TetB share and gamma=1 follow. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | Scalar share and exchange law, degree-one equivalence, quiet/drive/brake diagnostic, bound-law counterexample. |

## Research continuity

Related engine synthesis: **Galactic forward and inverse validation**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/01-api-rotation-curves.md) · Git blob `76474c455a7b753d1a828584fd3d360dc859c0f9`. The original source is preserved; the proof foundations above distinguish established mathematical results, conditional theorems and remaining physical identification questions.

---

## Original treatment

*The page as published before the November 2026 revision, preserved without changes to its text ([pinned source](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/01-api-rotation-curves.md)). Its headings are shifted down one level to sit under this section. The revision above is a newer reading of the same material.*

> **Note:** this page documents the separate Field Dynamics web API at `api.fielddynamics.org`. It is kept for reference; the service may be offline, and it is not part of the documentation app.

The rotation curve endpoints compute predicted circular velocities for a named SPARC galaxy under one or more gravitational frameworks. Two methods are available, each as its own route.

### Photometric

**POST** `/v1/analysis/rotation-curve/photometric`

Uses SPARC tabulated velocity columns (`v_gas`, `v_disk`, `v_bul`) derived from deprojected surface brightness imaging. One data point per observed radius. No analytic function assumed. The word "photometric" refers to the origin of the mass model: light measurement.

```python
import requests

resp = requests.post(
    "https://api.fielddynamics.org/v1/analysis/rotation-curve/photometric",
    json={
        "galaxy_name": "NGC3198",
        "frameworks": ["gfd"]
    }
)
data = resp.json()

# data["observed"]["radius_kpc"]       -> observed radii
# data["observed"]["v_obs_km_s"]       -> observed velocities
# data["results"][0]["v_predicted_km_s"] -> GFD prediction
# data["decode"]["m_decoded_msun"]     -> decoded baryonic mass
```

| Response field | Description |
|-------|-------------|
| `observed.radius_kpc` | Observed radii from SPARC (N points) |
| `observed.v_obs_km_s` | Observed circular velocities |
| `observed.e_v_obs_km_s` | Velocity measurement errors |
| `results[].framework` | Framework name (`gfd`, `mond`, `newtonian`, `cdm`) |
| `results[].radius_kpc` | Radii for predicted curve (same as observed) |
| `results[].v_predicted_km_s` | Framework velocity prediction |
| `results[].residuals.per_point_km_s` | Per-point velocity residuals |
| `results[].residuals.rms_km_s` | RMS of velocity residuals |
| `decode.v_obs_smooth_km_s` | Observed velocities after 6.2% Gaussian smoothing |
| `decode.m_decoded_msun` | Enclosed baryonic mass decoded via GFD inverse |
| `decode.residuals[]` | Per-framework mass residuals (M_decoded minus M_forward) |

### Parametric

**POST** `/v1/analysis/rotation-curve/parametric`

Uses analytic functional forms (Hernquist bulge, exponential disk, exponential gas) with parameters derived from SPARC catalog metadata. Smooth by construction. Evaluated on a 500-point grid. The word "parametric" refers to the method: the mass model is an analytic function whose parameters are derived from catalog scalars.

```python
import requests

resp = requests.post(
    "https://api.fielddynamics.org/v1/analysis/rotation-curve/parametric",
    json={
        "galaxy_name": "NGC3198",
        "frameworks": ["gfd"]
    }
)
data = resp.json()

# data["results"][0]["radius_kpc"]      -> 500-point fine grid
# data["results"][0]["v_predicted_km_s"] -> GFD prediction on fine grid
# data["baryonic"]["mass_model"]        -> derived model parameters
```

| Response field | Description |
|-------|-------------|
| `results[].radius_kpc` | 500-point fine radial grid |
| `results[].v_predicted_km_s` | Smooth framework prediction |
| `results[].v_newtonian_km_s` | Newtonian (baryonic only) velocity on fine grid |
| `results[].residuals.per_point_km_s` | Residuals interpolated to observed radii |
| `baryonic.mass_model` | Derived parametric model (disk, gas, bulge masses and scale radii) |
| `decode` | Same decode block as photometric (always included) |
