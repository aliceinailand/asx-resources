#!/bin/sh
# Rebuild games/*.asx and games/catalog.json from games/source/.
set -eu
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
exec python3 "$ROOT/scripts/build-game-asx.py"