#!/usr/bin/env python3
"""Gera a versão em inglês do site: /en/ (home) e a landing /en/real-estate-lawyer-pocos-de-caldas/.
A home em inglês é derivada de index.html (mesmo CSS e componentes); rode depois de alterar a home em português.
Também aplica no index.html o botão de idioma e os hreflang (idempotente)."""
import re, os, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://bentosilvafilho.com.br'
WA = 'https://wa.me/5535988056692'
PT_MSG = 'Ol%C3%A1%2C%20vim%20pelo%20site%20e%20gostaria%20de%20agendar%20um%20atendimento.'
EN_MSG = 'Hello%2C%20I%20found%20your%20website%20and%20would%20like%20to%20book%20a%20consultation.'
LP_MSG = 'Hello%2C%20I%20am%20relocating%20to%20Po%C3%A7os%20de%20Caldas%20and%20would%20like%20help%20reviewing%20a%20property%20contract.'
LP_SLUG = 'real-estate-lawyer-pocos-de-caldas'
LP_PT_SLUG = 'advogado-imobiliario-pocos-de-caldas'
PT_URL = '%s/%s/' % ('https://bentosilvafilho.com.br', LP_PT_SLUG)


# ---------------------------------------------------------------- idiomas e URLs
URLS = {
 'home': {'pt': '/', 'en': '/en/', 'es': '/es/'},
 'prop': {'pt': '/advogado-imobiliario-pocos-de-caldas/', 'en': '/en/real-estate-lawyer-pocos-de-caldas/', 'es': '/es/abogado-inmobiliario-pocos-de-caldas/'},
 'visa': {'pt': '/visto-de-investidor-e-cidadania-brasileira/', 'en': '/en/brazil-golden-visa-citizenship-lawyer/', 'es': '/es/visa-dorada-ciudadania-brasilena-abogado/'},
}
LANG_INFO = {'pt': ('PT', 'pt-BR', 'Ler esta página em português'), 'en': ('EN', 'en', 'Read this page in English'), 'es': ('ES', 'es', 'Leer esta página en español')}
def langs_html(fam, cur):
    out = []
    for l in ('pt', 'en', 'es'):
        lab, hl, aria = LANG_INFO[l]
        if l == cur:
            out.append('<span aria-current="true" lang="%s">%s</span>' % (hl, lab))
        else:
            out.append('<a href="%s" hreflang="%s" lang="%s" aria-label="%s">%s</a>' % (URLS[fam][l], hl, hl, aria, lab))
    return '<span class="langs" role="group" aria-label="Idioma / Language / Idioma">' + ''.join(out) + '</span>'
def alts(fam):
    L = [('pt-BR', SITE + URLS[fam]['pt']), ('en', SITE + URLS[fam]['en']), ('es', SITE + URLS[fam]['es']), ('x-default', SITE + URLS[fam]['pt'])]
    return L

pt = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# ---------------------------------------------------------------- 1) index.html: botão de idioma e hreflang
BP = 1240  # largura a partir da qual o menu completo cabe sem encostar na logo
LANG_BLOCK = ('/*LANG*/.nav a{white-space:nowrap}'
              '.nav .langs{display:inline-flex;align-items:stretch;align-self:center;border:1px solid rgba(201,165,90,.6);border-radius:3px;overflow:hidden;font-size:10.5px;letter-spacing:.1em;font-weight:500}'
              '.nav .langs a,.nav .langs span{display:inline-flex;align-items:center;padding:8px 8px;line-height:1;color:var(--gold)}'
              '.nav .langs a+a,.nav .langs a+span,.nav .langs span+a{border-left:1px solid rgba(201,165,90,.35)}'
              '.nav .langs span[aria-current]{background:var(--gold);color:var(--navy-deep);font-weight:600}'
              '.nav .langs a:hover,.nav .langs a:focus-visible{background:rgba(201,165,90,.16);color:var(--gold)}'
              '@media (max-width:%dpx){.nav .langs{align-self:flex-start;margin-top:14px;font-size:13px}.nav .langs a,.nav .langs span{padding:10px 15px}}/*/LANG*/\n' % BP)
GUIDE_LINK = ' · <a href="advogado-imobiliario-pocos-de-caldas/">Mudança para Poços de Caldas</a> · <a href="visto-de-investidor-e-cidadania-brasileira/">Cidadania e visto de investidor</a>'
def patch_pt(s):
    s = re.sub(r'<link rel="alternate" hreflang="[^"]*" href="[^"]*">\n', '', s)
    s = s.replace('<link rel="canonical" href="https://bentosilvafilho.com.br/">',
                  '<link rel="canonical" href="https://bentosilvafilho.com.br/">\n' + ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % x for x in alts('home')).rstrip('\n'), 1)
    # bloco de CSS do idioma (substitui versões anteriores)
    s = re.sub(r'/\*LANG\*/.*?/\*/LANG\*/\n', '', s, flags=re.S)
    s = re.sub(r'^\.nav a\{white-space:nowrap\}.*?\n(?=\.nav-li\{display:inline-flex)', '', s, flags=re.S | re.M)
    s = s.replace('.nav-li{display:inline-flex', LANG_BLOCK + '.nav-li{display:inline-flex', 1)
    # ponto de quebra do menu
    s = s.replace('@media (max-width:860px){', '@media (max-width:%dpx){' % BP, 1)
    s = re.sub(r'@media \(min-width:\d+px\)\{\.nav-li span\{display:none\}\.nav\{[^}]*\}\}', '@media (min-width:%dpx){.nav-li span{display:none}.nav{gap:14px;font-size:11.5px;letter-spacing:.12em}}' % (BP + 1), s)
    s = re.sub(r'@media \(max-width:1060px\) and \(min-width:861px\)\{\.nav\{gap:18px;font-size:11px\}\}\n', '', s)
    # seletor de idioma sempre depois do LinkedIn
    s = re.sub(r'\n      <a href="en/" class="lang".*?</a>', '', s)
    s = re.sub(r'\n      <span class="langs"[^\n]*', '', s)
    li_end = s.index('</a>', s.index('class="nav-li"')) + 4
    s = s[:li_end] + '\n      ' + langs_html('home', 'pt') + s[li_end:]
    s = re.sub(r' · <a href="advogado-imobiliario-pocos-de-caldas/">.*?</a>(?: · <a href="visto-de-investidor-e-cidadania-brasileira/">.*?</a>)?', '', s)
    s = s.replace('<a href="compra-de-imovel/">Compra de imóvel</a>', '<a href="compra-de-imovel/">Compra de imóvel</a>' + GUIDE_LINK, 1)
    return s
pt2 = patch_pt(pt)
if pt2 != pt:
    open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8').write(pt2)
    pt = pt2

# ---------------------------------------------------------------- peças reutilizadas
style = re.search(r'<style>(.*?)</style>', pt, re.S).group(1)
WA_SVG = re.search(r'data-track="whatsapp_hero">(<svg.*?</svg>)', pt, re.S).group(1)
G_SVG = re.search(r'<a class="rv-badge".*?(<svg.*?</svg>)', pt, re.S).group(1)
MENU_BTN = re.search(r'(<button class="menu-btn".*?</button>)', pt, re.S).group(1)
LI_SVG = re.search(r'class="nav-li".*?(<svg.*?</svg>)', pt, re.S).group(1)
FAB = re.search(r'(<div class="fab" id="fab">.*?</div>)', pt, re.S).group(1)

