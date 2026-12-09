"""Deterministically rebuild the Swagger UI TOS 7 packages.

Renders the 4 package files from src/swagger-ui/ for x86_64 and
aarch64 into dist/swagger-ui/<platform>/swagger-ui-fe2131art.tar.gz
plus a .sha256 sidecar. Fixed mtime/uid/gid, sorted names
and gzip mtime 0 make the output reproducible: the sha256
values match the submitted release assets.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import json
import tarfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
KEY = "swagger-ui"
APP_ID = "swagger-ui-fe2131art"
VERSION = "5.36.0"
HOST_PORT = 18160
HELP_URL = "https://github.com/swagger-api/swagger-ui"
OFFICIAL_URL = "https://swagger.io/tools/swagger-ui/"
PUBLISHER = "fe2131-art"
PLATFORMS = ("x86_64", "aarch64")


def config_ini(platform: str) -> str:
    cfg = {
        "id": APP_ID,
        "icon": f"/images/icons/{APP_ID}.svg",
        "publisher": PUBLISHER,
        "path": "http://${ip}:%d" % HOST_PORT,
        "exec": True,
        "open_path": True,
        "resize": True,
        "maxmin": True,
        "width": 0,
        "height": 0,
        "help": HELP_URL,
        "version": VERSION,
        "beta": False,
        "low_version": "TOS7.0",
        "category": ["Utilities"],
        "depend": ["DockerEngine"],
        "relation": ["docker", "DockerEngine"],
        "platform": platform,
        "official": OFFICIAL_URL,
        "application_type": "docker",
        "system_id": "",
        "package": "",
        "compose_project": APP_ID,
        "user": APP_ID,
        "allow_open_in_mobile": False,
    }
    return json.dumps(cfg, indent=2, ensure_ascii=False) + "\n"


def render_files(platform: str) -> dict:
    src = ROOT / "src" / KEY
    lang_text = (src / f"{KEY}.lang").read_text(encoding="utf-8")
    lang_text = lang_text.replace("__PUBLISHER__", PUBLISHER)
    if PUBLISHER not in lang_text:
        raise ValueError("lang file has no __PUBLISHER__ token")
    compose_text = (src / "docker-compose.yml").read_text(
        encoding="utf-8")
    compose_text = compose_text.replace("__APP_ID__", APP_ID)
    if APP_ID not in compose_text:
        raise ValueError("compose file has no __APP_ID__ token")
    icon_text = (src / f"{KEY}.svg").read_text(encoding="utf-8")
    return {
        "config.ini": config_ini(platform),
        f"{APP_ID}.lang": lang_text,
        f"{APP_ID}.svg": icon_text,
        "docker-compose.yml": compose_text,
    }


def write_tar(tar_path: Path, files: dict) -> None:
    with open(tar_path, "wb") as raw:
        with gzip.GzipFile(filename="", mode="wb", fileobj=raw,
                           mtime=0) as gz:
            with tarfile.open(fileobj=gz, mode="w") as tar:
                for name in sorted(files):
                    data = files[name].encode("utf-8")
                    info = tarfile.TarInfo(name)
                    info.size = len(data)
                    info.mtime = 0
                    info.uid = info.gid = 0
                    info.uname = info.gname = ""
                    info.mode = 0o644
                    tar.addfile(info, io.BytesIO(data))


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    for platform in PLATFORMS:
        files = render_files(platform)
        plat_dir = ROOT / "dist" / KEY / platform
        plat_dir.mkdir(parents=True, exist_ok=True)
        tar_path = plat_dir / f"{APP_ID}.tar.gz"
        write_tar(tar_path, files)
        digest = sha256_file(tar_path)
        (plat_dir / f"{APP_ID}.tar.gz.sha256").write_text(
            f"{digest}  {APP_ID}.tar.gz\n", encoding="utf-8")
        print(f"{platform} {tar_path} sha256={digest}")


if __name__ == "__main__":
    main()
