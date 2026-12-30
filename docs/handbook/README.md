# 血液腫瘤重點筆記（handbook）

網址：https://cxrfile39-cell.github.io/hemaonco/handbook/

## 檔案
- `content.py`：人工整理的內容（章節 `chap(id, 名稱, 說明, secs)`）。**只改這裡加內容。**
- `refs.json`：書目，鍵為 PMID。`{"t": 標題, "s": "第一作者 et al. 期刊縮寫 年;卷:頁", "doi": "", "pmc": "", "lv": "全文" 或 "摘要"}`。
- `auto_guidelines.json`：每週一 GitHub Actions 由 `scripts/auto_guides.py` 自動產生（每週新指引章），**不要手改**。
- `auto_skipped.json`：每週排程評估過但不收錄的 PMID 與原因 `{pmid: reason}`。
- `PLAN.md`：分批補完的計畫與完成紀錄。
- `build.py`：產生 `index.html` 與 `HANDBOOK.md`。只可改 `UPDATED` 日期，不要改程式邏輯。
- `template.html`：頁面樣板，不要改。

## 條目格式
- 一般條目：`("Sentence one. Sentence two.", "PMID1 | PMID2")`，來源以 `|` 逐句分組，組數必須等於句數；整條只有一組來源時，每句共用。
- 表格：`T(["欄1","欄2"], [[...],[...]], "PMID PMID", "說明")`。
- `build.py` 以「句點＋空白＋大寫字母或數字」切句，縮寫 e.g.、vs.、et al. 不會切。一句內用分號連接，不要在不想切的地方放「. 」。

## 撰寫規則
- 英文書寫，章名中英並列。用自己的話濃縮，不照抄原句（不得連續抄 15 個字以上）。
- 每一句都要有來源，而且來源內容（摘要或全文）必須實際讀過並直接支持該句。數字、單位、適用族群必須與原文一致；不憑記憶補充。
- 只寫摘要或全文實際寫出的具體結論。沒有摘要或摘要沒有具體建議的文件不寫。
- 新文件取代或牴觸現有條目時，改寫該條並換來源，不要兩種說法並存。盡量不要改無關條目的文字（讀者的勾選紀錄依條目內容辨識）。
- 不再被使用的來源要從 `refs.json` 刪除，否則 build 會停止。
- 改完執行 `python3 docs/handbook/build.py`，必須成功；刪除 `docs/handbook/__pycache__`。

## 更新紀錄
- 2026-12-30 第 1–9 批完成（37 章、342 條）；加入每週新指引自動收錄章。
- 2026-12-30 第 10 批：少見血液腫瘤 I（新增 rlym 章；mds、mpn 章各加一節），新增 43 條、18 筆來源。
