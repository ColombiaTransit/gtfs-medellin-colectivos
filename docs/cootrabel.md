# Cootrabel

Builder: `scripts/build_gtfs_arcgis.py data/cootrabel_route_mapping.yml` · Output: `gtfs-cootrabel.zip`

**2 routes** in ArcGIS: **1 with frequency-based trips**, 1 spatial-only.

## Sources and decisions

```
Cootrabel
Build: python scripts/build_gtfs_arcgis.py data/cootrabel_route_mapping.yml
90374 172-178 FUSION: municipal press release (13 Nov 2025) for pilot route 178
Nuevo Amanecer-Centro, every 20 min 04:20-21:20 Mon-Sun (register
cootrabel_178_nuevo_amanecer_2025_pilot_evidence.csv). Not an operating
resolution; same-route identity not proven -> provisional.
90141 170 Belén Las Playas: no source - spatial-only.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 170 Belén Las Playas (90141) | – | – | spatial-only |
| 172-178 FUSION Belen la Gloria (90374) | Alcaldía de Medellín, boletín 2025-11-13: ruta 178 Nuevo Amanecer-Centro (piloto) | dia_normal: 04:20-21:20 cada 20 min (lunes a domingo); sabado: 04:20-21:20 cada 20 min (lunes a domingo); domingo: 04:20-21:20 cada 20 min (lunes a domingo) | provisional |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
