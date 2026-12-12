"""Build a local Bitendo Issue archive. No uploads. Requires Pillow."""

import argparse
import io
import json
import re
import zipfile
from pathlib import Path

from PIL import Image

MIB = 1024 * 1024


def clean_png(data, count):
    with Image.open(io.BytesIO(data)) as img:
        if (
            img.format != "PNG"
            or getattr(img, "n_frames", 1) != 1
            or img.width % count
            or img.width // count > 2048
            or img.height > 2048
            or img.width * img.height > 16_777_216
        ):
            raise ValueError("PNG 尺寸或切片数量无效。")
        plain = img.convert("RGBA")
        plain.info.clear()
        dest = io.BytesIO()
        plain.save(dest, "PNG")
        return dest.getvalue()


def unpack(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        names = z.namelist()
        if (
            len(names) > 3
            or len(set(names)) != len(names)
            or not set(names)
            <= set(["manifest.json", "cover.png", "slices.png", "index.html"])
        ):
            raise ValueError("作品包包含未知文件。")
        for info in z.infolist():
            limit = {"manifest.json": 8192, "cover.png": MIB}.get(
                info.filename, 8 * MIB
            )
            if not 0 < info.file_size <= limit or info.compress_type not in (0, 8):
                raise ValueError("文件尺寸或压缩方式无效。")
        m = json.loads(z.read("manifest.json"))
        for key, limit in [("title", 64), ("description", 300)]:
            if not isinstance(m.get(key), str) or not 0 < len(m[key].strip()) <= limit:
                raise ValueError("请检查作品名称和介绍。")
        cat = m.get("category")
        if cat not in ["games", "models", "other"]:
            raise ValueError("未知分区。")
        name = "slices.png" if cat == "models" else "index.html"
        if set(names) - {"manifest.json", "cover.png"} != {name}:
            raise ValueError("作品内容与分区不匹配。")
        raw = z.read(name)
        count = m.get("layers", 1)
        if type(count) is not int or not 1 <= count <= 128:
            raise ValueError("切片数量无效。")
        if cat == "models":
            raw = clean_png(raw, count)
        elif not re.search(
            r"<(?:!doctype\s+html|html|body|canvas|script)\b",
            raw.decode("utf-8-sig"),
            re.I,
        ):
            raise ValueError("需要可独立打开的 UTF-8 HTML。")
        cover = clean_png(z.read("cover.png"), 1) if "cover.png" in names else None
        if len(raw) > 8 * MIB or cover and len(cover) > MIB:
            raise ValueError("解码后作品超过文件大小限制。")
        meta = dict(
            category=cat,
            title=m["title"].strip(),
            description=m["description"].strip(),
            layers=count,
        )
        tags = m.get("tags", [])
        if not isinstance(tags, list) or not all(
            isinstance(t, str) and t.strip() for t in tags
        ):
            raise ValueError("请检查作品标签。")
        if tags:
            meta["tags"] = list(dict.fromkeys(t.strip() for t in tags))
        controls = m.get("controls", {})
        if not isinstance(controls, dict) or not all(
            k.strip() and isinstance(v, str) and v.strip() for k, v in controls.items()
        ):
            raise ValueError("请检查网页操作说明。")
        if controls:
            meta["controls"] = controls
        return meta, raw, cover


def pack(directory, output):
    def read(name, limit):
        path = directory / name
        if (
            path.is_symlink()
            or not path.is_file()
            or not 0 < path.stat().st_size <= limit
        ):
            raise ValueError(f"Missing, oversized or invalid input: {name}")
        return path.read_bytes()

    manifest = read("manifest.json", 8192)
    data = json.loads(manifest)
    if not isinstance(data, dict):
        raise ValueError("Expected manifest object")
    allowed = {"title", "description", "category", "layers", "tags", "controls"}
    if data.keys() - allowed:
        raise ValueError(
            "Unsupported manifest fields. Keep private data and page settings outside the archive."
        )
    name = "slices.png" if data.get("category") == "models" else "index.html"
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("manifest.json", manifest)
        archive.writestr(name, read(name, 8 * MIB))
        if (directory / "cover.png").exists():
            archive.writestr("cover.png", read("cover.png", MIB))
    raw = buffer.getvalue()
    if len(raw) > 10 * MIB:
        raise ValueError("Archive exceeds 10 MiB")
    unpack(raw)
    with output.open("xb") as handle:
        handle.write(raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    try:
        pack(args.directory, args.output)
    except (OSError, ValueError, Image.DecompressionBombError) as error:
        parser.exit(1, f"{error}\n")
    print(args.output)
