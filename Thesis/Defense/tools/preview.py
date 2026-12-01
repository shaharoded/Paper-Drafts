"""Build a local HTML preview of the deck: python3 tools/preview.py [out.html] [slide_id,...]"""
import json, pathlib, re, sys

root = pathlib.Path(__file__).resolve().parent.parent
out = sys.argv[1] if len(sys.argv) > 1 else str(root / "preview.html")
only = sys.argv[2].split(",") if len(sys.argv) > 2 else None
deck = json.load(open(root / "deck.json"))
blobs = json.load(open(root / "images" / "blobs.json"))
starts = {v["start"]: k for k, v in deck["sections"].items()}

items = []
for i, sid in enumerate(deck["order"], 1):
    if only and sid not in only:
        continue
    s = (root / "slides" / f"{sid}.html").read_text()
    s = re.sub(r"/_blob/([0-9a-f]{32})", lambda m: f"images/{blobs.get(m.group(1), 'missing.png')}", s)
    s = re.sub(r"<x-icon[^>]*></x-icon>", '<span style="font-size:28px;color:#2f5d73">&#9654;</span>', s)
    m = re.search(r"<aside>(.*?)</aside>", s, re.S)
    notes = m.group(1) if m else ""
    s = re.sub(r"<aside>.*?</aside>", "", s, flags=re.S)
    sec = f'<h3 class="sec">{starts[sid]}</h3>' if sid in starts else ""
    items.append(f'{sec}<div class="item"><div class="lbl">{i} · {sid}</div><div class="frame"><div class="scale">{s}</div></div><div class="notes">{notes}</div></div>')

css = """body{background:#2a2522;margin:0;padding:24px;font-family:Manrope,Arial,sans-serif;color:#eee}
.item{display:flex;gap:24px;align-items:flex-start;margin:0 0 28px}.lbl{width:120px;font-size:13px;color:#bbb}
.frame{width:960px;height:540px;overflow:hidden;flex:none;box-shadow:0 2px 12px #0008}
.scale{transform:scale(.5);transform-origin:0 0;width:1920px;height:1080px}
.scale section{position:relative;width:1920px;height:1080px;box-sizing:border-box;overflow:hidden}
.scale *{margin:0;box-sizing:border-box}.scale table{border-collapse:collapse}
.scale th{text-align:left;border-bottom:2px solid #6e6359}.scale td{border-bottom:1px solid #d9cfc1}
.notes{flex:1;max-width:560px;font-size:13px;line-height:1.45;color:#d8d0c4;white-space:pre-wrap}
.sec{color:#f7941d;text-transform:uppercase;letter-spacing:2px;margin:36px 0 12px 144px}
body.nonotes .notes{display:none}#t{position:fixed;top:12px;right:16px;padding:6px 12px;cursor:pointer}"""
fonts = "https://fonts.googleapis.com/css2?family=Fraunces:wght@400;600;700&family=Manrope:wght@400;600;700&family=JetBrains+Mono:wght@500&display=swap"
html = (f'<!doctype html><html><head><meta charset="utf-8"><title>Defense deck preview</title><base href="{root.as_uri()}/">'
        f'<link href="{fonts}" rel="stylesheet"><style>{css}</style></head><body>'
        f'<button id="t" onclick="document.body.classList.toggle(\'nonotes\')">toggle notes</button>{"".join(items)}</body></html>')
open(out, "w").write(html)
print(out)
