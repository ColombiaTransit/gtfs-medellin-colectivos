# Cootranspinal – Sistema 6F

Builder: `scripts/build_gtfs_arcgis.py data/cootranspinal_route_mapping.yml` · Output: `gtfs-cootranspinal.zip`

## Source

**Gaceta Oficial 4323** (25 September 2015), Res. 896/2015 (restructuring of 6F) and Res. 898/2015 (Cootranspinal's permits; convenio SITRANSCO with Cootransmallat and Copatra): fichas técnicas with hours
per day type and dispatch intervals. The feed uses the DÍA interval; the peak
(HMD) interval is not modelled. Festivo = Sunday. Classified as
`official_2015` in the coverage report.

- These are **historical 2015 official values** and **probably out of date**. Sistema 6F was amended later: Res. 201750005329 (2017), 201850052586 (2018), 202150041167 (2021), 202350089536 and 202350086596 (2023), listed in the Secretaría de Movilidad's management report (`data/resolutions/operator_coverage.csv`). Their texts have not been retrieved. Every `route_desc` says so.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte`. ArcGIS splits a route into destination variants; a ficha is applied to **one** variant only, so the legal frequency is not multiplied.

## Routes with trips

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 87 (90239) | 87 Pinar Torres | 04:00–22:30 | 04:30–22:30 | 05:00–22:00 | 4 / 6 / 9 | confirmed |
| 88 (90241) | 88 Pinar Torres | 03:50–23:00 | 04:30–23:00 | 05:00–22:00 | 4 / 4 / 7 | confirmed |

## Spatial-only routes

- **087 Horario Especial (90240):** no separate ficha; spatial-only (applying 87 again would double the service).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
