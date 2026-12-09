# Transporte Medellín Castilla

Builder: `scripts/build_gtfs_arcgis.py data/castilla_route_mapping.yml` · Output: `gtfs-castilla.zip`

**34 routes** in the ArcGIS routes layer. **4 were eliminated** by the 2025 act and
are left out, so the feed has **30 routes**: **13 with frequency-based trips** from
the 2025 official act, and 17 spatial-only. The feed has 78 trips and 192
frequency windows.

This is the largest operator in the ArcGIS layer. It runs the Castilla, 12 de
Octubre, Pilarica, Florencia and Santander routes in the northwest (comuna 5/6)
and the 14 "Anillo" circulars on the Carrera 65 and Carrera 73 corridors.

> **Update December 2026:** the first version of this feed was spatial-only,
> because Gaceta 4325 does not cover Castilla. The repository's research register
> has since provided the **2025 official act Resolución 202550076162/2025** (ASTREA,
> Gaceta 5671), which gives service spans and maximum intervals per route. The
> feed now uses it, with `scripts/build_gtfs_arcgis.py`. The old
> `build_gtfs_castilla.py` has been removed.

## 2025 routes with trips

| ArcGIS | 2025 legal route | Weekday: span, max PP/PVE/PVM (min) | Sunday/holiday | Match |
|---|---|---|---|---|
| 254 (90080) | 254 Picacho | 03:40-21:25 PP/PVE/PVM 6/10/8 | 04:10-20:30 PP/PVE/PVM 10/16/13 | confirmed |
| 263 (90111) | 263 12 de octubre | 04:00-21:30 PP/PVE/PVM 6/10/8 | 04:00-20:00 PP/PVE/PVM 12/16/14 | confirmed |
| 281 (90119) | 281 Florencia | 04:00-21:30 PP/PVE/PVM 6/10/8 | 04:30-20:00 PP/PVE/PVM 10/16/13 | confirmed |
| 261 (90107) | 261-1 López calle 94 | 04:00-21:30 PP/PVE/PVM 6/12/8 | 04:00-20:00 PP/PVE/PVM 10/19/13 | probable |
| 270i (90116) | 270-i Gratamira Integrada | 04:00-23:00 PP/PVE/PVM 12/20/15 | 04:30-22:20 PP/PVE/PVM 15/20/20 | probable |
| 283i (90122) | 283-i Estación Acevedo Integrada | 04:00-23:00 PP/PVE/PVM 8/15/10 | 04:30-22:20 PP/PVE/PVM 13/15/20 | probable |
| 261A (90104) | 261-2 Viejo terminal | 05:00-20:30 PP/PVE/PVM 15/20/15 | 05:40-19:30 PP/PVE/PVM 20/20/20 | provisional |
| 289 (90124) | 289 Picacho | 04:00-22:00 PP/PVE/PVM 6/10/8 | 04:35-21:00 PP/PVE/PVM 10/16/13 | provisional |
| 263i (90113) | 263-1i Estación Tricentenario | 04:00-22:50 PP/PVE/PVM 5/10/7 | 04:30-22:20 PP/PVE/PVM 10/14/12 | provisional |
| 306A (90125) | 306-2i Circular Noroccidental Antihorario | 03:30-22:50 PP/PVE/PVM 8/10/15 | 03:40-22:30 PP/PVE/PVM 13/15/20 | provisional |
| 306B (90126) | 306-1i Circular Noroccidental Horario | 03:30-23:15 PP/PVE/PVM 10/12/8 | 03:40-22:30 PP/PVE/PVM 16/16/20 | provisional |
| 254i (90105) | 254-1i Estación Hospital Integrada | 04:30-22:30 PP/PVE/PVM 10/15/12 | 04:45-22:10 PP/PVE/PVM 15/20/20 | provisional |
| 254iB TV 73 (90106) | 254-2i Estación Hospital Integrada | 04:30-22:20 PP/PVE/PVM 10/20/15 | 04:50-22:10 PP/PVE/PVM 15/20/20 | provisional |

