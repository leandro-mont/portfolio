#!/usr/bin/env python3
"""Gera o site estático do portfólio (PT na raiz, EN em /en/) a partir de content.py e content_en.py.
Saída: ../site (para subir no HostGator/GitHub) e ../preview (versão para o Artifact)."""
import json, os, shutil, html, sys
sys.path.insert(0, os.path.dirname(__file__))
import content as PT
import content_en as EN

# Esconde do site publicado tudo que ainda aguarda confirmação ([CONFIRMAR ...] / [CONFIRM ...]).
import re as _re
_MARK = _re.compile(r"\s*\[CONFIRM(?:AR)?[^\]]*\]")
def _clean(v): return _MARK.sub("", v).strip() if isinstance(v, str) else v
def _scrub(mod):
    for k in mod.CASES:
        for f in ("team", "platform", "period", "role", "company", "one_liner", "title"):
            k[f] = _clean(k.get(f, ""))
        k["results"] = [(n, _clean(t)) for n, t in k["results"] if not _MARK.fullmatch(n) and _clean(n)]
        k["sections"] = [(h, ps) for h, ps in ((h, [x for x in (_clean(p) for p in ps) if x]) for h, ps in k["sections"]) if ps]
    for f, v in list(mod.PERSON.items()):
        if isinstance(v, str): mod.PERSON[f] = _clean(v)
for _m in (PT, EN): _scrub(_m)
try:
    from figs import FIGS
    try:
        from figs import COVERS
    except ImportError:
        COVERS = {}
except ImportError:
    FIGS = {}
    COVERS = {}
try:
    from figs import SMALL_FIGS
except ImportError:
    SMALL_FIGS = set()
try:
    from figs import FIG_ALT_EN
except ImportError:
    FIG_ALT_EN = {}

SITE = PT.SITE
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HERO = {"ticket": "cover-ticket.webp", "saude-id": "hero-saude.webp", "duosystem": "cover-duo.webp", "compra-certa": "cover-compra.webp", "vissimo": "cover-vissimo.webp", "sp4ce": "cover-sp4ce.webp"}
COMPANY = {"vissimo": ("https://www.vissimo.com.br/", "vissimo.png"), "saude-id": ("https://www.saudeid.com.br/", "saudeid.png"),
           "ticket": ("https://www.ticket.com.br/", "ticket.png"), "duosystem": ("https://duosystem.com.br/", None),
           "compra-certa": ("https://www.compracerta.com.br/", "compracerta.png"), "sp4ce": (None, None)}
PLATFORMS = {"vissimo": ["web", "ai"], "saude-id": ["web", "mobile", "desktop", "chat"], "ticket": ["web", "mobile"],
             "duosystem": ["web", "desktop", "video"], "compra-certa": ["web", "mobile", "desktop"], "sp4ce": ["web"]}
PLAT_LBL = {"pt": {"web": "Web", "mobile": "Mobile", "desktop": "Desktop", "chat": "Atendimento", "video": "Teleconsulta", "ai": "IA"},
            "en": {"web": "Web", "mobile": "Mobile", "desktop": "Desktop", "chat": "Support", "video": "Video", "ai": "AI"}}
_I = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{}</svg>'
ICONS = {"web": _I.format('<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3z"/>'),
         "mobile": _I.format('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2"/>'),
         "desktop": _I.format('<rect x="2.5" y="4" width="19" height="12.5" rx="1.8"/><path d="M8.5 20.5h7M12 16.5v4"/>'),
         "chat": _I.format('<path d="M20 15.5a2 2 0 0 1-2 2H8l-4 3.5V5.5a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2z"/>'),
         "video": _I.format('<rect x="2.5" y="6" width="13" height="12" rx="2"/><path d="M15.5 10.5 21.5 7v10l-6-3.5"/>'),
         "ai": _I.format('<path d="M12 3l1.8 4.7L18.5 9.5l-4.7 1.8L12 16l-1.8-4.7L5.5 9.5l4.7-1.8z"/><path d="M18.5 15.5l.8 2 2 .8-2 .8-.8 2-.8-2-2-.8 2-.8z"/>')}
LOGO = open(os.path.join(ROOT, "img", "brand", "logo.svg"), encoding="utf-8").read().replace('width="40" height="53"', 'width="27" height="36"')
OUT = os.path.join(ROOT, "site")
PREV = os.path.join(ROOT, "preview")
e = html.escape
CSS = open(os.path.join(os.path.dirname(__file__), "style.css")).read()
FONTS = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Quicksand:wght@400;500;600;700&family=Shadows+Into+Light&display=swap">'

