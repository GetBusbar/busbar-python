#!/usr/bin/env bash
set -euo pipefail

sh "$(dirname "$0")/check-openapi-sha256.sh"

git diff --exit-code -- openapi.json

changes=$(git status --porcelain=v1 --untracked-files=all -- openapi.json busbar_admin setup.py GENERATED_CLIENT.md)
if [[ -n "$changes" ]]; then
  printf '%s\n' "$changes"
  echo "Generated client is out of date. Run 'make generate' and commit." >&2
  exit 1
fi
