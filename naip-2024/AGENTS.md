# AGENTS.md — naip-2024 (Missouri, 30 cm)

The Missouri half of the region: 110 NAIP DOQQs flown 2024-07-02 to 2024-10-03
at 30 cm, four bands (R, G, B, NIR), EPSG:26915, 159.1 GiB total.

**No pixels live in this collection.** Every item points at two public COGs of
the same scene: a `visual` RGB JPEG copy (~100 MB) on Source Cooperative from
the [nthh/naip](https://source.coop/nthh/naip) mirror, and a `data` four-band
lossless copy (~1.5 GB) on the Planetary Computer's public blob store. Both are
anonymously readable, range-readable and CORS-open. **Default to `visual`**; go
to `data` for the near-infrared band. No SAS token is required for either,
despite what most Planetary Computer documentation says — that applies to other
containers, not this one.

The catalog-level [AGENTS.md](../AGENTS.md) has the full recipes. The short
version:

```sql
-- the DOQQ covering a point
LOAD spatial;
SELECT id, datetime::DATE AS flown, assets.visual.href AS cog
FROM read_parquet(
  'https://data.source.coop/tge-labs/st-louis-naip/naip-2024/items.parquet')
WHERE ST_Intersects(geometry, ST_Point(-90.1848, 38.6247));
```

```python
import os; os.environ["GDAL_DISABLE_READDIR_ON_OPEN"] = "EMPTY_DIR"
import rasterio
with rasterio.open(cog) as src:          # 23767 x 18946, overviews [2,4,8,16,32,64]
    rgb = src.read((1, 2, 3), window=win)
```

## What is specific to this collection

- **30 cm**, twice the detail of the Illinois side. Supports roughly z19 in a
  web map; this collection's own `overview.tif` is 10 m, so go to the item
  COGs for anything past a context map.
- **Flight dates span July to October 2024** and are not uniform across the
  collection — `m_3809031` is 2024-07-02, the southern tiles are 2024-10-03.
  Sun angle and vegetation differ visibly between tiles flown months apart. The
  per-item `datetime` is the real acquisition date; do not assume one date for
  the collection.
- **Quadrant codes are upper-case in the filename** (`m_3809031_NE_...`) while
  the item id lower-cases them (`mo_m_3809031_ne_...`). Take hrefs from the
  asset.
- **Overlaps `naip-2025`** along the Mississippi, where the Missouri delivery
  runs past the state line. For the Illinois bank prefer
  [`naip-2025`](../naip-2025/collection.json), which is that state's own,
  newer flight.

## Columns in `items.parquet`

| Column | Meaning |
|---|---|
| `id` | STAC item id, state-prefixed (`mo_m_3809031_ne_15_30_20240702`) |
| `geometry` | DOQQ footprint, WGS 84 |
| `datetime` | Acquisition date of that tile |
| `gsd` | 0.3 for every item here |
| `proj:code` | `EPSG:26915` for every item here |
| `proj:shape`, `proj:transform`, `proj:bbox` | Native grid of the COG |
| `naip:year` | `"2024"` — a **string** |
| `naip:state` | `"mo"` |
| `assets.visual.href` | RGB JPEG COG, ~100 MB — **the default read** |
| `assets.visual."file:size"` / `"file:checksum"` | Bytes and sha256 multihash, from the nthh mirror's index |
| `assets.data.href` | Four-band lossless COG, ~1.5 GB — for NIR or exact pixels |
| `assets.data."file:size"` | Bytes, measured by HEAD on 2026-12-13 (no checksum: we do not hash 159 GiB of someone else's bytes) |

Derived: the 159.1 GiB total and the 110 item count in the description are
`SELECT count(*), sum(assets.data."file:size") FROM read_parquet(...)` over this
file.
