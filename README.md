# Alison Scorpion Satellite Packages

Optional content for [**ASX Satellite**](https://github.com/aliceinailand/asx-satellite-rust): language packs, games, and future add-on packs. **Not** embedded in the face binary (~28 MB WebKit chrome).

## Layout

```
lang/{code}.jsonl     # UI strings — one JSON object per line: {"key":"app_name","value":"…"}
games/manifest.json   # Construct games index
games/*.html          # Offline HTML games
```

## Install paths (on user machine)

| Pack | Path |
|------|------|
| Language | `~/.local/share/asx-satellite/addons/pkg/lang/{code}.jsonl` |
| Games | `~/.local/share/asx-satellite/addons/pkg/games/manifest.json` |

Named ASX profiles use the same `addons/pkg/` tree under that profile’s data root.

Legacy language cache `~/.local/share/asx-satellite/i18n/` is still read and migrated by face ≥0.8.108.

## Fetch (raw GitHub)

```
https://raw.githubusercontent.com/aliceinailand/asx-satellite-packages/main/lang/{code}.jsonl
```

Face default ref: `main`. Override with env `ASX_PACKAGES_GITHUB_REF`.

## Fetch script (language)

```bash
scripts/fetch-lang.sh ar   # → ~/.local/share/asx-satellite/addons/pkg/lang/ar.jsonl
```

## License

Same lineage as ASX Satellite face — optional packs are user-installable content, not engine code.
