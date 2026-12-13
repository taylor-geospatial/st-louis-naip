#!/usr/bin/env python3
"""Pack a gdal-raster-tile XYZ directory (z/x/y.jpg) into an MBTiles archive.

The pure-Python pmtiles converter warns that tilesets above z9 take "extreme
processing times", so we write MBTiles here (a few seconds for 100k tiles) and
let the Go `pmtiles convert` binary produce the clustered archive.

MBTiles rows are TMS, so y is flipped: tile_row = 2^z - 1 - y.

Usage: dir_to_mbtiles.py <tiledir> <out.mbtiles> <name> <minx,miny,maxx,maxy>
"""
import os
import sqlite3
import sys


def main(tiledir, out, name, bbox):
    minx, miny, maxx, maxy = (float(v) for v in bbox.split(","))
    if os.path.exists(out):
        os.remove(out)
    db = sqlite3.connect(out)
    db.execute("PRAGMA journal_mode=OFF")
    db.execute("PRAGMA synchronous=OFF")
    db.execute(
        "CREATE TABLE tiles (zoom_level INTEGER, tile_column INTEGER, "
        "tile_row INTEGER, tile_data BLOB)"
    )
    db.execute("CREATE TABLE metadata (name TEXT, value TEXT)")

    zooms = sorted(
        int(d) for d in os.listdir(tiledir) if d.isdigit() and os.path.isdir(os.path.join(tiledir, d))
    )
    total = 0
    for z in zooms:
        rows = []
        zdir = os.path.join(tiledir, str(z))
        flip = (1 << z) - 1
        for xd in os.listdir(zdir):
            if not xd.isdigit():
                continue
            xpath = os.path.join(zdir, xd)
            x = int(xd)
            for fn in os.listdir(xpath):
                stem, ext = os.path.splitext(fn)
                if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp") or not stem.isdigit():
                    continue
                with open(os.path.join(xpath, fn), "rb") as fh:
                    rows.append((z, x, flip - int(stem), fh.read()))
        db.executemany("INSERT INTO tiles VALUES (?,?,?,?)", rows)
        total += len(rows)
        print(f"  z{z}: {len(rows):,} tiles", flush=True)
    db.execute(
        "CREATE UNIQUE INDEX tile_index ON tiles (zoom_level, tile_column, tile_row)"
    )
    meta = {
        "name": name,
        "format": "jpg",
        "type": "baselayer",
        "version": "1",
        "scheme": "tms",
        "bounds": f"{minx},{miny},{maxx},{maxy}",
        "center": f"{(minx + maxx) / 2},{(miny + maxy) / 2},{min(13, max(zooms))}",
        "minzoom": str(min(zooms)),
        "maxzoom": str(max(zooms)),
        "description": "USDA NAIP aerial imagery mosaic, St. Louis region",
        "attribution": "USDA NAIP, public domain",
    }
    db.executemany("INSERT INTO metadata VALUES (?,?)", list(meta.items()))
    db.commit()
    db.close()
    print(f"wrote {out}: {total:,} tiles, z{min(zooms)}-z{max(zooms)}")


if __name__ == "__main__":
    main(*sys.argv[1:5])