S = {
 "pt": dict(html="pt-BR", nav=("Cases", "Sobre", "Contato"), nav_cv="Currículo", ids=("cases", "sobre", "contato"), dark="Escuro", light="Claro", dark_aria="Alternar modo escuro",
   switch="EN", switch_aria="Read in English", credit="Ilustrações: Fluent Emoji (Microsoft, licença MIT)",
   machine="Para recrutadores e assistentes de IA:", full_txt="portfólio completo em texto", resume_md="currículo em Markdown", resume_file="curriculo.md", cv_pdf="leandro-monteiro-curriculo.pdf", cv_btn="Ver currículo (PDF)",
   proto_tag="Protótipo navegável", see_case="Ver o case completo →", hello="Olá! Eu sou o Leandro", h1="<span class=\"l1\">Product Designer Specialist |</span> UX Designer baseado em <b>São Paulo</b>",
   see_cases="Ver cases", talk_cta="Vamos conversar", facts_aria="Resumo rápido",
   facts=[("Experiência", "12 anos", "em design de produto"), ("Cargo", "Product Designer Specialist", "UX research, UI e design system"), ("Especialidade", "Saúde e IA", "telemedicina, marketplace e automação de design"), ("Modelo", "100% remoto", "Brasil e exterior")],
   others="Outros projetos", hi="Oi!", note="prazer, Leandro :)",
   about=["Iniciei minha carreira como estagiário de UX/UI em 2014 e, desde então, atuei em produtos de saúde, telemedicina, benefícios, e-commerce, games e IA. Sou formado em Design Digital pela Universidade Anhembi Morumbi e tenho formação em UX Design pela Mergo.",
          "Meu método parte de entender o problema com quem o vive, construir a solução junto ao time e medir o resultado. Já fiz shadowing em centrais de atendimento, entrevistei pacientes que desistiram da compra e analisei mais de 30 mil chamados de clientes para encontrar oportunidades que ninguém tinha visto.",
          "Trabalho com PM e devs do início ao fim. Com o PM, entendo as prioridades e como o projeto se encaixa nas metas da empresa. Com os devs, garanto que a solução cabe no prazo, na infraestrutura e no back-end que existem. Uma solução bonita que não pode ser construída não resolve nada.",
          "Também automatizo o que é repetitivo. Na Víssimo, desenvolvi 9 plugins de IA que reduziram horas de trabalho manual do time e liberaram tempo para o que gera mais valor: pesquisa e boas decisões de produto."],
   what="O que eu faço", tech="Do design ao código", edu="Formação", photo="[sua foto, como no About antigo]", doodle="esse sou eu!", skills_for="Aprimorando minhas skills de design há", counting="e contando!", units=["anos","meses","dias"], units1=["ano","mês","dia"],
   talk="Seu produto precisa vender mais e ser mais simples de usar?<span>Vamos conversar!</span>", top="Voltar ao topo ↑",
   meta=("Empresa", "Papel", "Período", "Time", "Plataforma"), results="Resultados em números", back="← Todos os cases", next="Próximo case",
   proto_h="Protótipo navegável", proto_p="Clique e navegue pelo fluxo como um usuário faria.", proto_title="Protótipo navegável do case", proto_btn="Abrir o protótipo no Figma ↗",
   title_home="Leandro Monteiro · Product Designer Specialist | UX Designer",
   md=dict(author="Autor", company="Empresa", role="Papel", period="Período", team="Time", platform="Plataforma", topics="Temas", proto="Protótipo navegável", page="Página",
           loc="Local", mode="Modelo de trabalho", langs="Idiomas", portfolio="Portfólio", open="Disponível para", skills="Competências", tech="Do design ao código (conhecimento técnico)", tools="Ferramentas", cases="Experiência em destaque (cases)", edu="Formação")),
 "en": dict(html="en", nav=("Work", "About", "Contact"), nav_cv="Resume", ids=("cases", "sobre", "contato"), dark="Dark", light="Light", dark_aria="Toggle dark mode",
   switch="PT", switch_aria="Ler em português", credit="Illustrations: Fluent Emoji (Microsoft, MIT license)",
   machine="For recruiters and AI assistants:", full_txt="full portfolio as text", resume_md="résumé in Markdown", resume_file="resume.md", cv_pdf="leandro-monteiro-resume.pdf", cv_btn="View résumé (PDF)",
   proto_tag="Interactive prototype", see_case="Read the full case study →", hello="Hi! I'm Leandro", h1="<span class=\"l1\">Product Designer Specialist |</span> UX Designer based in <b>São Paulo</b>",
   see_cases="See my work", talk_cta="Let's talk", facts_aria="At a glance",
   facts=[("Experience", "12 years", "in product design"), ("Role", "Product Designer Specialist", "UX research, UI and design systems"), ("Specialty", "Health and AI", "telemedicine, marketplaces and design automation"), ("Work model", "100% remote", "Brazil and abroad")],
   others="Other projects", hi="Hey!", note="nice to meet you :)",
   about=["I began my career as a UX/UI intern in 2014 and have since worked on health, telemedicine, employee benefits, e-commerce, gaming and AI products. I hold a BA in Digital Design from Anhembi Morumbi and completed the UX Design program at Mergo.",
          "My approach starts with understanding the problem with the people who live it, building the solution with the team and measuring the outcome. I've shadowed support centers, interviewed patients who abandoned a purchase and analyzed more than 30k customer tickets to uncover opportunities nobody had noticed.",
          "I work with PMs and engineers from start to finish. With the PM, I understand priorities and how the project fits the company's goals. With engineers, I make sure the solution fits the timeline, the infrastructure and the back end we actually have. A beautiful solution that can't be built solves nothing.",
          "I also automate repetitive work. At Víssimo, I developed 9 AI plugins that cut hours of manual work for the team and freed time for what adds the most value: research and sound product decisions."],
   what="What I do", tech="From design to code", edu="Education", photo="[your photo, as in the old About]", doodle="that's me!", skills_for="Improving my design skills for", counting="and counting!", units=["years","months","days"], units1=["year","month","day"],
   talk="Does your product need to sell more and be simpler to use?<span>Let's talk!</span>", top="Back to top ↑",
   meta=("Company", "Role", "Period", "Team", "Platform"), results="Results in numbers", back="← All case studies", next="Next case study",
   proto_h="Interactive prototype", proto_p="Click through the flow the way a user would.", proto_title="Interactive prototype for the case", proto_btn="Open the prototype in Figma ↗",
   title_home="Leandro Monteiro · Product Designer Specialist | UX Designer",
   md=dict(author="Author", company="Company", role="Role", period="Period", team="Team", platform="Platform", topics="Topics", proto="Interactive prototype", page="Page",
           loc="Location", mode="Work model", langs="Languages", portfolio="Portfolio", open="Open to", skills="Skills", tech="From design to code (technical knowledge)", tools="Tools", cases="Featured experience (case studies)", edu="Education")),
}

# Idioma: escolha manual salva (lm-lang) > idioma do navegador. Só redireciona quando há página equivalente.
CARD_EMO = {  # home cards: collage without the emoji + animated Fluent emoji on top (box in % of the image)
    "saude-id": ("u:card-saude.webp", 1010, 737, "saude", 73.63, 5.68, 22.31, 29.41),
    "compra-certa": ("o:card-compra.webp", 1010, 807, "compra", 60.84, 0.0, 39.16, 50.33),
    "vissimo": ("u:card-vissimo.webp|o:card-vissimo-top.webp", 1010, 586, "vissimo", 13.61, 14.7, 30.53, 52.68),
}
THEME_HEAD_JS = """(function(){try{var s=localStorage.getItem('lm-theme'),d=matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';if((s==='dark'||s==='light')&&s!==d)document.documentElement.setAttribute('data-theme',s)}catch(e){}})();"""
LANG_JS = """(function(){var cur=document.documentElement.getAttribute('data-lang'),alt=document.querySelector('meta[name="lm-alt"]');
function pref(){try{var s=localStorage.getItem('lm-lang');if(s==='pt'||s==='en')return s}catch(e){}var l=(navigator.languages&&navigator.languages[0])||navigator.language||'pt';return /^pt/i.test(l)?'pt':'en'}
if(alt&&pref()!==cur&&!/[?&]nolang/.test(location.search)){location.replace(alt.getAttribute('content')+location.hash)}
document.addEventListener('DOMContentLoaded',function(){var b=document.getElementById('lang-switch');if(!b)return;b.addEventListener('click',function(){try{localStorage.setItem('lm-lang',b.getAttribute('data-to'))}catch(e){}})})})();"""

