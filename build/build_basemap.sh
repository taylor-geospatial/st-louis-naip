#!/bin/bash
# Build the St. Louis region NAIP raster basemap PMTiles.
#
# Submitted via:
#   sbatch --job-name=naip-basemap --partition=cpu_amd --cpus-per-task=32 \
#          --mem=150G --time=10:00:00 \
#          /u/cholmes/314maps/slurm/run.sbatch \
#          bash /u/cholmes/314maps/work/st-louis-naip/build/build_basemap.sh
#
# Stages:
#   1. Pull 184 NAIP DOQQs from the Planetary Computer blob store, decimating
#      to a common 0.6 m RGB grid in NAD83 / UTM 15N (EPSG:26915) on the way in.
#      Reads the COG overviews, so transfer is ~1/4 of the 186 GiB at full res.
#   2. VRT mosaic over the normalised tiles.
#   3. gdal raster tile -> WebMercatorQuad JPEG tiles, z8-z17.
#   4. Directory -> PMTiles, then cluster for a compact layout.
#   5. Thumbnail + copy-back to /u.
#
# Everything heavy happens on node-local NVMe ($SCRATCH). Copy-back runs in the
# main body with margin, and an EXIT trap saves whatever exists if we die.

set -euo pipefail

# Pin the toolchain explicitly rather than trusting the wrapper's micromamba
# activation: don't let a 10-hour job discover at stage 1 that gdal is missing.
GEO=/u/cholmes/micromamba/envs/geo
export PATH="$GEO/bin:$HOME/.local/bin:$PATH"
for t in gdalwarp gdalbuildvrt gdal_translate gdal python3 pmtiles; do
  command -v "$t" >/dev/null || { echo "FATAL: $t not on PATH"; exit 1; }
done
echo "toolchain: $(gdalinfo --version), pmtiles $(pmtiles --version 2>&1 | head -1)"

OUT_NFS=/u/cholmes/314maps/work/st-louis-naip/build/out
SRCLIST=/u/cholmes/314maps/work/st-louis-naip/build/doqq_urls.txt
MINZ=8
MAXZ=17
NPROC="${SLURM_CPUS_PER_TASK:-16}"

: "${SCRATCH:?SCRATCH not set - run through run.sbatch}"
SRC="$SCRATCH/src"
TILES="$SCRATCH/tiles"
mkdir -p "$SRC" "$TILES" "$OUT_NFS"

export GDAL_DISABLE_READDIR_ON_OPEN=EMPTY_DIR
export CPL_VSIL_CURL_ALLOWED_EXTENSIONS=.tif
export VSI_CACHE=TRUE
export VSI_CACHE_SIZE=100000000
export GDAL_HTTP_MAX_RETRY=5
export GDAL_HTTP_RETRY_DELAY=3
# 256 MB, not the usual 2 GB: stage 1 runs NPROC gdalwarps at once, and a 2 GB
# block cache each is tens of GiB of anonymous memory on top of the page cache
# from writing ~46 GiB of COGs. Budget per worker, not per process.
export GDAL_CACHEMAX=256
export CPL_TMPDIR="$SCRATCH"
# NAD83 (EPSG:26915) -> WebMercator needs the NOAA horizontal grids; without them
# PROJ falls back to a ballpark transform and spams errors. projsync pre-fetched
# us_noaa_mohpgn.tif / us_noaa_ilhpgn.tif into build/projdata.
export PROJ_DATA="/u/cholmes/314maps/work/st-louis-naip-cache/projdata:/u/cholmes/micromamba/envs/geo/share/proj"

say() { echo "[$(date -u +%H:%M:%S)] $*"; }

# Keep a shell trace on NFS. Node-local /tmp vanishes with the job, so a run that
# dies mid-stage otherwise leaves nothing to diagnose from.
exec 19>>"$OUT_NFS/trace-${SLURM_JOB_ID:-local}.log"
export BASH_XTRACEFD=19
set -x