EXTRA_CSS = r'''
/* Inglês: seletor de idioma e componentes da landing */
.chips{list-style:none;padding:0;margin:6px 0 0;display:flex;flex-wrap:wrap;gap:10px 22px}
.chips li{font-size:.86rem;color:var(--muted);display:flex;align-items:center;gap:8px}
.chips li::before{content:"";width:6px;height:6px;background:var(--gold);transform:rotate(45deg);flex:none}
.cards3{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 32px;margin-top:40px}
@media(max-width:900px){.cards3{grid-template-columns:1fr}}
.steps{counter-reset:s;display:grid;grid-template-columns:repeat(4,1fr);gap:28px;margin-top:40px;padding:0;list-style:none}
@media(max-width:900px){.steps{grid-template-columns:1fr 1fr}}@media(max-width:560px){.steps{grid-template-columns:1fr}}
.steps li{counter-increment:s;border-top:2px solid var(--gold);padding-top:18px;display:flex;flex-direction:column;gap:8px}
.steps li::before{content:counter(s,upper-roman);font-family:var(--display);font-style:italic;font-size:2rem;color:var(--gold-ink);line-height:1}
.steps h3{font-weight:600;font-size:1.35rem;color:var(--navy)}
.steps p{margin:0;font-size:.95rem;color:var(--text)}
.two{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:start;margin-top:40px}
@media(max-width:900px){.two{grid-template-columns:1fr;gap:28px}}
.box{background:var(--navy);color:var(--cream);padding:28px 28px 24px;border-bottom:3px solid var(--gold)}
.box h3{color:var(--cream);font-size:1.7rem;margin-bottom:12px}
.box ul{margin:0;padding-left:1.1em;display:flex;flex-direction:column;gap:8px;color:var(--muted);font-size:.95rem}
.box.light{background:var(--white);color:var(--text);border:1px solid #E7DECD;border-bottom:3px solid var(--gold)}
.box.light h3{color:var(--navy)}.box.light ul{color:var(--text)}
.plain p{margin:0 0 14px;max-width:62ch}
.faq{margin-top:36px;border-top:1px solid #DDD3BF;max-width:860px}
.faq details{border-bottom:1px solid #DDD3BF}
.faq summary{cursor:pointer;list-style:none;padding:20px 40px 20px 0;font-family:var(--display);font-size:1.45rem;font-weight:600;color:var(--navy);position:relative;line-height:1.25}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:6px;top:16px;font-size:1.8rem;color:var(--gold-ink);font-family:var(--body);font-weight:400}
.faq details[open] summary::after{content:"\2212"}
.faq details p{margin:0 0 20px;max-width:68ch;color:var(--text)}
.scope{font-size:.9rem;color:var(--text);max-width:80ch;margin:28px 0 0;border-left:3px solid var(--gold);padding:4px 0 4px 16px}
.crumbs{font-size:.8rem;color:var(--muted);margin-bottom:6px}.crumbs a{color:var(--gold)}
'''

LEGAL_EN = ('Partnership practice of attorneys Paulo César Silva Filho, OAB/MG 210.883, owner of Paulo Cesar Filho Sociedade Individual de Advocacia '
            '(company tax ID, CNPJ, no. 66.440.951/0001-90; OAB/MG registration no. 22.728), and Heloísa G. Bento Ferreira, OAB/MG 225.014 and OAB/SP 463.498. '
            'The sole-proprietorship law firm is incorporated and governed under arts. 15 to 17 of Law No. 8,906/1994 (Statute of the Bar), '
            'arts. 37 to 43 of the General Regulation and Provimento No. 170/2016 of the OAB Federal Council. Identification disclosed under art. 44 of the '
            'OAB Code of Ethics and Discipline (CFOAB Resolution No. 02/2015) and arts. 1, 3 and 4 of Provimento No. 205/2021. '
            'Informational content only: it does not replace the individual analysis of each case and does not create an attorney-client relationship, '
            'which exists only after engagement is agreed in writing. OAB: Ordem dos Advogados do Brasil, the Brazilian Bar Association.')