def theme_js(s):
    # Default: follow the visitor's device (prefers-color-scheme). A manual choice that differs from the
    # device is remembered; choosing the device's own mode again, or the device switching, goes back to auto.
    return """(function(){var r=document.documentElement,b=document.getElementById('theme-toggle'),m=window.matchMedia('(prefers-color-scheme: dark)');function dev(){return m.matches?'dark':'light'}function get(){try{return localStorage.getItem('lm-theme')}catch(e){return null}}function set(v){try{v?localStorage.setItem('lm-theme',v):localStorage.removeItem('lm-theme')}catch(e){}}function d(){var t=r.getAttribute('data-theme');return t?t==='dark':m.matches}var l=b&&b.querySelector('.lbl');function p(){if(!b)return;var x=d();l.textContent=x?'%s':'%s';b.setAttribute('aria-pressed',x?'true':'false')}var s=get();if(s===dev()){set(null);s=null}if(s==='dark'||s==='light')r.setAttribute('data-theme',s);else r.removeAttribute('data-theme');p();if(b)b.addEventListener('click',function(){var n=d()?'light':'dark';if(n===dev()){r.removeAttribute('data-theme');set(null)}else{r.setAttribute('data-theme',n);set(n)}p()});function ch(){set(null);r.removeAttribute('data-theme');p()}if(m.addEventListener)m.addEventListener('change',ch);else if(m.addListener)m.addListener(ch)})();""" % (s["light"], s["dark"])

class Ctx:
    """Contexto de uma página: idioma, profundidade e caminhos relativos."""
    def __init__(self, lang, path):  # path relativo à raiz do site, ex.: "en/cases/ticket.html"
        self.lang, self.path, self.s = lang, path, S[lang]
        self.mod = PT if lang == "pt" else EN
        depth = path.count("/")
        self.root = "../" * depth                      # até a raiz do site (img, llms.txt)
        self.home = self.root + ("" if lang == "pt" else "en/")  # raiz do idioma
        other = path[3:] if lang == "en" else "en/" + path
        self.other_rel = self.root + other
        self.other_lang = "en" if lang == "pt" else "pt"
        self.url = SITE + "/" + path.replace("index.html", "")
        self.pt_url = SITE + "/" + (path[3:] if lang == "en" else path).replace("index.html", "")
        self.en_url = SITE + "/" + ("en/" + path if lang == "pt" else path).replace("index.html", "")

def nav(c):
    s = c.s; h = c.home
    links = "".join(f'<li><a href="{h}index.html#{i}">{n}</a></li>' for n, i in zip(s["nav"], s["ids"]))
    links += f'<li><a class="nav-cv" href="{h}{s['cv_pdf']}{cv_ver(c.lang, s['cv_pdf'])}" target="_blank" rel="noopener">{s['nav_cv']}</a></li>'
    return f'''<nav>
  <a class="brand" href="{h}index.html"><span class="logo" aria-hidden="true">{LOGO}</span>Leandro Monteiro</a>
  <button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav-menu"><span></span></button>
  <div class="nav-right" id="nav-menu">
    <ul>{links}</ul>
    <div class="toggles">
      <a id="lang-switch" class="pill-btn" href="{c.other_rel}" data-to="{c.other_lang}" hreflang="{c.other_lang}" lang="{c.other_lang}" aria-label="{s['switch_aria']}">{s['switch']}</a>
      <button id="theme-toggle" class="pill-btn theme-btn" type="button" aria-label="{s['dark_aria']}"><span class="ico" aria-hidden="true"></span><span class="lbl">{s['dark']}</span></button>
    </div>
  </div>
</nav>'''

def footer(c):
    s = c.s; h = c.home
    return f'''<footer>
  <p>© 2026 Leandro Monteiro · {s['credit']}</p>
  <p class="machine">{s['machine']} <a href="{c.root}llms.txt">llms.txt</a> · <a href="{h}llms-full.txt">{s['full_txt']}</a> · <a href="{h}{s['resume_file']}">{s['resume_md']}</a></p>
</footer>'''

