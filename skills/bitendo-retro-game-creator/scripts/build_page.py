"""Build a local Bitendo showcase beside its assets. No network dependencies."""
import argparse
import json
import re
import base64
from html import escape
from pathlib import Path
from string import Template
from urllib.parse import quote


ASSETS = Path(__file__).resolve().parents[1] / "assets"


def brand_uri(filename):
    data = (ASSETS / "brand" / filename).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")


def asset(directory, name):
    if not isinstance(name, str) or not name or Path(name).is_absolute():
        raise ValueError(f"请提供本地素材的相对路径 {name}")
    path = (directory / name).resolve()
    if directory.resolve() not in path.parents or not path.is_file():
        raise ValueError(f"找不到本地素材 {name}")
    return quote(path.relative_to(directory.resolve()).as_posix())


def showcase_media(directory, shots, tr=str):
    if not isinstance(shots, list):
        raise ValueError("screenshots 应为截图列表")
    if not shots:
        return ""
    stories = []
    for shot in shots:
        if not isinstance(shot, dict) or not isinstance(shot.get("label"), str) or not shot["label"].strip():
            raise ValueError("请补充实机截图标签")
        src = asset(directory, shot.get("src"))
        label = escape(shot["label"].strip())
        paragraph = ""
        if "description" in shot:
            body = shot["description"]
            if not isinstance(body, str) or not body.strip():
                raise ValueError(f"请补充「{shot['label']}」的截图介绍")
            paragraph = f'<p>{escape(body.strip())}</p>'
        stories.append(
            f'<article><img src="{src}" alt="{label}{tr("实机画面")}">'
            f'<div><h3>{label}</h3>{paragraph}</div></article>'
        )
    return (
        tr('<section class="work-gallery" aria-labelledby="intro-title">'
        '<div class="story-head"><h2 id="intro-title">作品介绍</h2></div>'
        '<div class="story-track" role="group" aria-label="实机图文">')
        + "".join(stories) + '</div></section>'
    )


def prepare_bitboy(directory, config, fields):
    """Install the opted-in input bridge in the release copy, keeping the game standalone."""
    host = ASSETS / "game-boy"
    fields.update(bitboy_css="", bitboy_host="")
    entry = directory / "index.html"
    original = entry.read_text(encoding="utf-8")
    page = re.sub(r"<!-- bitboy:begin -->.*?<!-- bitboy:end -->", "", original, flags=re.S)
    if config is not None and config is not False:
        if not isinstance(config, dict) or not isinstance(config.get("controls"), dict):
            raise ValueError("请填写 bitboy.controls，或用 false 跳过适配")
        controls = config["controls"]
        keys = config.get("keys", {})
        if not controls or not all(key in ("方向键", "A", "B", "X", "Y", "SELECT", "START")
                                   and isinstance(value, str) and value.strip() for key, value in controls.items()):
            raise ValueError("请检查 BitBoy 操作说明")
        if not isinstance(keys, dict) or not all(key in ("up", "down", "left", "right", "a", "b", "x", "y", "select", "start")
                                                and isinstance(code, str) and code for key, code in keys.items()):
            raise ValueError("请检查 bitboy.keys 按键映射")
        spec = json.dumps(dict(controls=controls, keys=keys), ensure_ascii=False).replace("<", r"\u003c")
        block = '<!-- bitboy:begin --><script type="application/json" id="bitboy-controls">' + spec + '</script>'
        for ext, tag in [("css", "style"), ("js", "script")]:
            name = config.get(ext)
            if name:
                asset(directory, name)
                block += f"<{tag}>" + (directory / name).read_text(encoding="utf-8") + f"</{tag}>"
        block += '<script>' + (ASSETS / "bitboy-input.js").read_text(encoding="utf-8") + '</script><!-- bitboy:end -->'
        end = page.lower().rfind("</body>")
        if end < 0:
            end = len(page)
        page = page[:end] + block + page[end:]
        fields["bitboy_css"] = (host / "host.css").read_text(encoding="utf-8")
        art = base64.b64encode((directory / "icon.png").read_bytes()).decode("ascii")
        fields["bitboy_host"] = (host / "host.js").read_text(encoding="utf-8") + """
mountBitBoy({frame,root:document.body,anchor:document.querySelector('.title-actions'),
  title:document.querySelector('h1').textContent,cover:'data:image/png;base64,""" + art + """',shellURL:'bitboy.html'});
"""
        shell = (host / "index.html").read_text(encoding="utf-8")
        shell = shell.replace("../brand/symbol-white.svg", fields["brand_icon"])
        redirect = '<script>if(window===parent)location.replace("showcase.html#bitboy")</script>'
        (directory / "bitboy.html").write_text(shell.replace("</head>", redirect + "</head>", 1), encoding="utf-8")
    if page != original:
        entry.write_text(page, encoding="utf-8")