Match levels: **confirmed** means the same code and name. **probable** means a
name match with a renumbered code. **provisional** means a name-only match, a
conflicting name (289), an ambiguous variant (263-1i applied to 263i only) or an
assumed direction (306A Izquierda = antihorario, 306B Derecha = horario). Sources:
`data/resolutions/2025_official_service_windows_and_headways_by_day.csv` and
`2025_castilla_34_legacy_arcgis_reverse_review.csv`.

**254-1i / 254-2i (provisional, 9 Dec 2026).** The act extends or changes 254i
Pilarica Integrada (254IA) and 254IB Pilarica (considerando 1.4). It eliminates
254IB TV 75 and creates 254-1i (10.71 km) and 254-2i (11.68 km), both called
"Estación Hospital Integrada". They are assigned by order and length: 254i (90105,
12.1 km in ArcGIS) gets 254-1i, and 254iB TV 73 (90106, 13.0 km) gets 254-2i. The
ArcGIS geometry predates the change.

**Eliminated (considerando 5).** Castilla and Conaltracoop said they could not
serve 280 Santander – Carrera 73 (90117), 280 Directa (90118), 254IB TV 75
(90371) and 263II 12 de Octubre – Estación Tricentenario (90114). The act
approves their elimination, so they are listed with `status: eliminated` and
left out of the feed.

Spatial-only routes: the 14 Anillo routes (TRONCAL 4–13 have no values in the
act, and TRONCAL 65/73 have no defensible 1:1 ArcGIS match; Anillo F2 is now
metropolitan, see below), plus 261i Der/Izq, 261ii and 265, which have no
defensible 2025 match.

## Route 254 IP (operator flyer, not built)

An undated flyer from Transportes Medellín Castilla, received 9 Dec 2026, announces
a new **integrated route 254 IP**. It runs Monday–Saturday, 04:40–19:00. It is a
loop from **Estación Metro Hospital** past the Hospital San Vicente, Ruta N, UdeA,
Universidad Nacional, Punto Cero, Pascual Bravo, ITM, the Universidad Nacional
Robledo campus, Colegio Panamericano, **CAI López de Mesa**, the Tecnológico de
Antioquia, the Hospital Pablo Tobón Uribe and CC Florida.

- It is not built. No ArcGIS layer has it, the flyer map is schematic, and the
  flyer gives no frequency.
- 254 IP is different from the ArcGIS 254 integrated records. 254i (90105),
  254iB TV 73 (90106) and the eliminated TV 75 (90371) all run between Estación
  Hospital and Robledo/Pilarica (6.277 N), and none of them reaches López de Mesa.
- Res. 202550076162/2025 has two integrated 254 routes, **254-1i** and
  **254-2i**, both called "Estación Hospital Integrada":

  | Route | Weekday | Saturday | Sunday/holiday | Max. PP/PVE/PVM, weekday (min) |
  |---|---|---|---|---|
  | 254-1i | 04:30–22:30 | 04:30–22:20 | 04:45–22:10 | 10/15/12 |
  | 254-2i | 04:30–22:20 | 04:40–22:30 | 04:50–22:10 | 10/20/15 |

  They are applied provisionally to 90105 and 90106 (see above). 254 IP has
  hours different from both and may be later than the act.

## Anillo F2 is now a metropolitan route

**Resolución Metropolitana 3173 de 2025** (AMVA, 4 November 2025; Gaceta
Metropolitana, read 9 Dec 2026) gives the urban route **Anillo F2 Carrera 65 –
Av. Regional – San Diego** (ArcGIS 90133) metropolitan status:

- Medellín's Res. 202550076162/2025 had agreed to the transfer. The AMVA
  extends the route to Cafetal / Nueva Jerusalén in Bello as **route 270,
  ID 2108 "Troncal Gratamira – Cafetal"** (about 27.7 km), run by the Unión
  Temporal TMC-THV (Castilla + Hatoviejo).
- Capacity: bus, minimum 21, maximum 25. Under Medellín (Res. 201850066487/2018)
  it had 136 daily dispatches, 12 in the peak hour (HMD), 14 vehicles, 21.27 km.
- Transition, peak-hour dispatches / maximum fleet:

  | Section | Phase 1 (on transfer) | Phase 2 (June 2026) |
  |---|---|---|
  | París – Cafetal – Boyacá Las Brisas | 3 / 6 | 5 / 10 |
  | Boyacá Las Brisas – San Diego | 8 / 13 | 10 / 15 |

