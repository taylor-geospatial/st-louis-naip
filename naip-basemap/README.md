# NAIP raster basemap for the St. Louis region (PMTiles, z8–z17)

The whole St. Louis region as one raster basemap: USDA NAIP aerial
imagery mosaicked, reprojected to Web Mercator and tiled to JPEG at zoom
8–17 in a single PMTiles archive. One HTTP range-readable file, no tile
server. This is the only collection in this catalog, and the hosted PMTiles is
the one artifact unique to it.

Built from 184 NAIP DOQQs — Missouri 2024 (30 cm) and Illinois 2025 (60 cm) —
resampled to a common 0.6 m grid before tiling. The two state deliveries
overlap by about 22% along the Mississippi; the 30 cm Missouri imagery is
ordered last in the mosaic, so it is the one that renders where both cover the
same ground. The 184-DOQQ source list is kept as a build manifest, not as STAC
items, at `build/doqq_urls.txt` in the source repository; for discovering
those scenes (or any other NAIP scene) via STAC, see [AGENTS.md](AGENTS.md),
"Finding the source imagery".

This is the display copy. It is **RGB only** — the near-infrared band is dropped —
and it stops at z17, roughly 0.93 m/px. The 30 cm source supports about z19,
so for anything needing full resolution, or the NIR band, read the source DOQQs
directly (see AGENTS.md).

NAIP is US public domain. Credit `USDA NAIP, public domain`.