# Save partial results even on failure/timeout.
cleanup() {
  local rc=$?
  say "EXIT trap (rc=$rc) - rescuing artifacts"
  for f in "$SCRATCH"/*.pmtiles "$SCRATCH"/*.png "$SCRATCH"/*.json; do
    [ -e "$f" ] && cp -f "$f" "$OUT_NFS/" 2>/dev/null || true
  done
  df -h "$SCRATCH" | tail -1 || true
}
trap cleanup EXIT

say "=== Stage 1: fetch + normalise DOQQs (${NPROC} parallel) ==="
fetch_one() {
  local url="$1" out
  out="$SRC/$(basename "${url%.tif}").tif"
  if [ -s "$out" ]; then echo "skip $(basename "$out")"; return 0; fi
  for attempt in 1 2 3; do
    if gdalwarp -q -overwrite \
         -t_srs EPSG:26915 -tr 0.6 0.6 -r average -ovr AUTO \
         -srcband 1 -srcband 2 -srcband 3 \
         -of COG -co COMPRESS=DEFLATE -co BLOCKSIZE=512 \
         -co NUM_THREADS=1 -co OVERVIEWS=IGNORE_EXISTING \
         "/vsicurl/$url" "$out.part"; then
      mv -f "$out.part" "$out"; echo "ok $(basename "$out")"; return 0
    fi
    echo "retry $attempt $(basename "$out")" >&2; sleep $((attempt * 10))
  done
  echo "FAILED $url" >&2; return 1
}
export -f fetch_one; export SRC

# Fetch output goes to NFS, not node-local scratch: when a run dies here the log
# is the only evidence, and /tmp does not outlive the job. `|| true` so one bad
# tile does not abort the mosaic; we count below.
FETCHLOG="$OUT_NFS/fetch-${SLURM_JOB_ID:-local}.log"
xargs -a "$SRCLIST" -P "$NPROC" -I{} bash -c 'fetch_one "$@"' _ {} \
  > "$FETCHLOG" 2>&1 || say "xargs returned $? (continuing)"
say "Stage 1 fetch loop returned; $(grep -c '^ok ' "$FETCHLOG" || true) ok, $(grep -c '^FAILED' "$FETCHLOG" || true) failed"

NWANT=$(grep -c . "$SRCLIST")
NGOT=$(find "$SRC" -name '*.tif' | wc -l)
say "fetched $NGOT / $NWANT DOQQs ($(du -sh "$SRC" | cut -f1) on NVMe)"
if [ "$NGOT" -lt "$NWANT" ]; then
  say "WARNING: $((NWANT - NGOT)) DOQQ(s) missing:"; grep FAILED "$FETCHLOG" || true
fi
[ "$NGOT" -gt 0 ] || { say "FATAL: nothing fetched"; exit 1; }

# Drop clean page cache from the download pass before the read-heavy tiling.
python3 - "$SRC" <<'PY' || true
import os, sys
for root, _, files in os.walk(sys.argv[1]):
    for f in files:
        p = os.path.join(root, f)
        try:
            fd = os.open(p, os.O_RDONLY)
            os.posix_fadvise(fd, 0, 0, os.POSIX_FADV_DONTNEED)
            os.close(fd)
        except OSError:
            pass
print("fadvise DONTNEED swept", sys.argv[1])
PY

say "=== Stage 2: VRT mosaic ==="
# MO 2024 (30 cm, '_30_') and IL 2025 (60 cm, '_060_') DOQQ grids overlap by ~22%
# along the Mississippi, because each state's delivery covers a full quad past the
# state line. Later sources win in a VRT, so list IL first and MO last: where both
# cover the same ground the 30 cm imagery is the one that renders.
{ find "$SRC" -name '*_060_*.tif' | sort
  find "$SRC" -name '*_30_*.tif'  | sort; } > "$SCRATCH/vrt_inputs.txt"
gdalbuildvrt -q -input_file_list "$SCRATCH/vrt_inputs.txt" "$SCRATCH/naip.vrt"
gdalinfo "$SCRATCH/naip.vrt" | grep -E 'Size is|Pixel Size|Upper Left|Lower Right'

say "=== Stage 3: tile z$MINZ-z$MAXZ (WebMercatorQuad, JPEG) ==="
gdal raster tile \
  --tiling-scheme WebMercatorQuad \
  --min-zoom "$MINZ" --max-zoom "$MAXZ" \
  --output-format JPEG --co QUALITY=82 \
  --resampling cubic --overview-resampling average \
  --convention xyz --skip-blank --no-alpha \
  --webviewer none --resume \
  -j "$NPROC" --parallel-method thread \
  "$SCRATCH/naip.vrt" "$TILES"

NTILES=$(find "$TILES" -name '*.jpg' | wc -l)
say "generated $NTILES tiles ($(du -sh "$TILES" | cut -f1))"

say "=== Stage 4: PMTiles ==="
PM="$SCRATCH/naip-stl.pmtiles"
python3 /u/cholmes/314maps/work/st-louis-naip/build/dir_to_mbtiles.py \
  "$TILES" "$SCRATCH/naip-stl.mbtiles" \
  "NAIP aerial imagery, St. Louis region" "-90.75,38.35,-89.95,38.95"
# The Go binary clusters as it converts; the pure-Python converter is far too
# slow above z9.
~/.local/bin/pmtiles convert "$SCRATCH/naip-stl.mbtiles" "$PM"
rm -f "$SCRATCH/naip-stl.mbtiles"
~/.local/bin/pmtiles show "$PM" | tee "$SCRATCH/pmtiles_show.txt"
ls -l "$PM"

say "=== Stage 5: thumbnail ==="
# 3:2 preview straight off the VRT overviews.
gdal_translate -q -of PNG -outsize 1200 800 -r average \
  -projwin_srs EPSG:4326 -projwin -90.75 38.95 -89.95 38.35 \
  "$SCRATCH/naip.vrt" "$SCRATCH/thumbnail.png"
ls -l "$SCRATCH/thumbnail.png"

say "=== Stage 6: copy back to /u ==="
rsync -av --progress "$PM" "$SCRATCH/thumbnail.png" "$SCRATCH/pmtiles_show.txt" \
      "$SCRATCH/fetch.err" "$OUT_NFS/"
say "DONE. Artifacts in $OUT_NFS"
ls -lh "$OUT_NFS"
