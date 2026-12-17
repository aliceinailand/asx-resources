#!/bin/sh
# Fetch one language pack into the ASX Satellite addons layout.
set -eu
CODE="${1:?usage: fetch-lang.sh <code>}"
REF="${ASX_PACKAGES_GITHUB_REF:-main}"
BASE="${XDG_DATA_HOME:-$HOME/.local/share}/asx-satellite/addons/pkg/lang"
URL="https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/${REF}/lang/${CODE}.jsonl"
mkdir -p "$BASE"
curl -fsSL "$URL" -o "$BASE/${CODE}.jsonl"
echo "wrote $BASE/${CODE}.jsonl"
