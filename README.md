# 學習角落研究所好物清單（GitHub Pages 版）

- `cards.json` 是唯一資料來源；`index.html` 由 `build.py` 產生，不要手改 index.html。
- 圖片在本地 `images/<卡號>.jpg`（先核賣場主圖同款）；build.py 把圖縮至寬 600、品質 70 後 base64 內嵌進 index.html 成單檔（push-files 只吃 UTF-8，不推 binary）。
- 每日加卡：新卡物件加進 cards.json（no/name/price/image/link/as_of）→ 跑 `python3 build.py`（逐卡核連結格式、圖檔存在、卡號不重複）→ 推 cards.json、index.html、build.py、README.md 到 repo `study-corner-tw.github.io`。GitHub Pages 自動更新，不用 Chen 按 Share 同步。
- 整卡點擊直達分潤連結；頁尾無揭露段（Chen 2026-12-19 下令拿掉）。
- image 為 null 的卡顯示 No. 佔位圖，待補主圖（2026-12-31：02 竹製抽屜櫃、03 KINYO 夾燈賣場主圖網址 404 待補）。
