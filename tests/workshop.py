"""Verify the Workshop listing against the built release, from the repository root."""

import hashlib
import json
import re
import struct
import tomllib
from pathlib import Path
from zipfile import ZipFile


def main():
    plugin = json.loads(Path("plugin.json").read_bytes())
    listing = json.loads(Path("solidcraft-workshop.json").read_bytes())
    cargo = tomllib.loads(Path("Cargo.toml").read_text())["package"]
    version = plugin["version"]
    assert listing["version"] == version == cargo["version"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", version)
    assert listing["schema"] == 1 and listing["kind"] == "plugin"
    assert listing["id"] == plugin["id"] == cargo["name"]
    assert listing["licence"] == cargo["license"] == "MIT"
    assert 4 <= len(listing["summary"]) <= 160 and "\n" not in listing["summary"]
    assert len(listing["tags"]) <= 10
    assert all(re.fullmatch(r"[a-z0-9-]{1,30}", tag) for tag in listing["tags"])
    groups = {cmd.split(".")[0] for cmd in plugin["runtime"]["commands"]}
    assert set(listing["permissions"]) == {"commands:" + group for group in groups}
    files = listing["files"]
    name = f"solidinserts-{version}.zip"
    assert files[0] == {"asset": name, "role": "package"}
    assert 5 == len(files) and all(f["role"] == "image" for f in files[1:])
    images = [f["path"] for f in files[1:]]
    assert images[0] == "assets/workshop/cover.png" and len(set(images)) == 4
    description = Path(listing["description"])
    assert description.stat().st_size <= 200_000
    markdown = description.read_text(encoding="utf-8")
    for image in images:
        path = Path(image)
        assert path.stat().st_size < 10_000_000
        header = path.read_bytes()[:24]
        assert header[:8] == b"\x89PNG\r\n\x1a\n"
        assert struct.unpack(">II", header[16:]) == (1600, 1200)
        if image != images[0]:
            assert f"](../{image})" in markdown
    package = Path("dist") / name
    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    assert package.with_suffix(".zip.sha256").read_text().split() == [digest, name]
    with ZipFile(package) as archive:
        assert archive.testzip() is None
        assert len(set(archive.namelist())) == len(archive.namelist())
        assert json.loads(archive.read("solidinserts/plugin.json")) == plugin
        assert archive.read("solidinserts/plugin.wasm").startswith(b"\0asm")
    print(f"{name}: manifest, permissions, four images and package verified")


if __name__ == "__main__":
    main()
