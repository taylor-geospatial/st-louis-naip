# NAIP 2024, Missouri side of the St. Louis region (30 cm)

The 2024 National Agriculture Imagery Program flight over the Missouri
side of the St. Louis region: 110 DOQQs at 30 cm ground sample distance,
159.1 GiB of four-band (red, green, blue, near-infrared) Cloud-Optimized
GeoTIFFs in NAD83 / UTM zone 15N (EPSG:26915), flown 2024-07-02 to 2024-10-03.

**Nothing is copied here.** Every item carries the same scene twice, from two
independent public hosts, and this collection stores neither:

- `visual` — RGB, YCbCr JPEG, **about 100 MB**, from the
  [nthh/naip](https://source.coop/nthh/naip) mirror on Source Cooperative.
  Full 30 cm resolution. **Read this one unless you need otherwise.**
- `data` — RGB + near-infrared, DEFLATE, lossless, about 1.5 GB, from the
  [Planetary Computer](https://planetarycomputer.microsoft.com/dataset/naip).
  For NDVI, change detection, or anything JPEG artefacts would spoil.

Both are real COGs with six overview levels, anonymously readable, answering
HTTP range requests and sending `Access-Control-Allow-Origin: *` — no token,
and no need for this catalog to stand in the middle. What this collection adds
is the regional selection, the measured sizes and checksums, and the metadata.

This is the Missouri half of the region. Illinois is flown in alternate years and
lives in [naip-2025](../naip-2025/collection.json); the two together cover the
region with no gaps. See [AGENTS.md](AGENTS.md) for how to read a window.

NAIP is US public domain. Credit USDA FSA.

![NAIP](https://img.shields.io/badge/NAIP-blue) ![aerial](https://img.shields.io/badge/aerial-blue) ![imagery](https://img.shields.io/badge/imagery-blue) ![orthophoto](https://img.shields.io/badge/orthophoto-blue) ![St. Louis](https://img.shields.io/badge/St._Louis-blue) ![Missouri](https://img.shields.io/badge/Missouri-blue) ![Illinois](https://img.shields.io/badge/Illinois-blue) ![USDA](https://img.shields.io/badge/USDA-blue) ![public domain](https://img.shields.io/badge/public_domain-blue)

## Spatial Coverage

- **Bounding Box**: [-90.814563, 38.310974, -90.059784, 39.001534]
- **CRS**: EPSG:26915

## Temporal Coverage

- **Start**: 2024-07-02T00:00:00Z
- **End**: 2024-10-03T23:59:59Z

## Files

| File | Size | Checksum |
|------|------|----------|
| ./thumbnail.png | 1.6 MB | 1220d23f7228... |
| ./overview.tif | 28.1 MB | 122082395194... |
| ./items.parquet | 71.0 KB | 12206196e578... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809002_NE_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809002_NE_15_30_20240705.tif | 115.0 MB | 12203388468c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809002_SE_15_30_20240705.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809002_SE_15_30_20240705.tif | 96.4 MB | 1220b63c8b56... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809003_NE_15_30_20240705.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809003_NE_15_30_20240705.tif | 123.7 MB | 122015f535e3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809003_NW_15_30_20240705.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809003_NW_15_30_20240705.tif | 95.7 MB | 12204dacb04c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809003_SE_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809003_SE_15_30_20240705.tif | 102.2 MB | 12209b680245... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809003_SW_15_30_20240705.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809003_SW_15_30_20240705.tif | 100.5 MB | 1220435f2651... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809004_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809004_SE_15_30_20240702.tif | 94.6 MB | 1220341438e3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809004_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809004_SW_15_30_20240702.tif | 112.0 MB | 1220b5a52858... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809005_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809005_NE_15_30_20240702.tif | 108.6 MB | 1220f3d63423... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809005_NW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809005_NW_15_30_20240702.tif | 124.1 MB | 1220c8d52074... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809005_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809005_SE_15_30_20240702.tif | 82.6 MB | 12201c447946... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809005_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809005_SW_15_30_20240702.tif | 81.9 MB | 1220899f62d8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809006_NW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809006_NW_15_30_20240702.tif | 114.4 MB | 12206988df5d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809006_SE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809006_SE_15_30_20240702.tif | 85.9 MB | 122052145690... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809006_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809006_SW_15_30_20240702.tif | 86.1 MB | 1220feb5c656... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809007_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809007_SE_15_30_20240702.tif | 99.0 MB | 1220d641b07b... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809007_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809007_SW_15_30_20240702.tif | 98.0 MB | 122096615b43... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809010_NE_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809010_NE_15_30_20240705.tif | 113.1 MB | 1220b063c885... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809010_SE_15_30_20240806.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809010_SE_15_30_20240806.tif | 100.6 MB | 12206d0f0157... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809011_NE_15_30_20240705.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809011_NE_15_30_20240705.tif | 95.3 MB | 1220ed93c35e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809011_NW_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809011_NW_15_30_20240705.tif | 117.3 MB | 1220b90695fd... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809011_SE_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809011_SE_15_30_20240705.tif | 109.6 MB | 1220910939d9... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809011_SW_15_30_20240705.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809011_SW_15_30_20240705.tif | 119.6 MB | 1220b504c21f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809012_NE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809012_NE_15_30_20240702.tif | 87.1 MB | 122037e06210... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809012_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809012_NW_15_30_20240702.tif | 89.5 MB | 1220f279c29c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809012_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809012_SE_15_30_20240702.tif | 109.7 MB | 1220b95611a8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809012_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809012_SW_15_30_20240702.tif | 107.8 MB | 1220dd3922d2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809013_NE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809013_NE_15_30_20240702.tif | 88.9 MB | 122093b64570... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809013_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809013_NW_15_30_20240702.tif | 89.2 MB | 122034f70796... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809013_SE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809013_SE_15_30_20240702.tif | 92.1 MB | 122058a65b17... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809013_SW_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809013_SW_15_30_20240702.tif | 93.8 MB | 12204f67da0a... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809014_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809014_NE_15_30_20240702.tif | 110.1 MB | 12209c166e17... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809014_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809014_NW_15_30_20240702.tif | 104.4 MB | 12201c0193fd... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809014_SE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809014_SE_15_30_20240702.tif | 109.6 MB | 1220427aa517... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809014_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809014_SW_15_30_20240702.tif | 106.6 MB | 122034bff2a2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809015_NE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809015_NE_15_30_20240702.tif | 79.8 MB | 122064ec9ee0... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809015_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809015_NW_15_30_20240702.tif | 89.1 MB | 1220eb15f208... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809015_SE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809015_SE_15_30_20240702.tif | 85.6 MB | 1220ef2075f6... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809015_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809015_SW_15_30_20240702.tif | 108.0 MB | 122072153f57... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809016_NW_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809016_NW_15_30_20240702.tif | 88.1 MB | 1220b18263ae... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809016_SW_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809016_SW_15_30_20240702.tif | 76.0 MB | 122074bc8e50... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809018_NE_15_30_20240806.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809018_NE_15_30_20240806.tif | 127.4 MB | 1220f15787e4... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809018_SE_15_30_20240806.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809018_SE_15_30_20240806.tif | 93.2 MB | 122064b459d7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809019_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809019_NE_15_30_20240702.tif | 112.7 MB | 122053cf6015... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809019_NW_15_30_20240705.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809019_NW_15_30_20240705.tif | 130.6 MB | 1220c761ef8e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809019_SE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809019_SE_15_30_20240702.tif | 113.4 MB | 12207bdfcb39... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809019_SW_15_30_20240705.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809019_SW_15_30_20240705.tif | 132.1 MB | 12209a63312d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809020_NE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809020_NE_15_30_20240702.tif | 91.4 MB | 1220738d7a39... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809020_NW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809020_NW_15_30_20240702.tif | 109.3 MB | 1220bb647ad3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809020_SE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809020_SE_15_30_20240702.tif | 118.3 MB | 1220432f8028... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809020_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809020_SW_15_30_20240702.tif | 110.9 MB | 1220caa83028... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809021_NE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809021_NE_15_30_20240702.tif | 105.4 MB | 1220424f5990... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809021_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809021_NW_15_30_20240702.tif | 101.3 MB | 12204e3ef2ff... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809021_SE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809021_SE_15_30_20240702.tif | 112.7 MB | 1220a4b44d9f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809021_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809021_SW_15_30_20240702.tif | 116.5 MB | 122044aaaef2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809022_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809022_NE_15_30_20240702.tif | 110.7 MB | 1220d0e47864... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809022_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809022_NW_15_30_20240702.tif | 105.8 MB | 122054ff4a5d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809022_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809022_SE_15_30_20240702.tif | 111.3 MB | 122022589e9c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809022_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809022_SW_15_30_20240702.tif | 115.7 MB | 1220bda267f7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809023_NE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809023_NE_15_30_20240702.tif | 89.6 MB | 12207272cf6d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809023_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809023_NW_15_30_20240702.tif | 95.0 MB | 1220f70c6692... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809023_SE_15_30_20240702.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809023_SE_15_30_20240702.tif | 89.0 MB | 1220e21e14c3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809023_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809023_SW_15_30_20240702.tif | 105.1 MB | 1220fcc22e3f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809026_NE_15_30_20240806.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809026_NE_15_30_20240806.tif | 72.5 MB | 12205157e9a4... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809026_SE_15_30_20240806.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809026_SE_15_30_20240806.tif | 96.5 MB | 1220226411f7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809027_NE_15_30_20240702.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809027_NE_15_30_20240702.tif | 132.8 MB | 122091a6807e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809027_NW_15_30_20240806.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809027_NW_15_30_20240806.tif | 118.2 MB | 12202706594e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809027_SE_15_30_20240702.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809027_SE_15_30_20240702.tif | 130.6 MB | 1220a73d9f95... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809027_SW_15_30_20240806.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809027_SW_15_30_20240806.tif | 101.0 MB | 1220baf1f42e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809028_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809028_NE_15_30_20240702.tif | 119.0 MB | 1220ec4cf3ea... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809028_NW_15_30_20240702.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809028_NW_15_30_20240702.tif | 123.5 MB | 12200679b15e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809028_SE_15_30_20240702.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809028_SE_15_30_20240702.tif | 123.0 MB | 1220a9ee639b... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809028_SW_15_30_20240702.tif | 1.6 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809028_SW_15_30_20240702.tif | 128.7 MB | 12208251a1d5... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809029_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809029_NE_15_30_20240702.tif | 116.7 MB | 1220053994af... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809029_NW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809029_NW_15_30_20240702.tif | 119.7 MB | 1220418513ca... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809029_SE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809029_SE_15_30_20240702.tif | 108.2 MB | 1220a8045601... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809029_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809029_SW_15_30_20240702.tif | 102.6 MB | 12201059f850... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809030_NE_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809030_NE_15_30_20240702.tif | 115.2 MB | 1220e6c2b6b1... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809030_NW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809030_NW_15_30_20240702.tif | 116.2 MB | 12206359c733... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809030_SE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809030_SE_15_30_20240702.tif | 100.3 MB | 1220bcf31dfd... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809030_SW_15_30_20240702.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809030_SW_15_30_20240702.tif | 112.1 MB | 1220e730937c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809031_NE_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809031_NE_15_30_20240702.tif | 95.7 MB | 1220774020e7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809031_NW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809031_NW_15_30_20240702.tif | 106.0 MB | 1220c49500a1... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809031_SW_15_30_20240702.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809031_SW_15_30_20240702.tif | 88.8 MB | 12207291e909... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809034_NE_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809034_NE_15_30_20241003.tif | 103.2 MB | 12201e97d8d0... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809034_SE_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809034_SE_15_30_20241003.tif | 102.0 MB | 12209135a6fa... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809035_NE_15_30_20240817.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809035_NE_15_30_20240817.tif | 87.2 MB | 1220d1307584... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809035_NW_15_30_20241003.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809035_NW_15_30_20241003.tif | 97.7 MB | 12206b6e690c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809035_SE_15_30_20240817.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809035_SE_15_30_20240817.tif | 97.8 MB | 122034d4e504... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809035_SW_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809035_SW_15_30_20241003.tif | 102.4 MB | 1220349977e6... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809036_NE_15_30_20241003.tif | 1.7 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809036_NE_15_30_20241003.tif | 142.4 MB | 12205c2848c4... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809036_NW_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809036_NW_15_30_20241003.tif | 109.6 MB | 122003165fed... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809036_SE_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809036_SE_15_30_20241003.tif | 117.8 MB | 12203c1f3e67... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809036_SW_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809036_SW_15_30_20241003.tif | 100.3 MB | 122039a6f765... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809037_NE_15_30_20240809.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809037_NE_15_30_20240809.tif | 101.4 MB | 1220ce0cc0d7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809037_NW_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809037_NW_15_30_20241003.tif | 120.8 MB | 122011995217... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809037_SE_15_30_20240809.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809037_SE_15_30_20240809.tif | 107.8 MB | 12204b8184ed... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809037_SW_15_30_20241003.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809037_SW_15_30_20241003.tif | 116.6 MB | 1220be2eca94... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809038_NE_15_30_20240826.tif | 1.2 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809038_NE_15_30_20240826.tif | 71.1 MB | 12204ee6a9c9... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809038_NW_15_30_20240826.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809038_NW_15_30_20240826.tif | 98.0 MB | 122008e82202... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809038_SE_15_30_20240826.tif | 1.2 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809038_SE_15_30_20240826.tif | 61.5 MB | 1220f8ec9af7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809038_SW_15_30_20240826.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809038_SW_15_30_20240826.tif | 85.0 MB | 1220ec55c986... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809042_NE_15_30_20240817.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809042_NE_15_30_20240817.tif | 108.1 MB | 1220956c727b... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809043_NE_15_30_20240817.tif | 1.4 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809043_NE_15_30_20240817.tif | 98.9 MB | 1220d15203ac... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809043_NW_15_30_20240817.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809043_NW_15_30_20240817.tif | 99.3 MB | 122029c3b7ee... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809044_NE_15_30_20240809.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809044_NE_15_30_20240809.tif | 114.7 MB | 12209110b0ce... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809044_NW_15_30_20240817.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809044_NW_15_30_20240817.tif | 108.7 MB | 122075a1d7e3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809045_NE_15_30_20240809.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809045_NE_15_30_20240809.tif | 105.5 MB | 12209a679f5a... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809045_NW_15_30_20240809.tif | 1.5 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809045_NW_15_30_20240809.tif | 110.1 MB | 12201871f079... |
| https://naipeuwest.blob.core.windows.net/naip/v002/mo/2024/mo_030cm_2024/38090/m_3809046_NW_15_30_20240826.tif | 1.3 GB | - |
| https://data.source.coop/nthh/naip/mo/2024/30cm/rgb/38090/m_3809046_NW_15_30_20240826.tif | 71.1 MB | 1220c7d112c3... |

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
