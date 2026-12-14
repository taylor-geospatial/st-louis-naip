#!/usr/bin/env python3
"""Build the `naip-basemap` collection around the PMTiles the Slurm job produced.

Run after build_basemap.sh has copied naip-stl.pmtiles and thumbnail.png back to
build/out/. Writes collection.json, the default MapLibre style, and moves the
artifacts into place.
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "build", "out")
CDIR = os.path.join(ROOT, "naip-basemap")
PUBLIC = "https://data.source.coop/tge-labs/st-louis-naip"
PMTILES_URL = f"{PUBLIC}/naip-basemap/naip-stl.pmtiles"
UPDATED = os.environ.get("STL_NAIP_SYNCED", "2026-12-13T20:40:00Z")
BBOX = [-90.75, 38.35, -89.95, 38.95]
MINZ, MAXZ = 8, 17

DESCRIPTION = f"""The whole St. Louis region as one raster basemap: USDA NAIP aerial
imagery mosaicked, reprojected to Web Mercator and tiled to JPEG at zoom
{MINZ}–{MAXZ} in a single PMTiles archive. One HTTP range-readable file, no tile
server. This is the only collection in this catalog, and the hosted PMTiles is
the one artifact unique to it.

Built from 184 NAIP DOQQs — Missouri 2024 (30 cm) and Illinois 2025 (60 cm) —
resampled to a common 0.6 m grid before tiling. The two state deliveries
overlap by about 22% along the Mississippi; the 30 cm Missouri imagery is
ordered last in the mosaic, so it is the one that renders where both cover the
same ground. The 184-DOQQ source list is kept as a build manifest, not as STAC
items, at `build/doqq_urls.txt` in the source repository; for discovering
those scenes (or any other NAIP scene) via STAC, see [AGENTS.md](AGENTS.md),
"Finding the source imagery".

This is the display copy. It is **RGB only** — the near-infrared band is dropped —
and it stops at z{MAXZ}, roughly 0.93 m/px. The 30 cm source supports about z19,
so for anything needing full resolution, or the NIR band, read the source DOQQs
directly (see AGENTS.md).

