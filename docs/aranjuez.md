# Transportes Aranjuez Santa Cruz (system 6B)

Builder: `scripts/build_gtfs_arcgis.py data/aranjuez_route_mapping.yml` · Output: `gtfs-aranjuez.zip`

**7 routes**, all with official 2026 maximum intervals (2 provisional).

## Source

**Res. 202650052363 of 23 June 2026** (Gaceta Oficial 5859, 3 July 2026;
republished in Gaceta 5871): ex-officio restructuring of system 6B for Aranjuez
Santa Cruz, Transconor and Combuses. It repeals Res. 1161 and 1163/2015,
391/2017, 20170006872, 202050037299, 202050065694, 202150040743, 202350097300
and 202450094965, replacing the 2015 fichas (Res. 1160/2015) used before.

Frequencies are the legal **maximum** dispatch intervals: span start–04:30 and
20:30–end use the extreme-valley maximum (PVE, defined in the act as before 04:30
and after 20:30), 04:30–20:30 the midday-valley maximum (PVM). Peak (PP) is not
modelled because the act gives no peak clock times. Values in the table are
`hours PP/PVE/PVM`.

The ArcGIS geometry (2025-08-14) predates the act, which modifies several
routes. Crosswalk: `data/resolutions/2026_6b_8a_legal_to_arcgis_crosswalk.csv`.

| ArcGIS | Legal 2026 | Weekday | Saturday | Sunday | Match |
|---|---|---|---|---|---|
| 90203 22 | 022 Santa Cruz / Terminal | 03:45-22:30 PP/PVE/PVM 5/8/6 | 03:45-22:30 PP/PVE/PVM 5/8/6 | 04:20-20:00 PP/PVE/PVM 10/10/10 | confirmed |
| 90205 23 | 023 Popular | 04:20-22:30 PP/PVE/PVM 4/8/5 | 04:20-22:30 PP/PVE/PVM 4/8/5 | 04:20-20:00 PP/PVE/PVM 10/10/10 | confirmed |
| 90206 24 | 024-1 Playón / Hueco | 03:45-19:30 PP/PVE/PVM 8/12/12 | 03:45-19:30 PP/PVE/PVM 8/12/12 | 05:00-18:00 PP/PVE/PVM 10/10/10 | probable |
| 90207 24 | 024-2 Playón / Oriental | 03:50-19:30 PP/PVE/PVM 8/12/12 | 03:50-19:30 PP/PVE/PVM 8/12/12 | 05:08-18:30 PP/PVE/PVM 10/10/10 | confirmed |
| 90209 041D | 041-1 Aranjuez Anillo | 03:50-22:30 PP/PVE/PVM 5/8/6 | 03:50-22:30 PP/PVE/PVM 5/8/6 | 04:40-20:00 PP/PVE/PVM 14/14/14 | provisional |
| 90210 041I | 041-1 Aranjuez Anillo | 03:50-22:30 PP/PVE/PVM 5/8/6 | 03:50-22:30 PP/PVE/PVM 5/8/6 | 04:40-20:00 PP/PVE/PVM 14/14/14 | provisional |
| 90211 42 | 042 Aranjuez Intermedia | 04:30-22:30 PP/PVE/PVM 5/7/7 | 04:30-22:30 PP/PVE/PVM 5/7/7 | 05:00-20:00 PP/PVE/PVM 12/12/12 | confirmed |

- 024 Playón de los Comuneros → 024-1 Playón / Hueco (probable);
  024O → 024-2 Playón / Oriental.
- The two 041A ring variants (041D/041I in ArcGIS) became 041-1 Aranjuez Anillo
  and 041-2 Guadalupe / San Antonio, without saying which is which. Both ArcGIS
  records use the 041-1 values (041-2 is nearly identical; Sunday 12 instead
  of 14 min, end 21:00 instead of 20:00). **Provisional.**
- Without ArcGIS geometry (no trips): 024-3 Playón / Madre Laura (candidate
  90375 "024 Barrial", no operator in the layer), 024-4 Playón Combinada
  (evenings only).
- 041-1 and 041-2 are operated jointly with Combuses (24–29 vehicles). Aranjuez
  capacity: 131–150 vehicles.