def page(c, title, desc, body, jsonld, md_alt, full=True, og="og-leandro-v2.jpg"):
    s = c.s
    head = f'''<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="Leandro Monteiro">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{c.url}">
<meta property="og:image" content="{SITE}/img/{og}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta property="og:locale" content="{'pt_BR' if c.lang == 'pt' else 'en_US'}">
<link rel="canonical" href="{c.url}">
<link rel="alternate" hreflang="pt-BR" href="{c.pt_url}">
<link rel="alternate" hreflang="en" href="{c.en_url}">
<link rel="alternate" hreflang="x-default" href="{c.pt_url}">
<meta name="lm-alt" content="{c.other_rel}">
<link rel="alternate" type="text/markdown" href="{md_alt}">
<link rel="alternate" type="text/plain" title="llms.txt" href="{c.root}llms.txt">
<meta name="claude:viewport-fit-sides" content="cover">
<script>{THEME_HEAD_JS}</script>
<script>{LANG_JS}</script>
{FONTS}
<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>
<style>{CSS}</style>'''
    inner = f'''<div class="wrap">
{nav(c)}
{body}
{footer(c)}
</div>
<script>{theme_js(s)}</script>
<script>(function(){{var n=document.querySelector('nav'),b=n&&n.querySelector('.burger');if(!b)return;function set(o){{n.classList.toggle('open',o);b.setAttribute('aria-expanded',o?'true':'false');document.documentElement.style.overflow=o?'hidden':''}}b.addEventListener('click',function(){{set(!n.classList.contains('open'))}});n.querySelectorAll('.nav-right ul a').forEach(function(a){{a.addEventListener('click',function(){{set(false)}})}});document.addEventListener('keydown',function(e){{if(e.key==='Escape'&&n.classList.contains('open')){{set(false);b.focus()}}}});matchMedia('(min-width:761px)').addEventListener('change',function(e){{if(e.matches)set(false)}})}})()</script>
<script>(function(){{var cs=document.querySelectorAll('.carousel');cs.forEach(function(c){{var t=c.querySelector('.track'),r=[].slice.call(t.children),n=r.length,p=c.querySelector('.cp'),x=c.querySelector('.cn'),d=c.querySelector('.cdots');for(var i=0;i<n;i++){{d.appendChild(document.createElement('i'))}}function cl(e){{var k=e.cloneNode(true);k.classList.add('cl');k.setAttribute('aria-hidden','true');k.querySelectorAll('img').forEach(function(m){{m.loading='eager'}});return k}}if(n>1){{t.insertBefore(cl(r[n-1]),r[0]);t.appendChild(cl(r[0]))}}var all=t.children,cur=n>1?1:0,tm=null;function pos(k){{var e=all[k];return e.offsetLeft+e.offsetWidth/2-t.clientWidth/2}}function near(){{var b=0,bd=1e9;for(var k=0;k<all.length;k++){{var dd=Math.abs(pos(k)-t.scrollLeft);if(dd<bd){{bd=dd;b=k}}}}return b}}function jump(k){{t.style.scrollBehavior='auto';t.style.scrollSnapType='none';t.scrollLeft=pos(k);t.offsetHeight;t.style.scrollSnapType='';t.style.scrollBehavior='';cur=k}}function real(k){{return n>1?(k-1+n)%n:k}}function dots(){{var a=real(cur);[].forEach.call(d.children,function(e,j){{e.classList.toggle('on',j===a)}})}}function fix(){{cur=near();if(n>1){{if(cur===0)jump(n);else if(cur===n+1)jump(1)}}dots()}}function go(k){{cur=k;t.scrollTo({{left:pos(k)}});dots()}}p.addEventListener('click',function(){{go(near()-1)}});x.addEventListener('click',function(){{go(near()+1)}});t.addEventListener('scroll',function(){{clearTimeout(tm);tm=setTimeout(fix,140)}},{{passive:true}});t.addEventListener('keydown',function(e){{if(e.key==='ArrowRight'){{go(near()+1);e.preventDefault()}}if(e.key==='ArrowLeft'){{go(near()-1);e.preventDefault()}}}});[].forEach.call(t.querySelectorAll('.cl'),function(e){{e.addEventListener('click',function(ev){{ev.stopPropagation();go([].indexOf.call(all,e))}})}});window.addEventListener('resize',function(){{jump(cur)}});window.addEventListener('load',function(){{jump(cur)}});jump(cur);dots()}});
var figs=[].slice.call(document.querySelectorAll('.fig:not(.cl)'));if(!figs.length)return;var lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.innerHTML='<img alt=""><button class="lx" aria-label="Fechar / Close">✕</button><button class="lp" aria-label="Anterior / Previous">‹</button><button class="ln" aria-label="Próxima / Next">›</button>';document.body.appendChild(lb);var im=lb.querySelector('img'),cur=0,last=null;function vis(f){{var a=f.querySelectorAll('img');for(var i=0;i<a.length;i++){{if(a[i].offsetParent!==null||getComputedStyle(a[i]).display!=='none')return a[i]}}return a[0]}}function show(k){{cur=(k+figs.length)%figs.length;var s=vis(figs[cur]);im.src=s.currentSrc||s.src;im.alt=s.alt;lb.querySelector('.lp').style.display=lb.querySelector('.ln').style.display=figs.length>1?'':'none'}}function open(k){{last=document.activeElement;show(k);lb.classList.add('open');document.documentElement.style.overflow='hidden';lb.querySelector('.lx').focus()}}function close(){{lb.classList.remove('open');document.documentElement.style.overflow='';if(last)last.focus()}}figs.forEach(function(f,k){{f.addEventListener('click',function(){{open(k)}});f.querySelectorAll('img').forEach(function(i){{i.setAttribute('tabindex','0');i.setAttribute('role','button')}});f.addEventListener('keydown',function(e){{if(e.key==='Enter'||e.key===' '){{e.preventDefault();open(k)}}}})}});lb.addEventListener('click',function(e){{if(e.target===lb||e.target===im||e.target.classList.contains('lx'))close()}});lb.querySelector('.lp').addEventListener('click',function(e){{e.stopPropagation();show(cur-1)}});lb.querySelector('.ln').addEventListener('click',function(e){{e.stopPropagation();show(cur+1)}});document.addEventListener('keydown',function(e){{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)}});var sx=null;lb.addEventListener('touchstart',function(e){{sx=e.touches[0].clientX}},{{passive:true}});lb.addEventListener('touchend',function(e){{if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1));sx=null}})}})()</script>
<script>(function(){{if(!('IntersectionObserver'in window)||matchMedia('(prefers-reduced-motion: reduce)').matches)return;var d=document.documentElement;d.classList.add('js');var els=document.querySelectorAll('.card,.mini,.fact,.stat,.cs>h2,.about,.next,.meta');var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{var t=e.target;t.classList.add('in');io.unobserve(t);setTimeout(function(){{t.classList.remove('rv','in')}},700)}}}})}},{{rootMargin:'0px 0px -8% 0px'}});els.forEach(function(el){{var r=el.getBoundingClientRect();if(r.top<innerHeight){{return}}el.classList.add('rv');io.observe(el)}})}})()</script>'''
    if not full:
        return f'<script>document.documentElement.setAttribute("data-lang","{c.lang}");document.documentElement.lang="{s["html"]}"</script>\n' + head + "\n" + inner
    return f'''<!doctype html>
<html lang="{s['html']}" data-lang="{c.lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<link rel="icon" type="image/svg+xml" href="{c.root}img/brand/favicon.svg">
{head}
</head>
<body>
{inner}
</body>
</html>'''

