# Fares

`amva_2026.yml` transcribes the AMVA fare acts for 2026 (Acuerdos Metropolitanos
1 and 2 de 2026, read from alphasig.metropol.gov.co on 2026-12-09) and, under
`applied:`, the fares the feeds actually use.

| Feed | Routes | Fare | Status |
|---|---|---|---|
| pobladolaureles | El Poblado site routes (`pobladolaureles_web_*`) | 3.800 COP (Envigado – Medellín, bus) | assumed - see docs/pobladolaureles.md |

No other feed has fares: the urban fare of Medellín's colectivos is set by the
Distrito, and that act is not in the repo. `merge_gtfs.py` carries
`fare_attributes.txt` and `fare_rules.txt` into the merged feed.

Worth knowing from Acuerdo 1/2026 art. 1: Zamora – Aranjuez (2.500) and
El Pinar – Santo Domingo (2.750) are metropolitan relations. That may explain why
routes 002 Santa Rita – Zamora and 055 El Pinal, listed in the 2015-era TPM
route-system study, are in no ArcGIS layer of Medellín. Likewise 288 París –
Doce de Octubre is a metropolitan Castilla route (Res. Metropolitana 3173/2025,
see docs/castilla.md).
