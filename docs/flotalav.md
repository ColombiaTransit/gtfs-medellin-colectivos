# Flota la V

Builder: `scripts/build_gtfs_arcgis.py data/flotalav_route_mapping.yml` · Output: `gtfs-flotalav.zip`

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

All **5 routes are spatial-only** (stops and shapes, no trips):

| ArcGIS | Why there are no trips |
|---|---|
| 97 Cauces-Quintalinda (90175, 90176), 97 Quintalinda-El Vergel (90179) | The register puts both 097 fichas on `hold_ambiguous`: weekday and Saturday service ends at 10:30 according to the source. |
| 96 Buenos Aires (90173), 096 Horario Esp (90174) | No ficha found |

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
