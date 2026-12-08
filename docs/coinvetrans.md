# Coinvetrans

Builder: `scripts/build_gtfs_arcgis.py data/coinvetrans_route_mapping.yml` · Output: `gtfs-coinvetrans.zip`

**4 routes** in ArcGIS: **4 with frequency-based trips**, 0 spatial-only.

## Sources and decisions

```
Coinvetrans - Ruta de la Salud (308/309 + directas)
Build: python scripts/build_gtfs_arcgis.py data/coinvetrans_route_mapping.yml
Source: Resolución 202550076150/2025; crosswalk data/resolutions/2025_salud_hotelera_arcgis_code_mapping.csv.
308-2/309-2 (directas) only run weekdays 16:00-19:00 and only have a peak value.
Coinvetrans is also one of the four joint operators of Circular 313 - that
service is built once, in data/combuses_route_mapping.yml (ArcGIS assigns 90004 to Combuses).
Period model for 2025 acts (same as castilla/palenque): span start - 04:30 and
20:30 - span end at the extreme-valley (PVE) maximum, 04:30 - 20:30 at the
midday-valley (PVM) maximum; peak not modelled (no clock times). A service
that only has a peak value (e.g. 16:00-19:00 directas) uses that peak value.
Current 2026 validity not exhaustively verified.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 308 Ruta de la Salud derecha (90011) | Res. 202550076150/2025 ruta 308-1 Ruta de la Salud Horario | dia_normal: 04:15-20:00 PP/PVE/PVM 8/15/8; sabado: 04:15-19:00 PP/PVE/PVM 10/18/10; domingo: 05:55-17:55 PP/PVE/PVM 13/24/13 | probable |
| 308D Ruta de la Salud derecha directa (90012) | Res. 202550076150/2025 ruta 308-2 Ruta de la Salud Horario Directa | dia_normal: 16:00-19:00 PP/PVE/PVM 15/-/- | provisional |
| 309 Ruta de la Salud izquierda (90013) | Res. 202550076150/2025 ruta 309-1 Ruta de la Salud Antihorario | dia_normal: 04:15-20:00 PP/PVE/PVM 8/15/8; sabado: 04:20-19:05 PP/PVE/PVM 10/18/10; domingo: 06:00-18:00 PP/PVE/PVM 13/24/13 | probable |
| 309D Ruta de la Salud izquierda directa (90014) | Res. 202550076150/2025 ruta 309-2 Ruta de la Salud Antihorario Directa | dia_normal: 16:00-19:00 PP/PVE/PVM 15/-/- | provisional |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
