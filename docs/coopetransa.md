# Coopetransa

Builder: `scripts/build_gtfs_arcgis.py data/coopetransa_route_mapping.yml` · Output: `gtfs-coopetransa.zip`

**3 routes** in ArcGIS: **2 with frequency-based trips** (069 and 57) and 1 spatial-only.
The feed has 194 stops and 6 trips.

## Source

**Resolución 202350107467 de 2023** (28 December 2023, amending 201750008183)
governs Sistema 6E, which is run by the convenio TRESCOOP 6E (Coopetransa,
Cootransmon and Cootranscol). The original municipal act has not been retrieved.
Its ficha for route 069 is reproduced in Coopetransa's own
[2023 management report](https://coopetransa.com/wp-content/uploads/2024/05/3-Informe-de-gestion-ano-2023.pdf)
(p. 23), and the repository register transcribes it in
`data/resolutions/coopetransa_069_2023_operator_report_legal_fiche.csv`.

| Day type | Service span | DÍA (services/day) | HMD (services/peak hour) | Interval used |
|---|---|---|---|---|
| Weekday and Saturday | 03:00–23:00 | 228 | 24 | **6 min** |
| Sunday and holiday | 03:00–23:00 | 137 | 15 | **9 min** |

## How the interval is derived

The ficha gives **counts**, not minutes. The interval is therefore **derived**
as the service span divided by the daily count, rounded up: 1,200 min / 228 = 5.3,
so 6 min, and 1,200 / 137 = 8.8, so 9 min. Each day type gets one all-day window.
The peak is not modelled because there are no clock times for it. `route_desc`
says the interval is derived (`INTERVALO DERIVADO`).

## 57 Bello Oriente (update December 2026)

**Gaceta Oficial 4323** (25 September 2015), Res. 1013/2015 recodes route 057 as
**C6E1 Bello Oriente** (21.5 km), and Res. 1014/2015 (Coopetransa's permits)
holds its ficha. The DÍA interval is used, HMD not modelled, Festivo = Sunday.

| ArcGIS | Ficha | Weekday | Saturday | Sunday/holiday | DÍA interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|---|
| 57 (90236) | C6E1 Bello Oriente | 03:00–23:00 | 03:00–23:00 | 03:00–23:00 | 5 / 5 / 9 | confirmed |

These 2015 values are **probably out of date**: 6E was restructured again in 2017
and 2023 (the act used for 069 above), and Coopetransa's routes were ceded to
Coopeurbanos in 2026. The `route_desc` says so. The 2023 act's ficha for C6E1 has
not been found.

## Spatial-only routes

- **069 Ramal El Jardín–La Cima (90376):** the report gives only vehicle numbers
  for this variant, with no timetable of its own. Applying the 069 count to it as
  well would double the service.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
