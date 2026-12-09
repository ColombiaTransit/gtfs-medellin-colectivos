# Cootransblan

Builder: `scripts/build_gtfs_arcgis.py data/cootransblan_route_mapping.yml` · Output: `gtfs-cootransblan.zip`

**5 routes** in ArcGIS: **4 with frequency-based trips**, 1 spatial-only.

## Sources and decisions

```
Cootransblan - 246 family (sistema 2A)
Build: python scripts/build_gtfs_arcgis.py data/cootransblan_route_mapping.yml
Sources: Gaceta 4326 Res. 1166/2015 (2A fichas, register gacetas_4326_4327_visual_verified_2a_6d.csv)
and Gaceta 4348 Res. 2981/2015 for 246 DIRECTA (register medellin_p4_246_directa_2015_official_daytypes).
90061 246C Blanquizal Calazanía: no source - spatial-only.
2015 values as visually verified in data/resolutions/ (only the "DÍA" interval;
HMD not used; Domingo service = Sunday value - the source prints some holiday
values that differ, not modelled). Historical, current validity unconfirmed.
```

## Routes

| ArcGIS | Source | Hours and interval values (raw) | Match |
|---|---|---|---|
| 246 Blanquizal (90057) | Gaceta 4326 Res. 1166/2015 p.320 ficha 246 AL2 | dia_normal: 04:30-23:00 DÍA 8; sabado: 04:30-23:00 DÍA 8; domingo: 04:30-23:00 DÍA 16 | provisional |
| 246D Blanquizal Calazanía directa (90059) | Gaceta 4348 Res. 2981/2015 ficha 246 DIRECTA | dia_normal: 04:30-23:00 DÍA 16; sabado: 04:30-23:00 DÍA 16; domingo: 04:30-23:00 DÍA 31 | provisional |
| 246C Blanquizal Calazanía (90061) | – | – | spatial-only |
| 246i Blanquizal integrada (90063) | Gaceta 4326 Res. 1166/2015 p.371 ficha 246i | dia_normal: 04:30-23:00 DÍA 8; sabado: 04:30-23:00 DÍA 8; domingo: 04:30-23:00 DÍA 17 | confirmed |
| 246ii Blanquizal integrada (90064) | Gaceta 4326 Res. 1166/2015 p.373 ficha 246ii | dia_normal: 04:30-23:00 DÍA 8; sabado: 04:30-23:00 DÍA 8; domingo: 04:30-23:00 DÍA 17 | provisional |

Match levels: **confirmed** means the same code and name. **probable** means a
renumbered code with a matching title. **provisional** means a variant, a name or
family match only, or a non-resolution source. `route_desc` in `routes.txt`
carries the same caveat. The 2025 period model and the "DÍA" rule for 2015 are
described in [castilla.md](castilla.md) and [campovaldes.md](campovaldes.md).

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).

## Validity of the 2015 values

Res 202550079865/2025 (TRSC, Gaceta 5671) states that the 2015 system-2A
acts for TRSC (Res 1165/2015 adopting system 2A, Res 1167/2015 for TRSC's
permits) were repealed by Res 173 of 2 March 2017. The repo register
(`data/resolutions/arcgis_historical_and_later_acts_overview.csv`) lists
the Cootransblan counterpart: **Res 175 of 3 March 2017** ("restructuring
2A", route family 246/246C/246D/246i/246ii), later amended by
Res 201850002198 and 201950024605. The original texts have not been read,
so the 2015 Res 1166 values used here are most likely superseded. The
feed keeps them, marked in `route_desc`, until Res 175/2017 or a later act
is found.

