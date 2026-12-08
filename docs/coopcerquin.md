# Coopcerquin

Builder: `scripts/build_gtfs_arcgis.py data/coopcerquin_route_mapping.yml` · Output: `gtfs-coopcerquin.zip`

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
| 99 Cerros de Quintalinda (90180) | 099 Cerros de Quinta Linda | 04:00–22:00 | 04:20–21:30 | 4 / 4 / 7 | confirmed |
| 099 Horario Esp (90181) | – | – | – | – | spatial-only (special schedule not in any ficha) |

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
