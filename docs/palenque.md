# Palenque Robledal

Builder: `scripts/build_gtfs_arcgis.py data/palenque_route_mapping.yml` · Output: `gtfs-palenque.zip`

**22 routes**, all of this operator's routes in ArcGIS (sistema 2A). **16 have
frequency-based trips** from the 2025 official act and 6 are spatial-only. The
feed has 880 stops, 96 trips and 222 frequency windows.

## Data sources

| Source | What it gives us |
|---|---|
| Medellín ArcGIS `VC_Transporte/6` + `/5` | Geometry and stops |
| **Resolución 202550088689/2025** (30 Oct 2025, Gaceta 5694, ASTREA), which restructured the whole Palenque network | Service spans and maximum PP/PVE/PVM intervals per day type. Transcribed in `data/resolutions/palenque_2025_official_route_service_intervals.csv`. |
| `data/resolutions/palenque_2025_old_arcgis_to_new_legal_route_candidates.csv` | Candidate mapping from old ArcGIS routes to the new legal routes |

The 2025 act renumbered and merged routes, and the register has **not**
geometry-verified any old→new mapping. Therefore:

- Only ArcGIS routes with **exactly one** candidate get trips. They are
  **probable** when the user code is the same (251, 252, 267) and **provisional**
  when the match is by name or family only. `route_desc` states which.
- When two old routes map to one merged 2025 route (260-1 Córdoba/Torres and
  260-2 Clínica/Brisas), the legal interval is applied to **both**, which may
  overstate the service.
- Spatial-only: 250AiP and 250Aii (several possible new routes), 253D and 253I
  (Aures Paco or Mirador, not disambiguated), 250VF_C (2025 separates Villa Flora
  and Curazao) and 253iAR (the Ramal was eliminated in 2025).

## Routes with trips

| ArcGIS | 2025 legal route | Weekday: span, max PP/PVE/PVM (min) | Sunday/holiday | Match |
|---|---|---|---|---|
| 250R (90067) | 250-3 Robledales | 04:10-22:10 PP/PVE/PVM 8/15/8 | 04:40-19:20 PP/PVE/PVM 13/24/13 | provisional |
| 250iVF (90068) | 250-1i Villa Flora Integrada | 04:00-23:20 PP/PVE/PVM 6/15/6 | 04:40-21:50 PP/PVE/PVM 10/24/10 | provisional |
| 250iR (90069) | 250-2i Robledales Integrada | 04:00-23:30 PP/PVE/PVM 7/20/8 | 04:40-22:00 PP/PVE/PVM 11/30/13 | provisional |
| 250VF (90070) | 250-1 Villa Flora | 04:00-22:10 PP/PVE/PVM 8/15/9 | 04:30-19:15 PP/PVE/PVM 13/24/14 | provisional |
| 250AH (90071) | 250-4 La Huerta | 04:20-22:10 PP/PVE/PVM 9/20/9 | 04:40-19:20 PP/PVE/PVM 14/30/14 | provisional |
| 250M (90072) | 250-4i Moravia Integrada | 04:00-23:20 PP/PVE/PVM 9/25/10 | 04:25-22:00 PP/PVE/PVM 14/30/16 | provisional |
| 250AP (90073) | 250-5 Pajarito | 04:00-22:10 PP/PVE/PVM 8/15/9 | 04:30-19:20 PP/PVE/PVM 13/24/14 | provisional |
| 251 (90074) | 251 Margaritas | 03:50-20:00 PP/PVE/PVM 15/15/15 | 04:00-11:50 PP/PVE/PVM 24/24/24 | probable |
| 252 (90075) | 252 Kennedy | 04:15-20:50 PP/PVE/PVM 8/10/8 | 05:00-18:40 PP/PVE/PVM 13/16/13 | probable |
| 253iA (90078) | 253-i Aures Integrada | 04:00-23:20 PP/PVE/PVM 7/15/8 | 04:40-22:00 PP/PVE/PVM 11/24/13 | provisional |
| 260CL (90094) | 260-2 Clínica / Brisas | 04:40-21:00 PP/PVE/PVM 9/15/9 | 06:00-17:00 PP/PVE/PVM 14/24/14 | provisional |
| 260C (90095) | 260-1 Córdoba / Torres | 04:00-22:20 PP/PVE/PVM 6/20/7 | 04:45-20:40 PP/PVE/PVM 10/30/11 | provisional |
| 260i (90096) | 260-i Diamante / Seminario Integrada | 04:00-23:30 PP/PVE/PVM 3/15/5 | 04:40-22:00 PP/PVE/PVM 5/24/8 | provisional |
| 260BR (90097) | 260-2 Clínica / Brisas | 04:40-21:00 PP/PVE/PVM 9/15/9 | 06:00-17:00 PP/PVE/PVM 14/24/14 | provisional |
| 260T (90098) | 260-1 Córdoba / Torres | 04:00-22:20 PP/PVE/PVM 6/20/7 | 04:45-20:40 PP/PVE/PVM 10/30/11 | provisional |
| 267 (90099) | 267 Éxito | 04:45-20:10 PP/PVE/PVM 13/15/12 | 06:00-15:30 PP/PVE/PVM 21/24/19 | probable |

## How the 2025 values are modelled

For each day type the act gives a service span and three **maximum** intervals:
peak (PP), extreme valley (PVE) and midday valley (PVM). Only the PVE clock
boundaries are officially defined (before 04:30 and after 20:30; Gaceta 5671). So
each trip gets these windows in `frequencies.txt`:

| Window | Interval used |
|---|---|
| span start – 04:30 | PVE maximum |
| 04:30 – 20:30 | PVM maximum |
| 20:30 – span end | PVE maximum |

The peak is **not** modelled because there are no clock times for it, the same
reason the Gaceta's HMD is not used. Maximum intervals are conservative: real
service is at least this frequent. Whether these values are still in force in
2026 has not been exhaustively verified. The register screened 25 indexed 2026
acts. The builder handles several windows per day through `windows:` in the
mapping YAML.

## Validation

gtfs-validator v8.0.1: **0 errors**. Two ArcGIS stops have an address field
with only spaces. The builder now falls back to the stop's `nombre`, or to
"Parada n".
