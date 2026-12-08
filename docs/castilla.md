# Transporte Medellín Castilla

Builder: `scripts/build_gtfs_castilla.py` · Output: `gtfs-castilla.zip`

**34 routes**, every Castilla route in the ArcGIS routes layer. The feed has
**1,251 stops** and both directions' shapes, but **no trips yet**: we have no
frequency source for this operator.

This is the largest operator in the ArcGIS layer. It runs the Castilla, 12 de
Octubre, Pilarica, Florencia and Santander routes in the northwest (comuna 5/6)
and the 14 "Anillo" circulars on the Carrera 65 and Carrera 73 corridors.

## Data sources

| Source | What it gives us | Where |
|---|---|---|
| Medellín ArcGIS transport layers (`VC_Transporte/6` routes, `/5` stops) | Current official per-direction geometry and stops for all 34 `id_ruta`s (90080–90140, 90371) | `scripts/download_medellin_transporte_layers.py`, `raw/medellin_raw/` |
| — | No frequency source found | `data/castilla_route_mapping.yml` (`routes: []`) |

### Frequency sources checked (December 2026)

| Source | Result |
|---|---|
| Gaceta Oficial N°4325 (Res. 1042/2015) | **Not covered.** The resolution only restructures three systems: Norte (Cooptransnor/Autocol/Expreso Campo Valdés/Transconor), Aranjuez–Combuses–Transconor and 8A San Juan. Castilla is in system 2B. |
| Metro de Medellín integrated-system pages | Lists `254i` at Hospital station, but only gives the **station's** first and last vehicle times, not headways per route. |
| Operator website | None found. The city's bus-company directory only gives an address, phone number and e-mail (`transcastilla@masmedellin.com`). |
| Moovit "Rutas Integradas (Cuenca 2B)" | Exists, but not used: Moovit is not a reliable source under this project's policy. |
| News (El Colombiano, Telemedellín, Alcaldía) | Fares, a strike and road changes in Castilla. No frequencies. |

Per project policy, frequencies are **not assumed** unless the project owner
explicitly asks for that. Every route is therefore spatial-only.

## Decisions and data quirks

- **Operator name with a trailing space.** The stop layer spells the operator
  two ways: `"Transporte Medellín Castilla"` (458 stops, the 14 Anillo routes)
  and `"Transporte Medellín Castilla "` with a trailing space (793 stops, the 20
  numbered routes). An exact match would silently drop every stop on the
  numbered routes, so the builder strips whitespace before matching. The same
  quirk exists for Coopetransa and Transporte Aranjuez Santa Cruz. None of the
  operators built so far was affected.
- **Each route is built separately.** `Anillo 3H Carrera 65 Horario Esp`
  (90131), `280 Directa` (90118), `254iB_TV 73` (90106) and `254iB_TV 75`
  (90371) are separate `id_ruta`s with their own geometry, so they are separate
  GTFS routes. They are not merged with their base routes.
- **Stop IDs** are per route and direction (`castilla_<id_ruta>_<OD|DO>_<nro_parada>_<objectid>`),
  the same scheme used for the other ArcGIS-based operators.
- **Stop names** use the ArcGIS `direccion` field, the same as the other operators.
- **One stop is flagged.** In `261i Der` (90108), Origen-Destino, `CL 99 75A-33`
  lies 288 m from the line. It is kept in the feed and only reported in the log.
- **Unusually long direction.** `265 Castillita` is 22.7 km Origen-Destino against
  10.1 km Destino-Origen. That is how ArcGIS has it and it has not been verified.
- **Calendar.** `calendar.txt` is header-only because no trips exist.
  `DiaHabil`/`Sabado`/`Domingo` are added automatically once a route in the
  mapping file gets a `schedule`.

## Validation

MobilityData gtfs-validator v8.0.1: **0 errors**. The warnings are expected for
a feed with stops and shapes but no trips: `stop_without_stop_time` (1,251) and
`unused_shape` (68). The other warnings are cosmetic: `route_short_name_too_long`
for the Anillo names, `mixed_case_recommended_field` and a missing feed contact.

## Open items

1. **Find frequencies.** The best option is to file a *derecho de petición* with
   the Secretaría de Movilidad asking for the current dispatch plan (*plan de
   rodamiento*) of Transportes Medellín Castilla, or to e-mail the operator directly.
2. Check whether the 2B integrated routes (`254i`, `261i Der/Izq`, `261ii`,
   `263i`, `263ii`, `270i`, `283i`) appear in a Metro de Medellín route PDF
   (as with `MAPA-RUTA-C3-001`). Those PDFs show the route but have not
   included a frequency so far.
3. When a source is found, add a `schedule` block per route in
   `data/castilla_route_mapping.yml`. No code change is needed.
