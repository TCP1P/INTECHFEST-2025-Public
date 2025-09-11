#!/usr/bin/env bash
set -euo pipefail

TMPDIR="$(mktemp -d -t chromium-XXXXXX)"
cleanup() { rm -rf "$TMPDIR"; }
trap cleanup EXIT

chromium \
  --user-data-dir="$TMPDIR" \
  --no-first-run \
  --no-default-browser-check \
  --disable-extensions \
  --disable-popup-blocking \
  --disable-features=PopupBlocker \
  about:blank
