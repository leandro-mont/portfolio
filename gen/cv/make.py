# Gera currículo (PT/EN) e cover letter (PT/EN) em PDF no modelo do Figma do Leandro.
# Uso: python3 make.py            -> currículos em site/ e cover letters modelo em portfolio/cartas/
#      python3 make.py carta en "Company" "Role" "mission..." "inspired by..."  (ver fill_letter)
import os, re, sys, json, base64, subprocess, tempfile, html
from data import CV, CL, EMAIL, SITE, LINKEDIN, PHONE_PRIVATE
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
def b64(p): return base64.b64encode(open(os.path.join(HERE, p), "rb").read()).decode()
def qr_black(lang):  # QR preto (pedido do Leandro em 02/12)
    svg = open(os.path.join(HERE, "qr-" + lang + ".svg"), encoding="utf-8").read().replace("#490e6c", "#000")
    return base64.b64encode(svg.encode()).decode()
def icon(k): return open(os.path.join(HERE, "icons", k + ".svg")).read()
E = html.escape
FONTS = "<link href='https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600&family=Roboto:wght@400;500;700&display=swap' rel='stylesheet'>"
BASE = """
*{box-sizing:border-box} html,body{margin:0}
body{font-family:Roboto,sans-serif;color:#494949;background:#fff;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.dots{background-image:radial-gradient(#e6e3ea 1.6px,transparent 1.7px);background-size:51px 51px;background-position:20px 20px}
h2{font-family:Quicksand,sans-serif;font-weight:400;color:#490e6c;font-size:30px;line-height:38px;margin:0 0 14px}
"""
CSS_CV = BASE + """
@page{size:A4;margin:12mm 0}
.wrap{display:flex;gap:80px;padding:0 80px}
aside{width:420px;flex:none;background:rgba(246,246,247,.92);border-radius:16px;padding:30px 32px 4px;box-decoration-break:clone;-webkit-box-decoration-break:clone;align-self:stretch}
main{width:780px;flex:none}
.private .photo{width:150px} .private aside section{margin-bottom:16px}
.photo{width:200px;display:block;margin:0 auto 18px}
.who{margin:0 0 16px} .who h1{font-family:Quicksand,sans-serif;font-weight:500;font-size:38px;line-height:46px;color:#490e6c;margin:0} .who p{font-size:20px;line-height:30px;margin:6px 0 0!important;color:#494949}
aside section{margin-bottom:22px;break-inside:avoid} aside section:last-child{margin-bottom:0} aside p{font-size:20px;line-height:34px;margin:0 0 12px}
.name{font-size:20px;line-height:34px;margin:0!important}
.spec{display:flex;align-items:center;gap:14px;background:#ececee;border-radius:14px;padding:2px 14px;margin-bottom:8px;font-size:20px;color:#494949;break-inside:avoid}
.spec svg{width:38px;height:38px;flex:none;color:#494949}
.ct{display:flex;gap:14px;align-items:center} .ct-rows{flex:1;min-width:0} .ct-r{display:flex;align-items:center;gap:10px;color:#494949;text-decoration:none;font-size:18px;line-height:32px;white-space:nowrap} .ct-r img{width:30px;height:30px;flex:none}
.qr{flex:none;width:96px;text-align:center;color:#6a3fa0;text-decoration:none;font-size:13px;line-height:16px} .qr img{width:96px;height:96px;display:block;image-rendering:pixelated}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chip{background:#ececee;border-radius:100px;padding:6px 14px;font-size:17px;line-height:22px}
.chip.more{background:#e2dfe6}
.lang{font-size:20px;line-height:34px} .lang b{font-weight:500;color:#2c2c2c}
.title{display:flex;align-items:center;gap:16px;margin:0 0 18px} .title svg{width:44px;height:44px;color:#494949} .title h2{margin:0;font-size:40px;line-height:50px}
.tl{margin-left:19px;padding-left:42px}
.job:after{content:"";position:absolute;left:-42px;top:30px;bottom:-20px;width:2px;background:#ececee}
.job:last-child:after{display:none}
.job{position:relative;margin-bottom:20px;break-inside:avoid-page}
.job:before{content:"";position:absolute;left:-54px;top:4px;width:26px;height:26px;border-radius:50%;background:#e3dcec}
.job h3{font-size:20px;line-height:32px;margin:0 0 6px;font-weight:500;color:#2c2c2c}
.job h3 span{font-weight:400;color:#6b6b6b} .job h3 a.case{font-weight:500;color:transparent;text-decoration:none;font-size:18px;margin-left:6px}
.job p{font-size:20px;line-height:32px;margin:0 0 4px}
.job ul{margin:0;padding-left:28px} .job li{font-size:20px;line-height:32px;margin:0} .job li::marker{color:#494949}
.edu{margin-bottom:14px;break-inside:avoid} .edu b{display:block;font-weight:500;color:#2c2c2c;font-size:20px;line-height:32px} .edu span{font-size:20px;line-height:30px;color:#6b6b6b}
/* letra voltou ao tamanho original (02/12) */
@page{size:A4;margin:8mm 0}
.wrap{gap:56px;padding:0 56px} main{width:828px}
aside p,.name,.lang,.spec,.job h3,.job p,.job li,.edu b,.edu span{font-size:20px;line-height:32px}
.job h3 a.case{font-size:18px;white-space:nowrap} .ct-r{font-size:18px} .chip{font-size:17px} .who p{font-size:20px}
.top{margin-bottom:28px} .top h1{font-family:Quicksand,sans-serif;font-weight:500;font-size:44px;line-height:52px;color:#490e6c;margin:0} .top div{font-family:Quicksand,sans-serif;font-size:24px;line-height:34px;color:#5b5b5b;margin-top:4px}
/* barra esquerda refeita (02/12): foto grande, mais respiro, contato enxuto */
aside{padding:32px 34px 6px}
.who{margin:0 0 4px;text-align:left} .who h1{font-size:40px;line-height:48px} .who p{margin:4px 0 0!important}
.photo,.private .photo{width:264px;margin:30px auto 14px;position:relative;left:-19px} /* photo-site.webp = mesma colagem do About do site; left centraliza o blob, não os rabiscos */

aside section,.private aside section{margin-bottom:22px}
aside h2{font-size:28px;line-height:36px;margin:0 0 8px}
.name.ico{display:flex;align-items:flex-start;gap:12px} .name.ico img{width:30px;height:30px;flex:none;margin-top:1px}
.ct{gap:20px} .qr{width:112px} .qr img{width:112px;height:112px}
.ct-rows{display:flex;flex-direction:column;gap:2px} .ct-r{gap:12px;font-size:19px!important}
aside p,.name,.lang,.who p{line-height:30px}
.spec{padding:8px 14px;margin-bottom:8px}
/* 07/12: página sem faixa branca no fim: margem do PDF 0, respiro dentro do body e coluna até o pé da página */
@page{size:A4;margin:0} body{padding:44px 0} .wrap{min-height:1944px}
"""
def cv_html(d, private=False):
    h = d["h"]
    PH = PHONE_PRIVATE['pt' if d['lang'].startswith('pt') else 'en']
    phone_row = (f'<span class="ct-r">' + (f'<span style="color:#e5322d">{E(PH)}</span>' if PH.startswith("{") else E(PH)) + '</span>') if private else ""
    spec = "".join(f'<div class="spec">{icon(k)}<span>{E(t)}</span></div>' for k, t in d["spec"])
    chips = "".join(f'<span class="chip">{E(c)}</span>' for c in d["know"]) + f'<span class="chip more">{E(d["more"])}</span>'
    langs = "".join(f'<div class="lang"><b>{E(a)}</b> - {E(b)}</div>' for a, b in d["langs"])
    from data import CASE_URL
    def caselink(slug):
        if not slug: return ""
        u = CASE_URL.format(lang="" if d["lang"].startswith("pt") else "en/", slug=slug)
        return f' <a class="case" href="{u}">{E(d.get("case_lbl","case"))} ↗</a>'
    jobs = "".join(f'''<div class="job"><h3>{E(co)} - {E(role)} <span>({E(per)})</span>{caselink(j[5] if len(j)>5 else None)}</h3><p>{E(intro)}</p>{"<ul>" + "".join(f"<li>{E(x)}</li>" for x in bl) + "</ul>" if bl else ""}</div>''' for j in d["exp"] for co, role, per, intro, bl in [j[:5]])
    edu = "".join(f'<div class="edu"><b>{E(a)}</b><span>{E(b)}</span></div>' for a, b in d["edu"])
    return f'''<!doctype html><html lang="{d["lang"]}"><head><meta charset="utf-8"><title>{E(d["name"])} - {E(d["title"])}</title><meta name="author" content="Leandro Monteiro"><meta name="keywords" content="{E(", ".join(d["know"]))}">{FONTS}<style>{CSS_CV}</style></head>
<body class="dots{' private' if private else ''}"><div class="wrap">
<aside>
 <div class="who"><h1>{E(d["name"])}</h1><p>{E(d["title"])}</p></div>
 <img class="photo" src="data:image/webp;base64,{b64('photo-site.webp')}" alt="">
 <section><h2>{h["info"]}</h2><p class="name">{E(d["fullname"])}</p><p class="name">{E(d["location"])}</p></section>
 <section><h2>{h["contact"]}</h2><div class="ct"><a class="qr" href="{d["contact_url"]}"><img src="data:image/svg+xml;base64,{qr_black(d["lang"][:2])}" alt="QR code"></a><div class="ct-rows">
   <a class="ct-r" href="https://{SITE}">{SITE}</a>
   <a class="ct-r" href="mailto:{EMAIL}">{EMAIL}</a>
   <a class="ct-r" href="https://www.{LINKEDIN}">{LINKEDIN.replace("linkedin.com/in/", "in/")}</a>
   {phone_row}
  </div></div></section>
 <section><h2>{h["about"]}</h2>{"".join(f"<p>{E(p)}</p>" for p in d["about"])}</section>
 <section><h2>{h["spec"]}</h2>{spec}</section>
 <section><h2>{h["know"]}</h2><div class="chips">{chips}</div></section>
 <section><h2>{h["langs"]}</h2>{langs}</section>
</aside>
<main>
 <div class="title">{icon("hour")}<h2>{h["exp"]}</h2></div>
 <div class="tl">{jobs}</div>
 <div class="title" style="margin-top:26px">{icon("edu")}<h2>{h["edu"]}</h2></div>
 {edu}
</main></div></body></html>'''

