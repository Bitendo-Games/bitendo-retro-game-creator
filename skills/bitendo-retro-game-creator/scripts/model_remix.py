"""Pack or safely extract a Bitendo Model v1 viewer without running its scripts."""
import argparse
import base64
import io
import json
from pathlib import Path
import re
from zipfile import ZipFile, ZIP_DEFLATED

MARKER = '<script type="application/json" id="bitendo-remix">'
FILES = ('manifest.json', 'model.js', 'example.html', 'README.md', 'slices.png')
LIMIT = 8 * 1024**2


def validate(files):
    if set(files) not in (set(FILES), set(FILES[:-1])) or not all(files.values()):
        raise ValueError('缺少必需文件或包含未知文件')
    if sum(map(len, files.values())) > LIMIT:
        raise ValueError('模型包过大')
    info = json.loads(files['manifest.json'])
    for name in FILES[:-1]:
        files[name].decode('utf-8')
    if (info['protocol'] != 'bitendo.model/1' or info['entry'] != 'model.js'
            or not re.fullmatch('[a-z0-9-]{1,64}', info['id'])
            or not isinstance(info['author'], str) or not info['author'].strip()
            or not isinstance(info['motions'], list) or not info['motions']
            or info['rootMotion'] is not False):
        raise ValueError('请检查协议、署名、动作和原地运动声明')
    if 'slices.png' in files:
        png = files['slices.png']
        w, d, h = info['geometry']['size']
        if (not png.startswith(b'\x89PNG\r\n\x1a\n') or not 1 <= h <= 128
                or int.from_bytes(png[16:20], 'big') != w*h or int.from_bytes(png[20:24], 'big') != d):
            raise ValueError('切片尺寸与清单不一致')
    return info


def encode(value):
    return base64.b64encode(value).decode('ascii')


def pack(root):
    files = {name: (root/'remix'/name).read_bytes() for name in FILES if (root/'remix'/name).is_file()}
    info = validate(files)
    template = (root/'viewer.html').read_text(encoding='utf-8')
    if template.count('/*MODEL*/') != 1 or template.count('<!--REMIX-->') != 1:
        raise ValueError('查看器缺少唯一的模型或清单占位符')
    if MARKER in template or MARKER in files['model.js'].decode():
        raise ValueError('查看器或模型已包含 bitendo-remix 数据块')
    code = files['model.js'].decode()
    if '</script' in code.lower():
        raise ValueError('model.js 不能包含 script 结束标签')
    payload = json.dumps({name: encode(data) for name, data in files.items()}, separators=(',', ':'))
    buf = io.BytesIO()
    with ZipFile(buf,'w',ZIP_DEFLATED) as archive:
        for name, data in files.items():
            archive.writestr(name, data)
    archive_name = info['id']+'-remix.zip'
    script = MARKER+payload+'</script>\n'+"""<script>
if (window.top === window.self) {
  const link = document.getElementById('remix');
  if (link) {
    link.hidden = false;
    link.onclick = () => {
      const a = document.createElement('a');
      a.href = 'data:application/zip;base64,"""+encode(buf.getvalue())+"""';
      a.download = '"""+archive_name+"""';
      a.click();
    };
  }
}
</script>"""
    html = template.replace('<!--REMIX-->', script).replace('/*MODEL*/',code).encode()
    if len(html) > LIMIT:
        raise ValueError('HTML 超过 8 MiB')
    (root/archive_name).write_bytes(buf.getvalue())
    (root/'index.html').write_bytes(html)


def extract(src, out):
    if src.stat().st_size > LIMIT:
        raise ValueError('入口过大')
    if src.suffix.lower() == '.zip':
        with ZipFile(src) as archive:
            names = archive.namelist()
            if (len(names) != len(set(names)) or set(names)-set(FILES)
                    or sum(i.file_size for i in archive.infolist()) > LIMIT):
                raise ValueError('请提供标准 Remix 包')
            files = {name: archive.read(name) for name in names}
    else:
        html = src.read_text(encoding='utf-8')
        if html.count(MARKER) != 1:
            raise ValueError('需要唯一的 bitendo-remix 数据块')
        raw, end, _ = html.partition(MARKER)[2].partition('</script>')
        if not end:
            raise ValueError('数据块不完整')
        files = {k: base64.b64decode(v,validate=True) for k,v in json.loads(raw).items()}
    validate(files)
    out.mkdir(parents=True,exist_ok=False)
    for name,data in files.items():
        (out/name).write_bytes(data)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cmd = cli.add_subparsers(dest='mode',required=True)
    cmd.add_parser('pack').add_argument('root',type=Path)
    sub = cmd.add_parser('extract')
    sub.add_argument('source',type=Path)
    sub.add_argument('output',type=Path)
    args = cli.parse_args()
    if args.mode == 'pack':
        pack(args.root)
    else:
        extract(args.source,args.output)
