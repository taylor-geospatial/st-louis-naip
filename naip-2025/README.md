# NAIP 2025, Illinois side of the St. Louis region (60 cm)

The 2025 National Agriculture Imagery Program flight over the Illinois
side of the St. Louis region — the Metro East — 74 DOQQs at 60 cm ground sample
distance, 27.2 GiB of four-band (red, green, blue, near-infrared)
Cloud-Optimized GeoTIFFs, flown 2025-07-23 to 2025-09-17. The region straddles the UTM zone
15N/16N boundary, so these scenes are **not all in one CRS**: most are NAD83 /
UTM zone 15N (EPSG:26915) and 11 are NAD83 / UTM zone 16N (EPSG:26916) — see
`summaries.proj:code`, and read each item's own `proj:code` rather than
assuming the collection has a single projection.

**Nothing is copied here.** Every item carries the same scene twice, from two
independent public hosts, and this collection stores neither:

- `visual` — RGB, YCbCr JPEG, from the
  [nthh/naip](https://source.coop/nthh/naip) mirror on Source Cooperative.
  Full 60 cm resolution. **Read this one unless you need otherwise.**
- `data` — RGB + near-infrared, DEFLATE, lossless, from the
  [Planetary Computer](https://planetarycomputer.microsoft.com/dataset/naip).

Both are real COGs with overview levels, anonymously readable, answering HTTP
range requests and sending `Access-Control-Allow-Origin: *` — no token, and no
need for this catalog to stand in the middle. What this collection adds is the
regional selection, the measured sizes and checksums, and the metadata.

Illinois flies NAIP at 60 cm, half the detail of the 30 cm Missouri delivery in
[naip-2024](../naip-2024/collection.json), and a year later. The two together
cover the region with no gaps. See [AGENTS.md](AGENTS.md) for how to read a
window.

NAIP is US public domain. Credit USDA FSA.

![NAIP](https://img.shields.io/badge/NAIP-blue) ![aerial](https://img.shields.io/badge/aerial-blue) ![imagery](https://img.shields.io/badge/imagery-blue) ![COG](https://img.shields.io/badge/COG-blue) ![St. Louis](https://img.shields.io/badge/St._Louis-blue) ![Missouri](https://img.shields.io/badge/Missouri-blue) ![Illinois](https://img.shields.io/badge/Illinois-blue) ![USDA](https://img.shields.io/badge/USDA-blue) ![public domain](https://img.shields.io/badge/public_domain-blue)

## Spatial Coverage

- **Bounding Box**: [-90.689683, 38.310796, -89.934746, 39.001728]
- **CRS**: EPSG:26915

## Temporal Coverage

- **Start**: 2025-07-23T00:00:00Z
- **End**: 2025-09-17T23:59:59Z

## Files

| File | Size | Checksum |
|------|------|----------|
| ./thumbnail.png | 637.2 KB | 12203fb8e6e1... |
| ./overview.tif | 17.0 MB | 1220d3710617... |
| ./items.parquet | 57.8 KB | 1220e571c318... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808901_nw_16_060_20250826.tif | 369.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808901_nw_16_060_20250826.tif | 20.5 MB | 1220b51a9549... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808901_sw_16_060_20250808.tif | 344.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808901_sw_16_060_20250808.tif | 17.5 MB | 12205c44efc2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808909_nw_16_060_20250724.tif | 381.9 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808909_nw_16_060_20250724.tif | 23.6 MB | 1220fcda5ed2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808909_sw_16_060_20250724.tif | 401.9 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808909_sw_16_060_20250724.tif | 28.9 MB | 12200c6bca39... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808917_nw_16_060_20250724.tif | 404.9 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808917_nw_16_060_20250724.tif | 28.4 MB | 12208849ab16... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808917_sw_16_060_20250724.tif | 403.7 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808917_sw_16_060_20250724.tif | 27.1 MB | 12208c2ff63e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808925_nw_16_060_20250724.tif | 379.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808925_nw_16_060_20250724.tif | 25.0 MB | 12208af66b28... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808925_sw_16_060_20250826.tif | 404.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808925_sw_16_060_20250826.tif | 28.6 MB | 12209a147a79... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808933_nw_16_060_20250826.tif | 359.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808933_nw_16_060_20250826.tif | 18.9 MB | 122097529ee1... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808933_sw_16_060_20250815.tif | 336.8 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808933_sw_16_060_20250815.tif | 15.2 MB | 1220940ef6c2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38089/m_3808941_nw_16_060_20250815.tif | 330.9 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38089/m_3808941_nw_16_060_20250815.tif | 14.7 MB | 12203a3c726b... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809003_ne_15_060_20250723.tif | 364.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809003_ne_15_060_20250723.tif | 20.0 MB | 12207d64fad6... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809003_se_15_060_20250723.tif | 352.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809003_se_15_060_20250723.tif | 18.2 MB | 122066254106... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809004_ne_15_060_20250723.tif | 376.8 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809004_ne_15_060_20250723.tif | 22.5 MB | 12204ac469eb... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809004_nw_15_060_20250723.tif | 349.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809004_nw_15_060_20250723.tif | 16.5 MB | 12206f8e463d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809004_se_15_060_20250723.tif | 358.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809004_se_15_060_20250723.tif | 17.6 MB | 1220db50ff0e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809004_sw_15_060_20250723.tif | 368.8 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809004_sw_15_060_20250723.tif | 19.8 MB | 1220569e326b... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809005_ne_15_060_20250917.tif | 372.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809005_ne_15_060_20250917.tif | 22.1 MB | 1220e85cc1b6... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809005_nw_15_060_20250917.tif | 396.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809005_nw_15_060_20250917.tif | 26.7 MB | 1220cbdf2f45... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809005_sw_15_060_20250917.tif | 334.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809005_sw_15_060_20250917.tif | 13.7 MB | 1220ffc293ac... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809006_ne_15_060_20250808.tif | 385.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809006_ne_15_060_20250808.tif | 23.5 MB | 122027381f44... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809006_nw_15_060_20250917.tif | 400.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809006_nw_15_060_20250917.tif | 27.0 MB | 12204cb2e50e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809006_se_15_060_20250808.tif | 354.0 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809006_se_15_060_20250808.tif | 18.0 MB | 1220d499ea53... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809006_sw_15_060_20250917.tif | 345.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809006_sw_15_060_20250917.tif | 16.1 MB | 12201e820585... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809007_ne_15_060_20250808.tif | 387.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809007_ne_15_060_20250808.tif | 25.1 MB | 12204f79fd92... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809007_nw_15_060_20250808.tif | 375.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809007_nw_15_060_20250808.tif | 22.5 MB | 1220f53363d2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809007_se_15_060_20250808.tif | 383.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809007_se_15_060_20250808.tif | 25.3 MB | 122033380612... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809007_sw_15_060_20250808.tif | 377.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809007_sw_15_060_20250808.tif | 21.7 MB | 12205d9c8a95... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809008_ne_15_060_20250808.tif | 392.0 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809008_ne_15_060_20250808.tif | 23.5 MB | 12208b259e52... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809008_nw_15_060_20250808.tif | 384.3 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809008_nw_15_060_20250808.tif | 23.4 MB | 12201d0c00ad... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809008_se_15_060_20250808.tif | 369.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809008_se_15_060_20250808.tif | 20.8 MB | 1220ef5ff01f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809008_sw_15_060_20250808.tif | 382.7 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809008_sw_15_060_20250808.tif | 24.2 MB | 1220e405cec8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809012_ne_15_060_20250917.tif | 340.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809012_ne_15_060_20250917.tif | 16.8 MB | 1220c212a731... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809012_nw_15_060_20250723.tif | 337.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809012_nw_15_060_20250723.tif | 15.1 MB | 1220642881e8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809015_ne_15_060_20250724.tif | 357.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809015_ne_15_060_20250724.tif | 19.4 MB | 12206bd5a5a2... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809015_se_15_060_20250724.tif | 368.9 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809015_se_15_060_20250724.tif | 20.0 MB | 122098959649... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809016_ne_15_060_20250724.tif | 365.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809016_ne_15_060_20250724.tif | 19.9 MB | 12207e83d08e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809016_nw_15_060_20250724.tif | 379.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809016_nw_15_060_20250724.tif | 23.0 MB | 1220be9c06aa... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809016_se_15_060_20250724.tif | 360.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809016_se_15_060_20250724.tif | 20.3 MB | 1220480ccbb7... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809016_sw_15_060_20250724.tif | 373.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809016_sw_15_060_20250724.tif | 20.4 MB | 1220ef328ec8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809023_ne_15_060_20250724.tif | 385.8 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809023_ne_15_060_20250724.tif | 24.2 MB | 12204291c23e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809023_nw_15_060_20250724.tif | 389.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809023_nw_15_060_20250724.tif | 25.3 MB | 1220a9e732aa... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809023_se_15_060_20250724.tif | 386.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809023_se_15_060_20250724.tif | 24.0 MB | 12209e2e3948... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809023_sw_15_060_20250724.tif | 408.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809023_sw_15_060_20250724.tif | 31.6 MB | 122013b0fda5... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809024_ne_15_060_20250724.tif | 363.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809024_ne_15_060_20250724.tif | 19.2 MB | 12202ff6948d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809024_nw_15_060_20250724.tif | 380.8 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809024_nw_15_060_20250724.tif | 23.0 MB | 12208dc74c9e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809024_se_15_060_20250724.tif | 388.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809024_se_15_060_20250724.tif | 25.0 MB | 12209b4f960f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809024_sw_15_060_20250724.tif | 396.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809024_sw_15_060_20250724.tif | 24.4 MB | 1220bc1364f3... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809030_se_15_060_20250724.tif | 409.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809030_se_15_060_20250724.tif | 28.5 MB | 1220086916eb... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809031_ne_15_060_20250724.tif | 394.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809031_ne_15_060_20250724.tif | 26.1 MB | 1220cd2d4416... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809031_nw_15_060_20250724.tif | 410.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809031_nw_15_060_20250724.tif | 30.3 MB | 1220c59eb74c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809031_se_15_060_20250724.tif | 384.0 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809031_se_15_060_20250724.tif | 23.3 MB | 1220328e9d8f... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809031_sw_15_060_20250724.tif | 378.7 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809031_sw_15_060_20250724.tif | 21.0 MB | 1220604b6c7d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809032_ne_15_060_20250724.tif | 421.3 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809032_ne_15_060_20250724.tif | 30.4 MB | 1220bc010535... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809032_nw_15_060_20250724.tif | 407.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809032_nw_15_060_20250724.tif | 27.4 MB | 122078b59bd0... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809032_se_15_060_20250724.tif | 401.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809032_se_15_060_20250724.tif | 27.8 MB | 12206522e0c5... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809032_sw_15_060_20250724.tif | 400.3 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809032_sw_15_060_20250724.tif | 25.1 MB | 1220b7ccb35e... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809038_ne_15_060_20250724.tif | 379.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809038_ne_15_060_20250724.tif | 21.7 MB | 122023236ee5... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809038_se_15_060_20250724.tif | 354.6 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809038_se_15_060_20250724.tif | 16.1 MB | 12205a6b1d11... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809038_sw_15_060_20250724.tif | 410.0 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809038_sw_15_060_20250724.tif | 27.5 MB | 1220cc03eec9... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809039_ne_15_060_20250724.tif | 385.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809039_ne_15_060_20250724.tif | 22.9 MB | 12201695bbf0... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809039_nw_15_060_20250724.tif | 385.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809039_nw_15_060_20250724.tif | 23.5 MB | 12201a972a09... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809039_se_15_060_20250724.tif | 366.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809039_se_15_060_20250724.tif | 19.3 MB | 12204c177fa9... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809039_sw_15_060_20250724.tif | 399.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809039_sw_15_060_20250724.tif | 25.2 MB | 122077a21251... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809040_ne_15_060_20250724.tif | 316.5 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809040_ne_15_060_20250724.tif | 16.0 MB | 1220c566dfbf... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809040_nw_15_060_20250724.tif | 387.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809040_nw_15_060_20250724.tif | 22.8 MB | 12207dd0b725... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809040_se_15_060_20250815.tif | 330.2 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809040_se_15_060_20250815.tif | 16.9 MB | 12200e472c59... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809040_sw_15_060_20250724.tif | 381.7 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809040_sw_15_060_20250724.tif | 21.3 MB | 122033c16c3d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809046_ne_15_060_20250724.tif | 381.4 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809046_ne_15_060_20250724.tif | 20.7 MB | 12200f4e6687... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809046_nw_15_060_20250724.tif | 372.3 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809046_nw_15_060_20250724.tif | 19.1 MB | 1220b21dbd3c... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809047_ne_15_060_20250724.tif | 376.1 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809047_ne_15_060_20250724.tif | 22.0 MB | 12205c0c51f8... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809047_nw_15_060_20250724.tif | 416.7 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809047_nw_15_060_20250724.tif | 27.6 MB | 1220c2e8491d... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809048_ne_15_060_20250815.tif | 328.0 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809048_ne_15_060_20250815.tif | 16.5 MB | 1220235babbf... |
| https://naipeuwest.blob.core.windows.net/naip/v002/il/2025/il_060cm_2025/38090/m_3809048_nw_15_060_20250724.tif | 382.3 MB | - |
| https://data.source.coop/nthh/naip/il/2025/60cm/rgb/38090/m_3809048_nw_15_060_20250724.tif | 21.5 MB | 12208432251e... |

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

The 184 DOQQs this catalog references were selected with a STAC search against the Planetary Computer API (https://planetarycomputer.microsoft.com/api/stac/v1), collection `naip`, bbox -90.75,38.35,-89.95,38.95, taking the latest vintage available for each state: Missouri 2024 (110 DOQQs, 30 cm) and Illinois 2025 (74 DOQQs, 60 cm). Every one of the 184 is an item stub in `naip-2024` or `naip-2025`, carrying the `naipeuwest` blob URL of the 4-band original as its `data` asset and the nthh/naip RGB rendition as its `visual` asset; the same 184 URLs are also recorded as a flat build manifest at `build/doqq_urls.txt` in the source repository. Alternatives rejected for the fetch: AWS `naip-analytic` and `naip-visualization` are requester-pays (anonymous reads 403); the USGS `prd-tnm` bucket carries no NAIP; the USGS NAIP ImageServer is dynamic only, with no tile cache and `exportTilesAllowed: false`.

Each collection's 10 m `overview` COG was built on a Slurm compute node by warping that collection's `visual` COGs to EPSG:3857 — reading their overview pyramids, so the warp pulls tens of MB rather than the 186 GiB the items reference — to a lossless tiled intermediate, then translating that to a 512-block JPEG COG with embedded band statistics. The overview is what lets tiles.portolan-sdi.org draw the whole extent below the item mosaic's own zoom floor.

**Finding the source imagery.** This catalog's own `naip-2024` and `naip-2025` collections carry 184 item stubs pointing at the Planetary Computer (the 4-band originals) and the nthh/naip mirror (the small RGB renditions), plus a GeoParquet item mirror per collection — start there for this region. They were briefly removed on 2026-12-14 as duplicating discovery the national index already provides, and restored the same day: the item mirrors are the input tiles.portolan-sdi.org builds this region's seamless mosaic from, so the duplication is accepted for as long as this wrapper exists. For anything beyond these 184 scenes the national index is the right entry point, and three ways to reach it, or any other NAIP scene in the country, are: (a) nthh's data-publications NAIP catalog (https://nthh.github.io/data-publications/naip/collection.json) indexes the whole CONUS archive as STAC-GeoParquet — `naip.parquet` (https://data.source.coop/nthh/naip/stac/naip.parquet, 245,554 items incl. 5,018 in Missouri and 4,131 in Illinois, each with sha256, footprint, CRS and flight date), `naip-overviews.parquet` (https://data.source.coop/nthh/naip/stac/naip-overviews.parquet), and `naip.gti.fgb` (https://data.source.coop/nthh/naip/stac/naip.gti.fgb) — a GDAL tile index that opens the entire archive as one mosaic in GDAL or QGIS with no download. Query the index directly (run 2026-12-14; both counts and the 184 total were verified against the build manifest):

    INSTALL spatial; LOAD spatial;
    SELECT "naip:state", "naip:year", count(*) AS scenes
    FROM read_parquet('https://data.source.coop/nthh/naip/stac/naip.parquet')
    WHERE ST_Intersects(geometry, ST_GeomFromText(
      'POLYGON((-90.75 38.35, -89.95 38.35, -89.95 38.95, -90.75 38.95, -90.75 38.35))'))
    GROUP BY 1, 2 ORDER BY 1, 2;
    -- il | 2025 | 74
    -- mo | 2024 | 110

That 184-row total is exactly this catalog's item count. (b) The Planetary Computer's own STAC API serves the 4-band analytic COGs directly — a bbox search against `collections=naip` with this region's bbox returns the same scenes (verified 2026-12-14: `GET https://planetarycomputer.microsoft.com/api/stac/v1/search?collections=naip&bbox=-90.75,38.35,-89.95,38.95` returns features such as `il_m_3809012_ne_15_060_20250917`, each carrying `image` and `thumbnail` assets). (c) The Portolan registry (https://www.portolan-sdi.org, https://github.com/portolan-sdi/portolan-registry) is the place to discover both that catalog and others like it.


## Attribution

USDA NAIP, public domain

## License

[other](https://www.usa.gov/publicdomain/label/1.0/)

## Contact

TGE Labs <cholmes@9eo.org>

## Known Issues

The two state deliveries are different vintages and different resolutions: Missouri is 2024 at 30 cm, Illinois is 2025 at 60 cm. The seam runs along the Mississippi, so the Metro East reads visibly softer than the Missouri side and is a year newer, and the two deliveries overlap by about 22% along the river. NAIP is leaf-on summer/autumn imagery, so tree canopy hides streets and buildings in parts of the region. The fourth (near-infrared) band is present in every source DOQQ, reachable through each item's `data` asset, but the `visual` assets and the per-collection overviews are RGB only.

This catalog held a third collection, `naip-basemap`: the same imagery baked into one JPEG raster PMTiles archive at z8–z17. It was removed on 2026-12-14. Raster PMTiles is discouraged — the Portolan model expects a PMTiles archive to render vector GeoParquet owned by the same collection, which is what PTL-AST-009 (spec PORTO-FMT-062) checks, and a JPEG tileset has no GeoParquet behind it and cannot have one. Serving this region's imagery as tiles belongs to tiles.portolan-sdi.org's mosaic XYZ endpoint, which reads the item mirrors and overviews here; the baked tileset was always meant to be temporary. Its z17 ceiling (about 0.93 m/px, against roughly z19 of usable detail in the 30 cm source) was one of the reasons.


---

*Generated by [Portolan](https://github.com/portolan-sdi/portolan-cli) from STAC metadata and .portolan/metadata.yaml*
