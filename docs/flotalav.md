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
- Fichas that the register has put on hold (`hold_*`) are **not** used: 110
  and 113M. 097 Cauces – Quinta Linda is used for its interval only (see below).
- Geometry and stops come from Medellín ArcGIS `VC_Transporte/6` + `/5`.

## Route 097: operator post (Instagram, 1 Aug 2024)

The operator's [Instagram post](https://www.instagram.com/flota_la_v/p/C-IokZjRudk/)
(1 August 2024) gives the service hours of route 097:

| Service | Mon–Fri | Saturday | Sunday / holiday |
|---|---|---|---|
| Route 097 | 04:00–22:10 | 04:00–21:30 | 04:00–21:00 |
| Entry to the Minorista | 04:00–06:30 | 04:00–09:00 | 04:00–09:00 |

This explains the 2015 anomaly: the ficha's end time "10:30" is almost
certainly 10:30 p.m.

- **90175** (97 Cauces-Quintalinda) uses the hours from the post and the DÍA
  interval of the 2015 ficha "097 Cauces – Quinta Linda" (Gaceta 4327 p. 398):
  **3 / 3 / 5 min** (weekday / Saturday / Sunday-holiday). The post gives no
  intervals. Match: probable.
- **90176** is the second ArcGIS record of 97 Cauces-Quintalinda. It may be the
  Minorista variant, but that is not certain, so it stays spatial-only:
  applying the ficha to both records would double the frequency.
- **90179** (Quintalinda – El Vergel) stays spatial-only. Its ficha prints DÍA
  48/47/85 against a peak (HMD) of 4, a source anomaly.
- The Minorista entry window is not modelled.

## Routes

| ArcGIS | Status |
|---|---|
| 97 Cauces-Quintalinda (90175) | Trips: hours from the 2024 Instagram post, interval from the 2015 ficha |
| 97 Cauces-Quintalinda (90176) | Spatial-only (second record) |
| 97 Quintalinda-El Vergel (90179) | Spatial-only (2015 ficha anomalous) |
| 96 Buenos Aires (90173), 096 Horario Esp (90174) | Spatial-only (no ficha) |

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
