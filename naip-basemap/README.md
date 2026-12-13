# NAIP raster basemap for the St. Louis region (PMTiles, z8–z17)

The whole St. Louis region as one raster basemap: USDA NAIP aerial
imagery mosaicked, reprojected to Web Mercator and tiled to JPEG at zoom
8–17 in a single PMTiles archive. One HTTP range-readable file, no tile
server.

Built from the two imagery collections in this catalog —
[naip-2024](../naip-2024/collection.json) (Missouri, 30 cm) and
[naip-2025](../naip-2025/collection.json) (Illinois, 60 cm) — resampled to a
common 0.6 m grid before tiling. The two state deliveries overlap by about 22%
along the Mississippi; the 30 cm Missouri imagery is ordered last in the mosaic,
so it is the one that renders where both cover the same ground.

This is the display copy. It is **RGB only** — the near-infrared band is dropped —
and it stops at z17, roughly 0.93 m/px. The 30 cm source supports about z19,
so for anything needing full resolution, or the NIR band, read the COGs the
imagery collections point at. See [AGENTS.md](AGENTS.md).

NAIP is US public domain. Credit `USDA NAIP, public domain`.

![NAIP](https://img.shields.io/badge/NAIP-blue) ![aerial](https://img.shields.io/badge/aerial-blue) ![imagery](https://img.shields.io/badge/imagery-blue) ![orthophoto](https://img.shields.io/badge/orthophoto-blue) ![St. Louis](https://img.shields.io/badge/St._Louis-blue) ![Missouri](https://img.shields.io/badge/Missouri-blue) ![Illinois](https://img.shields.io/badge/Illinois-blue) ![USDA](https://img.shields.io/badge/USDA-blue) ![public domain](https://img.shields.io/badge/public_domain-blue)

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

DOQQ items were selected on 2026-12-13 with a STAC search against the Planetary Computer API (https://planetarycomputer.microsoft.com/api/stac/v1), collection `naip`, bbox -90.75,38.35,-89.95,38.95, taking the latest vintage available for each state: Missouri 2024 (110 DOQQs, 30 cm) and Illinois 2025 (74 DOQQs, 60 cm). The COGs are referenced in place, not copied, from two independent public hosts. The `data` assets point at the four-band DEFLATE originals on the Planetary Computer's `naip` container; the `visual` assets point at the same scenes as RGB JPEG COGs in the nthh/naip mirror on Source Cooperative (https://source.coop/nthh/naip), which the Portolan registry turned up and which holds exactly these 184 scenes for 12.8 GiB against 186 GiB. Both hosts were probed on 2026-12-13: an anonymous ranged GET returns 206 from a scrubbed environment, both send `Access-Control-Allow-Origin: *`, and both report `LAYOUT=COG` with six overview levels. The Planetary Computer hrefs carry no SAS token and its container is publicly listable, so the expiring-token problem that usually rules that host out does not apply here. A window read over the Gateway Arch returns identical pixels (mean 117.2) from either copy. Alternatives rejected: AWS `naip-analytic` and `naip-visualization` are requester-pays (anonymous reads 403); the USGS `prd-tnm` bucket carries no NAIP; and the USGS NAIP ImageServer is dynamic only, with no tile cache and `exportTilesAllowed: false`. Item geometry, projection and band metadata are carried through from the upstream STAC items; `file:size` on the `data` assets was measured with an HTTP HEAD, and `file:size` / `file:checksum` on the `visual` assets come from the nthh index. The `naip-basemap` PMTiles was built on a Slurm compute node: each DOQQ was resampled to a common 0.6 m RGB grid in EPSG:26915 (reading the COG overviews), mosaicked as a VRT with the 30 cm Missouri imagery ordered last so it wins in the ~22% of the region where the two state deliveries overlap, then tiled to WebMercatorQuad JPEG z8-z17 with `gdal raster tile` and packed to PMTiles. NAD83 to WGS 84 used the NOAA `us_noaa_mohpgn` / `us_noaa_ilhpgn` horizontal grids rather than PROJ's ballpark fallback.


## Attribution

USDA NAIP, public domain

## License

[other](https://www.usa.gov/publicdomain/label/1.0/)

## Contact

TGE Labs

## Known Issues

`portolan check` reports one error against `naip-basemap` that cannot be fixed without inventing data: PTL-AST-009 (spec PORTO-FMT-062), "PMTiles asset 'pmtiles' has no GeoParquet reference in its collection". The rule assumes a PMTiles archive renders vector GeoParquet owned by the same collection — `rashid_core.rules.assets._has_geoparquet_reference` requires an asset of type `application/vnd.apache.parquet` — and has no exemption for a raster tileset. This PMTiles holds JPEG raster tiles; there is no GeoParquet behind it and there cannot be. The collection does carry a raster `data` asset (`overview.tif`, the 10 m regional mosaic). This should be reported to the Portolan spec/rashid maintainers rather than worked around here. The `data` assets carry no `file:checksum`: hashing 186 GiB of bytes hosted by someone else would assert a guarantee that breaks the moment they republish. The `visual` assets do carry checksums, taken from the nthh mirror's own published index. The two state deliveries are different vintages and different resolutions: Missouri is 2024 at 30 cm, Illinois is 2025 at 60 cm. The seam runs along the Mississippi, so the Metro East reads visibly softer than the Missouri side and is a year newer. NAIP is leaf-on summer/autumn imagery, so tree canopy hides streets and buildings in parts of the region. The fourth (near-infrared) band is present in every referenced COG but is dropped from the basemap, which is RGB only. The basemap stops at z17 (about 0.93 m/px); the 30 cm source supports roughly z19, so zooming past z17 in a map client upsamples.


---

*Generated by [Portolan](https://github.com/portolan-sdi/portolan-cli) from STAC metadata and .portolan/metadata.yaml*
