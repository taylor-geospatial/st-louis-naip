# AGENTS.md — NAIP aerial imagery, St. Louis region

Practical notes for agents and LLMs working with this catalog. The
[README](README.md) covers what the data is; this covers how to get at it
without wasting requests.

## Overview

USDA National Agriculture Imagery Program coverage of the St. Louis metro,
bbox `-90.75, 38.35, -89.95, 38.95`. Three collections:

| Collection | What | Items | Bytes here |
|---|---|---|---|
| [`naip-2024`](naip-2024/collection.json) | Missouri, flown 2024, 30 cm, RGB+NIR COGs | 110 | none — referenced |
| [`naip-2025`](naip-2025/collection.json) | Illinois (Metro East), flown 2025, 60 cm, RGB+NIR COGs | 74 | none — referenced |
| [`naip-basemap`](naip-basemap/collection.json) | One RGB JPEG raster PMTiles, z8–z17 | — | the PMTiles |

**The two imagery collections host no pixels.** Every asset href points at a COG
someone else already serves anonymously. This catalog contributes the regional
selection, the measured sizes and checksums, and the documentation.

### Two copies of every scene — pick the right one

Each item carries the same DOQQ twice, from two independent public hosts:

| Asset | Roles | Bands | Compression | Size | Host |
|---|---|---|---|---|---|
| `visual` | `visual`, `overview` | RGB | YCbCr JPEG | **~100 MB** | `data.source.coop/nthh/naip` |
| `data` | `data` | RGB + **NIR** | DEFLATE (lossless) | ~1.5 GB | `naipeuwest.blob.core.windows.net` |

Both are full resolution (30 cm in Missouri), both are real COGs with six
overview levels, and both return the same pixels — a window read of the Arch
gives mean 117.2 from either. **Default to `visual`.** It is 15x smaller and
measurably faster, and unless you need the near-infrared band or lossless
values, it is the same picture. Reach for `data` for NDVI, change detection, or
anything where JPEG artefacts would matter.

`visual` also carries a real `file:checksum`; `data` carries only `file:size`,
because hashing 186 GiB of someone else's bytes would assert a guarantee we
cannot keep as they republish.

**No SAS token is needed for either.** The Planetary Computer *API* hands out
short-lived SAS tokens for some datasets, and much published advice says to go
get one. For the `naip` container you do not: the hrefs carry no query string,
the container is publicly listable, and an anonymous ranged GET returns `206`
from a scrubbed environment. Both hosts answer range requests and send
`Access-Control-Allow-Origin: *`, so a browser can read either directly.

## Picking the right collection

Missouri and Illinois are flown in alternate years, so the region is two
vintages at two resolutions with a seam on the Mississippi:

- West of the river → `naip-2024`, 30 cm.
- East of the river (Metro East: East St. Louis, Belleville, Granite City) →
  `naip-2025`, 60 cm.

The two DOQQ grids overlap by about 22% — each state's delivery runs past the
state line — so a point near the river matches an item in *both* collections.
Prefer the 30 cm one unless you specifically want the newer imagery.

## Find the DOQQ you need

Each collection ships `items.parquet` (STAC-GeoParquet, role `collection-mirror`)
so you can locate a tile with one query instead of 110 HTTP requests. The item
JSON remains normative.

```sql
-- Which 2024 DOQQ covers the Gateway Arch, and what does each copy cost?
LOAD spatial;
SELECT id,
       datetime::DATE                            AS flown,
       round(assets.visual."file:size" / 1e6)    AS visual_mb,
       round(assets.data."file:size"   / 1e6)    AS data_mb,
       assets.visual.href                        AS read_this
FROM read_parquet(
  'https://data.source.coop/tge-labs/st-louis-naip/naip-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-90.1848, 38.6247));
```

```
mo_m_3809031_ne_15_30_20240702 | 2024-07-02 | 100 | 1469 | https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809031_NE_15_30_20240702.tif
```

Note `assets.visual."file:size"` — the size lives inside the `assets` struct,
not at top level, and the colon needs the double quotes.

Both vintages at once:

```sql
LOAD spatial;
SELECT id, "naip:state", "naip:year", gsd
FROM read_parquet([
  'https://data.source.coop/tge-labs/st-louis-naip/naip-2024/items.parquet',
  'https://data.source.coop/tge-labs/st-louis-naip/naip-2025/items.parquet'])
WHERE ST_Intersects(geometry, ST_Point(-90.1600, 38.6200))
ORDER BY gsd;
```

## Read a window without downloading 1.5 GB

A DOQQ is 100 MB (`visual`) or 1.5 GB (`data`), but both are COGs: read the
window you want and GDAL fetches only those tiles.

