# Metrosán

Builder: `scripts/build_gtfs_arcgis.py data/metrosan_route_mapping.yml` · Output: `gtfs-metrosan.zip`

**11 routes**, all with frequency-based trips. The feed has 191 stops, 63 trips
and 136 frequency windows. It serves San Javier and Comuna 13 and is integrated
with Metro Line B.

> **Update December 2026:** this feed was first built from Gaceta 4325 (2015)
> only, with an **assumed** headway for 229i borrowed from 226i. It now uses the
> newer official acts already transcribed in `data/resolutions/`. The old
> `build_gtfs_metrosan.py` has been removed.

## Sources

| Routes | Source |
|---|---|
| 225i-1, 226i, 226i-D, 227i-1, 227i-A, 227i-B, 227i-C, 228i | **Resolución 202550079848/2025** (ASTREA, Gaceta 5671): Metrosán's 2025 restructuring into codes 225-i … 228-i. Crosswalk: `data/resolutions/2025_metrosan_legal_to_arcgis_crosswalk.csv` (strong name plus family code). |
| 229i Barrio Nuevo | **Resolución 202650039611/2026** (Gaceta 5830): a joint service of Tax Maya, Conducciones América and Metrosán. It is built **once**, here, because ArcGIS assigns 90377 to Metrosán. This **replaces the earlier assumption**. |
| 225i-2 Colinas, 227iB-2 Socorro | Not in the 2025 table, so the feed uses the **Gaceta 4325 (2015)** fichas as visually verified in `data/resolutions/gaceta_4325_visual_verified.csv` (DÍA interval, general window). |

Geometry and stops come from Medellín ArcGIS `VC_Transporte/6` + `/5`. The
2025 act prints its values once per legal route and leaves the return-direction
row blank. The values are applied to both ArcGIS directions; they are not doubled.

## Routes

| ArcGIS | Source | Weekday (raw) | Sunday/holiday (raw) |
|---|---|---|---|
| 225i-1 (90307) | Res. 202550079848/2025 ruta 225-i 20 DE JULIO | 04:15-23:25 PP/PVE/PVM 5/10/8 | 04:45-22:30 PP/PVE/PVM 8/16/13 |
| 225i-2 (90308) | Gaceta 4325 Res. 1154/2015 p.198 ficha 225-i2 COLINA | 04:30-23:00 DÍA 12 | 04:30-23:00 DÍA 22 |
| 226i (90309) | Res. 202550079848/2025 ruta 226-1i EL SALADO | 04:07-23:25 PP/PVE/PVM 5/10/8 | 04:39-22:30 PP/PVE/PVM 8/16/13 |
| 226i-D (90310) | Res. 202550079848/2025 ruta 226-2i EL DEPÓSITO | 04:46-23:00 PP/PVE/PVM 13/15/15 | 05:15-20:00 PP/PVE/PVM 21/24/24 |
| 227i-1 (90311) | Res. 202550079848/2025 ruta 227-4i QUINTAS | 04:07-23:25 PP/PVE/PVM 5/10/8 | 04:39-22:30 PP/PVE/PVM 8/16/13 |
| 227i-A (90312) | Res. 202550079848/2025 ruta 227-1i LAS PEÑITAS | 04:07-23:25 PP/PVE/PVM 6/10/8 | 04:39-22:30 PP/PVE/PVM 10/16/13 |
| 227i-B (90313) | Res. 202550079848/2025 ruta 227-2i LA GABRIELA | 04:30-23:25 PP/PVE/PVM 11/15/15 | 05:30-22:30 PP/PVE/PVM 18/24/24 |
| 227iB-2 (90314) | Gaceta 4325 Res. 1154/2015 p.210 ficha 227-iB2 SOCORRO | 04:30-23:00 DÍA 11 | 04:30-23:00 DÍA 20 |
| 227i-C (90315) | Res. 202550079848/2025 ruta 227-3i LA CASETA | 04:10-23:25 PP/PVE/PVM 5/10/8 | 04:39-22:30 PP/PVE/PVM 8/16/13 |
| 228i (90316) | Res. 202550079848/2025 ruta 228-i CONQUISTADORES | 04:15-23:25 PP/PVE/PVM 5/10/8 | 04:39-22:30 PP/PVE/PVM 8/16/13 |
| 229i (90377) | Res. 202650039611/2026 ruta 229-i Barrio Nuevo / Barrio Estación | 4:07-23:25 PP/PVE/PVM 6/10/8 | 4:39-22:30 PP/PVE/PVM 10/20/15 |

The 2025/2026 values are maximum intervals for the peak (PP), extreme valley
(PVE) and midday valley (PVM). The model is the same as in
[castilla.md](castilla.md): PVE before 04:30 and after 20:30, PVM from 04:30 to
20:30, and no peak.

## Known gaps

- **229i:** the Destino-Origen direction has only 1 ArcGIS stop, so only the
  Origen-Destino trips are built.
- **Earlier 2015 values:** the first version used 7/7/13 for 227i-1 Quintas,
  but the verified ficha reads 9/9/17. That route now uses the 2025 values, so
  the mistake no longer affects the feed.
- metrosan.co's Google My Maps (`mid_reference`) are kept for reference only and are not used.

## Validation

gtfs-validator v8.0.1: **0 errors** (built on `raw/medellin_raw` from 2026-12-06).
