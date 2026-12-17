# Alison Scorpion Satellite Packages

Optional content for [**ASX Satellite**](https://github.com/aliceinailand/asx-satellite-rust): language packs, per-game installs, and future add-ons. **Not** in the face binary (~28 MB WebKit chrome).

See **[PACKAGE_FORMAT.md](PACKAGE_FORMAT.md)** for `.po` / `.asx` specs and update-check fields.

## Layout

```
lang/{code}.po          # gettext language packs (native)
games/{id}.asx          # one installable game per file (ZIP)
games/catalog.json      # versions + sha256 for update detection
games/source/           # HTML sources to rebuild .asx files
scripts/                # fetch / build helpers
```

## Install paths (user machine)

| Pack | Path |
|------|------|
| Language | `~/.local/share/asx-satellite/addons/pkg/lang/{code}.po` |
| Game (installed) | `~/.local/share/asx-satellite/addons/pkg/games/{id}/` (unpacked from `{id}.asx`) |

Named ASX profiles use the same `addons/pkg/` tree under that profile’s data root.

## Fetch (raw GitHub)

```
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/lang/{code}.po
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/games/{id}.asx
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/games/catalog.json
```

Face env: `ASX_PACKAGES_GITHUB_REF` (default `main`).

## Scripts

```bash
scripts/fetch-lang.sh ar    # → addons/pkg/lang/ar.po
scripts/build-game-asx.sh   # rebuild games/*.asx from games/source/
```

## Why a separate repo

- Users install only languages they speak and games they want.
- Optional packs version independently of face semver.
- Public catalog + hashes enable update checks without private source access.