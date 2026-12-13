#!/usr/bin/env python3
"""Add child links, provenance links and the mirror `updated` stamp to the root.

`portolan init` writes a bare root catalog; the child links appear only once the
collections exist, and a mirror needs a top-level `updated` (PORTO-CORE-057).
Re-runnable: it rewrites the link list rather than appending to it.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATED = os.environ.get("STL_NAIP_SYNCED", "2026-12-13T20:40:00Z")

CHILDREN = [
    ("naip-2024", "NAIP 2024, Missouri side of the St. Louis region (30 cm)"),
    ("naip-2025", "NAIP 2025, Illinois side of the St. Louis region (60 cm)"),
    ("naip-basemap", "NAIP raster basemap for the St. Louis region (PMTiles, z8-z17)"),
]

path = os.path.join(ROOT, "catalog.json")
cat = json.load(open(path))
cat["updated"] = UPDATED

keep = [l for l in cat["links"] if l.get("rel") in ("root", "agents", "describedby")]
keep += [
    {"rel": "license", "href": "https://www.usa.gov/publicdomain/label/1.0/",
     "type": "text/html",
     "title": "US public domain: NAIP carries no copyright; credit USDA FSA"},
    {"rel": "via", "href": "https://planetarycomputer.microsoft.com/dataset/naip",
     "type": "text/html",
     "title": "NAIP on the Microsoft Planetary Computer (hosts the referenced COGs)"},
    {"rel": "related",
     "href": "https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/",
     "type": "text/html", "title": "USDA FSA: the NAIP program"},
    {"rel": "vcs", "href": "https://github.com/taylor-geospatial/st-louis-naip",
     "type": "text/html", "title": "Source repository (build pipeline and metadata)"},
    {"rel": "issues",
     "href": "https://github.com/taylor-geospatial/st-louis-naip/issues",
     "type": "text/html", "title": "Report a problem with this catalog"},
]
for cid, title in CHILDREN:
    if os.path.exists(os.path.join(ROOT, cid, "collection.json")):
        keep.append({"rel": "child", "href": f"./{cid}/collection.json",
                     "type": "application/json", "title": title})
    else:
        print(f"  (skipping {cid}: collection.json not built yet)")
cat["links"] = keep

json.dump(cat, open(path, "w"), indent=2)
print(f"root catalog: {sum(1 for l in keep if l['rel'] == 'child')} child links, "
      f"updated={UPDATED}")
