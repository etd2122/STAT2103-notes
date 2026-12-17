#!/usr/bin/env python3
"""Make the two printable PDFs for PE3 from data/site.js (run build.py first; needs Playwright and Chrome).

    python3 build/print_pdfs.py
"""
import html, json, os, re
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = open(os.path.join(ROOT, "data", "site.js"), encoding="utf-8").read()
site = json.loads(src[src.index("window.SITE = ") + 14:].rstrip().rstrip(";"))
pe3 = next(p for p in site["practice"] if p["id"] == "PE3")
BASE = f'<!DOCTYPE html><meta charset="utf-8"><base href="file://{ROOT}/">'

# ---- blank practice
SPACE = {"7(a)": 64, "7(b)": 60, "3(a)": 30, "6(b)": 46}
q = []
for s in pe3["sections"]:
    q.append(f'<h2>{html.escape(s["title"])}</h2>')
    for b in s["boxes"]:
        part = re.match(r"\d+\(\w\)", b["title"]).group(0)
        code = f'<pre>{html.escape(re.sub(r"(?m)^#> ?", "", b["code"]))}</pre>' if b["code"] else ""
        q.append(f'<div class="q"><p><b>{part}</b> {b["question"]}</p>{code}<div style="height:{SPACE.get(part, 38)}mm"></div></div>')
blank = BASE + """<style>@page{size:letter;margin:17mm 18mm}body{font:11pt/1.42 Inter,sans-serif;color:#111;margin:0}
h1{font-size:17pt;margin:0 0 2mm}h2{font-size:13pt;margin:5mm 0 2mm;border-bottom:1px solid #999;padding-bottom:1mm;break-after:avoid}
.q{break-inside:avoid;margin-bottom:2mm}.q p{margin:0 0 2mm}pre{font:9.3pt/1.4 "DejaVu Sans Mono",monospace;background:#f3f4f7;padding:2.5mm 3mm;margin:0 0 2mm}
img{display:block;max-width:100%;max-height:84mm;margin:3mm auto 0}a{color:inherit;text-decoration:none}.lead{margin:0;color:#333}</style>
<h1>STAT 2103 · Model fit, tests and outliers</h1><p class="lead">Harder practice in the style of Section 3. Written for the study site from the L11–L22 notes, not by the professor. All data are made up. Answers: etd2122.github.io/STAT2103-notes/#PE3</p>""" + "".join(q)

# ---- two-sided cheat sheet (same tables as the page intro)
intro = re.sub(r"<p><a [^>]*which-test-cheat-sheet.*?</p>", "", pe3["intro"], flags=re.S)
intro = re.sub(r"<h2([^>]*)>(Logistic regression: how)", r"""<h2\1 style="break-before:page;font-size:13pt">\2""", intro)  # back page
front, back = intro.split("<h2", intro.count("<h2"))[:-1], intro.split("<h2")[-1]
intro = "<h2".join(front) + '<div class="back"><h2' + back + "</div>"
sheet = BASE + """<style>@page{size:letter;margin:9mm 10mm}body{font:8.3pt/1.25 Inter,sans-serif;color:#111;margin:0}h1{font-size:13pt;margin:0 0 1mm}
h2{font-size:10.5pt;margin:2mm 0 .8mm}table{border-collapse:collapse;width:100%}th,td{border:.6px solid #999;padding:.55mm 1.4mm;text-align:left;vertical-align:top}
th{background:#e9edf5}code{font:7.3pt "DejaVu Sans Mono",monospace}.box{border:1px solid #1d5fae;border-radius:1.5mm;padding:1mm 2.5mm;margin:2mm 0}.box p{margin:1mm 0}.box-k{display:none}.box-t{font-weight:700}
.back{font-size:10.5pt;line-height:1.45;break-before:page}.back table{margin:0 0 4mm}.back td,.back th{padding:1.4mm 2mm}.back li{margin:1mm 0}
math[display=block]{margin:1mm 0}</style><h1>STAT 2103 · Which test, what it does, what breaks it</h1>""" + intro
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=os.environ.get("CHROME", "/usr/bin/google-chrome"), args=["--no-sandbox"])
    for name, doc in (("exam2-harder-practice", blank), ("which-test-cheat-sheet", sheet)):
        tmp = os.path.join(ROOT, "build", f".{name}.html"); open(tmp, "w", encoding="utf-8").write(doc)
        pg = b.new_page(); pg.goto("file://" + tmp); pg.wait_for_timeout(500)
        pg.pdf(path=os.path.join(ROOT, "assignments", name + ".pdf"), prefer_css_page_size=True, print_background=True); os.remove(tmp)
    b.close()
