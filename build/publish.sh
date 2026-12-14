#!/bin/bash
# Publish the catalog to Source Cooperative.
#
#   bash build/publish.sh            # probe, then push everything
#   bash build/publish.sh --dry-run  # show what would upload
#
# Three-collection layout (2026-12-14, restored): the catalog root plus
# `naip-2024` and `naip-2025` (collection.json, README.md, AGENTS.md, 184 item
# stubs, items.parquet, thumbnail.png, overview.tif) and `naip-basemap`
# (collection.json, README.md, AGENTS.md, styles/, thumbnail.png, overview.tif,
# naip-stl.pmtiles). `portolan push` only ever sees what is on disk and what
# each collection's versions.json tracks, so nothing here changes with the
# layout -- but the two overview.tif files are gitignored, so RUN
# `build/make_thumbnails.py` BEFORE pushing a fresh checkout (see .gitignore).
#
# As of 2026-12-13 the destination product does NOT exist yet: a PutObject to
# s3://tge-labs/st-louis-naip returns `NoSuchBucket: bucket not found`. The
# account exists and holds other products, so this is waiting on the product
# being created, not on credentials. This script probes first and says so
# rather than failing halfway through a 2 GB upload.

set -euo pipefail
cd "$(dirname "$0")/.."

export AWS_DEFAULT_REGION=us-west-2
export AWS_REGION=us-west-2
export AWS_ENDPOINT_URL_STS=https://data.source.coop/.sts
export AWS_ROLE_ARN=arn:aws:iam::tge-labs--rails-publishing:role/FullAccess
export AWS_WEB_IDENTITY_TOKEN_FILE=$HOME/.config/source-coop/rails-publishing.key
unset AWS_ACCESS_KEY_ID AWS_SECRET_ACCESS_KEY AWS_SESSION_TOKEN

AWS=/u/cholmes/.local/bin/aws
PORTOLAN=/u/cholmes/.local/bin/portolan

echo "== probing s3://tge-labs/st-louis-naip =="
if ! echo probe | AWS_ENDPOINT_URL_S3=https://data.source.coop \
     "$AWS" s3 cp - s3://tge-labs/st-louis-naip/.probe 2>/tmp/probe.err; then
  echo "BLOCKED: cannot write to the product yet:"
  sed 's/^/  /' /tmp/probe.err
  echo
  echo "Create the 'st-louis-naip' product under the tge-labs account at"
  echo "https://source.coop, then re-run this script."
  exit 1
fi
AWS_ENDPOINT_URL_S3=https://data.source.coop "$AWS" s3 rm s3://tge-labs/st-louis-naip/.probe >/dev/null
echo "product is writable"

# Upload strategy check, on the real PMTiles, before committing to it.
# The gateway is known to reject some multipart uploads, and a single-part PUT
# tops out at 5 GB. Find out which path works while there is still time to
# change course.
PM=naip-basemap/naip-stl.pmtiles
if [ -f "$PM" ]; then
  echo "== testing multipart upload of $(du -h "$PM" | cut -f1) =="
  if /u/cholmes/micromamba/envs/geo/bin/python - "$PM" <<'PY'
import os, sys, boto3
from boto3.s3.transfer import TransferConfig
s3 = boto3.client("s3", endpoint_url="https://data.source.coop")
cfg = TransferConfig(multipart_threshold=64 * 1024**2, multipart_chunksize=64 * 1024**2,
                     max_concurrency=8, use_threads=True)
try:
    s3.upload_file(sys.argv[1], "tge-labs", "st-louis-naip/" + os.path.basename(sys.argv[1]), Config=cfg)
    print("multipart OK")
except Exception as exc:  # noqa: BLE001 - we want the reason verbatim
    print(f"multipart FAILED: {exc}")
    sys.exit(1)
PY
  then echo "gateway accepts multipart; portolan push can use it"
  else echo "gateway rejected multipart - fall back to a single-part PUT (under the 5 GB ceiling)"
  fi
fi

# Source Cooperative wants the repository as the bucket and the account in the
# endpoint; with the account as the bucket, push cannot delete its own backup
# objects and fails.
export AWS_ENDPOINT_URL_S3=https://data.source.coop/tge-labs

echo "== portolan push =="
"$PORTOLAN" push s3://st-louis-naip "$@"

echo "== verifying the published catalog =="
"$PORTOLAN" check --live --url "https://data.source.coop/tge-labs/st-louis-naip" || true
~/.local/bin/pmtiles show "https://data.source.coop/tge-labs/st-louis-naip/naip-basemap/naip-stl.pmtiles"