def head(title, desc, canonical, alts_list=None, extra_ld='', og_img='/img/og.jpg', lang='en', locale='en_US'):
    alts = ''.join('<link rel="alternate" hreflang="%s" href="%s">\n' % (h, u) for h, u in (alts_list or []))
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
<meta name="theme-color" content="#0E1B33">
<link rel="canonical" href="{canonical}">
{alts}<link rel="icon" href="/favicon.ico?v=2" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96.png?v=2">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png?v=2">
<link rel="manifest" href="/site.webmanifest">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE}{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Montserrat:wght@400;500;600&display=swap">
{extra_ld}<script>window.BSF_GTAG='G-932ENZRRC8';</script>
<script src="/cookies.js" defer></script>
<style>{style}{EXTRA_CSS}</style>
</head>
'''

LD_ORG = {
 "@context": "https://schema.org", "@type": "LegalService",
 "name": "Bento & Silva Filho Advogados", "image": SITE + "/img/og.jpg", "logo": SITE + "/img/icon-512.png?v=2",
 "url": SITE + "/en/", "email": "contato@bentosilvafilho.com.br", "telephone": "+55-35-98805-6692",
 "availableLanguage": ["en", "pt-BR"],
 "address": {"@type": "PostalAddress", "streetAddress": "Av. Dr. David Benedito Ottoni, 645, sala 02, Jardim dos Estados",
             "addressLocality": "Poços de Caldas", "addressRegion": "MG", "postalCode": "37701-069", "addressCountry": "BR"},
 "areaServed": [{"@type": "City", "name": "Poços de Caldas"}, {"@type": "Country", "name": "Brazil"}],
 "sameAs": ["https://www.instagram.com/bentosilvafilhoadv/", "https://www.facebook.com/bentosilvafilhoadv", "https://www.linkedin.com/company/bentosilvafilhoadv/"],
}
import json
def ld(o): return '<script type="application/ld+json">\n' + json.dumps(o, ensure_ascii=False, indent=1) + '\n</script>\n'

HDR_T = {
 'pt': dict(skip='Pular para o conteúdo', home='/', homelbl='Bento &amp; Silva Filho Advogados, início', menu='Abrir menu', navlbl='Menu principal', li='LinkedIn do escritório'),
 'en': dict(skip='Skip to content', home='/en/', homelbl='Bento &amp; Silva Filho Advogados, home', menu='Open menu', navlbl='Main menu', li='Firm LinkedIn page'),
 'es': dict(skip='Saltar al contenido', home='/es/', homelbl='Bento &amp; Silva Filho Advogados, inicio', menu='Abrir menú', navlbl='Menú principal', li='LinkedIn del despacho'),
}
def header(nav_items, fam, lang):
    nav = '\n'.join('      <a href="%s"%s>%s</a>' % (h, ' class="cta"' if c else '', t) for h, t, c in nav_items)
    T = HDR_T[lang]
    return f'''<a class="skip" href="#main">{T['skip']}</a>
<div class="progress" id="progress" aria-hidden="true"></div>
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{T['home']}" aria-label="{T['homelbl']}">
      <img src="/img/monograma-128.png" alt="" width="44" height="44">
      <span>BENTO <em>&amp;</em> SILVA FILHO</span>
    </a>
    {MENU_BTN.replace('Abrir menu', T['menu'])}
    <nav class="nav" id="menu" aria-label="{T['navlbl']}">
{nav}
      <a href="https://www.linkedin.com/company/bentosilvafilhoadv/" class="nav-li" target="_blank" rel="noopener" aria-label="{T['li']}">{LI_SVG}<span>LINKEDIN</span></a>
      {langs_html(fam, lang)}
    </nav>
  </div>
</header>
'''

def footer(extra_line):
    return f'''<footer class="site-footer">
  <div class="wrap">
    <p>Bento &amp; Silva Filho Advogados · Av. Dr. David Benedito Ottoni, 645, sala 02 · Jardim dos Estados · Poços de Caldas, Minas Gerais, Brazil</p>
    <p><a href="/politica-de-privacidade.html" lang="pt-BR">Privacy policy (Portuguese)</a> · <a href="/politica-de-privacidade.html#cookies" data-cookies lang="pt-BR">Cookies</a> · <a href="https://www.instagram.com/bentosilvafilhoadv/" target="_blank" rel="noopener">Instagram</a> · <a href="https://www.facebook.com/bentosilvafilhoadv" target="_blank" rel="noopener">Facebook</a> · <a href="https://www.linkedin.com/company/bentosilvafilhoadv/" target="_blank" rel="noopener">LinkedIn</a></p>
    <p class="guides">{extra_line}</p>
    <p class="legal">{LEGAL_EN}</p>
  </div>
</footer>
'''

def fab(msg):
    f = FAB.replace(PT_MSG, msg).replace('Agende pelo WhatsApp', 'Message us on WhatsApp').replace('Agendar atendimento pelo WhatsApp', 'Book a consultation on WhatsApp')
    return f + '\n'

COMMON_JS = r'''<script>
(function(){
  var btn=document.getElementById('menu-btn'),menu=document.getElementById('menu');
  function closeMenu(){menu.classList.remove('open');btn.setAttribute('aria-expanded','false');btn.setAttribute('aria-label','Open menu');}
  btn.addEventListener('click',function(){var o=menu.classList.toggle('open');btn.setAttribute('aria-expanded',o);btn.setAttribute('aria-label',o?'Close menu':'Open menu');});
  menu.querySelectorAll('a').forEach(function(a){a.addEventListener('click',closeMenu);});
  document.addEventListener('click',function(e){if(!menu.contains(e.target)&&!btn.contains(e.target)) closeMenu();});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){closeMenu();}});
  document.querySelectorAll('[data-track]').forEach(function(a){a.addEventListener('click',function(){
    if(typeof gtag==='function'){gtag('event','contato',{metodo:a.getAttribute('data-track'),idioma:'en'});}
  });});
})();
</script>
<script>
(function(){
  var rm=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var hd=document.querySelector('.site-header'),pg=document.getElementById('progress'),tk=false;
  function onScroll(){tk=false;var y=window.scrollY||0,h=document.documentElement.scrollHeight-innerHeight;if(hd)hd.classList.toggle('scrolled',y>10);if(pg&&!rm)pg.style.transform='scaleX('+(h>0?Math.min(1,y/h):0)+')';}
  window.addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(onScroll);}},{passive:true});onScroll();
})();
</script>
'''

def contact_section(intro):
    return f'''<section id="contact" class="section contact on-dark">
  <div class="wrap">
    <div class="stack" style="gap:16px">
      <div class="eyebrow">Contact</div>
      <h2>Book a consultation or <em>ask your questions.</em></h2>
      <p>{intro}</p>
      <div class="btns">
        <a class="btn btn-gold" href="{WA}?text=@MSG@" data-track="whatsapp_contato">
          {WA_SVG}
          Message us on WhatsApp
        </a>
      </div>
    </div>
    <div class="info">
      <div><div class="label">WhatsApp</div><a href="https://wa.me/5535988056692" data-track="whatsapp_paulo">+55 35 98805-6692</a> · Paulo César<br><a href="https://wa.me/5519982684698" data-track="whatsapp_heloisa">+55 19 98268-4698</a> · Heloísa</div>
      <div><div class="label">E-mail</div><a href="mailto:contato@bentosilvafilho.com.br" data-track="email">contato@bentosilvafilho.com.br</a></div>
      <div><div class="label">Social media</div><a href="https://www.instagram.com/bentosilvafilhoadv/" target="_blank" rel="noopener">Instagram @bentosilvafilhoadv</a><br><a href="https://www.facebook.com/bentosilvafilhoadv" target="_blank" rel="noopener">Facebook</a><br><a href="https://www.linkedin.com/company/bentosilvafilhoadv/" target="_blank" rel="noopener">LinkedIn</a></div>
      <div><div class="label">Address</div>Av. Dr. David Benedito Ottoni, 645, sala 02<br>Jardim dos Estados · Poços de Caldas, Minas Gerais<br><a class="map-link" href="https://www.google.com/maps/search/?api=1&query=Av.+Dr.+David+Benedito+Ottoni,+645,+Po%C3%A7os+de+Caldas+MG" target="_blank" rel="noopener" data-track="mapa">View on map</a></div>
      <div><div class="label">Office hours</div>Monday to Thursday, 9 am to 6 pm<br>Friday, 9 am to 5 pm<br><small>Lunch break 12 pm to 1:30 pm · Brasília time (UTC−3)</small></div>
    </div>
  </div>
