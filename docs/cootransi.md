# Cootransi – Sistema 6H

Builder: `scripts/build_gtfs_arcgis.py data/cootransi_route_mapping.yml` · Output: `gtfs-cootransi.zip`

## Source

**Gaceta Oficial 4323** (25 September 2015), Res. 1003/2015 (restructuring of 6H) and Res. 1005/2015 (Cootransi's permits; convenio Transporte Centro Oriental with Copatra and Cootransvi): fichas técnicas with hours
per day type and dispatch intervals. The feed uses the DÍA interval; the peak
(HMD) interval is not modelled. Festivo = Sunday. Classified as
`official_2015` in the coverage report.

- These are **historical 2015 official values** and **probably out of date**. Sistema 6H was amended later for Cootransi and Cootransvi: Res. 201750022231 (2017), 201950077279 (2019), 202050056226 (2020, operating changes to 103/107) and 202350008449 (2023, route change), listed in the Secretaría de Movilidad's management report. Their texts have not been retrieved. Every `route_desc` says so.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte`. ArcGIS splits a route into destination variants; a ficha is applied to **one** variant only, so the legal frequency is not multiplied.

## Routes with trips

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 103 (90274) | 103 La Sierra | 03:30–23:30 | 04:30–23:00 | 05:00–22:00 | 4 / 6 / 9 | probable |

## Spatial-only routes

- **103 Sierra Minorista, Mirlas, Mirlas Minorista:** ArcGIS destination variants without a ficha of their own; spatial-only.
- The ArcGIS 103 Sierra line is ~22.6 km (both directions) against 10.5 km in the ficha, hence `probable`.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
