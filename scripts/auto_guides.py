#!/usr/bin/env python3
"""每週自動收錄：從 docs/data/issues/*.json 挑出 ASCO／ASH 分類裡的指引與共識，
寫入 docs/handbook/auto_guidelines.json，供 docs/handbook/build.py 放進重點筆記的「每週新指引」章。
判斷規則與首頁「本週焦點」相同：PubMed 文章類型是 Guideline／Consensus，或標題明確是指引、共識、建議。
只保留最近 KEEP 期，避免章節無限變長。"""
import glob, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")
OUT = os.path.join(DOCS, "handbook", "auto_guidelines.json")
KEEP = 8  # 最近 8 期（約兩個月）

NOT_START = re.compile(r"^(erratum|errata|correction|publisher correction|author correction|corrigendum|retraction|reply|response|comment on|in reply|re:)\b")
NOT_ANY = re.compile(r"systematic review|meta-analy|randomi[sz]ed|\btrial\b|cohort|retrospective|deep learning|machine learning|chatbot|artificial intelligence")
NOT_CTX = re.compile(r"\b(adherence|concordan\w*|uptake|compliance|implementation of|deviation\w*|awareness|knowledge|discordan\w*)\b[^.]{0,50}\bguideline|guideline-(recommended|concordant|directed|based|discordant)|consensus-(trained|based|derived)")
CITE = re.compile(r"^[\w'\-]+ [a-z]{1,3}, [\w'\-]+ [a-z]{1,3},")  # 標題其實是一筆引用（多為勘誤），如 "Zwaan CM, Tasian SK, ..."
YES = re.compile(r"\bguidelines?\b|\bposition (paper|statement)\b|\brecommendations?\b|\bconsensus (statement|recommendation|guideline|guidance|report|conference|criteria|paper|definition)s?\b|\b(expert|international|delphi|panel)\b[^.]{0,40}\bconsensus\b|\bconsensus\b[^.]{0,30}\b(of|from) (the )?(expert|international|working|task)")


def is_guide(a):
    tags = a.get("tags") or []
    t = str(a.get("title") or "").lower().strip()
    if NOT_START.search(t) or CITE.search(t):
        return False
    if a.get("gl") is True or (a.get("gl") is None and any(x in ("Guideline", "Consensus") for x in tags)):
        return True
    if any(x in ("Editorial", "Comment", "Letter") for x in tags):
        return False
    if NOT_ANY.search(t) or NOT_CTX.search(t):
        return False
    return bool(YES.search(t))


def main():
    cfg = json.load(open(os.path.join(DOCS, "panels.json"), encoding="utf-8"))
    pname = {p["id"]: (p.get("set", ""), p["name"]) for p in cfg["panels"]}
    files = sorted(glob.glob(os.path.join(DOCS, "data", "issues", "*.json")), reverse=True)[:KEEP]
    weeks = []
    for f in files:
        iss = json.load(open(f, encoding="utf-8"))
        arts, cats = iss.get("articles", {}), {}
        for pid, ids in iss.get("panels", {}).items():
            if pid not in pname:      # 只收 ASCO／ASH 分類，自訂關鍵字不收
                continue
            for i in ids:
                cats.setdefault(i, []).append(pname[pid])
        items = []
        for pmid, cl in cats.items():
            a = arts.get(pmid)
            if not a or not a.get("title") or not is_guide(a):
                continue
            items.append({"pmid": pmid, "title": a["title"].strip(), "journal": a.get("journal", ""),
                          "date": a.get("date", ""), "author": a.get("author", ""), "doi": a.get("doi", ""),
                          "cats": sorted({f"{s.upper()} · {n}" for s, n in cl})})
        items.sort(key=lambda x: (x["date"], x["pmid"]), reverse=True)
        weeks.append({"issue": iss["issue"], "start": iss.get("start", ""), "end": iss.get("end", ""), "items": items})
    out = {"updated": weeks[0]["issue"] if weeks else "", "weeks": weeks}
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
    print(f"auto guidelines: {sum(len(w['items']) for w in weeks)} items in {len(weeks)} issues")


if __name__ == "__main__":
    main()