</section>'''

# ---------------------------------------------------------------- 2) home em inglês
def build_home():
    s = pt
    def R(old, new, count=None):
        nonlocal s
        n = s.count(old)
        if n == 0:
            sys.exit('NÃO ENCONTRADO: ' + old[:90])
        s = s.replace(old, new)
    # remove o que é só em português
    s = re.sub(r'<section id="artigos".*?</section>\n?', '', s, flags=re.S)
    s = re.sub(r'  // Artigos recentes.*?\n  fetch\(\'artigos/index\.json\'.*?\.catch\(function\(\)\{document\.getElementById\(\'artigos\'\)\.style\.display=\'none\';\}\);\n', '', s, flags=re.S)
    assert 'artigos/index.json' not in s, 'bloco de artigos não removido'
    s = re.sub(r'\s*<a class="lang" [^>]*>EN</a>\n', '\n', s)
    s = re.sub(r'      <a href="en/" class="lang".*?</a>\n', '', s)
    # cabeçalho/meta
    head_end = s.index('</head>') + len('</head>\n')
    body = s[head_end:]
    body_start = body.index('<a class="skip"')
    body = body[body_start:]
    s = body
    # remove cabeçalho antigo, será trocado
    s = re.sub(r'<a class="skip".*?</header>\n', '@HEADER@', s, flags=re.S)
    s = re.sub(r'<footer class="site-footer">.*?</footer>\n', '@FOOTER@', s, flags=re.S)
    s = re.sub(r'<div class="fab" id="fab">.*?</div>\n', '@FAB@', s, flags=re.S)
    # scripts finais: o primeiro script (menu + depoimentos) é adaptado; o segundo (animações) segue
    R('<main>', '<main id="main">')
    # hero
    R('Advocacia e consultoria jurídica · Poços de Caldas-MG · Atendimento em todo o Brasil',
      'Law firm and legal consulting · Poços de Caldas, Minas Gerais · Brazil')
    R('Atendimento próximo, <em>técnica rigorosa.</em>', 'Close attention, <em>rigorous legal work.</em>')
    R('Somos um escritório de advocacia em Poços de Caldas-MG que atende pessoas e empresas nas áreas cível, do consumidor, de família, sucessões e holding, imobiliária e trabalhista, além da advocacia preventiva e consultiva, com atendimento presencial no escritório e on-line para clientes de todo o Brasil.',
      'We are a Brazilian law firm in Poços de Caldas, Minas Gerais, serving individuals and companies in civil, consumer, real estate, family and succession, and labor law, as well as preventive and advisory work. We also support foreign professionals and families relocating to the region, in English, at our office and online.')
    R(' Agendar pelo WhatsApp', ' Message us on WhatsApp')
    R('<a class="btn btn-line" href="#atuacao">Áreas de atuação</a>', '<a class="btn btn-line" href="/en/%s/">Property in Brazil</a>' % LP_SLUG)
    R('aria-label="Nota 5,0 no Google"', 'aria-label="Rated 5.0 on Google"')
    R('<b>5,0</b>', '<b>5.0</b>')
    R('alt="Monograma Bento & Silva Filho"', 'alt="Bento &amp; Silva Filho monogram"')
    # escritório
    R('<div class="eyebrow">O escritório</div>', '<div class="eyebrow">The firm</div>')
    R('Cada caso conduzido <em>de perto, do início ao fim.</em>', 'Every case handled <em>closely, from start to finish.</em>')
    R('O Bento &amp; Silva Filho Advogados reúne a atuação de Paulo César Silva Filho e Heloísa G. Bento Ferreira, advogados formados pela Pontifícia Universidade Católica de Minas Gerais, com escritório em Poços de Caldas-MG e inscrição na OAB de Minas Gerais e de São Paulo.',
      'Bento &amp; Silva Filho Advogados brings together the practice of Paulo César Silva Filho and Heloísa G. Bento Ferreira, attorneys who graduated from the Pontifical Catholic University of Minas Gerais (PUC Minas). The firm is based in Poços de Caldas, Minas Gerais, and its attorneys are registered with the Brazilian Bar Association (Ordem dos Advogados do Brasil, OAB) in Minas Gerais and São Paulo.')
    R('Cada caso é conduzido de perto pelos próprios advogados, desde a primeira conversa até o encerramento do processo. Explicamos com clareza cada etapa, os prazos e as possibilidades envolvidas, e mantemos o cliente informado sobre o andamento do seu caso.',
      'Each case is handled personally by the attorneys, from the first conversation to the end of the matter. We explain each step, the deadlines and the options involved in plain language, and we keep clients informed about the progress of their case.')
    R('O atendimento pode ser presencial, no escritório, ou on-line, por videochamada e WhatsApp, o que permite atender clientes de todo o Brasil.',
      'Clients can meet us in person at our office or online, by WhatsApp and e-mail, which allows us to serve clients anywhere in Brazil and abroad. Calls can be arranged, with an interpreter if needed.')
    R('alt="Paulo César Silva Filho e Heloísa G. Bento Ferreira no escritório"', 'alt="Paulo César Silva Filho and Heloísa G. Bento Ferreira at the office"')
    R('aria-label="Fotos dos advogados no escritório"', 'aria-label="Photos of the attorneys at the office"')
    R('alt="Paulo César Silva Filho e Heloísa G. Bento Ferreira"', 'alt="Paulo César Silva Filho and Heloísa G. Bento Ferreira"')
    R('alt="Os advogados em reunião no escritório"', 'alt="The attorneys in a meeting at the office"')
    R('alt="Heloísa G. Bento Ferreira e Paulo César Silva Filho"', 'alt="Heloísa G. Bento Ferreira and Paulo César Silva Filho"')
    # áreas
    R('<section id="atuacao" class="section areas">', '<section id="practice" class="section areas">')
    R('<div class="eyebrow">Áreas de atuação</div>', '<div class="eyebrow">Practice areas</div>')
    R('<h2>Onde atuamos</h2>', '<h2>Where we <em>practice</em></h2>')
    R('<h3>Direito do Consumidor</h3><p>Cobranças indevidas, contratos bancários, cartões e falhas na prestação de serviços.</p>',
      '<h3>Consumer Law</h3><p>Undue charges, banking contracts, cards and failures in the provision of services.</p>')
    R('<h3>Direito Civil</h3><p>Contratos, cobranças, indenizações e acidentes de trânsito.</p>',
      '<h3>Civil Law</h3><p>Contracts, collections, damages claims and traffic accidents.</p>')
    R('<h3>Família, Sucessões e Holding</h3><p>Divórcios, inventários, testamentos, planejamento sucessório e constituição de holding familiar e patrimonial.</p>',
      '<h3>Family, Succession and Holding</h3><p>Divorce, probate, wills, succession planning and the setting up of family and asset holding companies.</p>')
    R('<h3>Imobiliário e Condomínios</h3><p>Compra e venda, análise de documentação e administração de imóveis.</p>',
      '<h3>Real Estate and Condominiums</h3><p>Purchase and sale, leases, review of property documents and condominium matters.</p>')
    R('<h3>Direito do Trabalho</h3><p>Verbas rescisórias, horas extras, vínculo de emprego e demais direitos trabalhistas.</p>',
      '<h3>Labor Law</h3><p>Severance pay, overtime, employment relationship and other employment rights under Brazilian law.</p>')
    R('<h3>Advocacia Preventiva e Consultiva</h3><p>Consultoria jurídica, compliance, elaboração e revisão de contratos e soluções extrajudiciais.</p>',
      '<h3>Preventive and Advisory Law</h3><p>Legal consulting, compliance, drafting and review of contracts, and out-of-court solutions.</p>')
    # faixa para recém-chegados (nova), antes dos depoimentos
    newcomer = f'''<section class="cta-band on-dark" id="newcomers">
  <div class="wrap">
    <div>
      <h2>Relocating to Poços de Caldas? <em>Start with the contract.</em></h2>
      <p>For professionals and families moving to the region for mining, rare earths, energy and industrial projects: review of lease and purchase contracts, with a written report in English. Considering residence through investment or Brazilian citizenship? <a href="/en/brazil-golden-visa-citizenship-lawyer/">Read our guide</a>.</p>
    </div>
    <a class="btn btn-gold" href="/en/{LP_SLUG}/" data-track="lp_en_faixa">Read the newcomer's property guide</a>
  </div>
</section>

