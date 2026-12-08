# Invetrans

Builder: `scripts/build_gtfs_arcgis.py data/invetrans_route_mapping.yml` · Output: `gtfs-invetrans.zip`

**2 routes** in ArcGIS: **2 with frequency-based trips**, 0 spatial-only.

## Sources and decisions

```
Invetrans - Ruta Comercial Hotelera (304/305)
Build: python scripts/build_gtfs_arcgis.py data/invetrans_route_mapping.yml
Source: Resolución 202550076150/2025 (ASTREA, Gaceta 5671); crosswalk
data/resolutions/2025_salud_hotelera_arcgis_code_mapping.csv (exact code + direction name;
geometry not verified).
Period model for 2025 acts (same as castilla/palenque): span start - 04:30 and
20:30 - span end at the extreme-valley (PVE) maximum, 04:30 - 20:30 at the
midday-valley (PVM) maximum; peak not modelled (no clock times). A service
that only has a peak value (e.g. 16:00-19:00 directas) uses that peak value.
Current 2026 validity not exhaustively verified.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 304 Comercial Hotelera derecha (90009) | Res. 202550076150/2025 ruta 304 Ruta Comercial Hotelera Horario | dia_normal: 04:25-20:00 PP/PVE/PVM 10/20/15; sabado: 04:25-19:00 PP/PVE/PVM 12/20/18; domingo: 06:00-18:00 PP/PVE/PVM 16/30/24 | confirmed |
| 305 Comercial Hotelera izquierda (90010) | Res. 202550076150/2025 ruta 305 Ruta Comercial Hotelera Izquierda | dia_normal: 04:30-20:00 PP/PVE/PVM 10/20/15; sabado: 04:30-19:00 PP/PVE/PVM 12/20/18; domingo: 06:00-18:00 PP/PVE/PVM 16/30/24 | confirmed |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
