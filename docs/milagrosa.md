# Flota la Milagrosa

Builder: `scripts/build_gtfs_arcgis.py data/milagrosa_route_mapping.yml` · Output: `gtfs-milagrosa.zip`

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
| 111 El Salvador (90193) | 111 | 04:15–22:10 | 04:45–21:45 | 4 / 4 / 8 | confirmed |
| 111 El Salvador derecho (90191) | 111 | same | same | same | **provisional** (variant) |
| 111 El Salvador Barrio Nacional (90343) | 111 | same | same | same | **provisional** (variant) |
| 113B Ávila (90197) | 113B | 04:30–22:10 | 05:00–21:40 | 9 / 11 / 14 | confirmed |
| 113 Ávila – Cataluña (90199) | 113 | 04:00–22:30 | 05:00–22:00 | 6 / 6 / 11 | **provisional** (source title ambiguous: 113 / 113M Ávila) |
| 110 La Milagrosa (90188) | – | – | – | – | spatial-only (register: `hold_invalid_zero`) |
| 113M Pablo E. (90198) | – | – | – | – | spatial-only (register: `hold_ambiguous`) |

For the three variants of 111 there is only one ficha from 2015. It is applied
to each variant, which may overstate the service. The same approach is used for
Aranjuez 024/041 and Tax Maya C23i.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