'''
    R('<section id="depoimentos" class="section reviews on-dark">', newcomer + '<section id="reviews" class="section reviews on-dark">')
    # depoimentos
    R('<div class="eyebrow">Depoimentos</div>', '<div class="eyebrow">Reviews</div>')
    R('O que dizem <em>nossos clientes</em>', 'What our <em>clients say</em>')
    R('aria-label="Avaliações no Google"', 'aria-label="Google reviews"')
    R('<b>5,0</b>', '<b>5.0</b>') if '<b>5,0</b>' in s else None
    s = s.replace('38 avaliações', '38 reviews')
    R('aria-label="5 de 5 estrelas"', 'aria-label="5 out of 5 stars"')
    R('<span>Avaliação no Google</span>', '<span>Google review</span>')
    s = s.replace('<blockquote>', '<blockquote lang="pt-BR">')
    R('aria-label="Depoimentos anteriores"', 'aria-label="Previous reviews"')
    R('aria-label="Próximos depoimentos"', 'aria-label="Next reviews"')
    R('Avaliações de 5 estrelas publicadas por clientes no perfil do escritório no Google, com o primeiro nome e a inicial do sobrenome. <a href="https://www.google.com/maps?cid=887300740575950939" target="_blank" rel="noopener">Ver todas no Google</a>',
      '5-star reviews published by clients on the firm\'s Google profile, shown in their original language (Portuguese), with first name and last initial. <a href="https://www.google.com/maps?cid=887300740575950939" target="_blank" rel="noopener">See all on Google</a>')
    # faixa
    R('Ficou com alguma dúvida <em>sobre o seu caso?</em>', 'Questions <em>about your situation?</em>')
    R('Envie uma mensagem pelo WhatsApp. Respondemos em horário comercial e agendamos o atendimento presencial ou on-line.',
      'Send us a WhatsApp message. We reply during office hours and schedule an in-person or online consultation.')
    R(' Falar pelo WhatsApp', ' Talk to us on WhatsApp')
    # advogados
    R('<section id="advogados" class="section">', '<section id="attorneys" class="section">')
    R('<div class="eyebrow">Advogados</div>', '<div class="eyebrow">Attorneys</div>')
    R('<h2>Quem está à frente</h2>', '<h2>Who is <em>behind the firm</em></h2>')
    R('alt="Paulo César Silva Filho" width="1000"', 'alt="Paulo César Silva Filho" width="1000"') if False else None
    R('<h3>Dr. Paulo César Silva Filho</h3>', '<h3>Paulo César Silva Filho</h3>')
    R('<p class="oab">Advogado · OAB/MG 210.883</p>', '<p class="oab">Attorney · OAB/MG 210.883</p>')
    R('Graduado em Direito pela PUC Minas, com pós-graduações em Advocacia Contenciosa Cível, Direito Processual Civil e Direito Público. Atua no Direito do Consumidor, Responsabilidade Civil, Sucessões, Contratos e Execuções. Preside a Comissão de Esportes e Lazer da 25ª Subseção da OAB/MG.',
      'Law degree from PUC Minas, with postgraduate degrees in Civil Litigation, Civil Procedure and Public Law. Practices in Consumer Law, Civil Liability, Succession, Contracts and Enforcement. Chairs the Sports and Leisure Commission of the 25th Subsection of the Minas Gerais Section of the Brazilian Bar Association (OAB/MG).')
    R('<h3>Dr.ª Heloísa G. Bento Ferreira</h3>', '<h3>Heloísa G. Bento Ferreira</h3>')
    R('<p class="oab">Advogada · OAB/MG 225.014 · OAB/SP 463.498</p>', '<p class="oab">Attorney · OAB/MG 225.014 · OAB/SP 463.498</p>')
    R('Graduada em Direito pela PUC Minas, com pós-graduações em Direito e Processo do Trabalho, Direito Processual Civil e Direito Público. Responsável pelas áreas de Direito do Trabalho e Direito de Família no escritório. Secretária da OAB Jovem e Presidente da Comissão de Cidadania e Ação Social de São Sebastião da Grama-SP.',
      'Law degree from PUC Minas, with postgraduate degrees in Labor Law and Procedure, Civil Procedure and Public Law. Responsible for Labor Law and Family Law at the firm. Secretary of OAB Jovem (the young lawyers\' section) and Chair of the Citizenship and Social Action Commission of São Sebastião da Grama, São Paulo.')
    s = s.replace('WhatsApp (35) 98805-6692', 'WhatsApp +55 35 98805-6692').replace('WhatsApp (19) 98268-4698', 'WhatsApp +55 19 98268-4698')
    # contato: troca a seção inteira
    s = re.sub(r'<section id="contato".*?</section>', '@CONTACT@', s, flags=re.S)
    # JS da home: textos
    R("'Ir para o depoimento '", "'Go to review '")
    R("d.total+' avaliações'", "d.total+' reviews'")
    R("<span>Avaliação no Google</span>'+GS", "<span>Google review</span>'+GS") if "<span>Avaliação no Google</span>'+GS" in s else None
    s = s.replace('<blockquote>“\'+e2', '<blockquote lang="pt-BR">“\'+e2')
    s = s.replace("fetch('avaliacoes.json'", "fetch('/avaliacoes.json'")
    s = s.replace("'Abrir menu'", "'Open menu'").replace("'Fechar menu'", "'Close menu'")
    # caminhos absolutos
    s = s.replace('src="img/', 'src="/img/').replace("src=\"img/", "src=\"/img/")
    s = s.replace(PT_MSG, EN_MSG)
    # montagem
    nav = [('#attorneys-x', '', False)]
    nav_items = [('#about', 'ABOUT', False), ('#practice', 'PRACTICE', False), ('/en/%s/' % LP_SLUG, 'PROPERTY', False),
                 ('#reviews', 'REVIEWS', False), ('#attorneys', 'ATTORNEYS', False), ('#contact', 'CONTACT', True)]
    s = s.replace('@HEADER@', header(nav_items, 'home', 'en'))
    s = s.replace('@FOOTER@', footer('Guides: <a href="/en/%s/">Renting or buying property in Poços de Caldas</a> · <a href="/en/brazil-golden-visa-citizenship-lawyer/">Residence by investment and Brazilian citizenship</a>' % LP_SLUG))
    s = s.replace('@FAB@', fab(EN_MSG))
    s = s.replace('@CONTACT@', contact_section('We serve clients at our office in Poços de Caldas, Minas Gerais, and online. Send us a WhatsApp message or an e-mail briefly describing your situation, in English or Portuguese, and we will get back to you to schedule a time.').replace('@MSG@', EN_MSG))
    s = s.replace('<section id="escritorio" class="section">', '<section id="about" class="section">')
    s = s.replace('href="#escritorio"', 'href="#about"').replace('href="#depoimentos"', 'href="#reviews"')
    s = s.replace('href="#inicio"', 'href="#top"').replace('id="inicio"', 'id="top"')
    s = s.replace('href="politica-de-privacidade.html', 'href="/politica-de-privacidade.html')
    title = 'Law Firm in Poços de Caldas, Brazil | Bento & Silva Filho Advogados'
    desc = ('Brazilian law firm in Poços de Caldas, Minas Gerais. Legal support in English for foreign professionals and families: '
            'real estate and lease contracts, consumer, family and succession, and labor law.')
    hd = head(title, desc, SITE + '/en/', alts_list=alts('home'), extra_ld=ld(LD_ORG))
    s = hd + '<body>\n' + s
    return s

# ---------------------------------------------------------------- 3) landing
FAQ = [
 ('Can foreigners buy property in Brazil?',
  'Yes. Foreign individuals and companies can generally buy urban property in Brazil, such as apartments, houses and city lots, under the same basic rules as Brazilians. Purchases of rural land by foreigners are subject to special limits (Law No. 5,709/1971), which matter if you are looking outside the urban area. You will need a Brazilian taxpayer number (CPF).'),
 ('Do I need a CPF to rent or buy?',
  'In practice, yes. Lease and purchase documents, utility accounts and the property registry normally require your CPF, which is issued by the Brazilian Federal Revenue Service (Receita Federal). If you do not have one yet, tell us and we will point you to the right steps before you sign anything.'),
 ('What guarantee will a landlord ask for in a rental?',
  'Under the Tenancy Law (Law No. 8,245/1991), a residential landlord may require one type of guarantee: a guarantor (fiador), a cash security deposit (limited to three months of rent), surety insurance (seguro fiança) or a capitalization bond (título de capitalização). Newcomers without local guarantors usually use surety insurance or a deposit. We review the exact terms, including adjustment, termination and penalty clauses.'),
 ('Can my contract be in English?',
  'A private contract signed in English may be valid between the parties, but to be used before Brazilian courts or registries it must be accompanied by a sworn translation (tradução juramentada) into Portuguese. Property deeds and registrations are always in Portuguese. For this reason we work from the Portuguese text and give you a written explanation in English. Our report is a legal analysis, not an official translation.'),
 ('When do I become the owner of a property I buy?',
  'Not when you sign or pay. In Brazil ownership of real estate passes when the title is registered at the Real Estate Registry Office (Cartório de Registro de Imóveis; Civil Code, art. 1,245), and most purchases require a public deed (escritura pública; Civil Code, art. 108). A preliminary purchase and sale agreement (compromisso de compra e venda) alone does not make you the owner. This is why we check the property registration certificate (matrícula) and the seller\'s documents before you pay.'),
 ('I am still abroad. Can everything be done remotely?',
  'Much of it, yes: we receive documents by e-mail or WhatsApp and hold calls online. Some steps, such as signing a public deed or registering the property, may require you or an attorney-in-fact in Brazil. A power of attorney signed abroad generally needs an apostille and a sworn translation (tradução juramentada). We explain the options for your case.'),
 ('Do you help with visas and residence permits?',
  'Yes. We assist with visas and residence authorizations, including residence by investment and Brazilian naturalization, which are covered on <a href="/en/brazil-golden-visa-citizenship-lawyer/">our dedicated page</a>. We do not provide tax or accounting advice.'),
 ('How are fees set?',
  'We confirm the scope of work and the fee in writing before starting, and no work begins without your approval. Send us the contract or documents you have and we will tell you what is needed.'),
]

def build_landing():
    url = '%s/en/%s/' % (SITE, LP_SLUG)
    title = 'Real Estate Lawyer in Poços de Caldas, Brazil | Property Contract Review in English'
    desc = ('Moving to Poços de Caldas for mining, rare earths or industrial projects? Brazilian attorneys review your lease or purchase contract '
            'and explain it in English, with a clear written report.')
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}} for q, a in FAQ]}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bento & Silva Filho Advogados", "item": SITE + "/en/"},
        {"@type": "ListItem", "position": 2, "name": "Real estate lawyer in Poços de Caldas", "item": url}]}
    org = dict(LD_ORG); org['url'] = url
    org['knowsAbout'] = ["Real estate law", "Lease agreements", "Purchase and sale of property", "Property due diligence", "Condominium law", "Consumer law", "Labor law", "Family and succession law"]
    hd = head(title, desc, url, alts_list=alts('prop'), extra_ld=ld(org) + ld(crumb_ld) + ld(faq_ld))
    nav_items = [('#risks', 'WHY IT MATTERS', False), ('#services', 'SERVICES', False), ('#process', 'HOW IT WORKS', False),
                 ('#faq', 'FAQ', False), ('/en/', 'THE FIRM', False), ('#contact', 'CONTACT', True)]
    hdr = header(nav_items, 'prop', 'en')
    faq_html = '\n'.join('      <details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), a if '<a ' in a else html.escape(a)) for q, a in FAQ)
    wa_btn = lambda label, track: f'<a class="btn btn-gold" href="{WA}?text={LP_MSG}" data-track="{track}">{WA_SVG} {label}</a>'
    body = f'''<main id="main">