CSS_CL = BASE + """
@page{size:A4;margin:0}
.page{padding:64px 80px 80px}
.head{background:#f7f7f8;border-radius:16px;padding:40px 32px;margin-bottom:56px}
.head h1{font-family:Quicksand,sans-serif;font-weight:400;font-size:40px;line-height:48px;color:#490e6c;margin:0}
.head .sub{font-family:Quicksand,sans-serif;font-size:30px;line-height:40px;color:#5b5b5b;margin:8px 0 28px}
.contacts{display:flex;gap:36px;font-size:18px;color:#494949}
.contacts span{display:flex;align-items:center;gap:12px} .contacts svg{width:26px;height:26px;color:#5a2d82}
.body p,.body li{font-size:22px;line-height:44px;margin:0 0 28px}
.body ul{margin:0 0 28px;padding-left:34px} .body li{margin:0 0 12px}
.ph{color:#e5322d} b{font-weight:500;color:#2c2c2c}
.date{color:#e5322d;font-size:24px;margin-bottom:36px}
.sig{font-family:'Shadows Into Light',cursive;font-size:44px;color:#2c2c2c;margin:8px 0 0;line-height:56px}
"""
ICO_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M20 15.5a2 2 0 0 1-2 2H8l-4 3.5V5.5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2z"/><path d="M8.5 10.5h.01M12 10.5h.01M15.5 10.5h.01"/></svg>'
ICO_MAIL = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3.5 6 8.5 7 8.5-7"/></svg>'
ICO_WEB = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 11V5.5a1.5 1.5 0 0 1 3 0V10l5 1.2a2 2 0 0 1 1.5 2.3l-.8 4.2A3 3 0 0 1 14.8 20H11a3 3 0 0 1-2.4-1.2L5.5 14.6a1.5 1.5 0 0 1 2.3-1.9L9 14"/><path d="M6 6.5 4.5 5M15 6.5 16.5 5M10.5 2.5V1"/></svg>'
def md(s, fill=None):
    s = E(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    def ph(m):
        k = m.group(1)
        if fill and k in fill: return E(fill[k])
        return f'<span class="ph">{{{k}}}</span>'
    return re.sub(r"\{([^}]+)\}", ph, s)
SIG_PATH = os.path.join(ROOT, "cartas", "assinatura.png")  # assinatura real: fica só em project files, fora do repo público
def sig_html():
    if os.path.exists(SIG_PATH):
        return '<img class="sig" style="width:258px;mix-blend-mode:multiply;display:block;margin:4px 0 0" alt="" src="data:image/png;base64,' + base64.b64encode(open(SIG_PATH,"rb").read()).decode() + '">'
    return '<div class="sig">Leandro Monteiro</div>'
def cl_html(d, fill=None):
    SIG = sig_html()
    paras = "".join(f"<p>{md(p, fill)}</p>" for p in d["paras"])
    bl = "<ul>" + "".join(f"<li>{md(x, fill)}</li>" for x in d["bullets"]) + "</ul>"
    paras2 = "".join(f"<p>{md(p, fill)}</p>" for p in d["paras2"])
    return f'''<!doctype html><html lang="{d["lang"]}"><head><meta charset="utf-8"><title>Leandro Monteiro</title>{FONTS}<link href="https://fonts.googleapis.com/css2?family=Shadows+Into+Light&display=swap" rel="stylesheet"><style>{CSS_CL}</style></head>
<body class="dots"><div class="page">
<div class="head"><h1>Leandro de Oliveira Alves Monteiro</h1><div class="sub">{E(d["title"])}</div>
<div class="contacts"><span>{ICO_PHONE}{PHONE_PRIVATE['pt' if d['lang'].startswith('pt') else 'en']}</span><span>{ICO_MAIL}{EMAIL}</span><span>{ICO_WEB}{SITE}</span><span>{ICO_WEB}{LINKEDIN.replace('linkedin.com/in/','in/')}</span></div></div>
<div class="body"><div class="date" style="{'color:#494949' if fill and d['date'].strip('{}') in fill else ''}">{md(d["date"], fill)}</div>
<p>{md(d["greet"], fill)}</p>{paras}{bl}{paras2}
<p style="margin-bottom:0">{E(d["close"])}</p>{SIG}<p>Leandro Monteiro</p></div>
</div></body></html>'''

def pdf(doc, out, mm=12):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = os.path.join(tempfile.gettempdir(), "cvdoc.html"); open(tmp, "w", encoding="utf-8").write(doc)
    lbl = os.path.join(tempfile.gettempdir(), "cvcase.png")
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1440,height:2000}},deviceScaleFactor:4}});
await p.goto('file://{tmp}',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:{json.dumps(out)},format:'A4',scale:{794/1440:.4f},printBackground:true,preferCSSPageSize:false,margin:{{top:'{mm}mm',bottom:'{mm}mm',left:0,right:0}}}});
const a=await p.$('a.case');if(a){{await p.addStyleTag({{content:'a.case{{color:#6a3fa0!important}}'}});await a.screenshot({{path:{json.dumps(lbl)},omitBackground:true}});}}
await b.close();}})();"""
    if os.path.exists(lbl): os.remove(lbl)
    subprocess.run(["node", "-e", js], check=True)
    if os.path.exists(lbl): screen_links(out, lbl)
    print("ok", os.path.relpath(out, ROOT), os.path.getsize(out))

def screen_links(path, png):
    """Troca os links "ver case" por botões que aparecem na tela e não saem na impressão
    (flag Print desligada). O texto no HTML fica transparente: o espaço e o texto para ATS continuam."""
    import io, zlib
    from PIL import Image
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (NameObject as N, NumberObject as Num, ArrayObject as A, DictionaryObject as D,
                               StreamObject, TextStringObject as T, FloatObject as F)
    im = Image.open(png).convert("RGBA"); w, h = im.size
    r = PdfReader(path); wr = PdfWriter(clone_from=r)
    def img_obj():
        rgb = StreamObject(); rgb._data = zlib.compress(im.convert("RGB").tobytes())
        mask = StreamObject(); mask._data = zlib.compress(im.getchannel("A").tobytes())
        for so, cs in ((rgb, "/DeviceRGB"), (mask, "/DeviceGray")):
            so.update({N("/Type"): N("/XObject"), N("/Subtype"): N("/Image"), N("/Width"): Num(w), N("/Height"): Num(h),
                       N("/ColorSpace"): N(cs), N("/BitsPerComponent"): Num(8), N("/Filter"): N("/FlateDecode")})
        rgb[N("/SMask")] = wr._add_object(mask)
        return wr._add_object(rgb)
    xo = img_obj(); fields = A(); n = 0
    for page in wr.pages:
        annots = page.get("/Annots")
        if not annots: continue
        keep = A()
        for ref in annots:
            an = ref.get_object(); uri = an.get("/A", {}).get("/URI", "")
            if an.get("/Subtype") != "/Link" or "/cases/" not in str(uri): keep.append(ref); continue
            x0, y0, x1, y1 = [float(v) for v in an["/Rect"]]; bw, bh = x1 - x0, y1 - y0
            ap = StreamObject(); ap._data = f"q {bw:.3f} 0 0 {bh:.3f} 0 0 cm /Im0 Do Q".encode()
            ap.update({N("/Type"): N("/XObject"), N("/Subtype"): N("/Form"), N("/BBox"): A([F(0), F(0), F(bw), F(bh)]),
                       N("/Resources"): D({N("/XObject"): D({N("/Im0"): xo})})})
            n += 1
            wd = D({N("/Type"): N("/Annot"), N("/Subtype"): N("/Widget"), N("/FT"): N("/Btn"), N("/Ff"): Num(65536),
                    N("/T"): T(f"case{n}"), N("/Rect"): an["/Rect"], N("/F"): Num(0),  # 0 = visível na tela, não imprime
                    N("/AP"): D({N("/N"): wr._add_object(ap)}), N("/MK"): D(), N("/H"): N("/P"),
                    N("/A"): D({N("/S"): N("/URI"), N("/URI"): T(str(uri))}), N("/P"): page.indirect_reference})
            wref = wr._add_object(wd); keep.append(wref); fields.append(wref)
        page[N("/Annots")] = keep
    if n:
        wr._root_object[N("/AcroForm")] = D({N("/Fields"): fields, N("/NeedAppearances"): __import__("pypdf").generic.BooleanObject(False)})
    with open(path, "wb") as f: wr.write(f)

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "carta":
        lang = sys.argv[2]; fill = json.loads(sys.argv[3]); out = sys.argv[4]
        pdf(cl_html(CL[lang], fill), os.path.abspath(out)); sys.exit()
    public_only = "--public" in sys.argv  # GitHub Actions: só os PDFs públicos (telefone e assinatura não estão no repo)
    for lang, d in CV.items():
        pdf(cv_html(d), os.path.join(HERE, "out", d["file"]), mm=0)  # build.py copia para site/
        if d.get("old"):  # nome antigo continua existindo (links já enviados)
            import shutil; shutil.copyfile(os.path.join(HERE, "out", d["file"]), os.path.join(HERE, "out", d["old"]))
        if public_only: continue
        pdf(cv_html(d, private=True), os.path.join(ROOT, "cartas", d["private_file"]), mm=0)  # com telefone: só project files
    for lang, d in CL.items():
        if public_only: break
        pdf(cl_html(d), os.path.join(ROOT, "cartas", d["file"]))