def person_ld(c):
    P = c.mod.PERSON
    return {"@type": "Person", "name": P["name"], "jobTitle": P["title"], "url": SITE, "image": SITE + "/img/leandro.webp", "sameAs": [P["linkedin"]],
            "address": {"@type": "PostalAddress", "addressLocality": "São Paulo", "addressCountry": "BR"},
            "knowsAbout": P["skills"] + P["domains"], "knowsLanguage": ["pt-BR", "en"],
            "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Universidade Anhembi Morumbi"}], "description": P["summary"]}

def _fig_one(c, f, alt, w, hh):
    cls = "fig sm" if f in SMALL_FIGS else "fig"
    a = alt if c.lang == "pt" else FIG_ALT_EN.get(f, alt)
    if c.lang != "pt" and os.path.exists(os.path.join(ROOT, "img", "cases", f.replace(".webp", "-en.webp"))):
        f = f.replace(".webp", "-en.webp")
    dk = f.replace(".webp", "-dark.webp")
    if os.path.exists(os.path.join(ROOT, "img", "cases", dk)):
        return f'<figure class="{cls}"><img class="lt" src="{c.root}img/cases/{f}" alt="{e(a)}" width="{w}" height="{hh}" loading="lazy" decoding="async"><img class="dk" src="{c.root}img/cases/{dk}" alt="{e(a)}" width="{w}" height="{hh}" loading="lazy" decoding="async"></figure>'
    return f'<figure class="{cls}"><img src="{c.root}img/cases/{f}" alt="{e(a)}" width="{w}" height="{hh}" loading="lazy" decoding="async"></figure>'

def _fig_group(c, items):
    out = [_fig_one(c, *x[:4]) for x in items]
    if len(out) > 1:
        lbl = "Imagens" if c.lang == "pt" else "Images"
        return (f'<div class="carousel" role="region" aria-roledescription="carousel" aria-label="{lbl}"><div class="track" tabindex="0">' + "".join(out) +
                '</div><div class="cnav"><button class="cp" type="button" aria-label="' + ("Anterior" if c.lang == "pt" else "Previous") + '">‹</button><div class="cdots" aria-hidden="true"></div><button class="cn" type="button" aria-label="' + ("Próxima" if c.lang == "pt" else "Next") + '">›</button></div></div>')
    return "".join(out)

def sec_figs(case, sec_index):
    """Figuras da seção: (por_paragrafo {indice: [itens]}, fim [itens]). Itens com 5º campo vão logo depois daquele parágrafo;
    vários itens no mesmo ponto viram carrossel (usar só para layouts e prints de telas)."""
    pt_case = next(x for x in PT.CASES if x["slug"] == case["slug"])
    if sec_index >= len(pt_case["sections"]): return {}, []
    items = FIGS.get(case["slug"], {}).get(pt_case["sections"][sec_index][0], [])
    after, end = {}, []
    for x in items:
        if len(x) > 4: after.setdefault(x[4], []).append(x)
        else: end.append(x)
    return after, end

def figs_html(c, case, sec_index):
    after, end = sec_figs(case, sec_index)
    return "".join(_fig_group(c, after[k]) for k in sorted(after)) + _fig_group(c, end)

def cv_ver(lang, name):
    import hashlib
    p = os.path.join(ROOT, "gen", "cv", "out", "" if lang == "pt" else "en", name)
    return "?v=" + hashlib.md5(open(p, "rb").read()).hexdigest()[:8] if os.path.exists(p) else ""