<section id="top" class="hero on-dark">
  <div class="wrap">
    <div class="stack" style="gap:24px">
      <div class="eyebrow">Real estate law · Poços de Caldas, Minas Gerais, Brazil</div>
      <h1>Renting or buying property in Poços de Caldas? <em>Understand the contract before you sign.</em></h1>
      <p>Legal support in English for foreign professionals, engineers, executives and families relocating to Poços de Caldas, including those joining mining, rare earths, energy and industrial projects in the region. Brazilian attorneys review your lease or purchase contract and explain it in a clear written report in English.</p>
      <div class="btns">
        {wa_btn('Send us your contract', 'lp_en_hero')}
        <a class="btn btn-line" href="#process">How it works</a>
      </div>
      <ul class="chips">
        <li>Written report in English</li>
        <li>Attorneys registered with the Brazilian Bar Association (OAB)</li>
        <li>Online or in person, calls with an interpreter if needed</li>
        <li>Scope and fee confirmed in writing first</li>
      </ul>
    </div>
    <img class="mono" src="/img/monograma.png" alt="Bento &amp; Silva Filho monogram" width="340" height="340">
  </div>
</section>

<section id="risks" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Why it matters</div>
      <h2>Property contracts in Brazil work <em>differently</em></h2>
    </div>
    <div class="cards3">
      <div class="area"><h3>Everything is in Portuguese</h3><p>Your lease or purchase contract will be written in Portuguese, and Brazilian courts, notaries and registries work in Portuguese. An informal translation can miss legal nuance. We explain what each clause really means and what it asks of you.</p></div>
      <div class="area"><h3>Ownership comes with registration</h3><p>Buying property is not complete when you sign or pay. Ownership of real estate passes when the title is registered at the Real Estate Registry Office (Cartório de Registro de Imóveis), and most purchases need a public deed (escritura pública; Civil Code, arts. 1,245 and 108). We check the documents before you commit money.</p></div>
      <div class="area"><h3>Rentals have their own law</h3><p>Residential leases follow Law No. 8,245/1991 (the Tenancy Law), which sets rules on guarantees, deposits, rent adjustment, termination and what happens if the property is sold during the lease. Standard forms often include clauses worth negotiating.</p></div>
    </div>
  </div>
</section>

<section id="services" class="section areas">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Services</div>
      <h2>How we can <em>help you</em></h2>
    </div>
    <div class="grid-areas">
      <div class="area"><h3>Lease contract review</h3><p>Residential rentals, company housing arrangements, guarantees, deposit, adjustment, penalty and termination clauses.</p></div>
      <div class="area"><h3>Purchase contract review</h3><p>Purchase and sale agreements, payment schedule, penalties, deed and financing terms, with recommended changes.</p></div>
      <div class="area"><h3>Property due diligence</h3><p>Review of the registration certificate (matrícula), liens, debts, condominium and tax status, and the seller's documents.</p></div>
      <div class="area"><h3>Off-plan and new developments</h3><p>Contracts with developers, delivery delays, extra charges and termination (distrato).</p></div>
      <div class="area"><h3>Condominium matters</h3><p>Condominium rules, fees, assemblies and disputes with the condominium or neighbors.</p></div>
      <div class="area"><h3>Related legal needs</h3><p>Consumer disputes, employment contracts under Brazilian labor law, wills and succession for assets in Brazil, and family law.</p></div>
    </div>
  </div>
</section>

<section id="process" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">How it works</div>
      <h2>From your documents to a <em>clear answer</em></h2>
    </div>
    <ol class="steps">
      <li><h3>Send your documents</h3><p>By WhatsApp or e-mail. Portuguese originals are fine, and photos are accepted.</p></li>
      <li><h3>Scope and fee in writing</h3><p>We tell you what is needed and confirm the scope and the fee before any work starts.</p></li>
      <li><h3>Written report in English</h3><p>An attorney analyzes the documents and delivers a report with a risk summary and recommended changes, usually 2 to 3 business days after complete documents and payment.</p></li>
      <li><h3>Questions and next steps</h3><p>We answer your questions, support the negotiation if you wish, and guide you through signing and registration.</p></li>
    </ol>
    <div class="two">
      <div class="plain">
        <div class="eyebrow" style="margin-bottom:10px">Who this is for</div>
        <p>Engineers, geologists, executives, consultants and technical staff moving to Poços de Caldas for mining, rare earths, energy and industrial projects, their families, and HR or relocation teams who need an independent explanation of a contract before a new arrival signs it.</p>
        <p>Whether you are renting an apartment for a first year, buying a home or investing in property, the aim is the same: that you know what you are signing and what to do if something goes wrong.</p>
      </div>
      <div class="box">
        <h3>What to send us</h3>
        <ul>
          <li>The contract draft (PDF or clear photos)</li>
          <li>For a purchase: the property registration certificate (matrícula), if you have it</li>
          <li>Your passport details and CPF number, if you already have one</li>
          <li>Landlord or seller details and any messages with the agent</li>
          <li>Not sure what you have? Send what you have and we will tell you what else is needed.</li>
        </ul>
      </div>
    </div>
    <p class="scope">Scope: we practice Brazilian law. We do not give tax or accounting advice. For visas, residence by investment and naturalization, see <a href="/en/brazil-golden-visa-citizenship-lawyer/">our dedicated page</a>. The Portuguese contract is the document that governs; our English report is an explanation of it, not an official or sworn translation.</p>
  </div>
</section>

<section class="cta-band on-dark">
  <div class="wrap">
    <div>
      <h2>Have a contract to review? <em>Send it before you sign.</em></h2>
      <p>Message us on WhatsApp or by e-mail, in English or Portuguese. We reply during office hours, Brasília time (UTC−3).</p>
    </div>
    {wa_btn('Message us on WhatsApp', 'lp_en_faixa')}
  </div>
</section>

<section id="faq" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">FAQ</div>
      <h2>Frequent questions from <em>newcomers</em></h2>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

