"""Render a local title card on approved cover art with offline Chromium."""

import argparse
import base64
import re
from pathlib import Path

from playwright.sync_api import sync_playwright


def render(
    browser,
    source,
    target,
    title,
    *,
    lang="en",
    box=(4, 32, 44, 36),
    ink="#301938",
    gold="#ffbd54",
    size=1484,
):
    x, y, w, h = box
    if not (0 <= x < x + w <= 100 and 0 <= y < y + h <= 100):
        raise ValueError("Use x y width height percentages inside the cover")
    if not all(re.fullmatch(r"#[a-fA-F0-9]{6}", value) for value in (ink, gold)):
        raise ValueError("Expected #rrggbb palette")
    if not title.strip() or len(title.splitlines()) > 3:
        raise ValueError("Supply one to three title lines")
    if size not in (742, 1484):
        raise ValueError("Use 742 or 1484")
    if target.exists():
        raise FileExistsError(target)
    image = base64.b64encode(source.read_bytes()).decode("ascii")
    page = browser.new_page(
        viewport={"width": 742, "height": 352},
        device_scale_factor=size // 742,
        offline=True,
    )
    try:
        page.set_content("""<style>
        *{box-sizing:border-box}body{margin:0;background:#17263a}
        img{width:100%;height:100%;object-fit:cover;image-rendering:pixelated}
        div{position:absolute;display:grid;place-content:center;text-align:center;
          background:var(--ink);border:4px solid var(--gold);
          box-shadow:0 0 0 5px var(--ink),0 9px 0 5px #170d24ba;
          outline:2px solid var(--gold);outline-offset:-10px;padding:15px}
        b{white-space:pre;font:1000 88px/.99 "Arial Black","PingFang SC",sans-serif;
          letter-spacing:-.035em;color:#fff3d0;text-shadow:0 4px 0 #9c482a,0 6px 0 #160c20}
        </style><img><div><b></b></div>""")
        page.evaluate(
            """async ([art,title,lang,x,y,w,h,ink,gold])=>{
          const img=document.querySelector('img'), box=document.querySelector('div'), label=box.firstChild;
          document.documentElement.lang=lang;
          img.src='data:image/png;base64,'+art;await img.decode();
          Object.assign(box.style,{left:x+'%',top:y+'%',width:w+'%',height:h+'%'});
          box.style.setProperty('--ink',ink);box.style.setProperty('--gold',gold);
          label.textContent=title;await document.fonts.ready;
          for(let px=88;px>=16;px--){
            label.style.fontSize=px+'px';
            if(label.offsetWidth<=box.clientWidth-32 && label.offsetHeight<=box.clientHeight-34)return;
          }
          throw Error('Title does not fit. Shorten it or enlarge the box.');
        }""",
            [image, title, lang, x, y, w, h, ink, gold],
        )
        data = page.screenshot(type="png")
        if len(data) > 1024**2:
            raise ValueError("Cover exceeds 1 MiB. Try --size 742")
        with target.open("xb") as output:
            output.write(data)
    finally:
        page.close()


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("source", type=Path)
    cli.add_argument("target", type=Path)
    cli.add_argument("title", help="Use a literal line break or | between lines")
    cli.add_argument("--lang", default="en")
    cli.add_argument("--box", nargs=4, type=float, default=(4, 32, 44, 36))
    cli.add_argument("--ink", default="#301938")
    cli.add_argument("--gold", default="#ffbd54")
    cli.add_argument("--size", type=int, default=1484)
    cli.add_argument("--channel", help="Use chrome for an existing Chrome installation")
    args = vars(cli.parse_args())
    args["title"] = args["title"].replace("|", "\n")
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=args.pop("channel"))
        render(browser, **args)
