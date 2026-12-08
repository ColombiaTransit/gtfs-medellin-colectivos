# Autobuses Poblado Laureles

Builder: `scripts/build_gtfs_pobladolaureles.py` · Output: `gtfs-pobladolaureles.zip`

**8 routes**, all of this operator's routes in ArcGIS: 6 frequency-based
(Gaceta) and 2 spatial-only. The feed has 376 stops and 36 trips.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` (`empresa` = "Autobuses Poblado Laureles") | Current per-direction geometry and stops |
| Gaceta Oficial N°4325, Sistema 8A Corredor San Juan – Carrera 92, fichas técnicas | Hours and DÍA dispatch interval for 6 routes |

| Route | id_ruta | Hours | Interval day/Sat/Sun (min) | Match |
|---|---|---|---|---|
| 190 Laureles Parque | 90282 | 05:00–22:00 | 6 / 6 / 11 | confirmed |
| 191 Laureles Éxito | 90283 | 04:00–22:00 | 6 / 6 / 11 | confirmed |
| 192 Laureles Nogal #1 | 90284 | 05:00–22:00 | 5 / 5 / 10 | confirmed |
| 193 Laureles Nogal #2 | 90285 | 05:00–21:00 | 8 / 8 / 15 | confirmed |
| 193i Estadio–Bolivariana–Laureles | 90286 | 04:00–23:00 | 7 / 7 / 13 | provisional |
| 193ii Estadio–Laureles Santa Teresita | 90287 | 04:00–23:00 | 13 / 13 / 24 | provisional |
| 302 Circular Antihorario | 90003 | – | – | spatial-only (not in Gaceta) |
| 287 Terminal de Transporte Norte | 90172 | – | – | spatial-only (not in Gaceta) |

For each route's exact values see `data/pobladolaureles_route_mapping.yml`.

## Open questions

- **Same company as "Autobuses El Poblado"?** autopobla.com.co ("Autobuses
  El Poblado Laureles") lists about 35 routes (130, 130a, 132A, 133, …).
  ArcGIS has 8 under this name, and the older El Poblado scrape had 11. This
  feed and the separate GTFS-Flex feed ([elpoblado.md](elpoblado.md)) have not
  been reconciled yet.
- Only the "DÍA" interval is used, not HMD (peak). Festivo equals Domingo.

## Validation

gtfs-validator v8.0.1: **0 errors** (rebuilt on `raw/medellin_raw` from 2026-12-06).
