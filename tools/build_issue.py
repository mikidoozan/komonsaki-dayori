#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""顧問先だより: 号データ(issue_data.py)から HTML / Markdown / PDF を生成する。

使い方:
  python3 tools/build_issue.py --office "山田社会保険労務士事務所" --contact "TEL 03-xxxx-xxxx / info@example.jp" --outdir out
  オプション: --no-memo (社労士向け確認メモを出力しない) --no-badge (サンプル表示を消す) --no-pdf
PDF生成には Google Chrome(headless) が必要です。
"""
import argparse, html, os, shutil, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
import issue_data as D

e = html.escape
STATUS = {"confirmed": ("確認済", "ok"), "partial": ("一部要確認", "warn")}

CSS = """
@page { size: A4; margin: 14mm 14mm 16mm 14mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans CJK JP','Hiragino Sans','Yu Gothic',Meiryo,sans-serif; color:#1f2a37; line-height:1.75; font-size:10.5pt; margin:0; background:#fff; }
.wrap { max-width: 820px; margin: 0 auto; padding: 24px 20px; }
header.masthead { border-bottom: 4px solid #0f4c81; padding-bottom: 10px; margin-bottom: 16px; position:relative; }
.office { font-size: 12pt; color:#0f4c81; font-weight:700; letter-spacing:.03em; }
h1 { font-size: 24pt; margin: 2px 0 0; line-height:1.3; }
h1 small { font-size: 13pt; color:#475569; font-weight:500; margin-left:.5em; }
.asof { color:#64748b; font-size:9pt; margin-top:4px; }
.badge { position:absolute; right:0; top:0; background:#fff4e5; color:#b45309; border:1px solid #f59e0b; border-radius:4px; font-size:8.5pt; padding:2px 8px; font-weight:700; }
.box { background:#f0f6fc; border-left:5px solid #0f4c81; padding:10px 16px; margin:12px 0 18px; border-radius:4px; }
.box h2 { margin:0 0 4px; font-size:12pt; color:#0f4c81; }
.box ol { margin:4px 0 2px 1.2em; padding:0; }
h2.sec { font-size: 13pt; border-bottom:1px solid #cbd5e1; padding-bottom:3px; margin:22px 0 8px; color:#0f4c81;}
table.cal { width:100%; border-collapse: collapse; font-size:9.5pt; }
table.cal th, table.cal td { border:1px solid #d6dde6; padding:5px 8px; vertical-align:top; }
table.cal th { background:#eef2f7; text-align:left; white-space:nowrap; }
td.when { white-space:nowrap; font-weight:700; width:9.5em; }
article.item { border:1px solid #d6dde6; border-radius:8px; padding:12px 16px 10px; margin:12px 0; }
article.item h3 { break-after: avoid; }
.todo, .src, table.cal tr { break-inside: avoid; }
h2.sec { break-after: avoid; }
article.item h3 { font-size:13pt; margin:4px 0 4px; line-height:1.45; }
.no { display:inline-block; background:#0f4c81; color:#fff; border-radius:50%; width:1.7em; height:1.7em; text-align:center; line-height:1.7em; font-size:10pt; margin-right:.4em; }
.tag { display:inline-block; font-size:8.5pt; background:#e8f0fe; color:#1d4ed8; border-radius:4px; padding:1px 8px; font-weight:700; }
.lead { color:#334155; margin:2px 0 6px; font-weight:500; }
h4 { margin:8px 0 2px; font-size:10pt; color:#0f4c81; }
ul { margin: 2px 0 4px 1.3em; padding:0; }
li { margin: 2px 0; }
.todo { background:#f7faf5; border:1px solid #cfe3c8; border-radius:6px; padding:4px 12px 6px; margin-top:6px; }
.todo h4 { color:#2f6b1f; margin-top:4px; }
.note { font-size:9pt; color:#64748b; margin:4px 0; }
.src { font-size:8.5pt; color:#475569; margin-top:6px; border-top:1px dashed #cbd5e1; padding-top:4px; }
.src a { color:#1d4ed8; word-break: break-all; }
.src ul { margin-left:1.1em; }
.disc { font-size:8.5pt; color:#64748b; border-top:1px solid #cbd5e1; margin-top:20px; padding-top:8px; }
.foot { font-size:9.5pt; margin-top:10px; color:#0f4c81; font-weight:700;}
section.memo { page-break-before: always; border:2px dashed #b45309; border-radius:8px; padding:10px 16px; margin-top:24px; background:#fffaf0; }
section.memo h2 { color:#b45309; font-size:13pt; margin:0 0 4px; }
table.memo { width:100%; border-collapse:collapse; font-size:8.8pt; margin-top:6px; }
table.memo th, table.memo td { border:1px solid #e5d3b0; padding:4px 6px; vertical-align:top; }
table.memo th { background:#fdf0d5; }
table.memo td:nth-child(2) { white-space:nowrap; width:5.5em; }
table.memo td:nth-child(1) { width:30%; }
.ok { color:#15803d; font-weight:700; } .warn { color:#b45309; font-weight:700; }
@media print { .wrap { padding:0; } a { color:#1d4ed8; text-decoration:none; } }
"""

def sources_html(srcs):
    return "<div class='src'>出典(公的機関の原文):<ul>" + "".join(
        f"<li>{e(t)}<br><a href='{e(u)}'>{e(u)}</a></li>" for t, u in srcs) + "</ul></div>"

def build_html(office, contact, memo, badge):
    p = []
    p.append(f"<!doctype html><html lang='ja'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
             f"<title>{e(office)} 顧問先だより {e(D.ISSUE_LABEL)}</title><style>{CSS}</style></head><body><div class='wrap'>")
    p.append("<header class='masthead'>" + ("<span class='badge'>サンプル号</span>" if badge else "") +
             f"<div class='office'>{e(office)}</div><h1>顧問先だより<small>{e(D.ISSUE_LABEL)}</small></h1>"
             f"<div class='asof'>情報の確認日: {e(D.AS_OF)}(各項目の出典は公的機関の原文です)</div></header>")
    p.append("<div class='box'><h2>今月のポイント</h2><ol>" + "".join(f"<li>{e(s)}</li>" for s in D.SUMMARY) + "</ol></div>")
    p.append("<h2 class='sec'>これからのカレンダー</h2><table class='cal'><tr><th>時期</th><th>内容</th><th>詳細</th></tr>")
    for w, c, n in D.CALENDAR:
        p.append(f"<tr><td class='when'>{e(w)}</td><td>{e(c)}</td><td>項目{e(str(n))}</td></tr>")
    p.append("</table>")
    p.append("<h2 class='sec'>項目別の解説</h2>")
    for it in D.ITEMS:
        p.append("<article class='item'>"
                 f"<span class='tag'>{e(it['tag'])}</span><h3><span class='no'>{it['no']}</span>{e(it['title'])}</h3>"
                 f"<div class='lead'>{e(it['lead'])}</div><h4>ポイント</h4><ul>" + "".join(f"<li>{e(x)}</li>" for x in it['points']) + "</ul>"
                 "<div class='todo'><h4>貴社でやっておくこと</h4><ul>" + "".join(f"<li>{e(x)}</li>" for x in it['todo']) + "</ul></div>"
                 + (f"<div class='note'>※ {e(it['note'])}</div>" if it['note'] else "")
                 + sources_html(it['sources']) + "</article>")
    p.append("<h2 class='sec'>今後の動き(まだ決まっていないこと)</h2>")
    for w in D.WATCH:
        p.append(f"<article class='item'><h3>{e(w['title'])}</h3><div>{e(w['body'])}</div>{sources_html(w['sources'])}</article>")
    p.append(f"<div class='foot'>{e(office)}" + (f" ／ {e(contact)}" if contact else "") + "</div>")
    p.append(f"<div class='disc'>{e(D.DISCLAIMER)}</div>")
    if memo:
        p.append("<section class='memo'><h2>【社労士向け・顧問先には送らないでください】確認メモ</h2>"
                 "<div class='note'>このページは配信前の確認用です。各項目をどこまで一次情報で確認したか、不確実な点を記録しています。--no-memo で出力から除外できます。</div>"
                 "<table class='memo'><tr><th>項目</th><th>確認状況</th><th>確認内容・不確実な点</th></tr>")
        for it in D.ITEMS + [dict(no='W', title=w['title'], status='partial', memo=w['memo']) for w in D.WATCH]:
            lab, cls = STATUS[it['status']]
            p.append(f"<tr><td>{e(str(it['no']))}. {e(it['title'])}</td><td class='{cls}'>{lab}</td><td>{e(it['memo'])}</td></tr>")
        p.append("</table><h4>全体の注意</h4><ul>"
                 "<li>確認日はすべて2026年12月7日(JST)。配信日までに改正・公表があった場合は、各出典URLで最新情報をご確認ください。</li>"
                 "<li>顧問先向けの文言は一般的な説明です。個別の事案に当てはまるかの判断・税務の判断は、先生ご自身(または税理士)の確認を経てください。</li>"
                 "<li>自動下書きは、公的機関の原文(厚労省・e-Gov・日本年金機構・国税庁・消費者庁・協会けんぽ)にあたって作成しています。引用していない民間記事は根拠として使っていません。</li>"
                 "</ul></section>")
    p.append("</div></body></html>")
    return "\n".join(p)

def build_md(office, contact, memo, badge):
    m = [f"# {office}　顧問先だより　{D.ISSUE_LABEL}" + ("（サンプル号）" if badge else ""), "", f"_情報の確認日: {D.AS_OF}（各項目の出典は公的機関の原文です）_", "", "## 今月のポイント", ""]
    m += [f"{i}. {s}" for i, s in enumerate(D.SUMMARY, 1)]
    m += ["", "## これからのカレンダー", "", "| 時期 | 内容 | 詳細 |", "|---|---|---|"]
    m += [f"| {w} | {c} | 項目{n} |" for w, c, n in D.CALENDAR]
    m += ["", "## 項目別の解説", ""]
    for it in D.ITEMS:
        m += [f"### {it['no']}. {it['title']}", "", f"`{it['tag']}`", "", it['lead'], "", "**ポイント**", ""]
        m += [f"- {x}" for x in it['points']]
        m += ["", "**貴社でやっておくこと**", ""] + [f"- [ ] {x}" for x in it['todo']]
        if it['note']: m += ["", f"> ※ {it['note']}"]
        m += ["", "出典:", ""] + [f"- {t} <{u}>" for t, u in it['sources']] + [""]
    m += ["## 今後の動き（まだ決まっていないこと）", ""]
    for w in D.WATCH:
        m += [f"### {w['title']}", "", w['body'], "", "出典:", ""] + [f"- {t} <{u}>" for t, u in w['sources']] + [""]
    m += ["---", f"{office}" + (f" ／ {contact}" if contact else ""), "", f"> {D.DISCLAIMER}", ""]
    if memo:
        m += ["", "---", "", "## 【社労士向け・顧問先には送らないでください】確認メモ", "", "| 項目 | 確認状況 | 確認内容・不確実な点 |", "|---|---|---|"]
        for it in D.ITEMS + [dict(no='W', title=w['title'], status='partial', memo=w['memo']) for w in D.WATCH]:
            m.append(f"| {it['no']}. {it['title']} | {STATUS[it['status']][0]} | {it['memo']} |")
        m += ["", "- 確認日はすべて2026年12月7日(JST)。配信日までに改正・公表があった場合は、各出典URLで最新情報を確認してください。", "- 個別事案への当てはまり・税務の判断は、先生ご自身（または税理士）の確認を経てください。", ""]
    return "\n".join(m)

def to_pdf(html_path, pdf_path):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        print("Chrome not found; skip PDF"); return False
    subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf_path}", "file://" + os.path.abspath(html_path)], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--office", default="◯◯社会保険労務士事務所")
    ap.add_argument("--contact", default="")
    ap.add_argument("--outdir", default="out")
    ap.add_argument("--basename", default="komonsaki-dayori-2026-12")
    ap.add_argument("--no-memo", action="store_true"); ap.add_argument("--no-badge", action="store_true"); ap.add_argument("--no-pdf", action="store_true")
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    memo, badge = not a.no_memo, not a.no_badge
    hp = os.path.join(a.outdir, a.basename + ".html")
    open(hp, "w", encoding="utf-8").write(build_html(a.office, a.contact, memo, badge))
    open(os.path.join(a.outdir, a.basename + ".md"), "w", encoding="utf-8").write(build_md(a.office, a.contact, memo, badge))
    if not a.no_pdf: to_pdf(hp, os.path.join(a.outdir, a.basename + ".pdf"))
    print("built", a.outdir)

if __name__ == "__main__":
    main()
