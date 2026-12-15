"""Create independent language editions outside the source project."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
from tempfile import TemporaryDirectory
from html import escape

from build_page import asset, build
from pack import MIB, clean_png, pack

EN = {
    "作品简介": "About",
    "作品介绍": "Gallery",
    "操作说明": "Controls",
    "作品标签": "Tags",
    "实机图文": "Screenshots",
    "实机画面": " screenshot",
    "封面": " cover",
    "下载作品": "Download",
    "下载 Remix 模型包": "Download Remix model",
    "下载": "Download",
    "分享作品": "Share work",
    "分享内容": "Share text",
    "分享": "Share",
    "点击复制": "Copy",
    "复制作品链接": "Copy link",
    "复制作品介绍": "Copy description",
    "复制": "Copy",
    "已复制": "Copied",
    "请手动复制已选中的内容。": "Select and copy manually.",
    "将可玩文件发给朋友，打开即可试玩。": "Send the playable file to a friend.",
    "保存可玩文件": "Save game",
    "返回作品页": "Back to game",
    "关闭": "Close",
    "尚未署名": "Uncredited",
    "创作者与作品统计": "Credits and stats",
    "创作者": "Creator",
    "在线体验": "Play",
    "独立窗口": "Open separately",
    "在新窗口": "Open: ",
    "查看": "Views",
    "点赞": "Like",
    "本机统计": "On this device",
    "作品": "Works",
    "进入 BitBoy": "Play on BitBoy",
    "上一张": "Previous",
    "下一张": "Next",
    "游戏介绍": "Info",
    "开启声音": "Unmute",
    "静音": "Mute",
    "跳过开机动画": "Skip startup",
    "重播插卡动画": "Replay startup",
    "重播插卡": "Replay",
    "掌机工具": "Controls",
    "方向键": "D-pad",
    "点问号查看操作。": "Open help for controls.",
}


def translate(text, labels):
    pattern = "|".join(map(re.escape, sorted(labels, key=len, reverse=True)))
    return re.sub(pattern, lambda match: labels[match[0]], text)


def edition(source, target, lang, record, languages):
    if not isinstance(record, dict):
        raise ValueError("Expected locale object")
    target.mkdir()

    def copy(name, dest=None):
        asset(source, name)
        file = target / (dest or name)
        file.parent.mkdir(parents=True, exist_ok=True)
        if file.exists():
            raise ValueError(f"Duplicate output: {file.name}")
        shutil.copyfile(source / name, file)

    for key in ("title", "description", "action", "cover"):
        if not isinstance(record.get(key), str) or not record[key].strip():
            raise ValueError(f"{lang}: missing {key}")
    copy(record.get("entry", "index.html"), "index.html")
    copy(record["cover"], "cover.png")
    copy(record.get("icon", "icon.png"), "icon.png")
    data = {
        key: record[key]
        for key in (
            "title",
            "description",
            "action",
            "tags",
            "controls",
            "author",
            "iconGrid",
            "embedShowcase",
            "bitboy",
            "screenshots",
        )
        if key in record
    }
    if record.get("remixPackage"):
        copy(record["remixPackage"], "model-remix.zip")
        data["remixPackage"] = "model-remix.zip"
    if record.get("authorAvatar"):
        copy(record["authorAvatar"], "avatar.png")
        data["authorAvatar"] = "avatar.png"
    for i, shot in enumerate(data.get("screenshots", [])):
        name = f"screen-{i}.png"
        copy(shot["src"], name)
        shot["src"] = name
    if data.get("bitboy"):
        for ext in ("js", "css"):
            if data["bitboy"].get(ext):
                name = "adapter." + ext
                copy(data["bitboy"][ext], name)
                data["bitboy"][ext] = name

    def write(name, value):
        (target / name).write_text(
            json.dumps(value, ensure_ascii=False, indent=2), encoding="utf8"
        )

    write("page.json", data)
    build(target)
    manifest = {
        k: data[k] for k in ("title", "description", "controls", "tags") if k in data
    }
    # Issue imports expect HTML viewers in "other" and reserve "models" for PNG.
    category = record.get("category", "other" if data.get("remixPackage") else "games")
    if category not in ("games", "other"):
        raise ValueError("Use games or other for HTML editions. Pack PNG models with pack.py.")
    manifest.update(category=category, layers=1)
    write("manifest.json", manifest)
    pack(target, target / "bitendo-work.zip")
    pack(target, target / "bitendo-upload.html")
    data["package"] = "bitendo-work.zip"
    write("page.json", data)
    labels = {} if lang.startswith("zh") else dict(EN)
    for key, value in record.get("ui", {}).items():
        if key not in EN or not isinstance(value, str) or not value.strip():
            raise ValueError(f"Invalid UI label {key}")
        labels[key] = (
            escape(value)
            .replace("$", "&#36;")
            .replace("\\", "&#92;")
            .replace("\n", " ")
            .replace("\r", " ")
        )

    def translate_template(text):
        if not labels:
            return text
        # The protocol key must survive even when the displayed label changes.
        direction = labels.get("方向键", "方向键")
        text = text.replace("['方向键','A'", "['__PAD__','A'")
        text = translate(text, labels)
        return text.replace("__PAD__", "方向键").replace(
            "controls[key]=labels[key]",
            "controls[key==='方向键'?" + json.dumps(direction) + ":key]=labels[key]",
        )

    build(target, translate_template)
    for filename in ("showcase.html", "creator.html", "bitboy.html"):
        file = target / filename
        if not file.exists():
            continue
        text = file.read_text(encoding="utf8")
        if filename == "bitboy.html":
            text = translate_template(text)
        text = text.replace('lang="zh-CN"', f'lang="{lang}"', 1)
        if filename != "bitboy.html":
            links = " ".join(
                f'<a href="../{other}/{filename}" hreflang="{other}" style="color:inherit;padding:6px">{other}</a>'
                for other in languages
                if lang != other
            )
            text = text.replace(
                'class="brand-logo"', 'class="brand-logo" style="margin-right:auto"', 1
            )
            text = text.replace(
                'alt="Bitendo">',
                'alt="Bitendo"><nav style="margin-left:auto;font:600 14px system-ui">'
                + links
                + "</nav>",
                1,
            )
        file.write_text(text, encoding="utf8")


def review_sheet(output, records):
    """Keep the public copy and artwork together, outside the game archives."""
    def cell(text):
        return escape(str(text)).replace("|", "&#124;").replace("\n", "<br>")

    rows = ["# 发行文案与封面 · Release copy and covers", ""]
    rows.append("| | " + " | ".join(records) + " |")
    rows.append("| --- |" + " --- |" * len(records))
    rows.append("| 封面 · Cover | " + " | ".join(
        f"![{lang}]({lang}/cover.png)" for lang in records
    ) + " |")
    for field, label in (("title", "标题 · Title"), ("teaser", "推荐 · Pitch"),
                         ("description", "简介 · About"), ("tags", "标签 · Tags"),
                         ("controls", "操作 · Controls"), ("action", "按钮 · Action")):
        values = []
        for record in records.values():
            value = record.get(field, "")
            if isinstance(value, dict):
                value = " / ".join(f"{k} — {v}" for k, v in value.items())
            elif isinstance(value, list):
                value = " · ".join(value)
            values.append(cell(value))
        rows.append(f"| {label} | " + " | ".join(values) + " |")
    rows.append("| 预览 · Preview | " + " | ".join(
        f"[{lang}]({lang}/showcase.html)" for lang in records
    ) + " |")
    (output / "RELEASE.md").write_text("\n".join(rows) + "\n", encoding="utf8")


def run(source, destination, languages=("zh-CN", "en")):
    records = json.loads((source / "locales.json").read_text(encoding="utf8"))
    if (
        not isinstance(records, dict)
        or not records
        or not all(
            re.fullmatch(r"[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*", k) for k in records
        )
    ):
        raise ValueError("Use language codes such as zh-CN, en or ja")
    if destination.exists():
        raise FileExistsError(destination)
    missing = set(languages) - records.keys()
    if missing:
        raise ValueError("Missing editions: " + ", ".join(sorted(missing)))
    covers = {}
    for lang, record in records.items():
        if not isinstance(record, dict):
            raise ValueError(f"{lang}: expected a locale object")
        name = record.get("cover")
        asset(source, name)
        path = source / name
        if path.stat().st_size > MIB:
            raise ValueError(f"{lang}: cover exceeds 1 MiB")
        # Decode and normalize for comparison only. Keep the original file untouched.
        digest = hashlib.sha256(clean_png(path.read_bytes(), 1)).digest()
        if digest in covers:
            raise ValueError(f"{lang} and {covers[digest]} need independently illustrated covers")
        covers[digest] = lang
    with TemporaryDirectory(dir=destination.parent) as temp:
        for lang, record in records.items():
            edition(source, Path(temp) / lang, lang, record, records)
        review_sheet(Path(temp), records)
        Path(temp).rename(destination)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("destination", type=Path)
    cli.add_argument("--languages", nargs="+", default=["zh-CN", "en"],
                     help="Required locale keys, default zh-CN en")
    args = cli.parse_args()
    run(args.source, args.destination, args.languages)
