#!/bin/bash
# Publish the catalog to Source Cooperative.
#
#   bash build/publish.sh            # probe, then push everything
#   bash build/publish.sh --dry-run  # show what would upload
#
# Two-collection layout (2026-12-14): the catalog root plus `naip-2024` and
# `naip-2025` -- collection.json, README.md, AGENTS.md, 184 item stubs,
# items.parquet, thumbnail.png and overview.tif. `portolan push` only ever sees
# what is on disk and what each collection's versions.json tracks, so nothing
# here changes with the layout -- but the two overview.tif files are gitignored,
# so RUN `build/make_thumbnails.py` BEFORE pushing a fresh checkout (see
# .gitignore).
#
# Expected upload: 49.8 MB (47.5 MiB) across 203 files, measured on disk --
# 47.04 MB of overview COGs (29.22 + 17.82), 1.61 MB of thumbnails, 132 KB of
# items.parquet mirrors, and 1.04 MB of JSON and Markdown across the root, the
# two collections and the 184 item stubs. The `naip-basemap` collection that
# used to dominate this push (2.48 GB of naip-stl.pmtiles plus a 26 MB
# overview.tif) was removed on 2026-12-14, so there is no longer a
# multi-gigabyte object here and no multipart upload to worry about.
#
# As of 2026-12-13 the destination product does NOT exist yet: a PutObject to
# s3://tge-labs/st-louis-naip returns `NoSuchBucket: bucket not found`. The
# account exists and holds other products, so this is waiting on the product
# being created, not on credentials. This script probes first and says so
# rather than failing partway through.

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

# The multipart-upload probe that used to sit here was for the 2.48 GB PMTiles:
# the gateway rejects some multipart uploads and a single-part PUT tops out at
# 5 GB, so it was worth finding out before a long transfer. With the basemap
# gone the largest object is a 29 MB COG -- far below any multipart threshold --
# so the probe has nothing left to test and the write probe above is enough.

# Source Cooperative wants the repository as the bucket and the account in the
# endpoint; with the account as the bucket, push cannot delete its own backup
# objects and fails.
export AWS_ENDPOINT_URL_S3=https://data.source.coop/tge-labs

echo "== portolan push =="
"$PORTOLAN" push s3://st-louis-naip "$@"

echo "== verifying the published catalog =="
"$PORTOLAN" check --live --url "https://data.source.coop/tge-labs/st-louis-naip" || true
