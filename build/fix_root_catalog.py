#!/usr/bin/env python3
"""Add child links, provenance links and the mirror `updated` stamp to the root.

`portolan init` writes a bare root catalog; the child links appear only once the
collections exist, and a mirror needs a top-level `updated` (PORTO-CORE-057).
Re-runnable: it rewrites the link list (and the title/description) rather than
appending to it.

Two-collection layout (2026-12-14): `naip-2024` and `naip-2025`, the reference
collections whose `collection-mirror` item mirrors are what
tiles.portolan-sdi.org builds this region's seamless COG mosaic from (that
repo's docs/plans/seamless-raster.md, D5 and Phase 1). They duplicate
discovery that nthh's national NAIP STAC-GeoParquet catalog also provides;
that duplication is real and accepted for this thin wrapper's lifetime, and
the root links still route readers to nthh's catalog and the registry for
anything beyond these 184 scenes.

`naip-basemap` was removed on 2026-12-14. It was a JPEG raster PMTiles
tileset, and raster PMTiles is discouraged: the Portolan model expects a
PMTiles archive to render vector GeoParquet owned by the same collection,
which is exactly what PTL-AST-009 checks. Serving this region's imagery as
tiles is the mosaic XYZ endpoint's job, not a baked tileset's; the basemap
was always meant to be temporary.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UPDATED = os.environ.get("STL_NAIP_SYNCED", "2026-12-13T20:40:00Z")

TITLE = "NAIP aerial imagery, St. Louis region"
DESCRIPTION = (
    "USDA NAIP aerial imagery covering the St. Louis metropolitan region, "
    "public domain: 184 DOQQs referenced in place as Cloud-Optimized GeoTIFFs "
    "(2024 Missouri at 30 cm, 2025 Illinois at 60 cm), each collection with a "
    "GeoParquet item mirror and a 10 m overview COG. For NAIP scenes "
    "outside this region, see nthh's national NAIP STAC-GeoParquet catalog "
    "and the Portolan registry (AGENTS.md, 'Finding the source imagery')."
)

CHILDREN = [
    ("naip-2024", "NAIP 2024, Missouri side of the St. Louis region (30 cm)"),
    ("naip-2025", "NAIP 2025, Illinois side of the St. Louis region (60 cm)"),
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
     "title": "NAIP on the Microsoft Planetary Computer (hosts the referenced COGs)"},
    {"rel": "related",
     "href": "https://nthh.github.io/data-publications/naip/collection.json",
     "type": "application/json",
     "title": "nthh's national NAIP STAC-GeoParquet catalog (registered in the "
              "Portolan registry) - find any NAIP DOQQ beyond this region's 184"},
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
