#!/usr/bin/env python3
"""Generate the two reference (metadata-only) NAIP collections.

One item per DOQQ, each pointing at the Cloud-Optimized GeoTIFF where the
Planetary Computer already serves it. Nothing is copied: the upstream blobs are
anonymously readable, honour range requests, and send CORS `*`, so they satisfy
the Portolan Data Storage requirements as they stand.

Structure follows the usgs-3dep-13 precedent: collection.json carries item links
and item_assets, and each item lives in its own directory.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Bulk inputs (the upstream item dump, the measured sizes, the PROJ grids) live
# outside the catalog tree so `portolan check` and `portolan push` never see
# them. Override with STL_NAIP_CACHE.
CACHE = os.environ.get("STL_NAIP_CACHE", ROOT + "-cache")
# The spec wants exactly one provider with the 'host' role, listed last
# (PORTO-CORE-046/047). For these two collections the bytes genuinely live on
# Microsoft's blob store, so Microsoft is the host and TGE Labs is the processor
# that assembled the selection — the same shape the usgs-rasters catalog uses for
# its referenced USGS rasters. Producer (USDA) differs from host, so these are
# mirrors and carry a `via` link and an `updated` timestamp.
PROVIDERS = [
    {
        "name": "USDA Farm Production and Conservation Business Center (FPAC-BC)",
        "roles": ["producer", "licensor"],
        "description": (
            "Acquires NAIP through the Aerial Photography Field Office. "
            "US federal work, released into the public domain."
        ),
        "url": "https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/",
    },
    {
        "name": "TGE Labs",
        "roles": ["processor"],
        "description": (
            "Selected the DOQQs covering the St. Louis region, measured them, and "
            "wrote this metadata. Hosts no raster bytes for this collection."
        ),
        "url": "https://github.com/taylor-geospatial/st-louis-naip",
    },
    {
        "name": "nthh",
        "roles": ["processor"],
        "description": (
            "Publishes the RGB JPEG Cloud-Optimized GeoTIFF mirror of NAIP on "
            "Source Cooperative that this collection's `visual` assets point at."
        ),
        "url": "https://source.coop/nthh/naip",
    },
    {
        "name": "Microsoft Planetary Computer",
        "roles": ["processor", "host"],
        "description": (
            "Converts the USDA deliveries to Cloud-Optimized GeoTIFFs and serves "
            "them anonymously from Azure Blob Storage. Hosts the four-band raster "
            "bytes this collection's `data` assets point at."
        ),
        "url": "https://planetarycomputer.microsoft.com/dataset/naip",
    },
]
PORTOLAN_SCHEMA = "https://schemas.portolan-sdi.org/portolan/v0.3.0/schema.json"
# Time this selection was synced from the upstream STAC API. A mirror without a
# date cannot be compared against the live service (PORTO-CORE-057).
UPDATED = os.environ.get("STL_NAIP_SYNCED", "2026-12-13T20:40:00Z")

SPEC = {
    "2024": dict(
        state="Missouri",
        abbr="mo",
        gsd=0.3,
        res="30 cm",
        cid="naip-2024",
        title="NAIP 2024, Missouri side of the St. Louis region (30 cm)",
    ),
    "2025": dict(
        state="Illinois",
        abbr="il",
        gsd=0.6,
        res="60 cm",
        cid="naip-2025",
        title="NAIP 2025, Illinois side of the St. Louis region (60 cm)",
    ),
}

DESC = {
    "2024": """The 2024 National Agriculture Imagery Program flight over the Missouri
side of the St. Louis region: {n} DOQQs at 30 cm ground sample distance,
{gb:.1f} GiB of four-band (red, green, blue, near-infrared) Cloud-Optimized
GeoTIFFs in NAD83 / UTM zone 15N (EPSG:26915), flown {dates}.

**Nothing is copied here.** Every item carries the same scene twice, from two
independent public hosts, and this collection stores neither:

- `visual` — RGB, YCbCr JPEG, **about 100 MB**, from the
  [nthh/naip](https://source.coop/nthh/naip) mirror on Source Cooperative.
  Full 30 cm resolution. **Read this one unless you need otherwise.**
- `data` — RGB + near-infrared, DEFLATE, lossless, about 1.5 GB, from the
  [Planetary Computer](https://planetarycomputer.microsoft.com/dataset/naip).
  For NDVI, change detection, or anything JPEG artefacts would spoil.

Both are real COGs with six overview levels, anonymously readable, answering
HTTP range requests and sending `Access-Control-Allow-Origin: *` — no token,
and no need for this catalog to stand in the middle. What this collection adds
is the regional selection, the measured sizes and checksums, and the metadata.

This is the Missouri half of the region. Illinois is flown in alternate years and
lives in [naip-2025](../naip-2025/collection.json); the two together cover the
region with no gaps. See [AGENTS.md](AGENTS.md) for how to read a window.

NAIP is US public domain. Credit USDA FSA.""",
    "2025": """The 2025 National Agriculture Imagery Program flight over the Illinois
side of the St. Louis region — the Metro East — {n} DOQQs at 60 cm ground sample
distance, {gb:.1f} GiB of four-band (red, green, blue, near-infrared)
Cloud-Optimized GeoTIFFs, flown {dates}. The region straddles the UTM zone
15N/16N boundary, so these scenes are **not all in one CRS**: most are NAD83 /
UTM zone 15N (EPSG:26915) and 11 are NAD83 / UTM zone 16N (EPSG:26916) — see
`summaries.proj:code`, and read each item's own `proj:code` rather than
assuming the collection has a single projection.

**Nothing is copied here.** Every item carries the same scene twice, from two
independent public hosts, and this collection stores neither:

- `visual` — RGB, YCbCr JPEG, from the
  [nthh/naip](https://source.coop/nthh/naip) mirror on Source Cooperative.
  Full 60 cm resolution. **Read this one unless you need otherwise.**
- `data` — RGB + near-infrared, DEFLATE, lossless, from the
  [Planetary Computer](https://planetarycomputer.microsoft.com/dataset/naip).

Both are real COGs with overview levels, anonymously readable, answering HTTP
range requests and sending `Access-Control-Allow-Origin: *` — no token, and no
need for this catalog to stand in the middle. What this collection adds is the
regional selection, the measured sizes and checksums, and the metadata.

Illinois flies NAIP at 60 cm, half the detail of the 30 cm Missouri delivery in
[naip-2024](../naip-2024/collection.json), and a year later. The two together
cover the region with no gaps. See [AGENTS.md](AGENTS.md) for how to read a
window.

NAIP is US public domain. Credit USDA FSA.""",
}


def main():
    items = json.load(open(os.path.join(CACHE, "pc_items.json")))
    sizes = {}
    for y in ("2024", "2025"):
        sizes.update(json.load(open(os.path.join(CACHE, f"sizes_{y}.json"))))
    # Thumbnails are a few KB each, so we fetch and checksum them for real. The
    # COGs are 1.2-1.7 GiB each and we do not host them, so they carry file:size
    # (measured by HEAD) but no checksum: hashing 186 GiB of someone else's bytes
    # would assert a guarantee we cannot keep as they re-publish.
    thumbs = json.load(open(os.path.join(CACHE, "thumbs.json")))
    # The same 184 scenes also exist as RGB JPEG COGs in the nthh/naip mirror on
    # Source Cooperative — 100 MB a scene against 1.5 GB for the four-band
    # DEFLATE originals, same pixels and same full resolution. Carry both: the
    # lossless four-band copy as `data`, the small RGB copy as `visual`. They key
    # on the DOQQ filename, which is identical on both hosts (verified: 184/184).
    nthh = {os.path.basename(r["href"]): r
            for r in json.load(open(os.path.join(CACHE, "nthh.json")))}

    byyear = {"2024": [], "2025": []}
    for f in items:
        byyear[f["properties"]["naip:year"]].append(f)

    for year, feats in byyear.items():
        s = SPEC[year]
        cdir = os.path.join(ROOT, s["cid"])
        os.makedirs(cdir, exist_ok=True)
        item_links = []
        bbox = [180, 90, -180, -90]
        dts = set()
        total = 0

        for f in sorted(feats, key=lambda x: x["id"]):
            iid = f["id"].lower()
            href = f["assets"]["image"]["href"]
            size = sizes[href]
            total += size
            p = f["properties"]
            dts.add(p["datetime"][:10])
            b = f["bbox"]
            bbox = [min(bbox[0], b[0]), min(bbox[1], b[1]),
                    max(bbox[2], b[2]), max(bbox[3], b[3])]
            blobpath = href.split("blob.core.windows.net/", 1)[1]

            item = {
                "type": "Feature",
                "stac_version": "1.1.0",
                "stac_extensions": [
                    "https://stac-extensions.github.io/file/v2.1.0/schema.json",
                    "https://stac-extensions.github.io/alternate-assets/v1.2.0/schema.json",
                    "https://stac-extensions.github.io/projection/v2.0.0/schema.json",
                    "https://stac-extensions.github.io/eo/v2.0.0/schema.json",
                ],
                "id": iid,
                "collection": s["cid"],
                "bbox": b,
                "geometry": f["geometry"],
                "properties": {
                    "datetime": p["datetime"],
                    "gsd": p["gsd"],
                    "proj:code": p["proj:code"],
                    "proj:shape": p["proj:shape"],
                    "proj:transform": p["proj:transform"],
                    "proj:bbox": p["proj:bbox"],
                    "naip:year": year,
                    "naip:state": p["naip:state"],
                },
                "assets": {
                    "data": {
                        "href": href,
                        "type": "image/tiff; application=geotiff; profile=cloud-optimized",
                        "title": f"NAIP {year} DOQQ {iid} ({s['res']}, RGB+NIR)",
                        "description": (
                            "Cloud-Optimized GeoTIFF, read in place from the "
                            "Planetary Computer's public blob store. Anonymous, "
                            "range-readable, CORS-open; no token needed."
                        ),
                        "roles": ["data"],
                        "gsd": p["gsd"],
                        "file:size": size,
                        "eo:bands": f["assets"]["image"]["eo:bands"],
                        "alternate": {
                            "azure": {
                                "href": f"az://{blobpath}",
                                "title": "Azure Blob, anonymous, West Europe (naipeuwest)",
                            }
                        },
                    },
                    "visual": {
                        "href": nthh[os.path.basename(href)]["href"],
                        "type": "image/tiff; application=geotiff; profile=cloud-optimized",
                        "title": f"NAIP {year} DOQQ {iid} ({s['res']}, RGB, JPEG)",
                        "description": (
                            "The same scene at the same full resolution, RGB only and "
                            "YCbCr JPEG compressed: about 100 MB instead of 1.5 GB. "
                            "Read this one for display or a quick look; read `data` "
                            "for the near-infrared band or lossless pixels. Hosted on "
                            "Source Cooperative by the nthh/naip mirror."
                        ),
                        "roles": ["visual", "overview"],
                        "gsd": p["gsd"],
                        "file:size": nthh[os.path.basename(href)]["size"],
                        "file:checksum": nthh[os.path.basename(href)]["checksum"],
                        "eo:bands": f["assets"]["image"]["eo:bands"][:3],
                    },
                    "thumbnail": {
                        "href": f["assets"]["thumbnail"]["href"],
                        "type": "image/jpeg",
                        "title": f"DOQQ {iid}: 200 px preview",
                        "description": (
                            "200 px JPEG preview of this DOQQ, generated upstream. "
                            "For catalog browsers and eyeballing coverage, not analysis."
                        ),
                        "roles": ["thumbnail"],
                        "file:size": thumbs[f["assets"]["thumbnail"]["href"]]["size"],
                        "file:checksum": thumbs[f["assets"]["thumbnail"]["href"]]["checksum"],
                    },
                },
                "links": [
                    {"rel": "root", "href": "../../catalog.json", "type": "application/json"},
                    {"rel": "parent", "href": "../collection.json", "type": "application/json"},
                    {"rel": "collection", "href": "../collection.json", "type": "application/json"},
                    {"rel": "via", "href": f"https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip/items/{f['id']}",
                     "type": "application/geo+json",
                     "title": "Upstream STAC item on the Planetary Computer"},
                ],
            }
            idir = os.path.join(cdir, iid)
            os.makedirs(idir, exist_ok=True)
            with open(os.path.join(idir, f"{iid}.json"), "w") as fh:
                json.dump(item, fh, indent=2)
            item_links.append({
                "rel": "item",
                "href": f"./{iid}/{iid}.json",
                "type": "application/geo+json",
                "title": f"NAIP {year} DOQQ {iid}",
            })

        dmin, dmax = min(dts), max(dts)
        dates = dmin if dmin == dmax else f"{dmin} to {dmax}"
        coll = {
            "type": "Collection",
            "stac_version": "1.1.0",
            "stac_extensions": [
                PORTOLAN_SCHEMA,
                "https://stac-extensions.github.io/file/v2.1.0/schema.json",
                "https://stac-extensions.github.io/projection/v2.0.0/schema.json",
                "https://stac-extensions.github.io/eo/v2.0.0/schema.json",
            ],
            "id": s["cid"],
            "title": s["title"],
            "updated": UPDATED,
            "description": DESC[year].format(
                n=len(feats), gb=total / 1024 ** 3, dates=dates
            ),
            "keywords": ["NAIP", "aerial", "imagery", "orthophoto", "COG",
                         s["state"], "St. Louis", "USDA", "public domain"],
            "license": "other",
            "providers": PROVIDERS,
            "extent": {
                "spatial": {"bbox": [[round(v, 6) for v in bbox]]},
                "temporal": {"interval": [[f"{dmin}T00:00:00Z", f"{dmax}T23:59:59Z"]]},
            },
            # proj:code is derived from the items, never assumed. Illinois
            # straddles the UTM 15N/16N boundary and 11 of its DOQQs are
            # EPSG:26916, which a hand-written "EPSG:26915" would quietly
            # misreport.
            "summaries": {
                "gsd": [s["gsd"]],
                "proj:code": sorted({f["properties"]["proj:code"] for f in feats}),
                "naip:year": [year],
                "naip:state": [s["abbr"]],
            },
            "item_assets": {
                "data": {
                    "type": "image/tiff; application=geotiff; profile=cloud-optimized",
                    "title": f"NAIP {year} DOQQ ({s['res']}, RGB+NIR, DEFLATE)",
                    "roles": ["data"],
                    "eo:bands": [
                        {"name": "Red", "common_name": "red"},
                        {"name": "Green", "common_name": "green"},
                        {"name": "Blue", "common_name": "blue"},
                        {"name": "NIR", "common_name": "nir",
                         "description": "near-infrared"},
                    ],
                },
                "visual": {
                    "type": "image/tiff; application=geotiff; profile=cloud-optimized",
                    "title": f"NAIP {year} DOQQ ({s['res']}, RGB, JPEG)",
                    "roles": ["visual", "overview"],
                    "eo:bands": [
                        {"name": "Red", "common_name": "red"},
                        {"name": "Green", "common_name": "green"},
                        {"name": "Blue", "common_name": "blue"},
                    ],
                },
                "thumbnail": {"type": "image/jpeg", "roles": ["thumbnail"]},
            },
            "links": [
                {"rel": "root", "href": "../catalog.json", "type": "application/json"},
                {"rel": "parent", "href": "../catalog.json", "type": "application/json"},
                {"rel": "self", "href": "./collection.json", "type": "application/json"},
                {"rel": "describedby", "href": "./README.md", "type": "text/markdown",
                 "title": f"{s['title']}: README"},
                {"rel": "agents", "href": "./AGENTS.md", "type": "text/markdown",
                 "title": f"{s['title']}: agent guide"},
                {"rel": "license", "href": "https://www.usa.gov/publicdomain/label/1.0/",
                 "type": "text/html",
                 "title": "US public domain: NAIP carries no copyright; credit USDA FSA"},
                {"rel": "via", "href": "https://planetarycomputer.microsoft.com/dataset/naip",
                 "type": "text/html",
                 "title": "NAIP on the Microsoft Planetary Computer (hosts these COGs)"},
                {"rel": "canonical",
                 "href": "https://planetarycomputer.microsoft.com/api/stac/v1/collections/naip",
                 "type": "application/json",
                 "title": "Upstream STAC collection for NAIP"},
                {"rel": "related",
                 "href": "https://www.fsa.usda.gov/programs-and-services/aerial-photography/imagery-programs/naip-imagery/",
                 "type": "text/html", "title": "USDA FSA: the NAIP program"},
                {"rel": "related", "href": "../naip-basemap/collection.json",
                 "type": "application/json",
                 "title": "The web basemap built from this imagery"},
                {"rel": "related",
                 "href": "https://source.coop/nthh/naip",
                 "type": "text/html",
                 "title": "nthh/naip: the CONUS RGB JPEG COG mirror the `visual` assets come from"},
            ] + item_links,
        }
        # Collection-level assets (thumbnail, overview) are produced separately by
        # make_thumbnails.py and are expensive to rebuild, so carry them across a
        # regeneration instead of dropping them on the floor.
        cpath = os.path.join(cdir, "collection.json")
        if os.path.exists(cpath):
            prior = json.load(open(cpath)).get("assets") or {}
            if prior:
                coll["assets"] = {**prior, **coll.get("assets", {})}
                print(f"  carried over {len(prior)} collection asset(s): "
                      f"{', '.join(sorted(prior))}")
        with open(cpath, "w") as fh:
            json.dump(coll, fh, indent=2)
        print(f"{s['cid']}: {len(feats)} items, {total / 1024 ** 3:.1f} GiB referenced, "
              f"bbox {[round(v, 4) for v in bbox]}, {dates}")


if __name__ == "__main__":
    main()