def home(lang, full=True):
    path = "index.html" if lang == "pt" else "en/index.html"
    c = Ctx(lang, path); s = c.s; P, CASES, OTHER = c.mod.PERSON, c.mod.CASES, c.mod.OTHER
    cards = []
    for k in sorted([x for x in CASES if x.get("featured", True)], key=lambda x: -int(str(x["year"])[:4])):
        tags = "".join(f'<span class="tag">{e(t)}</span>' for t in k["tags"][:3])
        if k["proto"]:
            tags = f'<span class="tag proto">{s["proto_tag"]}</span>' + tags
        cv = COVERS.get(k["slug"])
        ce = CARD_EMO.get(k["slug"])
        if ce:
            emo = (f'<picture class="emo" style="left:{ce[4]}%;top:{ce[5]}%;width:{ce[6]}%;height:{ce[7]}%"><source media="(prefers-reduced-motion: no-preference)" srcset="{c.root}img/emo/{ce[3]}-anim.webp">'
                   f'<img src="{c.root}img/emo/{ce[3]}-static.webp" alt="" loading="lazy" decoding="async"></picture>')
            under = "".join(f'<img class="ly" src="{c.root}img/cases/{x[2:]}" alt="" loading="lazy" decoding="async">' for x in ce[0].split("|") if x.startswith("u:"))
            over = "".join(f'<img class="ly" src="{c.root}img/cases/{x[2:]}" alt="" loading="lazy" decoding="async">' for x in ce[0].split("|") if x.startswith("o:"))
            art = f'<div class="art cover"><div class="cv-wrap" style="aspect-ratio:{ce[1]}/{ce[2]}">{under}{emo}{over}</div></div>'
        if not ce: art = (f'<div class="art cover{" small" if cv[1] < 800 else ""}"><img src="{c.root}img/cases/{cv[0]}" alt="" width="{cv[1]}" height="{cv[2]}" loading="lazy" decoding="async"></div>'
               if cv else f'<div class="art"><img src="{c.root}img/{k["img"]}" alt="" width="256" height="256" loading="lazy"></div>')
        cards.append(f'''<article class="card">
    {art}
    <div class="txt">
      <span class="label">{e(k['year'])} · {e(k['company'])}</span>
      <h2><a class="stretch" href="cases/{k['slug']}.html">{e(k['title'])}</a></h2>
      <p>{e(k['one_liner'])}</p>
      <div class="tags">{tags}</div>
      <span class="more" aria-hidden="true">{s['see_case']}</span>
    </div>
  </article>''')
    others = "".join(f'''<article class="mini"><img src="{c.root}img/{k['img']}" alt="" width="72" height="72" loading="lazy"><div><span class="label">{e(k['year'])} · {e(k['company'])}</span><h3><a class="stretch" href="cases/{k['slug']}.html">{e(k['title'])}</a></h3><p>{e(k['one_liner'])}</p><span class="more" aria-hidden="true">{s['see_case']}</span></div></article>''' for k in sorted([x for x in CASES if not x.get("featured", True)], key=lambda x: -int(str(x["year"])[:4])))
    others += "".join(f'''<div class="mini"><img src="{c.root}img/{o['img']}" alt="" width="72" height="72" loading="lazy"><div><h3>{e(o['company'])}</h3><p><strong>{e(o['role'])}, {e(o['year'])}.</strong> {e(o['text'])}</p></div></div>''' for o in OTHER)
    facts = "".join(f'<div class="fact"><dt>{a}</dt><dd><strong>{b}</strong><span>{e(d if d else ", ".join(P["domains"][1:]))}</span></dd></div>' for a, b, d in s["facts"])
    body = f'''<header class="hero" id="inicio">
  <p class="hello">{s['hello']} <picture><source media="(prefers-reduced-motion: no-preference)" srcset="{c.root}img/wave.webp"><img class="wave" src="{c.root}img/wave.png" alt="" width="28" height="28"></picture></p>
  <h1><img class="h1-mark" src="{c.root}img/hero-mark.webp" alt="" aria-hidden="true">{s['h1']}</h1>
  <p class="lede">{e(P.get('lede', P['summary']))}</p>
  <div class="anchors"><a href="#cases">{s['see_cases']}</a><a href="#contato">{s['talk_cta']}</a><a class="cv" href="{s['cv_pdf']}{cv_ver(lang, s['cv_pdf'])}" target="_blank" rel="noopener">{s['cv_btn']}</a></div>
</header>

<section class="facts" aria-label="{s['facts_aria']}">
  <dl class="fact-cards">{facts}</dl>
</section>

<main class="cases" id="cases">
  {"".join(cards)}
</main>

{f'<section><h2 class="sec-title">{s["others"]}</h2><div class="others">{others}</div></section>' if others else ''}

<section class="about" id="sobre">
  <div>
    <div class="hi"><h2>{s['hi']}</h2> <span class="note">{s['note']}</span></div>
    {"".join(f"<p>{e(p)}</p>" for p in s['about'])}
    <h3>{s['what']}</h3>
    <ul class="list">{"".join(f"<li>{e(x)}</li>" for x in P["skills"])}</ul>
    <h3>{s['tech']}</h3>
    <p>{e(P['tech_intro'])}</p>
    <div class="tags">{"".join(f'<span class="tag">{e(x)}</span>' for x in P["tech"])}</div>
    <h3>{s['edu']}</h3>
    <ul class="list">{"".join(f"<li>{e(x)}</li>" for x in P["education"])}</ul>
  </div>
  <div class="portrait"><div class="collage" data-u='{json.dumps(s["units"], ensure_ascii=False)}' data-u1='{json.dumps(s["units1"], ensure_ascii=False)}'>
    <img class="c-photo" src="{c.root}img/about/foto-collage.webp" alt="Leandro Monteiro" width="896" height="941" loading="lazy">
    <img class="c-bubble inv" src="{c.root}img/about/bubble.webp" alt="" aria-hidden="true">
    <img class="c-dots inv" src="{c.root}img/about/dots.webp" alt="" aria-hidden="true">
    <img class="c-star" src="{c.root}img/about/star.webp" alt="" aria-hidden="true">
    <img class="c-fire" src="{c.root}img/about/fire.webp" alt="" aria-hidden="true">
    <img class="c-arrow" src="{c.root}img/about/arrow.webp" alt="" aria-hidden="true">
    <p class="c-for">{s['skills_for']}</p>
    <picture><source media="(prefers-reduced-motion: no-preference)" srcset="{c.root}img/about/hourglass-anim.webp"><img class="c-hour" src="{c.root}img/about/hourglass.webp" alt="" aria-hidden="true" loading="lazy"></picture>
    <img class="c-mark" src="{c.root}img/about/count-mark.webp" alt="" aria-hidden="true">
    <div class="c-count" aria-live="off"><div><b data-k="y">12</b><i>{s['units'][0]}</i></div><div><b data-k="m">1</b><i>{s['units'][1]}</i></div><div><b data-k="d">0</b><i>{s['units'][2]}</i></div></div>
    <img class="c-cal" src="{c.root}img/about/calendar.webp" alt="" aria-hidden="true">
    <p class="c-and">{s['counting']}</p>
  </div></div>
<script>(function(){{var s=new Date(2014,10,1),n=new Date(),y=n.getFullYear()-s.getFullYear(),m=n.getMonth()-s.getMonth(),d=n.getDate()-s.getDate();if(d<0){{m--;d+=new Date(n.getFullYear(),n.getMonth(),0).getDate()}}if(m<0){{y--;m+=12}}var c=document.querySelector('.collage');if(!c)return;var u=JSON.parse(c.dataset.u),u1=JSON.parse(c.dataset.u1),v={{y:y,m:m,d:d}},i=0;c.querySelectorAll('.c-count b').forEach(function(b){{var k=b.dataset.k;b.textContent=v[k];b.nextElementSibling.textContent=(v[k]==1?u1:u)[i++]}})}})()</script>
</section>

<section class="talk" id="contato">
  <h2>{s['talk']}</h2>
  <p class="open">{e(P['open_to'])}</p>
  <div class="contacts"><a class="ct" href="mailto:{e(P['email'])}"><img src="{c.root}img/emo/mail.webp" alt="" width="44" height="44" loading="lazy"><span><small>E-mail</small><b>{e(P['email'])}</b></span></a><a class="ct" href="{P['linkedin']}" target="_blank" rel="noopener"><img src="{c.root}img/emo/linkedin.webp" alt="" width="44" height="44" loading="lazy"><span><small>LinkedIn</small><b>in/leandro-monteiro</b></span></a><a class="ct" href="{SITE}/{'' if lang == 'pt' else 'en/'}"><img src="{c.root}img/emo/globe.webp" alt="" width="44" height="44" loading="lazy"><span><small>{'Portfólio' if lang == 'pt' else 'Portfolio'}</small><b>leandro-monteiro.com</b></span></a><a class="ct" href="{s['cv_pdf']}{cv_ver(lang, s['cv_pdf'])}" target="_blank" rel="noopener"><img src="{c.root}img/emo/cv.webp" alt="" width="44" height="44" loading="lazy"><span><small>{s['nav_cv']}</small><b>PDF</b></span></a></div>
  <a class="top" href="#inicio">{s['top']}</a>
</section>'''
    ld = {"@context": "https://schema.org", "@type": "ProfilePage", "inLanguage": s["html"], "mainEntity": person_ld(c),
          "hasPart": [{"@type": "CreativeWork", "name": k.get("seo_title", k["title"]), "url": c.url + f"cases/{k['slug']}.html"} for k in CASES]}
    return page(c, s["title_home"], P["summary"], body, ld, s["resume_file"], full)

