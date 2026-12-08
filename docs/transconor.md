# Transconor

Builder: `scripts/build_gtfs_arcgis.py data/transconor_route_mapping.yml` · Output: `gtfs-transconor.zip`

**1 route**, 90202 `6` La Francia (sistema 6B), frequency-based. The feed has
69 stops and 6 trips.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` | Geometry and stops |
| Gaceta Oficial N°4325, **Resolución 1162 de 2015** (permits of Transconor), ficha técnica **006 LA FRANCIA**, p. 126 | Real hours per day type, trips per day and dispatch interval |

| Item | Value |
|---|---|
| Length Gaceta / ArcGIS | 16.9 / 20.5 km (same code and name, **confirmed**) |
| Weekdays and Saturdays | 04:00–22:00, every 4 min |
| Sundays and holidays | 04:30–19:40, every 7 min |

Transconor is also a member of the 6C convenio (ATCEX C6), but ArcGIS assigns
it no 6C route. The 6C fichas are therefore used for
[Expreso Campo Valdés](campovaldes.md) and [Autocol](autocol.md). Only the
"DÍA" interval is used.

## Validation

gtfs-validator v8.0.1: **0 errors**.
