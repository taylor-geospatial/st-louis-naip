# AGENTS.md — NAIP aerial imagery, St. Louis region

Practical notes for agents and LLMs working with this catalog. The
[README](README.md) covers what the data is; this covers how to get at it
without wasting requests.

## Overview

This catalog holds **three collections**, all covering the St. Louis metro
(bbox `-90.75, 38.35, -89.95, 38.95`), built from the same 184 USDA NAIP
DOQQs — Missouri flown 2024 at 30 cm, Illinois (Metro East) flown 2025 at
60 cm:

- [`naip-2024`](naip-2024/collection.json) — 110 Missouri DOQQs at 30 cm,
  referenced in place. Item stubs plus `items.parquet`, a STAC-GeoParquet
  item mirror (role `collection-mirror`), plus a 10 m `overview.tif`.
- [`naip-2025`](naip-2025/collection.json) — 74 Illinois DOQQs at 60 cm,
  same shape. Straddles UTM 15N/16N: 11 items are EPSG:26916, the rest
  EPSG:26915.
- [`naip-basemap`](naip-basemap/collection.json) — the same imagery
  mosaicked, reprojected to Web Mercator and tiled into one RGB JPEG raster
  PMTiles archive, zoom 8–17.

**This catalog hosts no source imagery.** `naip-2024`/`naip-2025` are
reference collections: every item points at bytes someone else serves — the
Planetary Computer for the 4-band originals (`data`), the nthh/naip mirror on
data.source.coop for the small RGB renditions (`visual`). Only the PMTiles,
the two overview COGs and the item mirrors are this catalog's own bytes.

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

184 scenes total — exactly this basemap's source list (see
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

## The basemap

`naip-basemap` is one PMTiles of RGB JPEG tiles, z8–z17, WebMercatorQuad, built
from the 184 DOQQs above. Use it for display; use the source DOQQs (via a or b
above) for analysis. It is RGB only — the NIR band is not in it.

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

See [naip-basemap/AGENTS.md](naip-basemap/AGENTS.md) for the full usage guide
(styles, inspecting the PMTiles header, what z17 costs you).

## Gotchas (reading the source DOQQs directly, from nthh or the Planetary Computer)

These no longer apply to anything stored in *this* catalog — there are no
items here — but they are real facts about the NAIP scenes you will fetch from
(a) or (b) above, so they are worth keeping in front of you.

- **CRS is NAD83 / UTM, not WGS 84** — reproject your query point, not the
  raster. And it is not one zone: Missouri DOQQs in this region are all
  **EPSG:26915** (zone 15N), but Illinois straddles the zone boundary, so some
  of its DOQQs are EPSG:26916 (zone 16N). Read `proj:code` per item; do not
  assume it. This also means `gdalbuildvrt` **cannot** mosaic a set of Illinois
  scenes spanning both zones — it refuses mixed projections and skips the odd
  ones with only a warning, leaving a hole. Use `gdalwarp`, which reprojects
  them (this is exactly why `build/build_basemap.sh` uses `gdalwarp`, not
  `gdalbuildvrt`, in its fetch stage).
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