NAIP is US public domain. Credit `USDA NAIP, public domain`."""

STYLE = {
    "version": 8,
    "name": "NAIP aerial imagery, St. Louis region",
    "sources": {
        "naip": {
            "type": "raster",
            "url": f"pmtiles://{PMTILES_URL}",
            "tileSize": 256,
            "minzoom": MINZ,
            "maxzoom": MAXZ,
            "attribution": "USDA NAIP, public domain",
        }
    },
    "layers": [
        {
            "id": "background",
            "type": "background",
            "paint": {"background-color": "#0b1013"},
        },
        {
            "id": "naip",
            "type": "raster",
            "source": "naip",
            "paint": {"raster-opacity": 1, "raster-resampling": "linear"},
        },
    ],
}


def multihash(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def asset(href, path, mtype, title, description, roles):
    return {
        "href": href, "type": mtype, "title": title,
        "description": description, "roles": roles,
        "file:size": os.path.getsize(path),
        "file:checksum": multihash(path),
    }


def main():
    pm_src = os.path.join(OUT, "naip-stl.pmtiles")
    th_src = os.path.join(OUT, "thumbnail.png")
    if not os.path.exists(pm_src):
        sys.exit(f"missing {pm_src} — has the Slurm job finished?")
    os.makedirs(os.path.join(CDIR, "styles"), exist_ok=True)

    pm = os.path.join(CDIR, "naip-stl.pmtiles")
    th = os.path.join(CDIR, "thumbnail.png")
    ovr = os.path.join(CDIR, "overview.tif")
    shutil.copy2(pm_src, pm)
    if os.path.exists(th_src):
        shutil.copy2(th_src, th)

    style_path = os.path.join(CDIR, "styles", "aerial.json")
    json.dump(STYLE, open(style_path, "w"), indent=2)

    # Read the real header back rather than trusting the build script's intent.
    show = subprocess.run([os.path.expanduser("~/.local/bin/pmtiles"), "show", pm],
                          capture_output=True, text=True).stdout
    print(show)

    coll = {
        "type": "Collection",
        "stac_version": "1.1.0",
        "stac_extensions": [
            "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json",
            "https://stac-extensions.github.io/file/v2.1.0/schema.json",
            # required to declare the rel:pmtiles link (PTL-VIZ-003); pinned at
            # v1.3.0 per the Portolan extension registry (PTL-CNF-004).
            "https://stac-extensions.github.io/web-map-links/v1.3.0/schema.json",
        ],
        "id": "naip-basemap",
        "title": "NAIP raster basemap for the St. Louis region (PMTiles, z8–z17)",
        "description": DESCRIPTION,
        "keywords": ["NAIP", "aerial", "imagery", "basemap", "PMTiles", "raster",
                     "St. Louis", "USDA", "public domain"],
        "license": "other",
        "updated": UPDATED,
        "providers": [
            {
                "name": "USDA Farm Production and Conservation Business Center (FPAC-BC)",
                "roles": ["producer", "licensor"],
                "description": ("Acquires NAIP through the Aerial Photography Field "
                                "Office. US federal work, released into the public domain."),
                "url": "https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/",
            },
            {
                "name": "TGE Labs",
                "roles": ["processor", "host"],
                "description": ("Mosaicked, reprojected and tiled the imagery, and "
                                "hosts this PMTiles archive."),
                "url": "https://github.com/taylor-geospatial/st-louis-naip",
            },
        ],
        "extent": {
            "spatial": {"bbox": [BBOX]},
            "temporal": {"interval": [["2024-07-02T00:00:00Z", "2025-09-17T23:59:59Z"]]},
        },
        "summaries": {"gsd": [0.6], "proj:code": ["EPSG:3857"]},
        "assets": {
            # The whole region as one COG. It is the collection's primary data
            # asset: a raster PMTiles has no GeoParquet behind it, so without a
            # raster `data` asset the collection reads as having no data at all.
            # It is also the thing to open if you want the mosaic in GDAL rather
            # than in a web map.
            "overview": asset(
                "./overview.tif", ovr,
                "image/tiff; application=geotiff; profile=cloud-optimized",
                "NAIP St. Louis region mosaic, 10 m overview (COG)",
                ("The whole region as a single RGB Cloud-Optimized GeoTIFF at "
                 "10 m in EPSG:3857, mosaicked from both state deliveries. Open "
                 "this in GDAL or QGIS for the regional picture; use the PMTiles "
                 "for a web map and the imagery collections for full resolution."),
                ["data", "overview"]),
            "pmtiles": asset(
                "./naip-stl.pmtiles", pm, "application/vnd.pmtiles",
                "NAIP St. Louis region basemap (PMTiles, z8–z17, JPEG)",
                ("Single-file raster tile archive. Read tiles over HTTP range "
                 "requests with the pmtiles protocol; no tile server needed."),
                ["visual"]),
            "thumbnail": asset(
                "./thumbnail.png", th, "image/png",
                "NAIP St. Louis region basemap: preview",
                ("Static preview of the mosaic extent, for catalog browsers and "
                 "search results, not for analysis."),
                ["thumbnail"]) if os.path.exists(th) else None,
            "style-aerial": asset(
                "./styles/aerial.json", style_path,
                "application/vnd.mapbox.style+json",
                "Default style: aerial imagery",
                ("MapLibre style drawing the NAIP mosaic full-opacity over a dark "
                 "background, so gaps outside the region read as empty rather than white."),
                ["style", "default"]),
        },
        "links": [
            {"rel": "root", "href": "../catalog.json", "type": "application/json"},
            {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
            {"rel": "self", "href": "./collection.json", "type": "application/json"},
            {"rel": "describedby", "href": "./README.md", "type": "text/markdown",
             "title": "NAIP raster basemap: README"},
            {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown",
             "title": "NAIP raster basemap: agent guide"},
            {"rel": "license", "href": "https://www.usa.gov/publicdomain/label/1.0/",
             "type": "text/html",
             "title": "US public domain: NAIP carries no copyright; credit USDA FSA"},
            {"rel": "via",
             "href": "https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/",
             "type": "text/html",
             "title": "USDA FSA NAIP: the imagery this mosaic is built from"},
            {"rel": "canonical",
             "href": "https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip",
             "type": "application/json",
             "title": "Upstream STAC collection for NAIP (source of the 184 DOQQs this mosaic was built from)"},
            {"rel": "pmtiles", "href": "./naip-stl.pmtiles",
             "type": "application/vnd.pmtiles",
             "title": "NAIP St. Louis region basemap (PMTiles)",
             # web-map-links types pmtiles:layers as an array of strings, not
             # objects.
             "pmtiles:layers": ["naip"]},
            {"rel": "related",
             "href": "https://nthh.github.io/data-publications/naip/collection.json",
             "type": "application/json",
             "title": "nthh's national NAIP STAC-GeoParquet catalog (registered in "
                      "the Portolan registry) - find the 184 source DOQQs this "
                      "basemap was built from, or any other NAIP scene"},
            {"rel": "via",
             "href": "https://github.com/taylor-geospatial/st-louis-naip/blob/main/build/doqq_urls.txt",
             "type": "text/plain",
             "title": "Build manifest: the 184 source DOQQ URLs this mosaic was built from"},
        ],
    }
    coll["assets"] = {k: v for k, v in coll["assets"].items() if v}
    json.dump(coll, open(os.path.join(CDIR, "collection.json"), "w"), indent=2)
    print(f"naip-basemap: pmtiles {os.path.getsize(pm)/1024**3:.2f} GiB, "
          f"style + {len(coll['assets'])} assets")

    write_versions(coll["assets"])


# `portolan push` discovers a collection by finding `<collection>/versions.json`
# (portolan_cli.sync.push.discover_collections rglobs for that filename); a
# collection with none is invisible to `portolan push` and silently skipped -
# including, if it is the catalog's only collection, the root catalog.json/
# README.md/AGENTS.md, which push also declines to upload when it finds zero
# collections. naip-basemap never went through `portolan add`, so it never
# got one. This writes it, tracking the four binary/generated collection
# assets (collection.json, README.md and AGENTS.md are STAC documents, synced
# unconditionally and never go in here) so `portolan push` can find and
# version this collection. Schema matches portolan_core.versions.VersionsFile;
# re-running this is idempotent - unchanged assets do not bump the version.
def write_versions(assets):
    vpath = os.path.join(CDIR, "versions.json")
    # href -> {sha256, size_bytes} from the asset dict (file:checksum is the
    # multihash "1220" + sha256 hex; versions.json wants the raw hex). hrefs
    # are relative to the CATALOG ROOT, not this collection dir - push
    # resolves them as `catalog_root / href` (see naip-2024/versions.json's
    # prior convention, "naip-2024/items.parquet").
    current = {
        href: {
            "sha256": asset["file:checksum"].removeprefix("1220"),
            "size_bytes": asset["file:size"],
            "href": href,
        }
        for href, asset in (
            ("naip-basemap/" + a["href"].lstrip("./"), a) for a in assets.values()
        )
    }

    prior = {"spec_version": "1.0.0", "current_version": None, "versions": []}
    if os.path.exists(vpath):
        prior = json.load(open(vpath))

    prior_assets = prior["versions"][-1]["assets"] if prior["versions"] else {}
    changed = sorted(
        href for href, a in current.items()
        if prior_assets.get(href, {}).get("sha256") != a["sha256"]
    )
    if not changed and prior["versions"]:
        print(f"versions.json: unchanged, still at {prior['current_version']}")
        return

    major, minor, patch = (
        tuple(int(p) for p in prior["current_version"].split("."))
        if prior["current_version"] else (1, 0, -1)
    )
    next_version = f"{major}.{minor}.{patch + 1}"
    prior["versions"].append({
        "version": next_version,
        "created": UPDATED if not prior["versions"]
                   else datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "breaking": False,
        "assets": current,
        "changes": changed or sorted(current),
        "message": "naip-basemap collection assets (PMTiles, overview COG, "
                   "thumbnail, style)",
    })
    prior["current_version"] = next_version
    json.dump(prior, open(vpath, "w"), indent=2)
    print(f"versions.json: {next_version}, tracking {len(current)} asset(s)")


if __name__ == "__main__":
    main()
