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

## El Poblado routes (130 series), from the operator website

**El Poblado and Poblado Laureles are one company.** autopobla.com.co is the
site of Autobuses El Poblado Laureles S.A. (NIT 890927437-3). It lists both the
Laureles routes (190–193ii, 302, also in ArcGIS) and the El Poblado routes, and
the city's bus-operator directory has only this one company. Gaceta 4325 calls
Res. 1154/2015 the "Autobuses El Poblado–Laureles" act. The former separate
GTFS-Flex feed "Autobuses El Poblado" has been removed.

The **El Poblado family is in no ArcGIS layer of the city**. This was checked
live on 9 December 2026 in VC_Transporte/6 and VM_Movilidad/1; VM_Transporte/4
and VC_Infraest_Gestion_Transporte/9 return server errors. The operator site is
therefore the only source:

- `scripts/scrape_elpoblado.py` reads the route list embedded in the homepage:
  a route line, usually a full loop, and named stops with coordinates.
- `scripts/add_elpoblado_site_routes.py` adds every route whose code is not
  already built from ArcGIS to `gtfs-pobladolaureles.zip`.
- Where an official **2015 ficha** matches the route, it gets frequency-based
  trips (see below); the other routes are spatial-only.
- Route ids are `pobladolaureles_web_<code>`, and `route_desc` names the sources.
- These routes are not counted in `data/coverage/route_coverage.csv`, which
  lists ArcGIS routes only.

### Frequencies: 2015 fichas (Res. 2601/2015)

