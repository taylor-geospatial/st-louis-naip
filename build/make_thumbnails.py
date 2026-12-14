#!/usr/bin/env python3
"""Build a collection thumbnail and a low-resolution overview COG per collection.

Both come from a warp over the *remote* COGs. Because the sources carry overview
pyramids, asking for a coarse target resolution makes GDAL read the small
overview levels, so this pulls tens of MB rather than the 186 GiB the
collections reference.

- thumbnail.png: 3:2, for catalog browsers (PORTO: every collection needs a
  'thumbnail' role asset).
- overview.tif: the whole collection as one JPEG COG at 10 m, roles
  ['visual', 'overview'], so a client can draw the full extent without opening
  110 scenes.

The overview is NOT decoration. tiles.portolan-sdi.org renders it for every
zoom below the item mosaic's own floor (that repo's docs/contracts.md §17,
"Overview fallback below minzoom"), which is what makes one XYZ URL span z0 to
native resolution. Without a published overview.tif the mosaic's TileJSON keeps
`minzoom: 12` and the whole low-zoom half of the seamless map silently does not
exist -- the service degrades quietly rather than failing loudly, so nothing
else will tell you it is missing.

Sources (changed 2026-12-14): the per-item `visual` hrefs recorded in this
repo's own item stubs, i.e. the 3-band RGB JPEG COGs nthh publishes on
data.source.coop. Previously this read `assets.image` out of an uncommitted
`$STL_NAIP_CACHE/pc_items.json` -- the 4-band Planetary Computer
originals, with `-srcband 1 -srcband 2 -srcband 3` to drop NIR. Reading the
stubs instead makes the script reproducible from a clean checkout, and matches
the overview to the exact pixels the mosaic tier itself serves (the tiles
service only renders an overview with the mosaic's own preset when their
band_count/dtype/nodata agree). It also means the rebuilt bytes do not
reproduce the file:checksum recorded by the old cache-driven run.
"""
import hashlib
import json
import os
import subprocess
import sys
from datetime import UTC, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = os.environ.get("STL_NAIP_CACHE", ROOT + "-cache")
GEO_BIN = "/u/cholmes/micromamba/envs/geo/bin"
ENV = dict(
    os.environ,
    PATH=GEO_BIN + os.pathsep + os.environ.get("PATH", ""),
    GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR",
    CPL_VSIL_CURL_ALLOWED_EXTENSIONS=".tif",
    GDAL_HTTP_MAX_RETRY="5",
    GDAL_HTTP_RETRY_DELAY="3",
    VSI_CACHE="TRUE",
    PROJ_DATA=f"{CACHE}/projdata:/u/cholmes/micromamba/envs/geo/share/proj",
)
OVERVIEW_RES = 10.0  # metres; whole region is ~70 km, so ~7000 px across


def run(cmd):
    subprocess.run(cmd, check=True, env=ENV)


