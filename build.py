#!/usr/bin/env python3
"""由 cards.json 產生單檔 index.html（圖片縮至寬600/品質70後 base64 內嵌，因 push-files 只吃 UTF-8）。每日加卡：改 cards.json（+放圖到 images/）→ 跑 python3 build.py → 推 cards.json、index.html、build.py、README.md 到 repo。"""
import base64, io, json, html, pathlib, re, sys
from PIL import Image

root = pathlib.Path(__file__).parent
data = json.loads((root / "cards.json").read_text(encoding="utf-8"))
cards = sorted(data["cards"], key=lambda c: c["no"])

for c in cards:  # 連結格式逐卡核
    assert re.fullmatch(r"https://s\.shopee\.tw/[A-Za-z0-9]+", c["link"]), f"卡{c['no']} 連結格式異常: {c['link']}"
    if c.get("image"):
        assert (root / c["image"]).exists(), f"卡{c['no']} 圖檔不存在: {c['image']}"
assert len({c["no"] for c in cards}) == len(cards), "卡號重複"

def img_uri(path):
    im = Image.open(root / path).convert("RGB")
    if im.width > 600:
        im = im.resize((600, round(im.height * 600 / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=70, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()

def card_html(c):
    img = (f'<img src="{img_uri(c["image"])}" alt="{html.escape(c["name"])}" loading="lazy">'
           if c.get("image") else f'<div class="ph">No.{c["no"]:02d}</div>')
    return (f'<a class="card" href="{c["link"]}" target="_blank" rel="noopener">{img}'
            f'<div class="body"><span class="no">No.{c["no"]:02d}</span>'
            f'<h2>{html.escape(c["name"])}</h2><p class="price">{html.escape(c["price"])}</p>'
            f'<span class="cta">去蝦皮看 →</span></div></a>')

page = f"""<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(data['title'])}</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;font-family:-apple-system,"PingFang TC","Microsoft JhengHei",sans-serif;background:#faf6ef;color:#333}}
header{{text-align:center;padding:28px 16px 8px}}h1{{font-size:24px;margin:0 0 6px;color:#5b4636}}
header p{{margin:0;color:#8a7a68;font-size:14px}}
.grid{{max-width:960px;margin:0 auto;padding:14px;display:grid;grid-template-columns:repeat(2,1fr);gap:12px}}
.card{{background:#fff;border-radius:16px;overflow:hidden;text-decoration:none;color:inherit;box-shadow:0 2px 10px rgba(91,70,54,.10);display:flex;flex-direction:column}}
.card img{{width:100%;aspect-ratio:1;object-fit:cover;display:block}}
.ph{{aspect-ratio:1;background:#f0e4d3;color:#b09a7d;display:flex;align-items:center;justify-content:center;font-size:22px;font-weight:700}}
.body{{padding:12px 14px 14px;display:flex;flex-direction:column;gap:4px;flex:1}}
.no{{font-size:12px;color:#c08a4e;font-weight:700;letter-spacing:.05em}}
h2{{font-size:15px;margin:0;line-height:1.35}}
.price{{margin:0;font-size:17px;font-weight:800;color:#d3543a}}
.cta{{margin-top:auto;padding-top:8px;font-size:14px;font-weight:700;color:#fff;background:#ee4d2d;border-radius:10px;text-align:center;padding-bottom:8px}}
@media(min-width:700px){{.grid{{grid-template-columns:repeat(3,1fr);gap:16px;padding:20px}}h1{{font-size:30px}}}}@media(max-width:360px){{.grid{{gap:8px;padding:10px}}h2{{font-size:14px}}.body{{padding:10px}}}}footer{{text-align:center;color:#a5937f;font-size:12px;padding:8px 16px 32px}}
</style></head><body>
<header><h1>{html.escape(data['title'])}</h1><p>{html.escape(data['subtitle'])}</p></header>
<main class="grid">
{chr(10).join(card_html(c) for c in cards)}
</main>
<footer>價格以蝦皮賣場為準</footer>
</body></html>
"""
(root / "index.html").write_text(page, encoding="utf-8")
print(f"OK {len(cards)} cards -> index.html")
