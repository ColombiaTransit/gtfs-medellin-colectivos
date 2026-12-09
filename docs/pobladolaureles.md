# Autobuses El Poblado Laureles

Builder: `scripts/build_gtfs_arcgis.py data/pobladolaureles_route_mapping.yml` · Output: `gtfs-pobladolaureles.zip`

**8 routes**, all with official maximum intervals: 7 from the 2026 act, 302 Circular from its own 2025 act.

## Source

**Res. 202650051889 of 19 June 2026** (Gaceta Oficial 5859, 3 July 2026;
republished in Gaceta 5871): ex-officio restructuring of systems 5A (287) and
8A (190–193-3i). It repeals Res. 220 and 301/2017, 202050028597, 202150064544,
202150129293 and 202550044132, and with them the 2015 fichas (Gaceta 4325,
Res. 1042/2015) this feed used before.

Frequencies are the legal **maximum** dispatch intervals: span start–04:30 and
20:30–end use the extreme-valley maximum (PVE, defined in the act as before 04:30
and after 20:30), 04:30–20:30 the midday-valley maximum (PVM). Peak (PP) is not
modelled because the act gives no peak clock times. Values in the table are
`hours PP/PVE/PVM`.

The ArcGIS geometry (2025-08-14) predates the act, which modifies several
routes. Crosswalk: `data/resolutions/2026_6b_8a_legal_to_arcgis_crosswalk.csv`.

| ArcGIS | Legal 2026 | Weekday | Saturday | Sunday | Match |
|---|---|---|---|---|---|
| 90172 287 | 287 Terminal de Transporte Norte | 05:00-21:30 PP/PVE/PVM 10/20/14 | 05:00-21:30 PP/PVE/PVM 12/20/17 | 05:00-21:30 PP/PVE/PVM 16/30/22 | confirmed |
| 90282 190 | 190 Laureles Parque | 05:00-22:00 PP/PVE/PVM 6/12/8 | 05:00-21:50 PP/PVE/PVM 7/14/10 | 05:00-21:30 PP/PVE/PVM 10/19/13 | confirmed |
| 90283 191 | 191 Laureles Éxito | 05:00-21:30 PP/PVE/PVM 10/15/12 | 05:00-21:30 PP/PVE/PVM 12/18/14 | 05:00-21:30 PP/PVE/PVM 16/24/19 | confirmed |
| 90284 192 | 192 Laureles Nogal - Avenida 33 | 05:00-22:00 PP/PVE/PVM 5/12/8 | 05:00-21:50 PP/PVE/PVM 6/14/10 | 05:00-21:30 PP/PVE/PVM 8/19/13 | confirmed |
| 90285 193 | 193 Laureles - Carrera 65 - El Hueco | 05:00-21:00 PP/PVE/PVM 10/18/18 | 05:00-19:30 PP/PVE/PVM 12/20/20 | 05:00-20:30 PP/PVE/PVM 16/29/29 | confirmed |
| 90286 193i | 193-1i Circular Laureles Avenida 33 - Calle 35 Integrada | 05:00-20:20 PP/PVE/PVM 10/20/16 | 05:00-20:20 PP/PVE/PVM 11/20/20 | 05:00-20:00 PP/PVE/PVM 15/30/26 | probable |
| 90287 193ii | 193-2i Circular Laureles Calle 35 - Avenida 33 Integrada | 05:00-20:20 PP/PVE/PVM 10/20/16 | 05:00-20:20 PP/PVE/PVM 11/20/20 | 05:00-20:00 PP/PVE/PVM 15/30/26 | probable |

- 190, 191 and 193 have modified routes (considerandos 1.1–1.2); 193 is now
  "Laureles – Carrera 65 – El Hueco". 192, 193i, 193ii and 287 are unchanged.
- 193i/193ii became 193-1i/193-2i (circular, both directions). Which ArcGIS
  record is which is not stated, but both have identical hours and intervals.
- New route **193-3i Laureles Carrera 76 Integrada** (Mon–Sat, students) has
  no ArcGIS record yet.
- **302 Circular Antihorario** (ArcGIS 90003) is not in this act. It has its
  own act, **Res. 202550051387 of 11 July 2025** (Gaceta 5627): joint
  operation with Conducciones América and Transportes La Mayoritaria
  (25–29 / 23–26 / 6–7 vehicles). The route itself is unchanged. Hours and
  intervals (PP/PVE/PVM): weekday 04:10–21:30 3/7/4, Saturday 04:20–21:00
  4/8/4, Sunday 05:00–20:30 5/11/5.
- Capacity: 63–71 urban + 18–22 integrated vehicles.