- The act also restates Castilla's metropolitan routes (Res. Metropolitana
  3818/2023, article 1): 288 París – Doce de Octubre (ID 2101), 402 París –
  Transversal Occidental (2102), 282 París – Doce de Octubre – HPTU (2103),
  283/284 Barrio Nuevo – Carrera 70/74 (2104/2105), 283/284 Cafetal variants
  (2106/2107) and 270 (2108). Fleet for all of them: bus 129–154. These are
  AMVA routes and are not in Medellín's ArcGIS layers.

The feed keeps 90133 spatial-only, with this in `route_desc`: the ArcGIS line is
the old urban loop, and no dispatch interval is given for the new route.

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

## Data sources

| Source | What it gives us | Where |
|---|---|---|
| Medellín ArcGIS transport layers (`VC_Transporte/6` routes, `/5` stops) | Current official per-direction geometry and stops for all 34 `id_ruta`s (90080–90140, 90371) | `scripts/download_medellin_transporte_layers.py`, `raw/medellin_raw/` |
| Resolución 202550076162/2025 (ASTREA, Gaceta 5671), via the repository register `data/resolutions/` | Service spans and maximum PP/PVE/PVM intervals per day type | `data/castilla_route_mapping.yml` |

### Sources checked before the 2025 act was found (December 2026)

| Source | Result |
|---|---|
| Gaceta Oficial N°4325 (Res. 1042/2015) | **Not covered.** The resolution only restructures three systems: Norte (Cooptransnor/Autocol/Expreso Campo Valdés/Transconor), Aranjuez–Combuses–Transconor and 8A San Juan. Castilla is in system 2B. |
| Metro de Medellín integrated-system pages | Lists `254i` at Hospital station, but only gives the **station's** first and last vehicle times, not headways per route. |
| Operator website | None found. The city's bus-company directory only gives an address, phone number and e-mail (`transcastilla@masmedellin.com`). |
| Moovit "Rutas Integradas (Cuenca 2B)" | Exists, but not used: Moovit is not a reliable source under this project's policy. |
| News (El Colombiano, Telemedellín, Alcaldía) | Fares, a strike and road changes in Castilla. No frequencies. |

These were superseded by the 2025 act.

## Decisions and data quirks

- **Operator name with a trailing space.** The stop layer spells the operator
  two ways: `"Transporte Medellín Castilla"` (458 stops, the 14 Anillo routes)
  and `"Transporte Medellín Castilla "` with a trailing space (793 stops, the 20
  numbered routes). An exact match would silently drop every stop on the
  numbered routes, so the builder strips whitespace before matching. The same
  quirk exists for Coopetransa and Transporte Aranjuez Santa Cruz. None of the
  operators built so far was affected.
- **Each route is built separately.** `Anillo 3H Carrera 65 Horario Esp`
  (90131) and `254iB_TV 73` (90106) are separate `id_ruta`s with their own geometry, so they are separate
  GTFS routes. They are not merged with their base routes.
- **Stop IDs** are per route and direction (`castilla_<id_ruta>_<OD|DO>_<nro_parada>_<objectid>`),
  the same scheme used for the other ArcGIS-based operators.
- **Stop names** use the ArcGIS `direccion` field, the same as the other operators.
- **One stop is flagged.** In `261i Der` (90108), Origen-Destino, `CL 99 75A-33`
  lies 288 m from the line. It is kept in the feed and only reported in the log.
- **Unusually long direction.** `265 Castillita` is 22.7 km Origen-Destino against
  10.1 km Destino-Origen. That is how ArcGIS has it and it has not been verified.
- **Calendar.** Services `DiaHabil`, `Sabado` and `Domingo` (Domingo also covers holidays).

## Validation

gtfs-validator v8.0.1: **0 errors**. The warnings for the spatial-only routes are
expected: `stop_without_stop_time` and `unused_shape`.

## Open items

1. Match the Anillo routes in ArcGIS to TRONCAL 4–13 once the act's values for them are found.
2. Check the direction assumption for 306A/306B and the name conflict for 289 on the ground or in GTPC data.
3. Verify the 2025 act is still in force in 2026 (the register's screen was not exhaustive).
