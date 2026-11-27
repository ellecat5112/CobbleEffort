"""Packs CobbleEffort: Encore (data and assets only: no code, so no Gradle) into its jar and release zip:
encore/build/tmp/jar/cobbleeffort-encore-<v>+1.21.1.jar (an intermediate) and
encore/build/libs/cobbleeffort-encore-<v>.zip (the jar + README.txt + LICENSE.txt: what users get).
Checks first: every JSON parses, every sound in sounds.json has its .ogg, every disc model's texture exists.

    python3 tools/encore/make_jar.py
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ENC = HERE.parent.parent / "encore"
RES = ENC / "src" / "main" / "resources"
sys.path.insert(0, str(HERE))
import make_encore  # noqa: E402

T0 = (1980, 1, 1, 0, 0, 0)


def check():
    n = 0
    for f in RES.rglob("*.json"):
        json.loads(f.read_text())
        n += 1
    snd = json.loads((RES / "assets" / make_encore.NS / "sounds.json").read_text())
    for ev, spec in snd.items():
        for s in spec["sounds"]:
            ns, path = s["name"].split(":", 1)
            if not (RES / "assets" / ns / "sounds" / f"{path}.ogg").is_file():
                raise SystemExit(f"sound {ev}: missing {path}.ogg")
    for f in (RES / "assets" / make_encore.NS / "models" / "item").rglob("*.json"):
        tex = json.loads(f.read_text())["textures"]["layer0"]
        ns, path = tex.split(":", 1)
        if not (RES / "assets" / ns / "textures" / f"{path}.png").is_file():
            raise SystemExit(f"{f.name}: missing texture {tex}")
    print(f"encore check: {n} JSON files, {len(snd)} sounds OK")


def entry(z, name, data):
    info = zipfile.ZipInfo(name, T0)
    info.compress_type = zipfile.ZIP_STORED if name.endswith((".ogg", ".png")) else zipfile.ZIP_DEFLATED
    z.writestr(info, data)


def main():
    check()
    v = make_encore.version()
    jar = ENC / "build" / "tmp" / "jar" / f"cobbleeffort-encore-{v}+1.21.1.jar"
    jar.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(jar, "w") as z:
        entry(z, "META-INF/MANIFEST.MF", b"Manifest-Version: 1.0\r\n\r\n")
        entry(z, "LICENSE_cobbleeffort_encore", (ENC / "LICENSE.txt").read_bytes())
        for f in sorted(RES.rglob("*")):
            if f.is_file():
                entry(z, f.relative_to(RES).as_posix(), f.read_bytes())
    out = ENC / "build" / "libs" / f"cobbleeffort-encore-{v}.zip"
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(jar, jar.name)
        z.write(ENC / "README.txt", "README.txt")
        z.write(ENC / "LICENSE.txt", "LICENSE.txt")
    print(f"{out} ({out.stat().st_size // 1024} KB; jar {jar.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
