"""Packs the extension into dist/click-recorder-v<version>.zip: python scripts/build_zip.py

Only the files the browser needs go in (no tests, docs or MCP server), so the zip can be
loaded unpacked or uploaded to an extension store as is.
"""
import json
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = ["manifest.json", "background.js", "content.js", "main.js", "format.js", "popup.html", "popup.js",
         "import.html", "import.js", "style.css", "FORMAT.md", "LICENSE",
         "icons/icon16.png", "icons/icon32.png", "icons/icon48.png", "icons/icon128.png"]


def build():
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    # Every file the manifest points at must be packed, or the zip won't load
    used = {manifest["background"]["service_worker"], manifest["action"]["default_popup"], manifest["side_panel"]["default_path"]}
    used |= set(manifest["icons"].values())
    for cs in manifest["content_scripts"]:
        used |= set(cs["js"])
    missing = used - set(FILES)
    assert not missing, f"manifest uses files not in FILES: {missing}"

    out = ROOT / "dist" / f"click-recorder-v{manifest['version']}.zip"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in FILES:
            z.write(ROOT / f, f)
    print(out)
    return out


if __name__ == "__main__":
    build()
