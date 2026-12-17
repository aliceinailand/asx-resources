# Migration from asx-satellite-packages

This repository was renamed **asx-resources** (2026-12-17).

- `lang/*.po` → `satellite/lang/*.jsonl`
- `games/*` → `satellite/games/*`
- `games/catalog.json` → root `index.json`
- `.asx` archives use root `manifest.json` (not `pack.json`)
