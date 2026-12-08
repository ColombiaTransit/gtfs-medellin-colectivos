# Flota Nueva Villa

Builder: `scripts/build_gtfs_arcgis.py data/flotanuevavilla_route_mapping.yml` · Output: `gtfs-flotanuevavilla.zip`

**7 routes** in ArcGIS: **2 with frequency-based trips**, 5 spatial-only.

## Sources and decisions

```
Flota Nueva Villa - sistema 6D
Build: python scripts/build_gtfs_arcgis.py data/flotanuevavilla_route_mapping.yml
Source: Gaceta 4327 Res. 1019/2015 (6D, Flota Nueva Villa / Cootracovi), register
gacetas_4326_4327_visual_verified_2a_6d.csv.
Spatial-only: 080 V-M, 080 V-33, 080 V-O (register: HISTORICAL_PRINT_ANOMALY_REVIEW);
082 V-LAD (register: directa variant, do not reuse base frequency);
082 V-LA PILOTO (parked by the project owner).
2015 values as visually verified in data/resolutions/ (only the "DÍA" interval;
HMD not used; Domingo service = Sunday value - the source prints some holiday
values that differ, not modelled). Historical, current validity unconfirmed.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 080 V-33 Villa Hermosa - La Mansión-Directa La 33 (90226) | – | – | spatial-only |
| 080 V-M Villa Hermosa - La Mansión (90227) | – | – | spatial-only |
| 080 V-O Villa Hermosa - La Mansión-Directa Oriental (90228) | – | – | spatial-only |
| 81 Villa Hermosa - Derecho (90229) | Gaceta 4327 Res. 1019/2015 p.534 ficha 081 | dia_normal: 04:00-23:00 DÍA 8; sabado: 04:00-23:00 DÍA 8; domingo: 04:00-23:00 DÍA 15 | confirmed |
| 082 V-LA Villa Hermosa - Los Ángeles (90230) | Gaceta 4327 Res. 1019/2015 p.536 ficha 082 | dia_normal: 05:00-21:00 DÍA 8; sabado: 05:00-21:00 DÍA 8; domingo: 05:00-21:00 DÍA 16 | provisional |
| 082 V-LAD Villa Hermosa - Los Ángeles - Directa (90231) | – | – | spatial-only |
| 082 V-LA PILOTO Villa Hermosa-Los Angeles-Hospital la Piloto (90370) | – | – | spatial-only |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
