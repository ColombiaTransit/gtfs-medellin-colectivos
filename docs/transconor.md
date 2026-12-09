# Transconor (system 6B)

Builder: `scripts/build_gtfs_arcgis.py data/transconor_route_mapping.yml` · Output: `gtfs-transconor.zip`

**1 route**, 006 La Francia, with official 2026 maximum intervals.

## Source

**Res. 202650052363 of 23 June 2026** (Gaceta Oficial 5859), the system 6B
restructuring. It replaces Res. 1162/2015 used before; see
[aranjuez.md](aranjuez.md) for the repealed acts.

Frequencies are the legal **maximum** dispatch intervals: span start–04:30 and
20:30–end use the extreme-valley maximum (PVE, defined in the act as before 04:30
and after 20:30), 04:30–20:30 the midday-valley maximum (PVM). Peak (PP) is not
modelled because the act gives no peak clock times. Values in the table are
`hours PP/PVE/PVM`.

The ArcGIS geometry (2025-08-14) predates the act, which modifies several
routes. Crosswalk: `data/resolutions/2026_6b_8a_legal_to_arcgis_crosswalk.csv`.

| ArcGIS | Legal 2026 | Weekday | Saturday | Sunday | Match |
|---|---|---|---|---|---|
| 90202 6 | 006 La Francia | 05:00-21:30 PP/PVE/PVM 5/7/7 | 05:00-21:30 PP/PVE/PVM 7/8/8 | 06:00-21:00 PP/PVE/PVM 8/10/10 | confirmed |

The act modifies the 006 route (considerando 1.2). Capacity: 22–26 vehicles.
