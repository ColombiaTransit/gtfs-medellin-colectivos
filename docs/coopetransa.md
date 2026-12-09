# Coopetransa

Builder: `scripts/build_gtfs_arcgis.py data/coopetransa_route_mapping.yml` · Output: `gtfs-coopetransa.zip`

**3 routes** in ArcGIS: **2 with frequency-based trips** (069 and 57) and 1 spatial-only.
The agency is named **Coopeurbanos (Coopetransa Urbanos S.A.S., antes Coopetransa)**
because the 2026 act transfers the permit; the ArcGIS operator name is still
"Coopetransa".

## Source

**Gaceta Oficial 5871** (22 July 2026), **Res. 202650052364** of 23 June 2026.
Coopetransa ceded its four urban routes to **Coopetransa Urbanos S.A.S. –
Coopeurbanos**, and this act grants Coopeurbanos the permit. Coopetransa vehicles
may run the routes for up to six months during the transition. The act restates,
unchanged, the conditions of Res. 201750008183/2017 as amended by
**Res. 202350107467/2023** (Sistema 6E, convenio TRESCOOP 6E: Coopetransa,
Cootransmon, Cootranscol).

| Route | Length (act) | Service span | DÍA services wk = Sat / Sun | HMD wk / Sun | Interval used wk / Sun | ArcGIS |
|---|---|---|---|---|---|---|
| 056 La Esperanza | 17.97 km | 03:00–23:00 | 152 / 92 | 24 / 15 | **8 / 14 min** | 90235 (Cootranscol) |
| 057 Bello Oriente | 27.36 km | 03:00–23:00 | 181 / 109 | 19 / 12 | **7 / 12 min** | 90236 (Coopetransa) |
| 060 Santo Domingo | 14.58 km | 03:00–23:00 | 162 / 98 | 17 / 11 | **8 / 13 min** | 90237 (Cootranscol) |
| 069 El Jardín | 16.08 km | 03:00–23:00 | 228 / 137 | 24 / 15 | **6 / 9 min** | 90238 (Coopetransa) |

The act gives **counts**, not minutes. The interval is **derived** as the
1,200-minute span divided by the daily count, rounded up, with one all-day window
per day type. The peak is not modelled because the act gives no clock times for
it. `route_desc` says the interval is derived (`INTERVALO DERIVADO`).

ArcGIS lists 056 and 060 under **Cootranscol**, the TRESCOOP partner that runs
them, so those two are in the Cootranscol feed. The 069 figures match the
earlier transcription from Coopetransa's 2023 management report. These values
replace the 2015 fichas from Gaceta 4323 (C6E1 for 57, C6E4 for 56), which were
used briefly in December 2026.

## Spatial-only routes

- **069 Ramal El Jardín–La Cima (90376):** the act (parágrafo 1) allows this
  alternate route with 18–20 of the 069 vehicles, but gives it no count of its own.
  Applying the 069 count to it as well would double the service.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
