# Copatra

Builder: `scripts/build_gtfs_arcgis.py data/copatra_route_mapping.yml` · Output: `gtfs-copatra.zip`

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
| 112 Las Palmas (90195) | 112 | 05:30–21:00 | 09:00–19:30 | 10 / 10 / 19 | confirmed |
| 90, 91 (sistema 6F) and 93, 94, 95 (sistema 6H): 11 routes | – | – | – | – | spatial-only. The only frequency source is Moovit (see `data/resolutions/2026_6f_6h_…`), which this project does not use. |

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