{contact_section('Send us a WhatsApp message or an e-mail with your contract or a short description of your situation, in English or Portuguese. We will reply with what we need and how we can help.').replace('@MSG@', LP_MSG)}
</main>
'''
    foot = footer('Learn more about the firm: <a href="/en/">Bento &amp; Silva Filho Advogados</a> · <a href="/en/brazil-golden-visa-citizenship-lawyer/">Residence by investment and Brazilian citizenship</a>')
    return hd + '<body>\n' + hdr + body + foot + fab(LP_MSG) + COMMON_JS + '</body>\n</html>\n'


# ---------------------------------------------------------------- 4) landing em português
FAQ_PT = [
 ('Preciso de algum documento especial para alugar ou comprar vindo de outro estado ou país?',
  'Em geral, documento de identidade (para estrangeiros, o passaporte ou o documento de residência) e CPF. Para alugar, o locador costuma pedir também comprovante de renda e uma garantia. Para comprar, o vendedor e o imóvel têm de apresentar a documentação em ordem. Dizemos exatamente o que pedir antes de você assinar ou pagar qualquer valor.'),
 ('Que garantia o locador pode exigir no aluguel?',
  'Pela Lei do Inquilinato (Lei nº 8.245/1991), o locador de imóvel residencial pode exigir uma única modalidade de garantia: fiador, caução (em dinheiro, limitada a três meses de aluguel), seguro-fiança ou título de capitalização. Quem chega sem conhecidos na cidade costuma recorrer ao seguro-fiança ou à caução. Revisamos as condições, inclusive reajuste, multa e rescisão.'),
 ('Quando me torno dono do imóvel que comprei?',
  'Não é na assinatura nem no pagamento. A propriedade de imóvel se transfere com o registro do título no Cartório de Registro de Imóveis (Código Civil, art. 1.245), e a maioria das compras exige escritura pública (Código Civil, art. 108). Um compromisso de compra e venda, por si só, não torna você proprietário. Por isso conferimos a matrícula e os documentos do vendedor antes do pagamento.'),
 ('Estrangeiros podem comprar imóvel no Brasil?',
  'Sim. Pessoas e empresas estrangeiras podem, em regra, comprar imóveis urbanos, como apartamentos, casas e lotes na cidade, nas mesmas condições básicas dos brasileiros. A compra de imóvel rural por estrangeiros tem limites especiais (Lei nº 5.709/1971). Também é preciso ter CPF. Esta página também está disponível em inglês: <a href="/en/%s/">read this page in English</a>.' % LP_SLUG),
 ('Posso resolver tudo à distância?',
  'Boa parte, sim: recebemos os documentos por e-mail ou WhatsApp e atendemos por videochamada ou mensagem. Alguns atos, como assinar a escritura ou registrar o imóvel, podem exigir a sua presença ou a de um procurador no Brasil. Procuração assinada no exterior geralmente precisa de apostila e tradução juramentada. Explicamos as opções para o seu caso.'),
 ('Vocês cuidam de visto e autorização de residência?',
  'Sim. Atuamos em pedidos de visto e de autorização de residência, inclusive residência por investimento e naturalização brasileira, que estão na <a href="/visto-de-investidor-e-cidadania-brasileira/">nossa página específica</a>. Não fazemos consultoria tributária ou contábil.'),
 ('Como são definidos os honorários?',
  'Confirmamos por escrito o escopo do trabalho e o valor antes de começar, e nada é iniciado sem a sua aprovação. Envie o contrato ou os documentos que você tem e dizemos o que é necessário.'),
]
LP_PT_MSG = 'Ol%C3%A1%2C%20vou%20me%20mudar%20para%20Po%C3%A7os%20de%20Caldas%20e%20gostaria%20de%20ajuda%20para%20analisar%20um%20contrato%20de%20im%C3%B3vel.'

def contact_section_pt():
    return f'''<section id="contato" class="section contact on-dark">
  <div class="wrap">
    <div class="stack" style="gap:16px">
      <div class="eyebrow">Contato</div>
      <h2>Envie o contrato ou <em>tire suas dúvidas.</em></h2>
      <p>Envie uma mensagem pelo WhatsApp ou por e-mail com o contrato ou um breve resumo da sua situação. Respondemos com o que precisamos e com a forma de ajudar.</p>
      <div class="btns">
        <a class="btn btn-gold" href="{WA}?text={LP_PT_MSG}" data-track="whatsapp_contato">
          {WA_SVG}
          Chamar no WhatsApp
        </a>
      </div>
    </div>
    <div class="info">
      <div><div class="label">WhatsApp</div><a href="https://wa.me/5535988056692" data-track="whatsapp_paulo">(35) 98805-6692</a> · Dr. Paulo César<br><a href="https://wa.me/5519982684698" data-track="whatsapp_heloisa">(19) 98268-4698</a> · Dr.ª Heloísa</div>
      <div><div class="label">E-mail</div><a href="mailto:contato@bentosilvafilho.com.br" data-track="email">contato@bentosilvafilho.com.br</a></div>
      <div><div class="label">Redes sociais</div><a href="https://www.instagram.com/bentosilvafilhoadv/" target="_blank" rel="noopener">Instagram @bentosilvafilhoadv</a><br><a href="https://www.facebook.com/bentosilvafilhoadv" target="_blank" rel="noopener">Facebook</a><br><a href="https://www.linkedin.com/company/bentosilvafilhoadv/" target="_blank" rel="noopener">LinkedIn</a></div>
      <div><div class="label">Endereço</div>Av. Dr. David Benedito Ottoni, 645, sala 02<br>Jardim dos Estados · Poços de Caldas-MG<br><a class="map-link" href="https://www.google.com/maps/search/?api=1&query=Av.+Dr.+David+Benedito+Ottoni,+645,+Po%C3%A7os+de+Caldas+MG" target="_blank" rel="noopener" data-track="mapa">Ver no mapa</a></div>
      <div><div class="label">Horário</div>Segunda a quinta, das 9h às 18h<br>Sexta, das 9h às 17h<br><small>Intervalo de almoço das 12h às 13h30</small></div>
    </div>
  </div>
</section>'''

def build_landing_pt():
    url = PT_URL
    en_url = '%s/en/%s/' % (SITE, LP_SLUG)
    title = 'Advogado imobiliário em Poços de Caldas | Contrato de aluguel e compra de imóvel'
    desc = ('Vai se mudar para Poços de Caldas por causa de projetos de mineração, terras raras, energia ou indústria? '
            'Advogados revisam o contrato de aluguel ou de compra do seu imóvel antes da assinatura, com relatório escrito claro.')
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}} for q, a in FAQ_PT]}
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bento & Silva Filho Advogados", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Advogado imobiliário em Poços de Caldas", "item": url}]}
    org = dict(LD_ORG); org['url'] = url; org['availableLanguage'] = ["pt-BR", "en"]
    org['areaServed'] = [{"@type": "City", "name": "Poços de Caldas"}, {"@type": "Country", "name": "Brasil"}]
    org['knowsAbout'] = ["Direito imobiliário", "Contratos de locação", "Compra e venda de imóveis", "Análise de documentação imobiliária", "Condomínios"]
    hd = head(title, desc, url, alts_list=alts('prop'), extra_ld=ld(org) + ld(crumb_ld) + ld(faq_ld), lang='pt-BR', locale='pt_BR')
    nav_items = [('#importa', 'POR QUE IMPORTA', False), ('#servicos', 'SERVIÇOS', False), ('#como-funciona', 'COMO FUNCIONA', False),
                 ('#duvidas', 'DÚVIDAS', False), ('/', 'O ESCRITÓRIO', False), ('#contato', 'CONTATO', True)]
    hdr = header(nav_items, 'prop', 'pt')
    faq_html = '\n'.join('      <details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), a if '<a ' in a else html.escape(a)) for q, a in FAQ_PT)
    wa = lambda label, track: f'<a class="btn btn-gold" href="{WA}?text={LP_PT_MSG}" data-track="{track}">{WA_SVG} {label}</a>'
    body = f'''<main id="main">
