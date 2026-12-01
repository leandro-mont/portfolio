# Gera o currículo em PDF (PT e EN) a partir dos .md do site. Rodar depois do build.py.
import os, re, markdown, subprocess, json, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); SITE = os.path.join(HERE, "..", "site")
JOBS = [("curriculo.md", "curriculo-leandro-monteiro.pdf", "pt-BR"), ("en/resume.md", "en/resume-leandro-monteiro.pdf", "en")]
CSS = """@import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&display=swap');
@page{size:A4;margin:16mm 16mm 14mm}
body{font-family:Quicksand,sans-serif;color:#2b2840;font-size:10.2pt;line-height:1.5;margin:0}
h1{font-size:21pt;font-weight:600;margin:0 0 4pt;color:#1d1a33}
h1+blockquote{margin:0 0 10pt;padding:0;border:0;color:#5d5878;font-size:10.5pt}
blockquote p{margin:0}
h2{font-size:12pt;font-weight:700;color:#6a62c9;margin:14pt 0 5pt;padding-bottom:3pt;border-bottom:1.5px solid #e2ddf7;break-after:avoid}
ul{margin:0;padding-left:15pt} li{margin:0 0 3pt} li::marker{color:#827cd2}
p{margin:0 0 5pt} a{color:#5a52c0;text-decoration:none} strong{font-weight:700;color:#1d1a33}
li,p{break-inside:avoid}"""
def link(m):
    u = m.group(1); return f' <a href="{u}">{u.replace("https://","")}</a>'
for src, dst, lang in JOBS:
    md = open(os.path.join(SITE, src), encoding="utf-8").read()
    md = re.sub(r' \[(https?://[^\]]+)\]', lambda m: f' [{m.group(1).replace("https://","")}]({m.group(1)})', md)
    md = re.sub(r'(?<![(\[])(https?://[^\s)\]]+)', r'<\1>', md)
    html = markdown.markdown(md)
    doc = f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>Leandro Monteiro</title><style>{CSS}</style></head><body>{html}</body></html>'
    tmp = os.path.join(tempfile.gettempdir(), "cv.html"); open(tmp, "w", encoding="utf-8").write(doc)
    out = os.path.abspath(os.path.join(SITE, dst))
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{tmp}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:{json.dumps(out)},format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
    subprocess.run(["node", "-e", js], check=True)
    print("ok", dst, os.path.getsize(out))