**Resolución 2601 de 2015** (30 November 2015, Gaceta 4344) set the operating
conditions of Sistema 5A (convenio "Cuenca 5"). Its fichas are images in ASTREA
([R_SMMED_2601_2015](https://www.medellin.gov.co/normograma/docs/astrea/docs/R_SMMED_2601_2015.htm));
they were read by hand into `data/elpoblado_2015_fichas.yml`.

- Every ficha gives 05:00–22:00. The DÍA dispatch interval is used per day type
  (Festivo = Sunday); the peak (HMD) is not modelled.
- Stop times follow the site's stop order: straight-line distance between
  consecutive stops × 1.3, at 18 km/h.
- **Historical values.** Res. 220/2017 restructured the 130 series (not found
  online), and Res. 202150129293/2021 moved the metropolitan 5A routes to the
  AMVA, whose current act has not been found. The `route_desc` says so.

| Site route | 2015 ficha | km (ficha) | DÍA services wk/Sat/Sun | Interval wk/Sat/Sun (min) | Match |
|---|---|---|---|---|---|
| 130 | 130 El Poblado | 17.95 | 68/68/34 | 16/16/30 | confirmed |
| 130i | 130i Industriales – Poblado – Aguacatala | 12.83 | 132/132/66 | 8/8/15 | confirmed |
| 132i | 132i La Visitación – Oviedo – U. EAFIT | 9.17 | 79/79/40 | 14/14/26 | provisional |
| 132ia | 132iA (alterna of 132i) | 11.08 | 79/79/40 | 14/14/26 | provisional |
| 133 | 133 Avenida El Poblado | 20.1 | 68/68/34 | 16/16/30 | confirmed |
| 133D | 133D San Lucas Directa | 20.55 | 64/64/32 | 17/17/32 | probable |
| 133i | 133i San Lucas | 12.8 | 132/132/66 | 8/8/15 | probable |
| 133iia | 133iiA San Lucas Alterna | 11.85 | 94/94/47 | 12/11/22 | provisional |
| 134i | 134i La Y | 13.14 | 68/68/34 | 16/16/30 | confirmed |
| 134ia | 134iA Alterna | 16.41 | 64/64/32 | 17/17/32 | probable |
| 135 | 135 Poblado Campestre | 19.45 | 104/104/52 | 11/10/20 | confirmed |
| 135i | 135i Los Yarumos | 18.2 | 132/132/66 | 8/8/15 | provisional |
| 135ii | 135ii Patio Bonito | 8.13 | 132/132/66 | 8/8/15 | probable |
| 136 | 136 Las Palmas | 21.89 | 140/140/70 | 8/8/15 | confirmed |
| 136A | 136A Sierra Morena | 13.06 | 132/132/66 | 8/8/15 | probable |
| 136i | 136i Castropol | 12.77 | 132/132/66 | 8/8/15 | probable |
| 136ii | 136ii Las Palmas | 10.6 | 132/132/66 | 8/8/15 | probable |

Match: confirmed = code, name and length agree; probable = code agrees, name or
length differs; provisional = code agrees, name and length both differ (the
route was probably redesigned after 2015).

Not applied: **134** and **134C** (the site's two open halves of the Chacona
circuit; which of fichas 134CH La Chacona / 134Y La Y they are is unclear) and
**136ia** (no 2015 ficha) stay spatial-only. The fichas 130A, 132, 132A, 132ii
and 133ii have no route on the site.

Routes on the site (9 December 2026), 20 in all:

| Code | Name | Stops |
|---|---|---|
| 130 | Poblado | 40 |
| 130i | Industriales – Aguacatala | 28 |
| 132i | Aguacatala – Los Gonzales | 18 |
| 132ia | Aguacatala – Los Balsos | 24 |
| 133 | Centro – Poblado San Lucas | 61 |
| 133D | Centro – Palmas | 56 |
| 133i | Poblado Los Balsos | 31 |
| 133iia | Aguacatala Los Balsos | 21 |
| 134 | Y – Chacona | 45 |
| 134C | Chacona – Y | 42 |
| 134i | Estación Poblado – Tesoro La Y | 22 |
| 134ia | Poblado – Chuscalito | 25 |
| 135 | Poblado – Campestre | 33 |
| 135i | Estación Aguacatala – Frontera | 26 |
| 135ii | Poblado – Patiobonito | 11 |
| 136 | Palmas San Lucas | 55 |
| 136A | Colinas del Poblado | 24 |
| 136i | Castropol – Palmas Colegiatura | 35 |
| 136ia | Industriales – Palmas Túnel | 32 |
| 136ii | Exposiciones | 35 |

### Fare (assumed)

Every El Poblado site route gets one GTFS fare (`fare_attributes.txt` /
`fare_rules.txt`, fare id `amva2026_envigado_medellin_bus`): **3.800 COP**.

- Source: **Acuerdo Metropolitano 1 de 2026** (AMVA, approved 5 January 2026),
  article 1, relation Envigado – Medellín, bus (micro: 3.900). Transcribed in
  `data/fares/amva_2026.yml`.
- **ASSUMPTION.** No AMVA act found names the 130 series. The routes are
  metropolitan (cuenca 5 convenio) and Envigado – Medellín is the nearest
  relation in the act. `route_desc` says "Tarifa ASUMIDA".
- Integration with metro/cable is not modelled (GTFS fares v1 cannot). For
  reference, Acuerdo Metropolitano 2/2026 art. 4 sets the colectivo portion of an
  integrated trip at 2.535 for cuenca 5 (Envigado – Sabaneta) and 2.485 for
  Medellín, plus 2.230 for metro/cable, within 90 minutes.
- The Laureles routes (ArcGIS) get no fare: their urban fare is set by Medellín,
  not the AMVA, and that act has not been found.

Open points:

- **Current frequencies.** Res. 202650051889/2026 does not cover the 130
  series: it calls them metropolitan routes under the AMVA. The AMVA act
  (after Resolución Metropolitana 3819/2019, cuenca 5) has not been found.
  Checked 9 Dec 2026 in the built-in browser: the AMVA normograma
  (alphasig.metropol.gov.co) holds almost only 2026 acts and no 3819/2019 (all
  spellings 404; its search returns nothing), and the Gaceta Metropolitana API
  (sim.metropol.gov.co/serviciosportal/gaceta) has 45 metropolitan acts from
  2024–2026, none on routes. GitHub runners still time out on alphasig.
- **Laureles hours.** For 190–192 the site gives Mon–Sat 05:00–21:00 and
  Sun/holiday 05:30–20:00. The 2026 act used above gives 05:00–21:30/22:00;
  the act is kept.
