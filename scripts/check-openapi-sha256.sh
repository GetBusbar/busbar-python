#!/bin/sh
set -eu

expected=$(cat .busbar-openapi-sha256)
spec=${1:-openapi.json}
if command -v sha256sum >/dev/null 2>&1; then
  checksum=$(sha256sum < "$spec")
else
  checksum=$(shasum -a 256 < "$spec")
fi
if [ "${checksum%% *}" != "$expected" ]; then
  echo "$spec SHA-256 does not match .busbar-openapi-sha256" >&2
  exit 1
fi
