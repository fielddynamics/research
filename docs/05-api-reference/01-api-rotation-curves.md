# Rotation Curves API

> **Visual research edition** · DOC-29 · [Pinned original documentation](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/01-api-rotation-curves.md)
> The sections down to *Original treatment* are an editorial reading of the source. The original reference, with every field table, is preserved unchanged below.

![Rotation Curves API — explanatory diagram](../diagrams/05-api-reference/01-api-rotation-curves.svg)

**In one paragraph.** The separate Field Dynamics web API (`api.fielddynamics.org`) serves rotation-curve predictions for named SPARC galaxies under GFD, MOND, Newtonian gravity and ΛCDM, together with GFD's inverse mass decode. It has two routes. *Photometric* evaluates at the observed radii using SPARC's tabulated components. *Parametric* uses analytic profiles on a 500-point grid. The physics behind the GFD numbers is two exact equations, so any response can be checked locally against the oracle below. The service may be offline. This page documents its contract, and the contract was not live-tested for this edition.

## Routes

| Route | Baryonic input | Radii |
|---|---|---|
| `POST /v1/analysis/rotation-curve/photometric` | SPARC `v_gas`, `v_disk`, `v_bul` from deprojected surface photometry | observed radii, one point each |
| `POST /v1/analysis/rotation-curve/parametric` | Hernquist bulge, exponential disk and gas, from catalogue metadata | 500-point fine grid |

Both return the observed curve, one result per requested framework, and the inverse `decode` block.

```python
import requests

url = "https://api.fielddynamics.org/v1/analysis/rotation-curve/photometric"
r = requests.post(url, json={"galaxy_name": "NGC3198", "frameworks": ["gfd"]}, timeout=30)
r.raise_for_status()
data = r.json()
gfd = next(res for res in data["results"] if res["framework"] == "gfd")
```

## A local oracle for the GFD numbers

The GFD prediction and decode come from the spherical field equation, which the [quasi-static proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) derives from the action. Use these equations to check returned values at the stated radii and units:

```python
import numpy as np

G   = 6.67430e-11          # m^3 kg^-1 s^-2
A0  = 1.2e-10              # m s^-2, the shared empirical scale
KPC = 3.0857e19            # m
MSUN = 1.98892e30          # kg

def v_gfd(r_kpc, v_bar_kms):
    """Forward: baryonic circular speed -> GFD circular speed (km/s)."""
    r = np.asarray(r_kpc) * KPC
    g_bar = (np.asarray(v_bar_kms) * 1e3) ** 2 / r
    g = 0.5 * (g_bar + np.sqrt(g_bar**2 + 4 * A0 * g_bar))
    return np.sqrt(r * g) / 1e3

def m_decoded(r_kpc, v_kms):
    """Inverse: observed speed -> decoded enclosed mass (M_sun)."""
    r = np.asarray(r_kpc) * KPC
    v = np.asarray(v_kms) * 1e3
    return r * v**4 / (G * (A0 * r + v**2)) / MSUN
```

Here $v_{\rm bar}^2=v_{\rm gas}|v_{\rm gas}|+\Upsilon_{\rm disk}v_{\rm disk}^2+\Upsilon_{\rm bul}v_{\rm bul}^2$. SPARC's gas term is signed, and the SPARC test uses $\Upsilon=0.5$ for the disk and 0.7 for the bulge. Small differences from the API arise from the 6.2% smoothing the decode applies first, so compare against `decode.v_obs_smooth_km_s` when it is present.

## Validating a response

| Block | Check |
|---|---|
| `observed` | radius, velocity and error arrays have equal length; radii are positive |
| `results[]` | match by `framework`, never by position; predicted velocities align with their own `radius_kpc` |
| `residuals` | confirm the sign convention (observed − predicted), the RMS definition and any interpolation before comparing |
| `decode` | keep the raw and smoothed velocities, the smoothing metadata and the mass units ($M_\odot$) |
| `baryonic.mass_model` | parametric route only: record the profile parameters used |

Units are km/s, kpc and $M_\odot$. Convert to SI before applying physical equations. Production clients should handle timeouts, non-2xx status codes, invalid JSON and schema drift. Cache only with source and version metadata. The error schema is not documented, so do not assume one.

**Reading the decode.** The velocity round trip is exact by construction. The scientific output is `decode.residuals[]`, $M_{\rm dec}-M_{\rm forward}$. By the [tug-of-war proof](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/), $M_{\rm dec}/M_{\rm phot}=(g+w)/(g+a_0)$, so a positive residual is drive and a negative one is brake. See [Decoded Velocity to Effective Mass](../04-galactic-dynamics/02-decoded-velocity-to-effective-mass.md).

## What the proofs establish

| Proof | Recorded checks | Result established |
|---|---:|---|
| [sst quasi static limit](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/sst-quasi-static-limit/) | 26 | The exact spherical forward solver and decoder (the oracle above), the BTFR and the TetB share, from the action. |
| [constitutive law tug of war](https://github.com/fielddynamics/research/tree/e6b09c656085b71f6f4e695956d36450f2e2c18e/proofs/constitutive-law-tug-of-war/) | 42 + Lean | $M_{\rm dec}/M_{\rm phot}=(g+w)/(g+a_0)$: the meaning of the decode residual. |

## Research continuity

Related engine synthesis: **Galactic forward and inverse validation**. See the [150-test coverage index](../../tests/engine-synthesis/test_coverage.csv) for the historical engine source and the [GFD engine synthesis](../06-engine-synthesis/README.md) for the detailed test-to-article crosswalk.

**Source:** [Original Markdown at pinned commit](https://github.com/fielddynamics/research/blob/5fc270b6c639989c227d18dbb70154c21432c1a9/docs/05-api-reference/01-api-rotation-curves.md) · Git blob `76474c455a7b753d1a828584fd3d360dc859c0f9`.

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
