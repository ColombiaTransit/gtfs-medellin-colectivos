#!/usr/bin/env python3
"""
Try to fetch the acts that govern the El Poblado routes (130 series) of
Autobuses El Poblado Laureles, which Res. 202650051889/2026 calls metropolitan
routes moved to the Área Metropolitana del Valle de Aburrá (AMVA):

  - Resolución Metropolitana 3819 de 2019 (convenio cuenca 5) - AMVA normograma
  - Res. 202150129293 (12 Aug 2021) - Medellín, transfer of 5A to the AMVA
  - Res. 202050028597 (29 May 2020) - Medellín, amends Res. 220/2017

For every candidate URL it logs the HTTP status; for each document it gets, it
prints the text lines that mention the 130 series, cuenca 5, hours or
frequencies (and the first part of the text), and saves the files under
amva_out/ for the workflow artifact.

Usage: python scripts/fetch_amva_cuenca5_acts.py [extra URL ...]
"""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

ALLOWED = {"alphasig.metropol.gov.co", "www.metropol.gov.co", "metropol.gov.co", "www.medellin.gov.co"}
AMVA = "https://alphasig.metropol.gov.co/normograma/compilacion/docs/"
ASTREA = "https://www.medellin.gov.co/normograma/docs/astrea/docs/"
HIST = "https://www.medellin.gov.co/statements/innovaciondigital/gacetas/historico-mercurio"
CANDIDATES = []
for name in ("r_amva_3819_2019", "R_AMVA_3819_2019", "r_amva_03819_2019"):
    for ext in (".htm", ".pdf"):
        CANDIDATES.append(AMVA + name + ext)
CANDIDATES += [AMVA, "https://alphasig.metropol.gov.co/normograma/"]
for n in ("r_smmed_129293_2021", "r_smmed_28597_2020", "r_smmed_220_2017"):
    CANDIDATES.append(ASTREA + n + ".htm")
for act in ("202150129293", "202050028597"):
    CANDIDATES.append(f"{HIST}?numero_acto={act}")

TERMS = re.compile(r"\b13[0-6](?:\s?[A-Za-z]{1,3})?\b|cuenca\s*5|poblado|frecuencia|intervalo|horario|"
                   r"despacho|servicios?/d|3819|202150129293|202050028597|metroplús|metroplus", re.I)
OUT = Path("amva_out")


def fetch(url, i):
    host = urlparse(url).hostname
    if host not in ALLOWED:
        return {"url": url, "error": "host not allowed"}
    dest = OUT / f"{i:02d}_{re.sub(r'[^A-Za-z0-9._-]+', '_', url.split('//', 1)[1])[:120]}"
    c = subprocess.run(["curl", "--silent", "--show-error", "--location", "--max-redirs", "4",
                        "--connect-timeout", "20", "--max-time", "90", "--max-filesize", "40000000",
                        "--user-agent", "Mozilla/5.0 (compatible; ColombiaTransit-public-legal-audit/1.0)",
                        "--write-out", "%{http_code}\t%{content_type}\t%{url_effective}",
                        "--output", str(dest), url], capture_output=True, text=True, timeout=100)
    parts = c.stdout.strip().split("\t")
    r = {"url": url, "curl_exit": c.returncode, "http": parts[0] if parts else "",
         "type": parts[1] if len(parts) > 1 else "", "final": parts[2] if len(parts) > 2 else "",
         "err": c.stderr.strip()[-200:], "file": dest}
    r["bytes"] = dest.stat().st_size if dest.exists() else 0
    return r


def to_text(path):
    data = path.read_bytes()
    if data[:4] == b"%PDF":
        p = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True, text=True)
        return p.stdout
    t = data.decode("utf-8", "replace")
    if "charset=windows-1252" in t.lower() or "iso-8859-1" in t.lower():
        t = data.decode("cp1252", "replace")
    t = re.sub(r"(?is)<(script|style).*?</\1>", " ", t)
    t = re.sub(r"(?i)<br\s*/?>|</p>|</tr>|</div>|</h\d>", "\n", t)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"&nbsp;", " ", t)
    return "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in t.splitlines() if l.strip())


def main():
    OUT.mkdir(exist_ok=True)
    urls = CANDIDATES + sys.argv[1:]
    results = [fetch(u, i) for i, u in enumerate(urls)]
    print("=== STATUS")
    for r in results:
        print(f"{r.get('http', ''):>4} exit={r.get('curl_exit')} {r.get('bytes', 0):>9}B {r.get('type', '')[:30]:30} {r['url']}"
              + (f"  -> {r['final']}" if r.get("final") and r["final"] != r["url"] else "")
              + (f"  ERR {r['err']}" if r.get("err") else ""))
    for r in results:
        if r.get("http") != "200" or not r.get("bytes"):
            continue
        text = to_text(r["file"])
        Path(str(r["file"]) + ".txt").write_text(text, encoding="utf-8")
        lines = text.splitlines()
        print(f"\n=== {r['url']}  ({len(lines)} lines)")
        print("--- first 60 lines")
        print("\n".join(lines[:60]))
        hits = [i for i, l in enumerate(lines) if TERMS.search(l)]
        print(f"--- {len(hits)} matching lines (with 1 line of context)")
        shown = set()
        for i in hits[:400]:
            for j in range(max(0, i - 1), min(len(lines), i + 2)):
                if j not in shown:
                    print(f"{j:5d}: {lines[j]}")
                    shown.add(j)


if __name__ == "__main__":
    main()
