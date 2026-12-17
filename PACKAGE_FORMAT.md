# ASX Satellite package formats

Optional packs ship from this repo only — never embedded in the ~28 MB face binary.

## Language packs — `lang/{code}.po`

**Native format:** GNU gettext `.po` (subset).

- Keys are ASX string ids (`msgid`), translations are `msgstr`.
- Tiny packs today (e.g. `app_name` only); same format scales if we wire `gettext`/`gtk` later.
- **Deprecated:** `lang/*.jsonl` (face ≥0.8.108 reads `.po`; still loads cached `.jsonl` on disk).

**Install path:**

```
~/.local/share/asx-satellite/addons/pkg/lang/{code}.po
```

**Fetch:**

```
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/lang/{code}.po
```

## Game packs — `games/{id}.asx`

**Extension:** `.asx` — a **ZIP archive** (deflate) with:

| Entry | Role |
|-------|------|
| `pack.json` | Manifest: `format`, `id`, `name`, `version`, `entry` (main HTML file) |
| `{entry}` | Game HTML (and optional assets) |

Example `pack.json`:

```json
{
  "format": "asx-game-pack",
  "format_version": 1,
  "id": "snake",
  "name": "Snake",
  "version": "1.0.0",
  "entry": "snake.html"
}
```

**Catalog (update checks):** `games/catalog.json` lists every pack with `version`, `sha256`, `bytes`, and `file`. Face can poll raw catalog and compare installed hashes without private source.

**Install path (per game):**

```
~/.local/share/asx-satellite/addons/pkg/games/{id}/   # unpacked by Install UI
```

Legacy: flat `manifest.json` + HTML under `addons/pkg/games/` or `~/.local/share/asx-satellite/games/` still works in Construct.

**Fetch:**

```
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/games/{id}.asx
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/games/catalog.json
```

## Install / remove

| Pack | Install | Remove |
|------|---------|--------|
| Language | Settings › Appearance › language button → HTTP GET → `addons/pkg/lang/` | Delete `{code}.po` |
| Game | Download `{id}.asx` → unpack to `addons/pkg/games/{id}/` | Delete that directory |

Face ≥0.8.108: language install wired; per-game `.asx` Install/Remove UI forthcoming (Construct stub toast).

## Rebuild

- Languages: edit `lang/*.po` directly.
- Games: edit HTML under `games/source/`, run `scripts/build-game-asx.sh`.