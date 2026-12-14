#!/bin/sh
set -eu

expected=$(cat .busbar-openapi-sha256)
if command -v sha256sum >/dev/null 2>&1; then
  checksum=$(sha256sum openapi.json)
else
  checksum=$(shasum -a 256 openapi.json)
fi
if [ "${checksum%% *}" != "$expected" ]; then
  echo "openapi.json SHA-256 does not match .busbar-openapi-sha256" >&2
  exit 1
fi