```python
import os
os.environ["GDAL_DISABLE_READDIR_ON_OPEN"] = "EMPTY_DIR"  # stops a directory probe per open

import rasterio
from rasterio.warp import transform
from rasterio.windows import from_bounds

# the `visual` asset: RGB, ~100 MB, same 30 cm pixels
url = ("https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/"
       "m_3809031_NE_15_30_20240702.tif")

with rasterio.open(url) as src:
    print(src.crs, src.shape, src.overviews(1))
    # EPSG:26915 (23767, 18946) [2, 4, 8, 16, 32, 64]
    xs, ys = transform("EPSG:4326", src.crs, [-90.1870, -90.1826], [38.6225, 38.6269])
    win = from_bounds(min(xs), min(ys), max(xs), max(ys), src.transform)
    rgb = src.read((1, 2, 3), window=win)   # (3, 1523, 1227) uint8, mean 117.2
```

That returns the Arch and its shadow, in about a second.

For the near-infrared band, swap in the item's `data` href — the four-band
copy on Azure. There, band 4 is NIR, so `(4, 1, 2)` gives the classic
false-colour vegetation composite:

```python
url = item["assets"]["data"]["href"]
with rasterio.open(url) as src:
    false_colour = src.read((4, 1, 2), window=win)
```

Same thing from the shell:

```bash
GDAL_DISABLE_READDIR_ON_OPEN=EMPTY_DIR \
gdal_translate -projwin_srs EPSG:4326 \
  -projwin -90.1870 38.6269 -90.1826 38.6225 \
  /vsicurl/https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809031_NE_15_30_20240702.tif \
  arch.tif
```

**Always set `GDAL_DISABLE_READDIR_ON_OPEN=EMPTY_DIR`.** Without it GDAL probes
for sidecar files on every open, which is slow against blob storage.

Want the whole region cheaply instead of one DOQQ? Read an overview level
rather than the full grid — level 3 is 2.4 m and about 1/64 the bytes — or use
the `naip-basemap` PMTiles, which is exactly that already tiled.

## The basemap

`naip-basemap` is one PMTiles of RGB JPEG tiles, z8–z17, WebMercatorQuad, built
from both collections. Use it for display; use the COGs for analysis. It is RGB
only — the NIR band is not in it.

```js
// MapLibre GL JS
const p = new pmtiles.PMTiles(
  "https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles");
protocol.add(p);
map.addSource("naip", {
  type: "raster",
  url: "pmtiles://https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles",
  tileSize: 256,
  attribution: "USDA NAIP, public domain",
});
map.addLayer({ id: "naip", type: "raster", source: "naip" });
```

## Gotchas

- **CRS is NAD83 / UTM, not WGS 84** — reproject your query point, not the
  raster. And it is not one zone: all 110 Missouri DOQQs are **EPSG:26915**
  (zone 15N), but Illinois straddles the zone boundary, so `naip-2025` is 63
  scenes in EPSG:26915 and **11 in EPSG:26916** (zone 16N). Read `proj:code`
  per item; do not assume it. This also means `gdalbuildvrt` **cannot** mosaic
  the Illinois scenes — it refuses mixed projections and skips the odd ones
  with only a warning, leaving a hole. Use `gdalwarp`, which reprojects them.
- **NAD83 → WGS 84 is not a no-op here.** PROJ wants the NOAA
  `us_noaa_mohpgn` / `us_noaa_ilhpgn` grids; without them it falls back to a
  ballpark transform, which is a metre or two and spams errors. `projsync
  --bbox -91,38,-89,39` fetches them, or set `PROJ_NETWORK=ON`.
- **Leaf-on imagery.** NAIP flies in summer and early autumn, so canopy hides
  streets and buildings in a lot of the region. Not useful for building
  footprints under trees.
- **Item ids carry the state prefix** (`mo_m_3809031_...`) but the *filename* in
  the href does not (`m_3809031_...`), and the quadrant is upper-case in
  Missouri filenames (`_NE_`) and lower-case in Illinois ones (`_ne_`). Build
  hrefs from the asset, never by string-munging the id.
- **`naip:year` is a string**, not an integer — `WHERE "naip:year" = '2024'`.

## Why NAIP and not the sharper local orthoimagery

Both the City of St. Louis and St. Louis County fly **6-inch (0.1524 m)**
orthoimagery — 2x NAIP's linear resolution, and the city's is **leaf-off**,
which NAIP never is. Both serve it publicly from anonymous ArcGIS endpoints that
are easy to extract from.

We do not use it, because both publish explicit restrictions and no licence:

- City: *"No information may be sold or redistributed in any manner unless
  written permission is received from the City of St. Louis."*
- County: *"Copyright 2026 St. Louis County. All rights reserved"*, and, for the
  aerials specifically, *"these aerial images cannot be shared with outside
  individuals or organizations."*

NAIP is the only imagery of this region that can be redistributed. It also
covers both sides of the Mississippi, which neither local program does.

[docs/local-ortho-evaluation.md](docs/local-ortho-evaluation.md) has the full
evidence, the services and their capabilities, what extraction would cost, and
the permission route if someone wants to pursue a 6-inch layer.

## License

Public domain. NAIP is a work of the US federal government, published under the
[USA public domain label](https://www.usa.gov/publicdomain/label/1.0/). No
permission needed, no restriction on redistribution; credit
`USDA NAIP, public domain`.