def embed_showcase(directory, data):
    """Keep the artwork and public copy with the single-file game on account uploads."""
    entry = directory / "index.html"
    original = entry.read_text(encoding="utf-8")
    page = re.sub(r"<!-- showcase:begin -->.*?<!-- showcase:end -->", "", original, flags=re.S)
    if data.get("embedShowcase"):
        def png(name):
            asset(directory, name)
            image = (directory / name).read_bytes()
            if not image.startswith(b"\x89PNG\r\n\x1a\n"):
                raise ValueError("内嵌展示图片须为 PNG")
            return "data:image/png;base64," + base64.b64encode(image).decode("ascii")

        details = {key: data[key] for key in ("author", "tags", "controls") if key in data}
        details.update(version=1, icon=png("icon.png"))
        if data.get("authorAvatar"):
            details["authorAvatar"] = png(data["authorAvatar"])
        details["screenshots"] = [
            dict(src=png(shot["src"]), label=shot["label"], description=shot.get("description", ""))
            for shot in data.get("screenshots", [])
        ]
        payload = json.dumps(details, ensure_ascii=False).replace("<", r"\u003c")
        block = '<!-- showcase:begin --><script type="application/json" id="bitendo-showcase">' + payload + '</script><!-- showcase:end -->'
        end = page.lower().rfind("</body>")
        if end < 0:
            end = len(page)
        page = page[:end] + block + page[end:]
        if len(page.encode("utf-8")) > 8 * 1024 * 1024:
            raise ValueError("内嵌图文后超过 8 MiB，请压缩截图或关闭 embedShowcase")
    if page != original:
        entry.write_text(page, encoding="utf-8")


def build(directory, tr=str):
    for name in ("index.html", "icon.png", "cover.png", "page.json"):
        if not (directory / name).is_file():
            raise ValueError(f"缺少发布资料 {name}")
    data = json.loads((directory / "page.json").read_text(encoding="utf-8"))
    grid = data.get("iconGrid")
    if grid is not None and (type(grid) is not int or grid < 1):
        raise ValueError("iconGrid 应为原生图标每边的格数")
    fields = {
        "icon_grid": str(grid) if grid else "",
        "brand_logo": brand_uri("bitendo-white.svg"),
        "brand_icon": brand_uri("symbol-white.svg"),
    }
    for key in ("title", "description", "action"):
        value = data.get(key)
        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"请补充 {key}")
        fields[key] = escape(value.strip())
    tags = data.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(tag, str) and tag.strip() for tag in tags):
        raise ValueError("tags 应为非空标签组成的列表")
    items = "".join(f"<li>{escape(tag)}</li>" for tag in dict.fromkeys(t.strip() for t in tags))
    fields["tags"] = f'<ul class="work-tags" aria-label="{tr("作品标签")}">{items}</ul>' if items else ""
    author = data.get("author", "")
    if not isinstance(author, str):
        raise ValueError("author 应为署名文本")
    fields["author"] = escape(author.strip()) or tr("尚未署名")
    avatar = data.get("authorAvatar")
    fields["avatar"] = (f'<img class="avatar" src="{asset(directory, avatar)}" alt="">'
                        if avatar else f'<span class="avatar" aria-hidden="true">{escape(author[:1] or "◇")}</span>')
    controls = data.get("controls", {})
    if not isinstance(controls, dict):
        raise ValueError("controls 应为按键或动作及其说明的字典")
    rows = []
    for control, meaning in controls.items():
        if not isinstance(meaning, str) or not meaning.strip():
            raise ValueError(f"请补充 {control} 的操作说明")
        rows.append(f"<div><dt>{escape(control)}</dt><dd>{escape(meaning)}</dd></div>")
    fields["controls"] = tr('<details class="card"><summary>操作说明</summary><dl>') + "".join(rows) + "</dl></details>" if rows else ""
    fields["introduction"] = showcase_media(directory, data.get("screenshots", []), tr)
    titled = asset(directory, data["coverWithTitle"]) if data.get("coverWithTitle") else ""
    show_title = data.get("showCoverTitle", False)
    if type(show_title) is not bool or (show_title and not titled):
        raise ValueError("showCoverTitle 需为布尔值，开启时需提供 coverWithTitle")
    fields["initial_cover"] = titled if show_title else "cover.png"
    download = "index.html"
    if data.get("package"):
        selected = data.get("packageWithTitle") if show_title else data["package"]
        download = asset(directory, selected)
    fields["download"] = f'<a class="download" href="{download}" aria-label="{tr("下载作品")}" download>{tr("下载")}</a>'
    if data.get("remixPackage"):
        remix = asset(directory, data["remixPackage"])
        if remix == download:
            raise ValueError("Remix 包和作品下载必须分开")
        fields["download"] = (
            f'<a href="{remix}" aria-label="{tr("下载 Remix 模型包")}" download>Remix</a>'
            + fields["download"]
        )
    prepare_bitboy(directory, data.get("bitboy"), fields)
    fields["bitboy_host"] = tr(fields["bitboy_host"])
    embed_showcase(directory, data)
    template = ASSETS / "showcase.html"
    site = template.parent
    fields["details_css"] = (site / "work-details.css").read_text(encoding="utf-8")
    fields["gallery_js"] = tr((site / "work-gallery.js").read_text(encoding="utf-8")) if fields["introduction"] else ""
    fields["activity_script"] = template.with_name("work-card.js").read_text(encoding="utf-8")
    profile = Template(tr(template.with_name("creator.html").read_text(encoding="utf-8"))).substitute(fields)
    (directory / "creator.html").write_text(profile, encoding="utf-8")
    page = Template(tr(template.read_text(encoding="utf-8"))).substitute(fields)
    output = directory / "showcase.html"
    output.write_text(page, encoding="utf-8")
    return output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    try:
        print(build(args.directory))
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")