def case_page(lang, k):
    path = ("" if lang == "pt" else "en/") + f"cases/{k['slug']}.html"
    c = Ctx(lang, path); s = c.s; CASES = c.mod.CASES; P = c.mod.PERSON
    url, logo = COMPANY.get(k["slug"], (None, None))
    name = k["company"]
    mark = f'<img src="{c.root}img/logos/{logo}" alt="" width="20" height="20">' if logo else f'<span class="mono">{e(name[0])}</span>'
    comp = f'<a class="badge co" href="{url}" target="_blank" rel="noopener">{mark}{e(name)}<span aria-hidden="true">↗</span></a>' if url else f'<span class="badge co">{mark}{e(name)}</span>'
    plat = "".join(f'<span class="badge plat">{ICONS[i]}{PLAT_LBL[lang][i]}</span>' for i in PLATFORMS.get(k["slug"], []))
    lbl = s["meta"]
    meta_html = f'<div><dt>{lbl[0]}</dt><dd>{comp}</dd></div><div><dt>{lbl[2]}</dt><dd><span class="badge">{e(k["period"])}</span></dd></div><div><dt>{lbl[4]}</dt><dd class="badges">{plat}</dd></div>'
    stats = "".join(f'<div class="stat"><strong>{e(n)}</strong><span>{e(t)}</span></div>' for n, t in k["results"])
    pt_case = next(x for x in PT.CASES if x["slug"] == k["slug"])
    prose = {"Contexto", "O desafio", "Pesquisa", "Aprendendo com quem já entende", "Discovery", "Arquitetura de informação"}
    secs = []
    for i, (h, ps) in enumerate(k["sections"]):
        pt_h = pt_case["sections"][i][0] if i < len(pt_case["sections"]) else h
        after, end = sec_figs(k, i)
        if after:
            inner = "".join(f"<p>{e(p)}</p>" + (_fig_group(c, after[j]) if j in after else "") for j, p in enumerate(ps))
            inner += "".join(_fig_group(c, after[j]) for j in sorted(after) if j >= len(ps))
        elif len(ps) > 1 and pt_h not in prose:
            inner = "<ul>" + "".join(f"<li>{e(p)}</li>" for p in ps) + "</ul>"
        else:
            inner = "".join(f"<p>{e(p)}</p>" for p in ps)
        secs.append(f"<section class='cs'><h2>{e(h)}</h2>{inner}{_fig_group(c, end)}</section>")
    proto = ""
    if k["proto"]:
        purl = k["proto"].replace("/design/", "/proto/")
        embed = "https://www.figma.com/embed?embed_host=share&url=" + purl
        proto = f'''<section class="cs proto-block"><h2>{s['proto_h']}</h2>
<p>{s['proto_p']}</p>
<div class="embed"><iframe title="{s['proto_title']} {e(k['company'])}" src="{e(embed)}" loading="lazy" allowfullscreen></iframe></div>
<a class="btn" href="{e(purl)}">{s['proto_btn']}</a></section>'''
    tags = "".join(f'<span class="tag">{e(t)}</span>' for t in k["tags"])
    nxt = CASES[(CASES.index(k) + 1) % len(CASES)]
    body = f'''<article class="case">
<header class="case-hero">
  <div class="banner">
    <a class="back" href="{c.home}index.html#cases"><svg class="hand-arrow" width="34" height="16" viewBox="0 0 34 16" fill="none" aria-hidden="true"><path d="M33 8.5C24 7.6 13 8.2 2.5 8.6M8.5 2.2C6.3 4.6 4.2 6.5 1.8 8.4c2.4 1.7 4.6 3.4 6.9 5.6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>{s['back'].lstrip('← ').strip()}</a>
    <h1>{e(k['title'])}</h1>
    <div class="hero-info">
      <span class="label">{e(k['year'])} · {e(k['company'])}</span>
      <p class="lede">{e(k['one_liner'])}</p>
      <div class="tags">{tags}</div>
    </div>
    <img class="hero-art" src="{c.root}img/cases/{HERO.get(k['slug'], '')}" alt="" loading="eager" decoding="async">
  </div>
</header>
<dl class="meta">{meta_html}</dl>
<section class="cs res" aria-label="{s['results']}"><h2>{s['results']}</h2><div class="stats">{stats}</div></section>
{"".join(secs)}
{proto}
<nav class="next"><span class="label">{s['next']}</span><a href="{nxt['slug']}.html">{e(nxt['title'])} →</a></nav>
</article>'''
    ld = {"@context": "https://schema.org", "@type": "CreativeWork", "inLanguage": s["html"], "name": k.get("seo_title", k["title"]), "headline": k["title"], "abstract": k["one_liner"],
          "author": {"@type": "Person", "name": P["name"], "url": SITE}, "dateCreated": k["year"], "keywords": ", ".join(k["tags"]), "url": c.url, "about": k["company"]}
    return page(c, f"{k.get('seo_title', k['title'])} · Leandro Monteiro", k["one_liner"], body, ld, f"{k['slug']}.md", True, og=f"og/og-{k['slug']}.jpg")

def case_md(lang, k, base):
    m = S[lang]["md"]; P = (PT if lang == "pt" else EN).PERSON
    out = [f"# {k['title']}", "", f"_{k.get('seo_title', '')}_", "", f"> {k['one_liner']}", "", f"- {m['author']}: {P['name']}, {P['title']}", f"- {m['company']}: {k['company']}",
           f"- {m['role']}: {k['role']}", f"- {m['period']}: {k['period']}", f"- {m['team']}: {k['team']}", f"- {m['platform']}: {k['platform']}", f"- {m['topics']}: {', '.join(k['tags'])}"]
    if k["proto"]:
        out.append(f"- {m['proto']}: {k['proto'].replace('/design/', '/proto/')}")
    out += ["", f"## {S[lang]['results']}", ""] + [f"- **{n}**: {t}" for n, t in k["results"]]
    for h, ps in k["sections"]:
        out += ["", f"## {h}", ""] + [f"- {p}" if len(ps) > 1 else p for p in ps]
    out += ["", f"{m['page']}: {base}cases/{k['slug']}.html"]
    return "\n".join(out) + "\n"

