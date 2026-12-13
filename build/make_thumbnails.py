#!/usr/bin/env python3
"""Build a collection thumbnail and a low-resolution overview COG per collection.

Both come from a VRT over the *remote* COGs. Because the sources carry overview
pyramids, asking for a coarse target resolution makes GDAL read the small
overview levels, so this pulls tens of MB rather than the 186 GiB the
collections reference.

- thumbnail.png: 3:2, for catalog browsers (PORTO: every collection needs a
  'thumbnail' role asset).
- overview.tif: the whole collection as one JPEG COG at 10 m, roles
  ['visual', 'overview'], so a client can draw the full extent without opening
  110 scenes.
"""
import hashlib
import json
import os
import subprocess
import sys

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


def main():
    items = json.load(open(os.path.join(CACHE, "pc_items.json")))
    for year, cid in (("2024", "naip-2024"), ("2025", "naip-2025")):
        cdir = os.path.join(ROOT, cid)
        hrefs = [f["assets"]["image"]["href"] for f in items
                 if f["properties"]["naip:year"] == year]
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
        coll["assets"]["overview"] = {
            "href": "./overview.tif",
            "type": "image/tiff; application=geotiff; profile=cloud-optimized",
            "title": f"{coll['title']}: {OVERVIEW_RES:.0f} m overview mosaic",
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


if __name__ == "__main__":
    sys.exit(main())
