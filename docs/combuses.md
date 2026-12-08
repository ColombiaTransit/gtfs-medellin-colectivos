# Combuses

Builder: `scripts/build_gtfs_arcgis.py data/combuses_route_mapping.yml` · Output: `gtfs-combuses.zip`

**2 routes** in ArcGIS: **1 with frequency-based trips**, 1 spatial-only.

## Sources and decisions

```
Combuses - Circular 286 and Circular 313
Build: python scripts/build_gtfs_arcgis.py data/combuses_route_mapping.yml
313: Resolución 202550076168/2025 (Gaceta 5667, pp. 55-57, original PDF visually
verified in the register): ONE joint service with a single coordinated dispatch by
Combuses, Coometropol, Coinvetrans and Autobuses El Poblado Laureles. ArcGIS assigns
90004 to Combuses, so it is built here ONCE (not in the other operators' feeds).
286 (90002): no source - spatial-only.
Period model for 2025 acts (same as castilla/palenque): span start - 04:30 and
20:30 - span end at the extreme-valley (PVE) maximum, 04:30 - 20:30 at the
midday-valley (PVM) maximum; peak not modelled (no clock times). A service
that only has a peak value (e.g. 16:00-19:00 directas) uses that peak value.
Current 2026 validity not exhaustively verified.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 286 Circular 286 (90002) | – | – | spatial-only |
| 313 Terminal del Norte-Terminal del Sur (90004) | Res. 202550076168/2025 (Gaceta 5667) ruta 313 | dia_normal: 04:00-22:00 PP/PVE/PVM 7/15/8; sabado: 04:00-22:00 PP/PVE/PVM 7/15/8; domingo: 04:45-21:00 PP/PVE/PVM 12/15/12 | confirmed |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
