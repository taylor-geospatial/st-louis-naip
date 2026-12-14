#!/usr/bin/env python3
"""Add child links, provenance links and the mirror `updated` stamp to the root.

`portolan init` writes a bare root catalog; the child links appear only once the
collections exist, and a mirror needs a top-level `updated` (PORTO-CORE-057).
Re-runnable: it rewrites the link list (and the title/description) rather than
appending to it.

Single-collection layout (2026-12-14): the `naip-2024`/`naip-2025` reference
collections (184 item stubs duplicating discovery that nthh's national NAIP
STAC-GeoParquet catalog already provides, registered in the Portolan registry)
were removed. `naip-basemap` is the only child now, and the root links route
readers to nthh's catalog and the registry instead of re-publishing the item
stubs.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATED = os.environ.get("STL_NAIP_SYNCED", "2026-12-13T20:40:00Z")

TITLE = "NAIP aerial basemap, St. Louis region"
DESCRIPTION = (
    "The open-data aerial basemap for the St. Louis region: USDA NAIP imagery "
    "mosaicked, reprojected to Web Mercator and tiled into one JPEG raster "
    "PMTiles archive, zoom 8-17, public domain. For the source DOQQs this was "
    "built from, or any other NAIP scene, see nthh's national NAIP "
    "STAC-GeoParquet catalog and the Portolan registry (AGENTS.md, "
    "'Finding the source imagery')."
)

CHILDREN = [
    ("naip-basemap", "NAIP raster basemap for the St. Louis region (PMTiles, z8-z17)"),
]

path = os.path.join(ROOT, "catalog.json")
cat = json.load(open(path))
cat["title"] = TITLE
cat["description"] = DESCRIPTION
cat["updated"] = UPDATED

keep = [l for l in cat["links"] if l.get("rel") in ("root", "agents", "describedby")]
for l in keep:
    if l.get("rel") == "root":
        l["title"] = TITLE
keep += [
    {"rel": "license", "href": "https://www.usa.gov/publicdomain/label/1.0/",
     "type": "text/html",
     "title": "US public domain: NAIP carries no copyright; credit USDA FSA"},
    {"rel": "via", "href": "https://planetarycomputer.microsoft.com/dataset/naip",
     "type": "text/html",
     "title": "NAIP on the Microsoft Planetary Computer (source of this basemap's imagery)"},
    {"rel": "related",
     "href": "https://nthh.github.io/data-publications/naip/collection.json",
     "type": "application/json",
     "title": "nthh's national NAIP STAC-GeoParquet catalog (registered in the "
              "Portolan registry) - find any NAIP DOQQ, including this basemap's 184"},
    {"rel": "related", "href": "https://www.portolan-sdi.org",
     "type": "text/html",
     "title": "Portolan registry - discover other registered catalogs"},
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
