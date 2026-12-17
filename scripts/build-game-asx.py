#!/usr/bin/env python3
"""Build games/{id}.asx ZIP packs and catalog.json from games/source/."""
import hashlib
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GAMES = ROOT / "games"
SRC = GAMES / "source"
manifest = json.loads((SRC / "manifest.json").read_text())
packs = []
for g in manifest["games"]:
    gid, html, name = g["id"], g["file"], g["name"]
    ver = g.get("version", "1.0.0")
    meta = {
        "format": "asx-game-pack",
        "format_version": 1,
        "id": gid,
        "name": name,
        "version": ver,
        "entry": html,
    }
    asx = GAMES / f"{gid}.asx"
    with zipfile.ZipFile(asx, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("pack.json", json.dumps(meta, indent=2) + "\n")
        z.write(SRC / html, html)
    data = asx.read_bytes()
    packs.append(
        {
            "id": gid,
            "name": name,
            "file": f"{gid}.asx",
            "version": ver,
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
        }
    )
(GAMES / "catalog.json").write_text(
    json.dumps({"format": "asx-game-catalog", "version": 1, "packs": packs}, indent=2)
    + "\n"
)
print(f"built {len(packs)} packs under {GAMES}")