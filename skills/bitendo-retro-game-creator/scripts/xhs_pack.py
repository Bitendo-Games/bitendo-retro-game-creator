"""Offline preflight for a prepared mobile Web build. Never signs in or uploads."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import struct
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
from zipfile import ZipFile, ZIP_DEFLATED

MIB = 1024**2
ALLOWED = set("html css js json png jpg jpeg gif webp svg woff woff2 wav mp3 aac m4a mp4".split())


def require(ok, message):
    if not ok:
        raise ValueError(message)


def dimensions(path):
    with path.open("rb") as f:
        head = f.read(24)
        if head.startswith(b"\x89PNG\r\n\x1a\n") and head[12:16] == b"IHDR":
            require(path.suffix.lower() == ".png", "PNG suffix mismatch")
            return struct.unpack(">II", head[16:24])
        require(head.startswith(b"\xff\xd8") and path.suffix.lower() in (".jpg", ".jpeg"), "Expected PNG/JPEG")
        f.seek(2)
        while f.read(1) == b"\xff":
            marker = f.read(1)
            while marker == b"\xff":
                marker = f.read(1)
            size = int.from_bytes(f.read(2), "big")
            require(size >= 2, "Invalid JPEG segment")
            if marker in (b"\xc0", b"\xc1", b"\xc2"):
                h, w = struct.unpack(">HH", f.read(5)[1:])
                return w, h
            f.seek(size - 2, 1)
    raise ValueError("Missing JPEG dimensions")


def resource(root, parent, url, allow_image=False):
    url = url.strip()
    if allow_image and url.lower().startswith("data:image/"):
        require(len(url) < 1400000, "Extract large embedded image")
        return
    link = urlsplit(url)
    path = unquote(link.path)
    require(not (link.scheme or link.netloc or path.startswith("/") or "\\" in path), "Non-local asset: "+url[:80])
    target = (parent/path).resolve()
    require(root in target.parents and target.is_file(), "Missing or escaping asset: "+url[:80])


class Entry(HTMLParser):
    def __init__(self, root):
        super().__init__()
        self.root, self.scripts, self.mobile = root, 0, False

    def handle_starttag(self, tag, attrs):
        a = {k:v or "" for k,v in attrs}
        require(tag not in ("iframe","object","base","embed"), "Forbidden element: "+tag)
        require(not any(k.startswith("on") for k in a), "Inline event on "+tag)
        if tag == "meta" and a.get("name","").lower() == "viewport":
            self.mobile = "width=device-width" in a.get("content","").replace(" ","")
        if tag == "script":
            require(a.get("src") and a.get("type","").lower() in ("","text/javascript","application/javascript"), "Use external classic scripts")
            self.scripts += 1
        for key in ("src","href","poster"):
            if key in a and not a[key].startswith("#"):
                resource(self.root, self.root, a[key], tag == "img")


def audit(script, target):
    if script:
        subprocess.run([sys.executable, str(script), str(target)], check=True, stdout=sys.stderr)


def run(a):
    root, out = a.dist.resolve(), a.out.absolute()
    require(not a.dist.is_symlink() and (root/"index.html").is_file(), "Need dist/index.html")
    require(out.suffix.lower()==".zip" and root not in out.resolve().parents and not out.exists(), "Choose a new ZIP outside dist")
    files, seen = [], set()
    for p in sorted(root.rglob("*")):
        name = p.relative_to(root).as_posix()
        require(not p.is_symlink() and not p.name.startswith(".") and p.name not in ("node_modules","__MACOSX") and not re.search(r'[\\:\x00-\x1f]', name), "Unsafe or development file: "+name)
        require(name.casefold() not in seen, "Case collision: "+name)
        seen.add(name.casefold())
        if p.is_dir():
            continue
        ext = p.suffix.lower()[1:]
        require(p.is_file() and ext in ALLOWED and (ext!="html" or name=="index.html"), "Unsupported file: "+name)
        if ext in ("html","css","js"):
            text = p.read_text(encoding="utf-8")
            if ext == "html":
                doc = Entry(root)
                doc.feed(text)
                doc.close()
                require(doc.mobile and doc.scripts, "Need mobile viewport and JS entry")
            if ext in ("css","html"):
                for url in re.findall(r'''url\(\s*['"]?([^'")\s]+)''',text,re.I):
                    if not url.startswith("#"):
                        resource(root,p.parent,url,True)
            if ext == "js":
                bad = re.search(r'\b(?:localStorage|sessionStorage|indexedDB|XMLHttpRequest|WebSocket|WebAssembly|Worker)\b|\b(?:fetch|eval|import)\s*\(|new\s+Function\s*\(|\?\.|\?\?',text)
                require(not bad, name+" review restricted API or syntax: "+(bad.group() if bad else ""))
        files.append(p)
    result = {"files":len(files),"official_size_audit":bool(a.audit)}
    for key in ("name","slogan"):
        value = getattr(a,key)
        if value is not None:
            length = len(value.encode("utf-16-le"))//2
            require(value.strip() and length<=14, key+" needs 1–14 UTF-16 units")
            result[key] = [value,length]
    for key, limit, x, y in (("icon",5,1,1),("cover",10,3,4)):
        p = getattr(a,key)
        if p:
            require(root not in p.resolve().parents and p.stat().st_size<=limit*MIB, key+" size or location")
            w,h = dimensions(p)
            require(w>0 and h>0 and w*y==h*x, key+" aspect ratio")
            result[key] = [w,h]
    audit(a.audit, root)
    out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=out.parent) as temp:
        z = Path(temp)/"artifact.zip"
        with ZipFile(z,"w",ZIP_DEFLATED) as archive:
            for p in files:
                archive.write(p,p.relative_to(root).as_posix())
        require(z.stat().st_size<=10*MIB,"ZIP exceeds 10 MiB")
        audit(a.audit,z)
        data = z.read_bytes()
        with out.open("xb") as f:
            f.write(data)
    result.update(zip=str(out),bytes=len(data),sha256=hashlib.sha256(data).hexdigest())
    print(json.dumps(result,ensure_ascii=False))


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dist",type=Path)
    parser.add_argument("out",type=Path)
    for field in ("icon","cover","audit"):
        parser.add_argument("--"+field,type=Path)
    parser.add_argument("--name")
    parser.add_argument("--slogan")
    try:
        run(parser.parse_args())
    except (OSError, ValueError, struct.error, subprocess.CalledProcessError) as err:
        parser.error(str(err))