def multihash(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return "1220" + h.hexdigest()


def visual_hrefs(cdir):
    """Every item stub's `visual` href, in item-id order. Reads this repo's own
    item documents rather than the uncommitted upstream dump, so a clean
    checkout can rebuild the overview."""
    hrefs = []
    for name in sorted(os.listdir(cdir)):
        stub = os.path.join(cdir, name, name + ".json")
        if os.path.isfile(stub):
            item = json.load(open(stub))
            href = item.get("assets", {}).get("visual", {}).get("href")
            if href:
                hrefs.append(href)
    return hrefs


def main():
    for cid in ("naip-2024", "naip-2025"):
        cdir = os.path.join(ROOT, cid)
        hrefs = visual_hrefs(cdir)
        if not hrefs:
            sys.exit(f"[{cid}] no item stubs with a 'visual' asset under {cdir}")
        # No gdalbuildvrt here. Illinois straddles the UTM 15N/16N boundary: 11
        # of its 74 DOQQs are EPSG:26916, and gdalbuildvrt cannot mix
        # projections — it SKIPS the odd ones with only a warning, which
        # silently punched a hole in the east of the first Illinois thumbnail.
        # gdalwarp reprojects heterogeneous sources properly, so feed it the
        # scenes directly and let it build the mosaic.
        ov = os.path.join(cdir, "overview.tif")
        print(f"[{cid}] overview COG at {OVERVIEW_RES} m from {len(hrefs)} "
              f"remote COGs ...", flush=True)
        run(["gdalwarp", "-q", "-overwrite", "-tr", str(OVERVIEW_RES),
             str(OVERVIEW_RES), "-r", "average", "-ovr", "AUTO",
             "-srcband", "1", "-srcband", "2", "-srcband", "3",
             "-t_srs", "EPSG:3857", "-of", "COG",
             "-co", "COMPRESS=JPEG", "-co", "QUALITY=85",
             "-co", "BLOCKSIZE=512", "-co", "NUM_THREADS=ALL_CPUS"]
            + ["/vsicurl/" + h for h in hrefs] + [ov])

        thumb = os.path.join(cdir, "thumbnail.png")
        print(f"[{cid}] thumbnail ...", flush=True)
        run(["gdal_translate", "-q", "-of", "PNG", "-outsize", "1200", "800",
             "-r", "average", ov, thumb])
        for junk in (thumb + ".aux.xml",):
            if os.path.exists(junk):
                os.remove(junk)

        # Register both as collection assets.
        cpath = os.path.join(cdir, "collection.json")
        coll = json.load(open(cpath))
        coll.setdefault("assets", {})
        coll["assets"]["thumbnail"] = {
            "href": "./thumbnail.png",
            "type": "image/png",
            "title": f"{coll['title']}: preview",
            "description": ("Static preview of the whole collection extent, "
                            "for catalog browsers and search results, not for analysis."),
            "roles": ["thumbnail"],
            "file:size": os.path.getsize(thumb),
            "file:checksum": multihash(thumb),
        }
        # start/end_datetime mirror the collection's own temporal extent
        # (PTL-VIZ-008): an overview is a composite of every item, so a client
        # matching it to a time slice needs the interval it was built from --
        # which matters once tiles.portolan-sdi.org serves per-year mosaics.
        interval = coll["extent"]["temporal"]["interval"][0]
        coll["assets"]["overview"] = {
            "href": "./overview.tif",
            "type": "image/tiff; application=geotiff; profile=cloud-optimized",
            "title": f"{coll['title']}: {OVERVIEW_RES:.0f} m overview mosaic",
            "start_datetime": interval[0],
            "end_datetime": interval[1],
            "description": (
                f"The whole collection as one RGB Cloud-Optimized GeoTIFF at "
                f"{OVERVIEW_RES:.0f} m in EPSG:3857, so a client can draw the full "
                f"extent without opening every scene. Downsampled from the "
                f"referenced DOQQs; use the items for anything at native resolution."),
            "roles": ["visual", "overview"],
            "file:size": os.path.getsize(ov),
            "file:checksum": multihash(ov),
        }
        json.dump(coll, open(cpath, "w"), indent=2)
        print(f"[{cid}] thumbnail {os.path.getsize(thumb)/1024:.0f} KiB, "
              f"overview {os.path.getsize(ov)/1024**2:.1f} MiB", flush=True)

        write_versions(cid, cdir, coll["assets"])


# `portolan push` uploads a collection's non-STAC assets from
# `<collection>/versions.json` (portolan_cli.sync.push), so an asset missing
# from that file is never published, however correctly collection.json
# describes it. Before 2026-12-14 these two files tracked `items.parquet`
# alone -- whatever wrote them ran when that was the collection's only asset --
# so `thumbnail.png` and `overview.tif` were registered in STAC but never
# uploaded. Writing them here, where they are built, keeps the tracked set
# honest. Same shape and merge rules as make_basemap_collection.write_versions;
# re-running is idempotent, and unchanged assets do not bump the version.
TRACKED = ("items.parquet", "thumbnail.png", "overview.tif")


def write_versions(cid, cdir, assets):
    vpath = os.path.join(cdir, "versions.json")
    # hrefs are relative to the CATALOG ROOT, not the collection dir: push
    # resolves them as `catalog_root / href`. file:checksum is the multihash
    # "1220" + sha256 hex; versions.json wants the raw hex.
    current = {}
    for asset in assets.values():
        name = asset.get("href", "").lstrip("./")
        if name not in TRACKED or "file:checksum" not in asset:
            continue
        href = f"{cid}/{name}"
        current[href] = {
            "sha256": asset["file:checksum"].removeprefix("1220"),
            "size_bytes": asset["file:size"],
            "href": href,
        }
    missing = [n for n in TRACKED
               if os.path.exists(os.path.join(cdir, n))
               and f"{cid}/{n}" not in current]
    if missing:
        sys.exit(f"[{cid}] on disk but unregistered in collection.json, so it "
                 f"would not be published: {', '.join(missing)}")

    prior = {"spec_version": "1.0.0", "current_version": None, "versions": []}
    if os.path.exists(vpath):
        prior = json.load(open(vpath))

    prior_assets = prior["versions"][-1]["assets"] if prior["versions"] else {}
    changed = sorted(href for href, a in current.items()
                     if prior_assets.get(href, {}).get("sha256") != a["sha256"])
    # A prior entry counts as dropped only when the FILE it names is gone, not
    # when only its key spelling changed. portolan's own writer keyed these by
    # bare filename ("items.parquet") while recording the root-relative path in
    # `href`; make_basemap_collection.write_versions keys by that path, and
    # push accepts either (portolan_cli.sync.push._load_versioned_asset_paths
    # adds both the key and the href). Comparing keys alone would report the
    # re-keyed items.parquet as a deletion on the first run after this change.
    prior_hrefs = {a.get("href", key) for key, a in prior_assets.items()}
    dropped = sorted(href for href in prior_hrefs if href not in current)
    if not changed and not dropped and prior["versions"]:
        print(f"[{cid}] versions.json: unchanged, still at "
              f"{prior['current_version']}")
        return

    major, minor, patch = (
        tuple(int(p) for p in prior["current_version"].split("."))
        if prior["current_version"] else (1, 0, -1)
    )
    next_version = f"{major}.{minor}.{patch + 1}"
    prior["versions"].append({
        "version": next_version,
        "created": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "breaking": False,
        "assets": current,
        "changes": changed + dropped or sorted(current),
        "message": "item mirror, overview COG and thumbnail",
    })
    prior["current_version"] = next_version
    json.dump(prior, open(vpath, "w"), indent=2)
    print(f"[{cid}] versions.json: {next_version}, tracking "
          f"{len(current)} asset(s): {', '.join(sorted(current))}")


if __name__ == "__main__":
    sys.exit(main())
