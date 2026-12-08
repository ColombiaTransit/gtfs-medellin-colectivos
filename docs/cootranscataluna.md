# Cootranscataluña

Builder: `scripts/build_gtfs_arcgis.py data/cootranscataluna_route_mapping.yml` · Output: `gtfs-cootranscataluna.zip`

## Source

Sistema de Rutas **6A** is run jointly by SICO UT (Flota La V, Copatra, Flota La
Milagrosa, Cootranscataluña and Coopcerquin). Frequencies and hours come from
**Gaceta Oficial N°4327 (2015), Resolución 1047/2015**. The same 6A fichas also
appear in Res. 1046, 1048, 1049 and 1151. The values are taken from the
repository's visually verified register
[`data/resolutions/gaceta_4327_res_1047_visual_verified.csv`](../data/resolutions/gaceta_4327_res_1047_visual_verified.csv).

- These are **historical 2015 official values**. Whether they are still in force
  in 2026 has **not** been confirmed, and every `route_desc` says so.
- Only the "DÍA" interval is used, not HMD (peak). Festivo equals Domingo.
- Fichas that the register has put on hold (`hold_*`) are **not** used: 097,
  110 and 113M.
- Geometry and stops come from Medellín ArcGIS `VC_Transporte/6` + `/5`.

## Routes

| ArcGIS | Ficha | Weekday / Sat | Sun+hol | Interval day/Sat/Sun | Match |
|---|---|---|---|---|---|
| 102 Ávila-Iglesia Cataluña (90183) | 102 | 03:50–22:45 | 04:40–21:45 | 5 / 4 / 8 | confirmed |
| 102A Pablo Escobar-Cataluña (90187) | 102A | 03:50–22:45 | 04:40–21:45 | 3 / 3 / 6 | confirmed |
| 102D (90184) | – | – | – | – | spatial-only (direct variant without a ficha of its own) |

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
