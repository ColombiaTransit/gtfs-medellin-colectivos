# Cootranscol – Sistema 6E

Builder: `scripts/build_gtfs_arcgis.py data/cootranscol_route_mapping.yml` · Output: `gtfs-cootranscol.zip`

## Source

**Gaceta Oficial 4323** (25 September 2015), Res. 1013/2015 (restructuring of 6E; route 056 recoded as C6E4) and Res. 1015/2015 (Cootranscol's permits; convenio TRESCOOP 6E): fichas técnicas with hours
per day type and dispatch intervals. The feed uses the DÍA interval; the peak
(HMD) interval is not modelled. Festivo = Sunday. Classified as
`official_2015` in the coverage report.

- These are **historical 2015 official values**. Sistema 6E was restructured again by Res. 201750008183 (2017) and Res. 202350107467 (2023), which have not been retrieved, so the 2015 values are probably out of date; every `route_desc` says so.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte`. ArcGIS splits a route into destination variants; a ficha is applied to **one** variant only, so the legal frequency is not multiplied.

## Routes with trips

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 56 (90235) | C6E4 La Esperanza | 03:00–23:00 | 03:00–23:00 | 03:00–23:00 | 4 / 4 / 7 | confirmed |

## Spatial-only routes

- **60 Santo Domingo (90237):** Res. 1013/2015 merged 060M/060B into C6E1/C6E2; no ficha of its own, spatial-only.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
