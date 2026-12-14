# AGENTS.md — NAIP aerial imagery, St. Louis region

Practical notes for agents and LLMs working with this catalog. The
[README](README.md) covers what the data is; this covers how to get at it
without wasting requests.

## Overview

This catalog holds **two collections**, both covering the St. Louis metro
(bbox `-90.75, 38.35, -89.95, 38.95`), built from the same 184 USDA NAIP
DOQQs — Missouri flown 2024 at 30 cm, Illinois (Metro East) flown 2025 at
60 cm:

- [`naip-2024`](naip-2024/collection.json) — 110 Missouri DOQQs at 30 cm,
  referenced in place. Item stubs plus `items.parquet`, a STAC-GeoParquet
  item mirror (role `collection-mirror`), plus a 10 m `overview.tif`.
- [`naip-2025`](naip-2025/collection.json) — 74 Illinois DOQQs at 60 cm,
  same shape. Straddles UTM 15N/16N: 11 items are EPSG:26916, the rest
  EPSG:26915.

**This catalog hosts no source imagery.** Both are reference collections:
every item points at bytes someone else serves — the Planetary Computer for
the 4-band originals (`data`), the nthh/naip mirror on data.source.coop for
the small RGB renditions (`visual`). Only the two overview COGs, the two item
mirrors and the thumbnails are this catalog's own bytes — about 45 MB in all.

**Looking for rendered tiles?** There is no tileset here. A `naip-basemap`
collection (one JPEG raster PMTiles archive, z8–z17) was removed on
2026-12-14: raster PMTiles is discouraged, and serving this region as tiles is
the job of tiles.portolan-sdi.org's mosaic XYZ endpoint, which reads the item
mirrors and overview COGs in this catalog. See "Known issues" in the
[README](README.md).

Those two collections were briefly removed on 2026-12-14 as duplicating
discovery nthh's national NAIP STAC-GeoParquet catalog already provides, and
restored the same day: their item mirrors are what tiles.portolan-sdi.org
builds this region's seamless COG mosaic from, so the duplication is accepted
for as long as this wrapper exists. For any NAIP scene **outside** this
region, or the near-infrared band nationally, the national index is still the
right entry point — read on.

## Finding the source imagery

Three routes to the DOQQs this catalog references, or to any other NAIP
scene in the United States:

### (a) nthh's national NAIP STAC-GeoParquet catalog (registered in the Portolan registry)

Collection: https://nthh.github.io/data-publications/naip/collection.json

It indexes the whole CONUS NAIP archive as STAC-GeoParquet:

- `naip.parquet` — https://data.source.coop/nthh/naip/stac/naip.parquet —
  one row per DOQQ (245,554 items total, including 5,018 in Missouri and
  4,131 in Illinois), each with `sha256`/`file:checksum`, footprint, CRS, and
  flight date.
- `naip-overviews.parquet` —
  https://data.source.coop/nthh/naip/stac/naip-overviews.parquet — a coarser
  per-scene overview index.
- `naip.gti.fgb` — https://data.source.coop/nthh/naip/stac/naip.gti.fgb — a
  GDAL tile index (GTI). Open it directly in GDAL or QGIS and the entire
  national archive reads as one mosaic, no download, no STAC client needed:

  ```bash
  gdalinfo /vsicurl/https://data.source.coop/nthh/naip/stac/naip.gti.fgb
  ```

Query the items index directly for this region. This was run against the live
file on 2026-12-14 and the counts below are real, not illustrative:

```sql
INSTALL httpfs; LOAD httpfs;
INSTALL spatial; LOAD spatial;

-- St. Louis-region NAIP scenes, by state and vintage
SELECT "naip:state", "naip:year", count(*) AS scenes
FROM read_parquet('https://data.source.coop/nthh/naip/stac/naip.parquet')
WHERE ST_Intersects(geometry, ST_GeomFromText(
  'POLYGON((-90.75 38.35, -89.95 38.35, -89.95 38.95, -90.75 38.95, -90.75 38.35))'))
GROUP BY 1, 2 ORDER BY 1, 2;
```

```
┌──────────────┬────────────┬─────────┐
│ naip:state   │ naip:year  │ scenes  │
├──────────────┼────────────┼─────────┤
│ il           │ 2025       │ 74      │
│ mo           │ 2024       │ 110     │
└──────────────┴────────────┴─────────┘
```

184 scenes total — exactly this catalog's item count (see
[`build/doqq_urls.txt`](https://github.com/taylor-geospatial/st-louis-naip/blob/main/build/doqq_urls.txt)
in this repository for the literal URL list). To read one, select its `href`
out of the `assets.image` struct:

```sql
SELECT id, datetime::DATE AS flown, assets.image.href AS url
FROM read_parquet('https://data.source.coop/nthh/naip/stac/naip.parquet')
WHERE ST_Intersects(geometry, ST_Point(-90.1848, 38.6247));
```

Note `naip:state` is lowercase (`mo`, `il`, not `MO`/`IL`), and `naip:year` is
a `BIGINT` here (unlike the string it used to be in this catalog's removed
item stubs) — check the type before filtering.

### (b) The Planetary Computer's STAC API, for the 4-band analytic COGs

The nthh index above links JPEG visual COGs. For the lossless 4-band
(RGB + near-infrared) originals, query the Planetary Computer directly:

```bash
curl -s "https://planetarycomputer.microsoft.com/api/stac/v1/search?collections=naip&bbox=-90.75,38.35,-89.95,38.95&limit=10"
```

Verified 2026-12-14: this returns real features (e.g.
`il_m_3809012_ne_15_060_20250917`), each carrying `image` (the 4-band COG,
no SAS token needed — the `naip` container is publicly listable and
anonymously range-readable) and `thumbnail` assets. Page through with
`limit`/`token`, or use `pystac-client` for a Python search session against
`https://planetarycomputer.microsoft.com/api/stac/v1`, collection `naip`.

### (c) The Portolan registry, for discovery generally

https://www.portolan-sdi.org (entries:
https://github.com/portolan-sdi/portolan-registry) is where nthh's catalog —
and this one — are listed. Start there to find other registered catalogs
covering a region or theme you care about.

## Drawing the imagery

There is no tileset in this catalog. Two things to draw instead:

- **Per collection, the whole extent at once:** `overview.tif`, a 10 m RGB
  JPEG COG in EPSG:3857 with embedded band statistics, role
  `["visual", "overview"]`. One range-readable file, good for a context map or
  a locator; not for analysis.
- **Seamless, z0 to native resolution:** tiles.portolan-sdi.org builds an XYZ
  mosaic from these collections' `items.parquet` mirrors, using each
  collection's `overview.tif` below the item mosaic's own zoom floor. That
  service, not a baked tileset, is how this region's imagery is served.

For analysis read the source DOQQs through (a) or (b) above — full resolution
and the NIR band.

A `naip-basemap` collection (one RGB JPEG raster PMTiles archive, z8–z17,
built from the 184 DOQQs) lived here until 2026-12-14. Raster PMTiles is
discouraged: the Portolan model expects a PMTiles archive to render vector
GeoParquet owned by the same collection (PTL-AST-009 / PORTO-FMT-062), and a
JPEG tileset has nothing of the kind behind it. Any code still pointing at
`naip-basemap/naip-stl.pmtiles` should move to the mosaic XYZ endpoint.

## Gotchas (reading the source DOQQs directly, from nthh or the Planetary Computer)

These are facts about the NAIP scenes you will fetch from (a) or (b) above
rather than about the item stubs stored here, so they are worth keeping in
front of you before you open one.

- **CRS is NAD83 / UTM, not WGS 84** — reproject your query point, not the
  raster. And it is not one zone: Missouri DOQQs in this region are all
  **EPSG:26915** (zone 15N), but Illinois straddles the zone boundary, so some
  of its DOQQs are EPSG:26916 (zone 16N). Read `proj:code` per item; do not
  assume it. This also means `gdalbuildvrt` **cannot** mosaic a set of Illinois
  scenes spanning both zones — it refuses mixed projections and skips the odd
  ones with only a warning, leaving a hole. Use `gdalwarp`, which reprojects
  them (this is exactly why `build/make_thumbnails.py` feeds the scenes to
  `gdalwarp` directly instead of building a VRT first).
- **NAD83 → WGS 84 is not a no-op here.** PROJ wants the NOAA
  `us_noaa_mohpgn` / `us_noaa_ilhpgn` grids; without them it falls back to a
  ballpark transform, which is a metre or two and spams errors. `projsync
  --bbox -91,38,-89,39` fetches them, or set `PROJ_NETWORK=ON`.
- **Leaf-on imagery.** NAIP flies in summer and early autumn, so canopy hides
  streets and buildings in a lot of the region. Not useful for building
  footprints under trees.
- **Filenames vs. item ids.** nthh's item ids carry the state prefix
  (`mo_m_3809031_...`), the Planetary Computer's do not. In both, the quadrant
  is upper-case in Missouri filenames (`_NE_`) and lower-case in Illinois ones
  (`_ne_`). Build hrefs from the asset, never by string-munging the id.
- **`naip:year` is a `BIGINT`** in nthh's index (it was a string in this
  catalog's removed item stubs) — `WHERE "naip:year" = 2024`, not `'2024'`.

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
