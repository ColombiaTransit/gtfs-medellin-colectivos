# Cootransvi – Sistema 6H

Builder: `scripts/build_gtfs_arcgis.py data/cootransvi_route_mapping.yml` · Output: `gtfs-cootransvi.zip`

## Source

**Gaceta Oficial 4323** (25 September 2015), Res. 1003/2015 (restructuring of 6H) and Res. 1004/2015 (Cootransvi's permits): fichas técnicas with hours
per day type and dispatch intervals. The feed uses the DÍA interval; the peak
(HMD) interval is not modelled. Festivo = Sunday. Classified as
`official_2015` in the coverage report.

- These are **historical 2015 official values** and **probably out of date**. Sistema 6H was amended later for Cootransi and Cootransvi: Res. 201750022231 (2017), 201950077279 (2019), 202050056226 (2020, operating changes to 103/107) and 202350008449 (2023, route change), listed in the Secretaría de Movilidad's management report. Their texts have not been retrieved. Every `route_desc` says so.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte`. ArcGIS splits a route into destination variants; a ficha is applied to **one** variant only, so the legal frequency is not multiplied.

## Routes with trips

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 107 (90278) | 107 Perlas | 03:35–23:30 | 04:00–23:00 | 04:00–23:00 | 4 / 6 / 8 | confirmed |

## Spatial-only routes

- **107 San Antonio, Ratón Pelao and the Minorista variants (5 routes):** ArcGIS variants without a ficha of their own; spatial-only.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
