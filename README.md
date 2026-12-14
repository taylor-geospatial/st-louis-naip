# NAIP aerial basemap, St. Louis region

![NAIP](https://img.shields.io/badge/NAIP-blue) ![aerial](https://img.shields.io/badge/aerial-blue) ![imagery](https://img.shields.io/badge/imagery-blue) ![basemap](https://img.shields.io/badge/basemap-blue) ![PMTiles](https://img.shields.io/badge/PMTiles-blue) ![St. Louis](https://img.shields.io/badge/St._Louis-blue) ![Missouri](https://img.shields.io/badge/Missouri-blue) ![Illinois](https://img.shields.io/badge/Illinois-blue) ![USDA](https://img.shields.io/badge/USDA-blue) ![public domain](https://img.shields.io/badge/public_domain-blue)

The open-data aerial basemap for the St. Louis region: USDA NAIP imagery — Missouri flown 2024 at 30 cm, Illinois flown 2025 at 60 cm — mosaicked, reprojected to Web Mercator and tiled into one JPEG raster PMTiles archive, zoom 8-17. Public domain. This catalog holds exactly one collection, naip-basemap, because the hosted PMTiles is the one artifact unique to it. The 184 source DOQQs it was mosaicked from are already discoverable through nthh's national NAIP STAC-GeoParquet catalog, registered in the Portolan registry — see "Finding the source imagery" below.

## Collections

### [NAIP raster basemap for the St. Louis region (PMTiles, z8–z17)](st-louis-naip/naip-basemap/)

The whole St. Louis region as one raster basemap: USDA NAIP aerial
imagery mosaicked, reprojected to Web Mercator and tiled to JPEG at zoom
8–17 in a single PMTiles archive. One HTTP range-readable...

## Coverage

**Spatial Extent**

- West: -90.7500, South: 38.3500, East: -89.9500, North: 38.9500

**Temporal Extent**

- 2024-07-02 to 2025-09-17

## Source

[https://planetarycomputer.microsoft.com/dataset/naip](https://planetarycomputer.microsoft.com/dataset/naip)

## Processing Notes

The 184 DOQQs this basemap was mosaicked from were selected with a STAC search against the Planetary Computer API (https://planetarycomputer.microsoft.com/api/stac/v1), collection `naip`, bbox -90.75,38.35,-89.95,38.95, taking the latest vintage available for each state: Missouri 2024 (110 DOQQs, 30 cm) and Illinois 2025 (74 DOQQs, 60 cm). The full list of 184 source URLs is kept as a build manifest, not as STAC item stubs, at `build/doqq_urls.txt` in the source repository — one `naipeuwest` blob URL per DOQQ, the input list `build/build_basemap.sh` fetches to regenerate the mosaic. Alternatives rejected for the fetch: AWS `naip-analytic` and `naip-visualization` are requester-pays (anonymous reads 403); the USGS `prd-tnm` bucket carries no NAIP; the USGS NAIP ImageServer is dynamic only, with no tile cache and `exportTilesAllowed: false`.

The PMTiles was built on a Slurm compute node: each DOQQ was resampled to a common 0.6 m RGB grid in EPSG:26915 (reading the COG overviews, about 1/4 of the 186 GiB full-resolution bytes), mosaicked as a VRT with the 30 cm Missouri imagery ordered last so it wins in the ~22% of the region where the two state deliveries overlap, then tiled to WebMercatorQuad JPEG z8-z17 with `gdal raster tile` and packed to PMTiles. NAD83 to WGS 84 used the NOAA `us_noaa_mohpgn` / `us_noaa_ilhpgn` horizontal grids rather than PROJ's ballpark fallback.

**Finding the source imagery.** This catalog used to carry two reference collections, `naip-2024` and `naip-2025`, of 184 item stubs pointing at the Planetary Computer and the nthh/naip mirror. They were removed on 2026-12-14 (architecture decision): a national NAIP STAC-GeoParquet index already exists and is registered in the Portolan registry, so duplicating its discovery here added nothing but drift risk. Three ways to find the DOQQs behind this basemap, or any other NAIP scene in the country: (a) nthh's data-publications NAIP catalog (https://nthh.github.io/data-publications/naip/collection.json) indexes the whole CONUS archive as STAC-GeoParquet — `naip.parquet` (https://data.source.coop/nthh/naip/stac/naip.parquet, 245,554 items incl. 5,018 in Missouri and 4,131 in Illinois, each with sha256, footprint, CRS and flight date), `naip-overviews.parquet` (https://data.source.coop/nthh/naip/stac/naip-overviews.parquet), and `naip.gti.fgb` (https://data.source.coop/nthh/naip/stac/naip.gti.fgb) — a GDAL tile index that opens the entire archive as one mosaic in GDAL or QGIS with no download. Query the index directly (run 2026-12-14; both counts and the 184 total were verified against the build manifest):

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

TGE Labs

---

*Generated by [Portolan](https://github.com/portolan-sdi/portolan-cli) from STAC metadata and .portolan/metadata.yaml*
