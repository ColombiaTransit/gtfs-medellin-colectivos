# Cootracovi

Builder: `scripts/build_gtfs_arcgis.py data/cootracovi_route_mapping.yml` · Output: `gtfs-cootracovi.zip`

**3 routes** in ArcGIS: **1 with frequency-based trips**, 2 spatial-only.

## Sources and decisions

```
Cootracovi - sistema 6D
Build: python scripts/build_gtfs_arcgis.py data/cootracovi_route_mapping.yml
Source: Gaceta 4327 Res. 1019/2015, ficha 085 LA HONDA (printed 04:00-24:00).
Spatial-only: 085 L H MINO (register: minorista variant differs from base 085),
085 L C La Cruz (no source).
2015 values as visually verified in data/resolutions/ (only the "DÍA" interval;
HMD not used; Domingo service = Sunday value - the source prints some holiday
values that differ, not modelled). Historical, current validity unconfirmed.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 085 La Honda (90232) | Gaceta 4327 Res. 1019/2015 p.538 ficha 085 | dia_normal: 04:00-24:00 DÍA 3; sabado: 04:00-24:00 DÍA 3; domingo: 04:00-24:00 DÍA 7 | confirmed |
| 085 L C La Cruz (90335) | – | – | spatial-only |
| 085 L H MINO La Honda Minorista (90337) | – | – | spatial-only |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
