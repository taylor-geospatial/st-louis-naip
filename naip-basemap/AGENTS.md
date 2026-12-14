# AGENTS.md — naip-basemap

One PMTiles archive holding the whole St. Louis region as RGB JPEG raster tiles,
zoom 8–17, WebMercatorQuad. This is the **display** copy, and the only
collection in this catalog. For analysis, or for the near-infrared band, this
catalog does not carry the source DOQQs itself — see the catalog root's
[AGENTS.md](../AGENTS.md), "Finding the source imagery", for how to locate and
read them directly from nthh's STAC-GeoParquet index or the Planetary
Computer's STAC API.

```
https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles
```

## Put it on a map

PMTiles is a single file read over HTTP range requests — there is no tile
server, and nothing to deploy. Register the protocol once, then use a normal
raster source.

```html
<script src="https://unpkg.com/pmtiles@4/dist/pmtiles.js"></script>
```

```js
const protocol = new pmtiles.Protocol();
maplibregl.addProtocol("pmtiles", protocol.tile);

const URL = "https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles";

map.addSource("naip", {
  type: "raster",
  url: `pmtiles://${URL}`,
  tileSize: 256,
  minzoom: 8,
  maxzoom: 17,
  attribution: "USDA NAIP, public domain",
});
map.addLayer({ id: "naip", type: "raster", source: "naip" });
```

`addProtocol` must run **before** the map requests the source, and once per
page, not once per map. Registering it twice is harmless; registering it late
produces a silent blank layer.

The collection's default style, [`styles/aerial.json`](styles/aerial.json), is a
complete MapLibre style doing exactly the above over a dark background — pass it
straight to `new maplibregl.Map({ style })`.

## Beyond z17

`maxzoom: 17` matters. Without it MapLibre asks for z18+ tiles, gets 404s, and
draws nothing when the user zooms in. With it, MapLibre overzooms the z17 tile
instead — blurry but present. If you need real detail past z17, read the COGs.

## Inspect it without a browser

```bash
pmtiles show naip-stl.pmtiles              # header: bounds, zooms, tile count
pmtiles tile naip-stl.pmtiles 13 2037 3147 > tile.jpg
```

Both work against the remote URL too, so you can check the published archive
without downloading it:

```bash
pmtiles show "https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles"
```

## How it was built, and what that costs you

Each of the 184 source DOQQs was resampled to a common **0.6 m** grid in
EPSG:26915 (reading the source COGs' overviews, so the build moved roughly a
quarter of the 186 GiB of full-resolution bytes), mosaicked as a VRT, then
tiled with `gdal raster tile` to WebMercatorQuad JPEG and packed to PMTiles.
The 184 source URLs are kept as a build manifest at
[`build/doqq_urls.txt`](https://github.com/taylor-geospatial/st-louis-naip/blob/main/build/doqq_urls.txt)
in the source repository, not as STAC items in this catalog — see the catalog
root's [AGENTS.md](../AGENTS.md) for how to find those scenes (or any other
NAIP scene) via STAC.

Consequences worth knowing:

- **Two vintages, one image.** Missouri is 2024, Illinois is 2025. The seam runs
  along the Mississippi. Colour and sun angle change across it, and within
  Missouri too — those DOQQs were flown between July and October.
- **Missouri wins the overlap.** The two state grids overlap by about 22%; the
  30 cm imagery is ordered last in the VRT, so it renders on top.
- **0.6 m source, z17 ceiling.** z17 is about 0.93 m/px, so the tiles are not
  resolution-starved, but the 30 cm detail in the Missouri COGs is not here.
- **JPEG, quality 82.** No alpha. Outside the region there are no tiles at all
  (`--skip-blank`), so put a background layer under it or the map shows the
  canvas colour.
- **Leaf-on.** NAIP flies in summer and early autumn; canopy hides a lot.

## License

Public domain, [USA public domain label](https://www.usa.gov/publicdomain/label/1.0/).
Attribute as `USDA NAIP, public domain`.