![NAIP](https://img.shields.io/badge/NAIP-blue) ![aerial](https://img.shields.io/badge/aerial-blue) ![imagery](https://img.shields.io/badge/imagery-blue) ![basemap](https://img.shields.io/badge/basemap-blue) ![PMTiles](https://img.shields.io/badge/PMTiles-blue) ![St. Louis](https://img.shields.io/badge/St._Louis-blue) ![Missouri](https://img.shields.io/badge/Missouri-blue) ![Illinois](https://img.shields.io/badge/Illinois-blue) ![USDA](https://img.shields.io/badge/USDA-blue) ![public domain](https://img.shields.io/badge/public_domain-blue)

## Spatial Coverage

- **Bounding Box**: [-90.75, 38.35, -89.95, 38.95]
- **CRS**: EPSG:3857

## Temporal Coverage

- **Start**: 2024-07-02T00:00:00Z
- **End**: 2025-09-17T23:59:59Z

## Files

| File | Size | Checksum |
|------|------|----------|
| ./overview.tif | 25.1 MB | 1220c3e14d7e... |
| ./naip-stl.pmtiles | 2.3 GB | 1220091af79b... |
| ./thumbnail.png | 2.0 MB | 1220b15e45a2... |
| ./styles/aerial.json | 670 B | 122006b619cb... |

## Quick Start

```python
import rasterio

with rasterio.open("image.tif") as src:
    data = src.read(1)
    print(f"Shape: {data.shape}, CRS: {src.crs}")
```

## STAC Metadata

- **root**: `../catalog.json`
- **parent**: `../catalog.json`
- **self**: `./collection.json`

## Source

[https://planetarycomputer.microsoft.com/dataset/naip](https://planetarycomputer.microsoft.com/dataset/naip)

## Processing Notes

The 184 DOQQs this basemap was mosaicked from were selected with a STAC search against the Planetary Computer API (https://planetarycomputer.microsoft.com/api/stac/v1), collection `naip`, bbox -90.75,38.35,-89.95,38.95, taking the latest vintage available for each state: Missouri 2024 (110 DOQQs, 30 cm) and Illinois 2025 (74 DOQQs, 60 cm). The full list of 184 source URLs is kept as a build manifest, not as STAC item stubs, at `build/doqq_urls.txt` in the source repository — one `naipeuwest` blob URL per DOQQ, the input list `build/build_basemap.sh` fetches to regenerate the mosaic. Alternatives rejected for the fetch: AWS `naip-analytic` and `naip-visualization` are requester-pays (anonymous reads 403); the USGS `prd-tnm` bucket carries no NAIP; the USGS NAIP ImageServer is dynamic only, with no tile cache and `exportTilesAllowed: false`.

The PMTiles was built on a Slurm compute node: each DOQQ was resampled to a common 0.6 m RGB grid in EPSG:26915 (reading the COG overviews, about 1/4 of the 186 GiB full-resolution bytes), mosaicked as a VRT with the 30 cm Missouri imagery ordered last so it wins in the ~22% of the region where the two state deliveries overlap, then tiled to WebMercatorQuad JPEG z8-z17 with `gdal raster tile` and packed to PMTiles. NAD83 to WGS 84 used the NOAA `us_noaa_mohpgn` / `us_noaa_ilhpgn` horizontal grids rather than PROJ's ballpark fallback.

**Finding the source imagery.** This catalog's own `naip-2024` and `naip-2025` collections carry 184 item stubs pointing at the Planetary Computer (the 4-band originals) and the nthh/naip mirror (the small RGB renditions), plus a GeoParquet item mirror per collection — start there for this region. They were briefly removed on 2026-12-14 as duplicating discovery the national index already provides, and restored the same day: the item mirrors are the input tiles.portolan-sdi.org builds this region's seamless mosaic from, so the duplication is accepted for as long as this wrapper exists. For anything beyond these 184 scenes the national index is the right entry point, and three ways to reach it, or any other NAIP scene in the country, are: (a) nthh's data-publications NAIP catalog (https://nthh.github.io/data-publications/naip/collection.json) indexes the whole CONUS archive as STAC-GeoParquet — `naip.parquet` (https://data.source.coop/nthh/naip/stac/naip.parquet, 245,554 items incl. 5,018 in Missouri and 4,131 in Illinois, each with sha256, footprint, CRS and flight date), `naip-overviews.parquet` (https://data.source.coop/nthh/naip/stac/naip-overviews.parquet), and `naip.gti.fgb` (https://data.source.coop/nthh/naip/stac/naip.gti.fgb) — a GDAL tile index that opens the entire archive as one mosaic in GDAL or QGIS with no download. Query the index directly (run 2026-12-14; both counts and the 184 total were verified against the build manifest):

    INSTALL spatial; LOAD spatial;
    SELECT "naip:state", "naip:year", count(*) AS scenes
    FROM read_parquet('https://data.source.coop/nthh/naip/stac/naip.parquet')
    WHERE ST_Intersects(geometry, ST_GeomFromText(
      'POLYGON((-90.75 38.35, -89.95 38.35, -89.95 38.95, -90.75 38.95, -90.75 38.35))'))
    GROUP BY 1, 2 ORDER BY 1, 2;
    -- il | 2025 | 74
    -- mo | 2024 | 110

That 184-row total is exactly this basemap's source list. (b) The Planetary Computer's own STAC API serves the 4-band analytic COGs directly — a bbox search against `collections=naip` with this region's bbox returns the same scenes (verified 2026-12-14: `GET https://planetarycomputer.microsoft.com/api/stac/v1/search?collections=naip&bbox=-90.75,38.35,-89.95,38.95` returns features such as `il_m_3809012_ne_15_060_20250917`, each carrying `image` and `thumbnail` assets). (c) The Portolan registry (https://www.portolan-sdi.org, https://github.com/portolan-sdi/portolan-registry) is the place to discover both that catalog and others like it.


## Attribution

USDA NAIP, public domain

## License

[other](https://www.usa.gov/publicdomain/label/1.0/)

## Contact

TGE Labs <cholmes@9eo.org>

## Known Issues

`portolan check` reports one error against `naip-basemap` that cannot be fixed without inventing data: PTL-AST-009 (spec PORTO-FMT-062), "PMTiles asset 'pmtiles' has no GeoParquet reference in its collection". The rule assumes a PMTiles archive renders vector GeoParquet owned by the same collection — `rashid_core.rules.assets._has_geoparquet_reference` requires an asset of type `application/vnd.apache.parquet` — and has no exemption for a raster tileset. This PMTiles holds JPEG raster tiles; there is no GeoParquet behind it and there cannot be. The collection does carry a raster `data` asset (`overview.tif`, the 10 m regional mosaic). This should be reported to the Portolan spec/rashid maintainers rather than worked around here. The two state deliveries are different vintages and different resolutions: Missouri is 2024 at 30 cm, Illinois is 2025 at 60 cm. The seam runs along the Mississippi, so the Metro East reads visibly softer than the Missouri side and is a year newer. NAIP is leaf-on summer/autumn imagery, so tree canopy hides streets and buildings in parts of the region. The fourth (near-infrared) band is present in every source DOQQ but is dropped from the basemap, which is RGB only. The basemap stops at z17 (about 0.93 m/px); the 30 cm source supports roughly z19, so zooming past z17 in a map client upsamples.


---

*Generated by [Portolan](https://github.com/portolan-sdi/portolan-cli) from STAC metadata and .portolan/metadata.yaml*
