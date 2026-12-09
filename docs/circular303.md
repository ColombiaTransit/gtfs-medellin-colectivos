# Ruta Circular Derecha 303

Builder: `scripts/build_gtfs_arcgis.py data/circular303_route_mapping.yml` · Output: `gtfs-circular303.zip`

**1 route**, 303 Circular Horario (ArcGIS id_ruta 90001), run jointly under a
convenio de colaboración empresarial by Santra (20–22 buses), Cootrabel (5–6),
Coonatra (16–18) and Sotrames (10–11).

## Source

**Res. 202550051386 of 11 July 2025** (Gaceta Oficial 5627, 15 July 2025),
ex-officio restructuring. It repeals Res. 201750008727 and 201750021302/2017.

| Day | Hours | PP / PVE / PVM (max. min) |
|---|---|---|
| Weekday | 04:10–21:30 | 2 / 10 / 3 |
| Saturday | 04:10–21:30 | 2 / 12 / 4 |
| Sunday/holiday | 05:00–20:50 | 3 / 16 / 5 |

Frequencies are the legal maximum intervals: PVE before 04:30 and after 20:30
(as defined in the act), PVM in between. Peak is not modelled.

## Notes

- ArcGIS files 303 under empresa "Coonatra". The Coonatra feed cannot be
  rebuilt from committed data and is not in the merged feed, so 303 gets its
  own feed. `only_listed_routes: true` in the YAML keeps the other Coonatra
  ArcGIS routes out of it.
- The act re-routes 303 via Calle 43 to avoid the Av. 80 / San Juan
  roundabout. The ArcGIS geometry (2025-08-14) may predate that change.
- The act notes 303 will be restructured again when the Metro Ligero de la 80
  starts operating.
