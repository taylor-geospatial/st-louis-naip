# AGENTS.md — naip-2025 (Illinois / Metro East, 60 cm)

The Illinois half of the region — East St. Louis, Belleville, Granite City,
Edwardsville — 74 NAIP DOQQs flown 2025-07-23 to 2025-09-17 at 60 cm, four
bands (R, G, B, NIR), EPSG:26915, 27.2 GiB total.

**No pixels live in this collection.** Every item points at two public COGs of
the same scene: a `visual` RGB JPEG copy (~25 MB) on Source Cooperative from the
[nthh/naip](https://source.coop/nthh/naip) mirror, and a `data` four-band
lossless copy (~0.37 GB) on the Planetary Computer's public blob store. Both are
anonymously readable, range-readable and CORS-open. **Default to `visual`**; go
to `data` for the near-infrared band. No SAS token is required for either.

The catalog-level [AGENTS.md](../AGENTS.md) has the full recipes. The short
version:

```sql
LOAD spatial;
SELECT id, datetime::DATE AS flown, assets.visual.href AS cog
FROM read_parquet(
  'https://data.source.coop/tge-labs/st-louis-naip/naip-2025/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-90.1500, 38.6200));
```

## What is specific to this collection

- **60 cm, half the detail of Missouri's 2024 delivery.** This is not a defect
  in the mirror: Illinois is flown at 60 cm, Missouri at 30 cm, under the same
  program. Since 2018 NAIP's standard is 60 cm with 30 cm as a state option.
- **A year newer than [`naip-2024`](../naip-2024/collection.json).** States
  alternate years, so the region is never one vintage. If recency matters more
  than resolution, this is the newer imagery — including for the strip of
  Missouri bank that Illinois DOQQs overlap.
- **Rasters are 9400 × 11850** with overviews `[2, 4, 8, 16, 32]` — one level
  fewer than the Missouri tiles, and each file is 0.31–0.41 GiB rather than
  1.2–1.7 GiB.
- **Quadrant codes are lower-case** in these filenames (`m_3809012_ne_...`),
  unlike Missouri's. Take hrefs from the asset rather than constructing them.
- **This collection spans two UTM zones.** Illinois crosses the 15N/16N
  boundary at 90°W, so 63 scenes are EPSG:26915 and **11 are EPSG:26916**
  (their filenames carry `_16_` where the others carry `_15_`). Consequences:
  read `proj:code` per item, and do not try to `gdalbuildvrt` this collection —
  it refuses heterogeneous projections and **silently skips** the 16N scenes
  with a warning, leaving a hole over the eastern edge. `gdalwarp` handles the
  mix correctly:

  ```bash
  gdalwarp -t_srs EPSG:3857 -tr 10 10 -r average \
    /vsicurl/<scene1.tif> /vsicurl/<scene2.tif> ... mosaic.tif
  ```

## Columns in `items.parquet`

| Column | Meaning |
|---|---|
| `id` | STAC item id, state-prefixed (`il_m_3809012_ne_15_060_20250917`) |
| `geometry` | DOQQ footprint, WGS 84 |
| `datetime` | Acquisition date of that tile |
| `gsd` | 0.6 for every item here |
| `proj:code` | **Two values**: `EPSG:26915` (63 items) and `EPSG:26916` (11) |
| `proj:shape`, `proj:transform`, `proj:bbox` | Native grid of the COG |
| `naip:year` | `"2025"` — a **string** |
| `naip:state` | `"il"` |
| `assets.visual.href` | RGB JPEG COG, ~25 MB — **the default read** |
| `assets.visual."file:size"` / `"file:checksum"` | Bytes and sha256 multihash, from the nthh mirror's index |
| `assets.data.href` | Four-band lossless COG, ~0.37 GB — for NIR or exact pixels |
| `assets.data."file:size"` | Bytes, measured by HEAD on 2026-12-13 (no checksum: we do not hash 27 GiB of someone else's bytes) |

Derived: the 27.2 GiB total and the 74 item count in the description are
`SELECT count(*), sum(assets.data."file:size") FROM read_parquet(...)` over this
file.
