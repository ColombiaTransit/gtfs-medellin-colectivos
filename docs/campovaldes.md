# Expreso Campo Valdés

Builder: `scripts/build_gtfs_arcgis.py data/campovaldes_route_mapping.yml` · Output: `gtfs-campovaldes.zip`

**7 routes**, every route this operator has in ArcGIS (sistema 6C). 5 have
frequency-based trips (3 confirmed, 2 provisional) and 2 are spatial-only.
The feed has 284 stops and 30 trips.

This is the first operator built with the **generic builder**
`scripts/build_gtfs_arcgis.py`. All operator-specific settings (ArcGIS
`empresa`, agency, output name, routes and schedules) live in the mapping YAML.

## Data sources

| Source | What it gives us | Where |
|---|---|---|
| Medellín ArcGIS transport layers (`VC_Transporte/6` routes, `/5` stops) | Current per-direction geometry and stops for the 7 `id_ruta`s (90212–90224) | `raw/medellin_raw/` |
| Gaceta Oficial N°4325, **Resolución 1043 de 2015**, which applies only to Expreso Campo Valdés S.A. (PDF pp. 25–46; *fichas técnicas* 6C1–6C9 on pp. 27–43) | Service hours, trips per day and dispatch interval per route of Sistema de Rutas 6C | `data/campovaldes_route_mapping.yml` |

Sistema 6C is operated jointly under the convenio **ATCEX C6**
(Cooptransnor, Autocol, Expreso Campo Valdés and Transconor). The same nine
fichas also appear under Resolución 1042 (Transconor, pp. 5–21). ArcGIS
assigns the Popular (031) and Campo Valdés (51-52) routes to this operator.

## Matching

Gaceta lengths cover the full loop, so they are compared with ArcGIS
Origen-Destino plus Destino-Origen.

| ArcGIS | id_ruta | Gaceta | Length Gaceta / ArcGIS (km) | Interval day/Sat/Sun (min) | Match |
|---|---|---|---|---|---|
| 031 P-C Popular Centro | 90212 | 6C2 Popular-Centro | 22.4 / 21.2 | 18 / 18 / 33 | confirmed |
| 031 P-F Popular Ferrocarril | 90214 | 6C3 Popular-Ferrocarril | 21.3 / 20.2 | 18 / 18 / 33 | confirmed |
| 51-52 CV-O Campo Valdés Oriental | 90223 | 6C7 Campo Valdez-Oriental | 14.1 / 14.0 | 18 / 17 / 32 | confirmed |
| 51-52 CV-C Campo Valdés Centro | 90220 | 6C8 Campo Valdez-Centro | 22.3 / **14.2** | 18 / 17 / 32 | **provisional** |
| 51-52 CV-F Campo Valdés Ferrocarril | 90222 | 6C9 Campo Valdez-Ferrocarril | 21.2 / **13.1** | 18 / 17 / 32 | **provisional** |
| 031 P-SD Popular Centro San Diego | 90215 | none | – / 23.6 | – | spatial-only |
| 51-52 CV-SD Campo Valdés San Diego | 90224 | none | – / 19.0 | – | spatial-only |

- The current CV-C and CV-F routes are about 8 km shorter than in 2015. Per
  project policy the **ArcGIS geometry is trusted** and the 2015 frequency is
  kept on it. `route_desc` marks both routes as PROVISIONAL.
- The San Diego variants did not exist in the 2015 6C system. Ficha 6C1
  Popular-Oriental (14.1 km) is **not** used for P-SD (23.6 km, different terminus).
- Only the "DÍA" interval is used, not HMD (peak), because the Gaceta gives
  no clock times for the peak windows. Festivo equals Domingo in every 6C
  ficha, so no separate holiday service is modelled.

## ⚠️ Service hours: assumed 03:00–22:00

Every 6C ficha says **"HORARIO DE SERVICIO: DE 3:00:00 A 2:00:00"**. That
can't be right:

- The ficha's own numbers don't fit it. 60–62 trips per day at an 18-minute
  interval is about 18–19 hours of service, not 23.
- The 6B fichas (Aranjuez system, Resolución 1159/1160, same Gaceta) give
  realistic hours per day type. For example, 022 runs 03:25–21:04 on
  weekdays and Saturdays and 04:20–20:30 on Sundays.

**Decision (project owner, December 2026):** use **03:00–22:00** for every day
type. The start time comes from the ficha; the end time is derived from the
trip count times the interval. It is an **assumption**, and every route's
`route_desc` marks it as `HORARIO ASUMIDO`. The same rule applies to the other
6C operators (Autocol, Transconor).

## Validation

gtfs-validator v8.0.1: **0 errors**. The warnings are for the 2 spatial-only
routes (`stop_without_stop_time` 92, `unused_shape` 4), plus a missing
feed contact and mixed-case fields.
