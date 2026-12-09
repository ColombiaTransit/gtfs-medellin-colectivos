#!/usr/bin/env python3
"""List every act in Medellin's 'Historico de Gacetas' portal whose description
matches a query (default: "transporte público colectivo"), across all pages.
Prints a CSV to stdout and writes data/resolutions/gaceta_historico_transit_index.csv.
The document id gives the download URL .../historico-mercurio/descargar/<id>."""
import csv, html, re, sys, time
from pathlib import Path
import requests

BASE = "https://www.medellin.gov.co/statements/innovaciondigital/gacetas/historico-mercurio"
QUERIES = sys.argv[1:] or ["transporte público colectivo"]
ROW = re.compile(r"<tr>(.*?)</tr>", re.S)

def cells(row):
    gac = re.search(r'badge bg-primary[^>]*>\s*(\d+)', row)
    year = re.search(r'badge bg-secondary[^>]*>\s*(\d+)', row)
    tds = re.findall(r"<td>(.*?)</td>", row, re.S)
    desc = re.search(r'data-bs-original-title="([^"]*)"', row)
    doc = re.search(r"descargarDocumento\(this, '(\d+)'\)", row)
    txt = [re.sub(r"<[^>]+>", "", t).strip() for t in tds]
    if not (gac and doc and len(txt) >= 7):
        return None
    return {"gaceta": gac.group(1), "year": year.group(1) if year else "",
            "tipo": txt[2], "numero_acto": txt[3],
            "descripcion": html.unescape(desc.group(1)).strip() if desc else txt[4],
            "fecha_acto": txt[5], "fecha_pub": txt[6], "doc_id": doc.group(1),
            "download": f"{BASE}/descargar/{doc.group(1)}"}

rows, seen = [], set()
s = requests.Session(); s.headers["User-Agent"] = "Mozilla/5.0 (research; ColombiaTransit GTFS)"
for q in QUERIES:
    page = 1
    while True:
        r = s.get(BASE, params={"descripcion_acto": q, "page": page}, timeout=60)
        r.raise_for_status()
        found = [c for c in (cells(x) for x in ROW.findall(r.text)) if c]
        if not found:
            break
        for c in found:
            k = (c["gaceta"], c["numero_acto"])
            if k not in seen:
                seen.add(k); c["query"] = q; rows.append(c)
        print(f"{q!r} page {page}: {len(found)} rows", file=sys.stderr)
        page += 1
        time.sleep(1)
out = Path("data/resolutions/gaceta_historico_transit_index.csv")
cols = ["gaceta","year","tipo","numero_acto","fecha_acto","fecha_pub","descripcion","doc_id","download","query"]
with out.open("w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, cols); w.writeheader(); w.writerows(rows)
w = csv.DictWriter(sys.stdout, cols); w.writeheader(); w.writerows(rows)
print(f"{len(rows)} acts", file=sys.stderr)