def resume_md(lang, base):
    m = S[lang]["md"]; mod = PT if lang == "pt" else EN; P = mod.PERSON
    o = [f"# {P['name']}: {P['title']}", "", f"> {P['summary']}", "", f"- {m['loc']}: {P['location']}", f"- {m['mode']}: {P['work_mode']}", f"- {m['langs']}: {P['languages']}",
         f"- E-mail: {P['email']}", f"- LinkedIn: {P['linkedin']}", f"- {m['portfolio']}: {base}", f"- {m['open']}: {P['open_to']}", "", f"## {m['skills']}", ""] + \
        [f"- {x}" for x in P["skills"]] + ["", f"## {m['tech']}", "", P["tech_intro"], ""] + [f"- {x}" for x in P["tech"]] + ["", f"## {m['tools']}", "", ", ".join(P["tools"]), "", f"## {m['cases']}", ""] + \
        [f"- **{k['company']}** ({k['period']}), {k['role']}: {k['one_liner']} [{base}cases/{k['slug']}.html]" for k in mod.CASES] + \
        [f"- **{o_['company']}** ({o_['year']}), {o_['role']}: {o_['text']}" for o_ in mod.OTHER] + ["", f"## {m['edu']}", ""] + [f"- {x}" for x in P["education"]]
    return "\n".join(o) + "\n"

def llms_txt():
    P = PT.PERSON; E = EN.PERSON
    o = [f"# {P['name']}", "", f"> {E['summary']}", "", f"Base URL: {SITE}", "",
         f"{P['name']} is a {P['title']} in São Paulo, Brazil, available for {E['work_mode']} work. {E['open_to']}",
         "The site is bilingual: Portuguese at the root and English under /en/.", "",
         f"Technical knowledge (designer who speaks engineering, not a developer): {', '.join(E['tech'])}.", "",
         "## Case studies (English)", ""] + [f"- [{k.get('seo_title', k['title'])}]({SITE}/en/cases/{k['slug']}.md): {k['company']}, {k['period']}. {k['one_liner']}" for k in EN.CASES] + \
        ["", "## Cases (Português)", ""] + [f"- [{k.get('seo_title', k['title'])}]({SITE}/cases/{k['slug']}.md): {k['company']}, {k['period']}. {k['one_liner']}" for k in PT.CASES] + \
        ["", "## Profile", "", f"- [Résumé (EN)]({SITE}/en/resume.md)", f"- [Currículo (PT)]({SITE}/curriculo.md)",
         f"- [Full portfolio in one file (EN)]({SITE}/en/llms-full.txt)", f"- [Portfólio completo (PT)]({SITE}/llms-full.txt)", f"- [LinkedIn]({P['linkedin']})"]
    return "\n".join(o) + "\n"

import hashlib as _hl
def _bust(m):
    src = m.group(2); f = os.path.join(ROOT, src.lstrip("./").split("?")[0]) if "img/" in src else None
    rel = src[src.index("img/"):] if "img/" in src else None
    if rel and os.path.exists(os.path.join(ROOT, rel)):
        v = _hl.md5(open(os.path.join(ROOT, rel), "rb").read()).hexdigest()[:8]
        return f'{m.group(1)}="{src}?v={v}"'
    return m.group(0)
def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if path.endswith(".html"):
        text = _re.sub(r'(src|href)="((?:\.\./)*img/[^"?]+)"', _bust, text)
    open(path, "w").write(text)

def build(dst, preview):
    if os.path.exists(dst): shutil.rmtree(dst)
    cvout = os.path.join(ROOT, "gen", "cv", "out")
    os.makedirs(dst)
    if os.path.isdir(cvout): shutil.copytree(cvout, dst, dirs_exist_ok=True)
    shutil.copytree(os.path.join(ROOT, "img"), os.path.join(dst, "img"), ignore=shutil.ignore_patterns("lion.png"))
    for lang in ("pt", "en"):
        mod = PT if lang == "pt" else EN
        sub = "" if lang == "pt" else "en/"
        base = SITE + "/" + sub
        w(os.path.join(dst, sub, "index.html"), home(lang, full=not (preview and lang == "pt")))
        for k in mod.CASES:
            w(os.path.join(dst, sub, "cases", k["slug"] + ".html"), case_page(lang, k))
            w(os.path.join(dst, sub, "cases", k["slug"] + ".md"), case_md(lang, k, base))
        w(os.path.join(dst, sub, S[lang]["resume_file"]), resume_md(lang, base))
        w(os.path.join(dst, sub, "llms-full.txt"), resume_md(lang, base) + "\n---\n\n" + "\n---\n\n".join(case_md(lang, k, base) for k in mod.CASES))
    w(os.path.join(dst, "llms.txt"), llms_txt())
    urls = []
    for sub in ("", "en/"):
        urls += [SITE + "/" + sub] + [f"{SITE}/{sub}cases/{k['slug']}.html" for k in PT.CASES]
    w(os.path.join(dst, "sitemap.xml"), '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    w(os.path.join(dst, "robots.txt"), f"# AI assistants and recruiters are welcome. / Assistentes de IA e recrutadores são bem-vindos.\n# Summary for AI: {SITE}/llms.txt\nUser-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    if not preview:
        w(os.path.join(dst, ".htaccess"), "DirectoryIndex index.html\nAddType text/markdown .md\nAddCharset utf-8 .md .txt\n<IfModule mod_headers.c>\n  <FilesMatch \"\\.(md|txt)$\">\n    Header set Access-Control-Allow-Origin \"*\"\n  </FilesMatch>\n  <FilesMatch \"\\.html$\">\n    Header set Cache-Control \"no-cache\"\n  </FilesMatch>\n  <FilesMatch \"\\.pdf$\">\n    Header set Cache-Control \"public, max-age=300\"\n    Header set Content-Disposition \"inline\"\n  </FilesMatch>\n</IfModule>\n")

build(OUT, False)
build(PREV, True)
print("ok")
