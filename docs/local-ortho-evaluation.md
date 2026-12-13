# Can we use the local 6-inch orthoimagery instead of NAIP?

Evaluated 2026-12-13, before building this catalog. **Verdict: no, not without
written permission.** Both local programs are technically open and explicitly
closed by their terms. NAIP, at half the resolution, is the only imagery of the
region we can actually redistribute.

This note records the evidence so the question does not have to be reopened
from scratch, and so the permission request has somewhere to start.

## What exists

Two separate 2024 programs, both at **0.5 US survey foot (0.1524 m, 6 inch)**
native ground sample distance — 2x the linear resolution of NAIP's 30 cm
Missouri delivery, 4x the pixel density.

### City of St. Louis

`https://maps8.stlouis-mo.gov/arcgis/rest/services/ORTHO/St_Louis_City_Limits_2024_WM/MapServer`

| | |
|---|---|
| Type | Cached MapServer (`singleFusedMapCache: true`), ArcGIS Server 11.2 |
| Bands | **RGB only** — no near-infrared (confirmed via `/identify`) |
| Vintage | **March 2024, leaf-off** (portal item `ed53b147719549edbb95ccdfffbcc630`) |
| Coverage | City limits only, ~171 km² |
| Cache depth | z0–z22; z23 returns 404 |
| `exportTilesAllowed` | `false` — `exportTiles` refuses with `ERROR 001562` |
| `maxImageWidth/Height` | 4096 × 4096 |
| `copyrightText` | **empty string** |

A sibling service `ORTHO/Greater_St_Louis_ORTHOS_2024` is published publicly
with a wider extent reaching into the county, but is **stopped** (HTTP 500,
"not started"). Worth re-checking if the city ever grants permission.

The same 2024 ortho is **also served dynamically** from a third host,
`https://maps7.stlouis-mo.gov/arcgis/rest/services/ORTHOS/STL_ORTHO2024/MapServer`,
with earlier vintages (2018, 2020, 2022) on `maps6`. The city flies **biennially,
leaf-off, in spring**, consistently at 6 inch / 0.5 ftUS. So the city side is a
multi-vintage series too, not a single capture — which makes the licence
question worth revisiting rather than closing.

There is **no ImageServer anywhere** on the city's public ArcGIS — a portal
search for `type:"Image Service"` returns 0. Several folders (including
`maps9`'s `ORTHO`) return `499 Token Required`, so secured services may exist;
none is publicly reachable.

### St. Louis County

`https://maps.stlouisco.com/image/rest/services/Aerials/` — **23 anonymous
ImageServers spanning 1937 to 2024.**

| | |
|---|---|
| Current | `Aerials2024Cache/ImageServer` |
| Bands | **4 (RGB + NIR)**, U8 |
| Pixel size | 0.5 ftUS, StatePlane MO East (ftUS) |
| Size | 602-raster mosaic, 570 GB uncompressed, whole county |
| `exportImage` | **returns real `image/tiff`**, max 15000 × 4100 px |
| `/download` | disabled (HTTP 400) |
| Tile cache | only `Aerials2022` is cached, and only to z14 (~9.5 m/px) |
| `copyrightText` | **empty string** |

The 1937→2024 continuous series is the genuinely rare asset here. NAIP only
starts in 2003.

## Is extraction technically possible?

Yes, and easily — which is precisely why the terms matter.

- **City**: ~440 `export` requests at 4096×4096 covers the whole city (a
  4096² request at 0.1524 m is a 624 m square, and one returned in 5.2 s).
  `bboxSR=4326` is honoured. But `format=tiff` **silently returns PNG**, there
  is no georeferencing in the response body, and the pixels come off a lossy
  JPEG "Mixed" cache. Tile scraping is the alternative: ~190k tiles ≈ 3 GB at
  z20.
- **County**: `exportImage` only (the cache is too shallow to scrape), but the
  output is **native-resolution 4-band GeoTIFF**. ~920 requests for the county
  land area, ~570 GB raw.

Neither needs a token, a referer, or a session. No robots.txt restricts either.

## Is it permitted?

**No.** Both jurisdictions publish explicit restrictions rather than an open
licence. Neither offers CC, ODbL, PDDL, or a public domain dedication.

**City of St. Louis**, [Mapping & Graphics terms of
use](https://stlouis-mo.gov/government/departments/planning/mapping-graphics/terms.cfm):

> No information may be sold or redistributed in any manner unless written
> permission is received from the City of St. Louis.

Mirroring the imagery, or publishing a derived tile set, is redistribution.
Supporting evidence that no open licence exists anywhere: `copyrightText` is
empty on both ORTHO services and on layer 0; the portal item's
`accessInformation` and `licenseInfo` are both `null`; the service's
`/info/metadata` `<useLimit/>` element is present and empty; and all 72
datasets in the city's `data.json` DCAT catalogue carry `license: null` —
the ortho is not listed there at all.

**St. Louis County**, `licenseInfo` on the Historic Aerials item
(`e9adb5d250ea49849f3157da379e018d`):

> Copyright 2026 St. Louis County. All rights reserved.

and, in the same item's description, specific to the aerials:

> Due to restrictions on access and usage rights, these aerial images cannot be
> shared with outside individuals or organizations.

The county's site-wide terms page is behind a Cloudflare interactive challenge
(HTTP 403) and was **not read**. Its contents are not inferred here.

## What NAIP costs us by comparison

| | Local ortho 2024 | NAIP (this catalog) |
|---|---|---|
| Resolution | 0.1524 m | 0.30 m (MO) / 0.60 m (IL) |
| Season | **Leaf-off** (city, March) | Leaf-on (July–October) |
| Bands | RGB (city) / RGB+NIR (county) | RGB+NIR |
| Coverage | City, or county — not the region | **Whole region, both states** |
| Historical depth | 1937→2024 (county) | 2003→ |
| Licence | **All rights reserved** | **Public domain** |

The real loss is not resolution, it is **leaf-off**. NAIP's summer canopy hides
streets and buildings across much of the region; the city's March capture does
not. For anything structural — footprints, roofs, sidewalks, curb ramps — the
local ortho is the better data and we cannot use it.

What NAIP wins on, beyond the licence, is regional coverage: neither local
program covers both sides of the Mississippi, and the app needs the Metro East.

## If someone wants to pursue this

Both jurisdictions publish the same remedy — ask.

- **City**: written permission, per the terms page above. Contacts found during
  recon: `carterm@stlouis-mo.gov`, and Ibrahim Gumel, GIS Manager, Planning &
  Urban Design.
- **County**: "Please direct all requests for St. Louis County GIS data to the
  GIS Service Center: 314-615-4GIS (4447) or gis@stlouisco.com."

There is precedent for an open answer. The **2012 and 2015 6-inch regional
orthos, flown for East-West Gateway, were free bulk downloads with no stated
licence.** The restriction appears to date from 2018, when the city and county
began buying imagery jointly through an Imagery Consortium — which is the likely
origin of the county's "cannot be shared" language. So the current terms reflect
a procurement arrangement, not a long-standing policy, and asking is reasonable.

Also unchecked: **MSDIS** (`moimagery.missouri.edu`), the University of
Missouri's spatial data archive, which may hold regional vintages under
different terms. It was unreachable during this recon and should be retried.

Missouri's Sunshine Law may entitle a requester to the records themselves, but
obtaining a record and obtaining a licence to redistribute it are different
questions, and that was not researched.

Until one of those comes back in writing, this catalog carries NAIP only.