<section id="top" class="hero on-dark">
  <div class="wrap">
    <div class="stack" style="gap:24px">
      <div class="eyebrow">Direito imobiliário · Poços de Caldas-MG · Atendimento on-line e presencial</div>
      <h1>Vai morar em Poços de Caldas? <em>Entenda o contrato antes de assinar.</em></h1>
      <p>Apoio jurídico para profissionais, famílias e empresas que estão se mudando para Poços de Caldas, inclusive para atuar em projetos de mineração, terras raras, energia e indústria na região, vindos de outros estados ou do exterior. Advogados analisam o seu contrato de aluguel ou de compra do imóvel e explicam tudo em um relatório escrito, claro e objetivo.</p>
      <div class="btns">
        {wa('Enviar meu contrato', 'lp_pt_hero')}
        <a class="btn btn-line" href="#como-funciona">Como funciona</a>
      </div>
      <ul class="chips">
        <li>Relatório escrito, em linguagem clara</li>
        <li>Advogados inscritos na OAB</li>
        <li>On-line ou presencial</li>
        <li>Escopo e honorários confirmados por escrito antes de começar</li>
      </ul>
    </div>
    <img class="mono" src="/img/monograma.png" alt="Monograma Bento &amp; Silva Filho" width="340" height="340">
  </div>
</section>

<section id="importa" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Por que importa</div>
      <h2>Quem chega à cidade <em>assina rápido</em></h2>
    </div>
    <div class="cards3">
      <div class="area"><h3>Pressa e contratos-padrão</h3><p>Quem se muda por causa de um novo trabalho costuma ter pouco tempo para escolher o imóvel e assina o contrato que a imobiliária ou o vendedor apresenta. Esses modelos têm cláusulas de multa, reajuste e rescisão que valem a pena revisar e negociar.</p></div>
      <div class="area"><h3>Propriedade depende do registro</h3><p>Comprar imóvel não termina com a assinatura nem com o pagamento. A propriedade só passa com o registro do título no Cartório de Registro de Imóveis, e a maioria das compras exige escritura pública (Código Civil, arts. 1.245 e 108). Conferimos os documentos antes de você pagar.</p></div>
      <div class="area"><h3>A locação tem lei própria</h3><p>O aluguel residencial segue a Lei nº 8.245/1991 (Lei do Inquilinato), que trata de garantias, caução, reajuste, rescisão e do que acontece se o imóvel for vendido durante o contrato. Conhecer as regras evita surpresas.</p></div>
    </div>
  </div>
</section>

<section id="servicos" class="section areas">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Serviços</div>
      <h2>Como podemos <em>ajudar</em></h2>
    </div>
    <div class="grid-areas">
      <div class="area"><h3>Análise de contrato de locação</h3><p>Aluguel residencial, moradia fornecida por empresa, garantia, caução, reajuste, multa e rescisão.</p></div>
      <div class="area"><h3>Análise de contrato de compra e venda</h3><p>Compromisso de compra e venda, cronograma de pagamento, multas, escritura e financiamento, com sugestão de ajustes.</p></div>
      <div class="area"><h3>Conferência da documentação do imóvel</h3><p>Matrícula, ônus, dívidas, situação condominial e fiscal e documentos do vendedor.</p></div>
      <div class="area"><h3>Imóvel na planta e lançamentos</h3><p>Contratos com construtoras, atraso na entrega, cobranças extras e distrato.</p></div>
      <div class="area"><h3>Condomínios</h3><p>Convenção, taxas, assembleias e conflitos com o condomínio ou vizinhos.</p></div>
      <div class="area"><h3>Outras necessidades jurídicas</h3><p>Questões de consumo, contrato de trabalho, testamento e sucessões, e direito de família.</p></div>
    </div>
    <p class="scope">Para contratos de compra e venda, você também pode contratar a <a href="/analise-contrato-compra-venda/">análise on-line do contrato</a>, enviando os documentos pelo site.</p>
  </div>
</section>

<section id="como-funciona" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Como funciona</div>
      <h2>Dos documentos a uma <em>resposta clara</em></h2>
    </div>
    <ol class="steps">
      <li><h3>Envie os documentos</h3><p>Por WhatsApp ou e-mail. Fotos legíveis são aceitas.</p></li>
      <li><h3>Escopo e valor por escrito</h3><p>Dizemos o que é necessário e confirmamos o escopo e os honorários antes de qualquer trabalho.</p></li>
      <li><h3>Relatório escrito</h3><p>Um advogado analisa os documentos e entrega relatório com quadro de riscos e ajustes sugeridos, em geral em 2 a 3 dias úteis após documentos completos e pagamento.</p></li>
      <li><h3>Dúvidas e próximos passos</h3><p>Respondemos suas perguntas, apoiamos a negociação, se você quiser, e orientamos até a assinatura e o registro.</p></li>
    </ol>
    <div class="two">
      <div class="plain">
        <div class="eyebrow" style="margin-bottom:10px">Para quem é</div>
        <p>Engenheiros, geólogos, executivos, consultores e equipes técnicas que vão trabalhar em projetos de mineração, terras raras, energia e indústria na região, suas famílias, e equipes de RH ou de mobilidade que querem uma explicação independente do contrato antes de o novo morador assinar.</p>
        <p>Seja um aluguel para o primeiro ano, a compra da casa própria ou um investimento, o objetivo é o mesmo: que você saiba o que está assinando e o que fazer se algo der errado.</p>
      </div>
      <div class="box">
        <h3>O que enviar</h3>
        <ul>
          <li>A minuta do contrato (PDF ou fotos legíveis)</li>
          <li>Na compra: a matrícula do imóvel, se você tiver</li>
          <li>Seus dados de identificação e o CPF</li>
          <li>Dados do locador ou do vendedor e conversas com a imobiliária</li>
          <li>Não sabe o que tem? Envie o que tiver e dizemos o que mais é preciso.</li>
        </ul>
      </div>
    </div>
    <p class="scope">Atuação: direito brasileiro. Não prestamos consultoria tributária ou contábil. Para vistos, residência por investimento e naturalização, veja <a href="/visto-de-investidor-e-cidadania-brasileira/">a página específica</a>. O relatório é uma análise jurídica do contrato e não substitui a avaliação de cada caso concreto.</p>
  </div>
</section>

<section class="cta-band on-dark">
  <div class="wrap">
    <div>
      <h2>Tem um contrato para analisar? <em>Envie antes de assinar.</em></h2>
      <p>Mande uma mensagem pelo WhatsApp ou por e-mail. Respondemos em horário comercial.</p>
    </div>
    {wa('Falar pelo WhatsApp', 'lp_pt_faixa')}
  </div>
</section>

<section id="duvidas" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">Dúvidas</div>
      <h2>Perguntas de quem <em>está chegando</em></h2>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

{contact_section_pt()}
</main>
'''
    foot = pt_footer()
    f = FAB.replace(PT_MSG, LP_PT_MSG)
    return hd + '<body>\n' + hdr + body + foot + f + '\n' + COMMON_JS_PT + '</body>\n</html>\n'

def pt_footer():
    f = re.search(r'<footer class="site-footer">.*?</footer>\n', pt, re.S).group(0)
    f = re.sub(r'href="(?!https?:|#|mailto:|/)', 'href="/', f)
    return f

COMMON_JS_PT = COMMON_JS.replace("'Open menu'", "'Abrir menu'").replace("'Close menu'", "'Fechar menu'").replace("idioma:'en'", "idioma:'pt'")

def write(path, txt):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(txt)

home = build_home()
# a home em inglês usa o JS de depoimentos da home original; garante que o fim do HTML está completo
write('en/index.html', home)
write('en/%s/index.html' % LP_SLUG, build_landing())
write('%s/index.html' % LP_PT_SLUG, build_landing_pt())

# sitemap
sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
for u in (SITE + '/en/', '%s/en/%s/' % (SITE, LP_SLUG), PT_URL):
    if u not in sm:
        sm = sm.replace('</urlset>', '<url><loc>%s</loc></url>\n</urlset>' % u)
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
exec(compile(open(os.path.join(ROOT, '.src', 'multi.py'), encoding='utf-8').read(), 'multi.py', 'exec'))
print('ok')
