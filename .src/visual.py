# Modelo visual das seis landings (imóvel e residência/cidadania, em PT, EN e ES).
# Executado no fim de multi.py, no mesmo namespace; sobrescreve as seis páginas.
import json as _json, math as _math

ICONS = _json.load(open(os.path.join(ROOT, '.src', 'icons.json'), encoding='utf-8'))

def ic(name, cls='ic'):
    return '<span class="%s" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">%s</svg></span>' % (cls, ICONS[name])

def hero_art(center, orbit, label):
    g = []
    g.append('<circle cx="170" cy="170" r="150" fill="none" stroke="#C9A55A" stroke-width="1.6"/>')
    g.append('<circle cx="170" cy="170" r="138" fill="none" stroke="#C9A55A" stroke-width=".7" opacity=".55"/>')
    g.append('<circle cx="170" cy="170" r="92" fill="#13244A" opacity=".55"/>')
    g.append('<g transform="translate(110 110) scale(5)" fill="none" stroke="#C9A55A" stroke-width=".55" stroke-linecap="round" stroke-linejoin="round">%s</g>' % ICONS[center])
    for i, name in enumerate(orbit):
        a = _math.radians(-50 + i * 120)
        x, y = 170 + 150 * _math.cos(a), 170 + 150 * _math.sin(a)
        g.append('<circle cx="%.1f" cy="%.1f" r="31" fill="#0A1426" stroke="#C9A55A" stroke-width="1.4"/>' % (x, y))
        g.append('<g transform="translate(%.1f %.1f) scale(1.5)" fill="none" stroke="#F3EBDD" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">%s</g>' % (x - 18, y - 18, ICONS[name]))
    return '<div class="mono hero-art" role="img" aria-label="%s"><svg viewBox="-20 -20 380 380" width="340" height="340">%s</svg></div>' % (html.escape(label), ''.join(g))

VCSS = '''<style>
.hero-art{display:block}.hero-art svg{width:100%;height:auto;display:block;overflow:visible}
.ic{display:inline-flex;align-items:center;justify-content:center;width:52px;height:52px;border-radius:50%;border:1.5px solid var(--gold);color:var(--gold-ink);flex:none;background:var(--white)}
.ic svg{width:24px;height:24px}
.on-dark .ic{background:transparent;color:var(--gold)}
.vcards{display:grid;grid-template-columns:repeat(3,1fr);gap:28px 32px;margin-top:40px}
.vcard{background:var(--white);padding:28px 26px;border-bottom:3px solid var(--gold);display:flex;flex-direction:column;gap:14px;box-shadow:0 10px 30px -22px rgba(14,27,51,.45)}
.vcard h3{font-weight:600;font-size:1.45rem;color:var(--navy);line-height:1.2}
.vcard p{margin:0;font-size:.95rem;color:var(--text)}
.path-sec{background:var(--navy);color:var(--cream)}
.path-sec h2{color:var(--white)}.path-sec h2 em{color:var(--gold)}
.path{list-style:none;padding:0;margin:48px 0 0;display:grid;grid-template-columns:repeat(5,1fr);gap:18px;position:relative}
.path::before{content:"";position:absolute;top:32px;left:10%;right:10%;height:1px;background:linear-gradient(90deg,transparent,var(--gold) 8%,var(--gold) 92%,transparent)}
.path li{position:relative;display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px}
.path .ic{width:64px;height:64px;background:var(--navy-deep);color:var(--gold);border-width:1.5px;position:relative}
.path .ic svg{width:28px;height:28px}
.path .n{position:absolute;top:-6px;right:-6px;width:22px;height:22px;border-radius:50%;background:var(--gold);color:var(--navy);font-size:11px;font-weight:700;display:flex;align-items:center;justify-content:center}
.path h3{font-size:1.2rem;color:var(--white);font-weight:600;line-height:1.2}
.path p{margin:0;font-size:.85rem;color:var(--muted);max-width:22ch}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1px;margin-top:56px;background:rgba(201,165,90,.35);border:1px solid rgba(201,165,90,.35)}
.stat{background:var(--navy);padding:26px 22px;display:flex;flex-direction:column;gap:6px}
.stat b{font-family:var(--display);font-weight:600;font-size:clamp(1.9rem,3.6vw,2.5rem);color:var(--gold);line-height:1.05}
.stat span{font-size:.84rem;color:var(--muted)}
.path-note{font-size:.8rem;color:var(--muted);opacity:.85;margin:18px 0 0;max-width:90ch}
.vsvc{display:grid;grid-template-columns:repeat(3,1fr);gap:22px 32px;margin-top:40px}
.vsvc .it{display:flex;gap:16px;align-items:flex-start;padding:18px 0;border-top:1px solid rgba(201,165,90,.5)}
.vsvc h3{font-size:1.25rem;font-weight:600;color:var(--navy);line-height:1.2;margin:2px 0 4px}
.vsvc p{margin:0;font-size:.9rem;color:var(--text)}
.vsteps{list-style:none;padding:0;margin:40px 0 0;display:grid;grid-template-columns:repeat(4,1fr);gap:28px;position:relative}
.vsteps::before{content:"";position:absolute;top:26px;left:26px;right:12%;height:1px;background:var(--gold)}
.vsteps li{position:relative;display:flex;flex-direction:column;gap:10px}
.vsteps h3{font-size:1.2rem;font-weight:600;color:var(--navy);line-height:1.2}
.vsteps p{margin:0;font-size:.9rem;color:var(--text)}
.vsteps small{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--gold-ink);font-weight:600}
.who{display:grid;grid-template-columns:minmax(0,380px) 1fr;gap:48px;align-items:center;margin-top:56px}
.who figure{margin:0;position:relative}
.who.wide{grid-template-columns:1.05fr .95fr}.who.wide img{aspect-ratio:4/3}
.who img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;display:block;position:relative;z-index:1}
.who figure::after{content:"";position:absolute;inset:16px -16px -16px 16px;border:1.5px solid var(--gold);z-index:0}
.who .lead{font-size:1.05rem;color:var(--text);margin:8px 0 22px}
.who .box{margin:0}
.box li{list-style:none;display:flex;gap:10px;align-items:flex-start}
.box ul{padding:0}
.box li::before{content:"";flex:none;width:16px;height:16px;margin-top:3px;background:no-repeat center/16px url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%23C9A55A' stroke-width='2.4' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M20 6 9 17l-5-5'/%3E%3C/svg%3E")}
.scope.small{font-size:.82rem;margin-top:36px}
@media(max-width:900px){.vcards{grid-template-columns:1fr}.vsvc{grid-template-columns:1fr 1fr}.stats{grid-template-columns:1fr 1fr}
 .path{grid-template-columns:1fr;gap:22px;margin-top:36px}.path::before{top:10px;bottom:10px;left:31px;right:auto;width:1px;height:auto;background:var(--gold)}
 .path li{flex-direction:row;align-items:flex-start;text-align:left;gap:18px}.path li>div{padding-top:8px}.path p{max-width:none}
 .vsteps{grid-template-columns:1fr 1fr}.vsteps::before{display:none}.who{grid-template-columns:1fr;gap:40px}.who figure{max-width:420px}}
@media(max-width:560px){.vsvc{grid-template-columns:1fr}.vsteps{grid-template-columns:1fr}.stat{padding:20px 16px}}
</style>
'''

def gloss(t, lang):
    if lang == 'en':
        t = t.replace('OAB registered', 'registered with the Brazilian Bar Association (OAB)')
    return t

def vrender(L):
    lang, fam = L['lang'], L['fam']
    url = SITE + URLS[fam][lang]
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r'<[^>]+>', '', a)}} for q, a in L['faq']]}
    home = SITE + URLS['home'][lang]
    crumb_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Bento & Silva Filho Advogados", "item": home},
        {"@type": "ListItem", "position": 2, "name": L['crumb'], "item": url}]}
    org = dict(LD_ORG); org['url'] = url; org['availableLanguage'] = ["pt-BR", "en", "es"]; org['knowsAbout'] = L['knows']
    hd = head(L['title'], L['desc'], url, alts_list=alts(fam), extra_ld=ld(org) + ld(crumb_ld) + ld(faq_ld),
              lang={'pt': 'pt-BR', 'en': 'en', 'es': 'es'}[lang], locale={'pt': 'pt_BR', 'en': 'en_US', 'es': 'es_ES'}[lang])
    hd = hd.replace('</head>', VCSS + '</head>', 1)
    hdr = header(L['nav'], fam, lang)
    esc = lambda s: s if '<a ' in s else html.escape(s)
    faq_html = '\n'.join('      <details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), esc(a)) for q, a in L['faq'])
    wa = lambda label, track: f'<a class="btn btn-gold" href="{WA}?text={L["msg"]}" data-track="{track}">{WA_SVG} {label}</a>'
    chips = '\n'.join('        <li>%s</li>' % c for c in L['chips'])
    cards = '\n'.join('      <div class="vcard">%s<h3>%s</h3><p>%s</p></div>' % (ic(i), t, p) for i, t, p in L['cards'])
    path = '\n'.join('      <li>%s<div><h3>%s</h3><p>%s</p></div></li>' % (ic(i).replace('</svg></span>', '</svg><span class="n">%d</span></span>' % (k + 1)), t, p) for k, (i, t, p) in enumerate(L['path']))
    stats = '\n'.join('      <div class="stat"><b>%s</b><span>%s</span></div>' % s for s in L['stats'])
    svc = '\n'.join('      <div class="it">%s<div><h3>%s</h3><p>%s</p></div></div>' % (ic(i), t, p) for i, t, p in L['services'])
    steps = '\n'.join('      <li>%s<small>%s %d</small><h3>%s</h3><p>%s</p></li>' % (ic(i), L['step_word'], k + 1, t, p) for k, (i, t, p) in enumerate(L['steps']))
    box = '\n'.join('          <li>%s</li>' % b for b in L['box'])
    note = ('\n    <p class="scope">%s</p>' % L['svc_note']) if L.get('svc_note') else ''
    body = f'''<main id="main">
<section id="top" class="hero on-dark">
  <div class="wrap">
    <div class="stack" style="gap:24px">
      <div class="eyebrow">{L['eyebrow']}</div>
      <h1>{L['h1']}</h1>
      <p>{L['lead']}</p>
      <div class="btns">
        {wa(L['cta1'], 'lp_%s_%s_hero' % (fam, lang))}
        <a class="btn btn-line" href="#process">{L['cta2']}</a>
      </div>
      <ul class="chips">
{chips}
      </ul>
    </div>
    {hero_art(*L['art'])}
  </div>
</section>

<section id="risks" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['risks_eyebrow']}</div>
      <h2>{L['risks_h2']}</h2>
    </div>
    <div class="vcards">
{cards}
    </div>
  </div>
</section>

<section id="path" class="section path-sec on-dark">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['path_eyebrow']}</div>
      <h2>{L['path_h2']}</h2>
    </div>
    <ol class="path">
{path}
    </ol>
    <div class="stats">
{stats}
    </div>
    <p class="path-note">{L['stats_note']}</p>
  </div>
</section>

<section id="services" class="section areas">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['svc_eyebrow']}</div>
      <h2>{L['svc_h2']}</h2>
    </div>
    <div class="vsvc">
{svc}
    </div>{note}
  </div>
</section>

<section id="process" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['proc_eyebrow']}</div>
      <h2>{L['proc_h2']}</h2>
    </div>
    <ol class="vsteps">
{steps}
    </ol>
    <div class="who{' wide' if L['photo'][0].endswith('escritorio-1.jpg') else ''}">
      <figure><img src="{L['photo'][0]}" alt="{L['photo'][1]}" loading="lazy" width="{1200 if L['photo'][0].endswith('escritorio-1.jpg') else 800}" height="{900 if L['photo'][0].endswith('escritorio-1.jpg') else 1000}"></figure>
      <div>
        <div class="eyebrow">{L['who_eyebrow']}</div>
        <p class="lead">{L['who']}</p>
        <div class="box">
          <h3>{L['box_h']}</h3>
          <ul>
{box}
          </ul>
        </div>
      </div>
    </div>
    <p class="scope small">{L['scope']}</p>
  </div>
</section>

<section class="cta-band on-dark">
  <div class="wrap">
    <div>
      <h2>{L['band_h2']}</h2>
      <p>{L['band_p']}</p>
    </div>
    {wa(L['band_btn'], 'lp_%s_%s_faixa' % (fam, lang))}
  </div>
</section>

<section id="faq" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['faq_eyebrow']}</div>
      <h2>{L['faq_h2']}</h2>
    </div>
    <div class="faq">
{faq_html}
    </div>
  </div>
</section>

{contact_gen(lang, L['ct_h2'], L['ct_p'], L['msg'])}
</main>
'''
    if lang == 'pt':
        foot = pt_footer(); fb = FAB.replace(PT_MSG, L['msg']) + '\n'; js = COMMON_JS_PT
    elif lang == 'en':
        foot = footer(L['foot']); fb = fab(L['msg']); js = COMMON_JS
    else:
        foot = footer_es(L['foot']); fb = fab_es(L['msg']); js = COMMON_JS_ES
    return hd + '<body>\n' + hdr + body + foot + fb + js + '</body>\n</html>\n'

STEP = {'pt': 'Etapa', 'en': 'Step', 'es': 'Paso'}
VPT, VEN, VES = URLS['visa']['pt'], URLS['visa']['en'], URLS['visa']['es']

# ================================================================ residência e cidadania
V_PT = dict(VISA_PT,
 lead='O Brasil não vende cidadania. O investimento em imóvel ou empresa permite pedir residência; anos depois, a naturalização é que leva ao passaporte. Explicamos cada etapa antes de você investir.',
 chips=['Sem promessa de resultado', 'Advogados inscritos na OAB', 'On-line ou presencial'],
 art=('globe', ['house', 'building-2', 'book-open-check'], 'Ilustração: investimento em imóvel ou empresa, residência e naturalização'),
 cards=[('scale', 'Não existe lei de “golden visa”', 'O nome é de mercado. A lei prevê autorização de residência para quem investe (Lei nº 13.445/2017 e resoluções do CNIg).'),
        ('id-card', 'Residência não é cidadania', 'O investimento permite pedir residência. A nacionalidade brasileira depende da naturalização.'),
        ('book-open-check', 'A naturalização tem requisitos', 'Em regra, 4 anos de residência, comunicação em português e ausência de condenação penal (Lei nº 13.445/2017, art. 65).')],
 path_eyebrow='O caminho', path_h2='Do investimento ao <em>passaporte</em>',
 path=[('wallet', 'Investimento', 'Imóvel urbano ou empresa brasileira, com recursos próprios de origem externa'),
       ('stamp', 'Residência', 'Pedido de autorização de residência no MigranteWeb'),
       ('refresh-cw', 'Prazo indeterminado', 'Renovação, cumpridas as condições'),
       ('book-open-check', 'Naturalização', '4 anos de residência, ou 1 ano nos casos do art. 66'),
       ('globe', 'Passaporte', 'Emitido a quem já é brasileiro')],
 stats=[('R$ 1 milhão', 'imóvel urbano, regra geral'), ('R$ 700 mil', 'imóvel no Norte e no Nordeste'),
        ('R$ 500 mil', 'investimento em empresa'), ('R$ 150 mil', 'empresa de inovação, ciência e tecnologia')],
 stats_note='Valores mínimos das Resoluções Normativas CNIg nº 36/2018 (imóvel) e nº 13/2017 (empresa), com alterações. Caráter informativo: conferimos a norma vigente na data do pedido.',
 services=[('house', 'Investimento em imóvel', 'Residência para quem compra imóvel urbano, pronto ou em construção.'),
           ('building-2', 'Investimento em empresa', 'Residência para sócio ou acionista de empresa brasileira.'),
           ('file-search', 'Análise antes de investir', 'Matrícula, ônus e documentos do vendedor, ou a situação da empresa.'),
           ('users', 'Familiares', 'Extensão da residência a cônjuge, companheiro e filhos, quando cabível.'),
           ('refresh-cw', 'Renovação', 'Renovação e residência por prazo indeterminado.'),
           ('book-open-check', 'Naturalização', 'Requisitos, contagem do prazo e pedido ao Ministério da Justiça e Segurança Pública.')],
 svc_note='O Decreto nº 12.657/2025 alterou o art. 151 do Decreto nº 9.199/2017, e os requisitos do pedido passam a constar de ato conjunto dos Ministérios da Justiça e Segurança Pública e das Relações Exteriores. Também atendemos outros pedidos de visto e de autorização de residência.',
 step_word=STEP['pt'],
 steps=[('message-circle', 'Conversa inicial', 'Seu objetivo, nacionalidade, família e investimento.'),
        ('file-signature', 'Escopo por escrito', 'O que será feito e o valor, antes de começar.'),
        ('clipboard-check', 'Documentos', 'Lista, apostila e tradução juramentada, quando necessárias.'),
        ('send', 'Pedido e acompanhamento', 'Protocolo e acompanhamento. Os prazos dependem dos órgãos públicos.')],
 photo=('/img/dupla.jpg', 'Paulo César Silva Filho e Heloísa G. Bento Ferreira, advogados do escritório'),
 who='Investidores, executivos e famílias que pensam em viver no Brasil, inclusive quem vem à região por projetos de mineração, terras raras, energia e indústria.',
 box=['Nacionalidade e situação migratória atual', 'Passaporte e, se tiver, o CPF', 'O investimento pretendido, com valores', 'Familiares a incluir'],
 scope='Atuamos em direito brasileiro. Não prometemos resultado, aprovação ou prazo, nem prestamos consultoria de investimento, tributária ou contábil. Conteúdo informativo.')

V_EN = dict(VISA_EN,
 lead='Brazil does not sell citizenship. Investing in property or a company lets you apply for residence; years later, naturalization is what leads to a Brazilian passport. We explain each step before you invest.',
 chips=['No promise of results', 'Attorneys registered with the Brazilian Bar Association (OAB)', 'Online or in person, with an interpreter if needed'],
 art=('globe', ['house', 'building-2', 'book-open-check'], 'Illustration: investment in property or a company, residence and naturalization'),
 cards=[('scale', 'There is no “golden visa” law', 'The name comes from the market. Brazilian law provides a residence authorization for investors (Law No. 13,445/2017 and resolutions of the National Immigration Council, CNIg).'),
        ('id-card', 'Residence is not citizenship', 'Investing lets you apply for residence. Brazilian nationality depends on naturalization.'),
        ('book-open-check', 'Naturalization has requirements', 'As a rule, 4 years of residence, ability to communicate in Portuguese and no criminal conviction (Law No. 13,445/2017, art. 65).')],
 path_eyebrow='The path', path_h2='From investment to <em>passport</em>',
 path=[('wallet', 'Investment', 'Urban property or a Brazilian company, with your own funds from abroad'),
       ('stamp', 'Residence', 'Residence authorization filed on MigranteWeb'),
       ('refresh-cw', 'Indefinite term', 'Renewal, once the conditions are met'),
       ('book-open-check', 'Naturalization', '4 years of residence, or 1 year in the cases of art. 66'),
       ('globe', 'Passport', 'Issued to Brazilian nationals')],
 stats=[('R$ 1 million', 'urban property, general rule'), ('R$ 700,000', 'property in the North and Northeast'),
        ('R$ 500,000', 'investment in a company'), ('R$ 150,000', 'innovation, science and technology company')],
 stats_note='Minimum amounts under CNIg Normative Resolutions No. 36/2018 (property) and No. 13/2017 (company), as amended. For information only: we check the rules in force on the date of your application.',
 services=[('house', 'Property investment', 'Residence for buyers of urban property, completed or under construction.'),
           ('building-2', 'Company investment', 'Residence for partners or shareholders of a Brazilian company.'),
           ('file-search', 'Review before investing', 'Title registration (matrícula), liens and seller documents, or the company status.'),
           ('users', 'Family members', 'Extending residence to a spouse, partner and children, where possible.'),
           ('refresh-cw', 'Renewal', 'Renewal and residence for an indefinite term.'),
           ('book-open-check', 'Naturalization', 'Requirements, residence count and filing with the Ministry of Justice and Public Security.')],
 svc_note='Decree No. 12,657/2025 amended art. 151 of Decree No. 9,199/2017, and the application requirements are now set by a joint act of the Ministries of Justice and Public Security and of Foreign Affairs. We also handle other visa and residence applications.',
 step_word=STEP['en'],
 steps=[('message-circle', 'First conversation', 'Your goal, nationality, family and investment.'),
        ('file-signature', 'Scope in writing', 'What we will do and the fee, before we start.'),
        ('clipboard-check', 'Documents', 'Checklist, apostille and sworn translation where needed.'),
        ('send', 'Filing and follow-up', 'We file and follow the case. Timelines depend on the authorities.')],
 photo=('/img/dupla.jpg', 'Paulo César Silva Filho and Heloísa G. Bento Ferreira, attorneys at the firm'),
 who='Investors, executives and families considering life in Brazil, including those coming to the region for mining, rare earths, energy and industrial projects.',
 box=['Your nationality and current immigration status', 'Passport and, if you have one, your Brazilian taxpayer ID (CPF)', 'The investment you have in mind, with amounts', 'Family members to include'],
 scope='We practice Brazilian law. We do not promise results, approval or timelines, and we do not give investment, tax or accounting advice. For information only.')

V_ES = dict(VISA_ES,
 lead='Brasil no vende la ciudadanía. Invertir en un inmueble o en una empresa permite solicitar la residencia; años después, la naturalización es lo que lleva al pasaporte. Le explicamos cada etapa antes de invertir.',
 chips=['Sin promesas de resultado', 'Abogados inscritos en el Colegio de Abogados de Brasil (OAB)', 'En línea o presencial, con intérprete si es necesario'],
 art=('globe', ['house', 'building-2', 'book-open-check'], 'Ilustración: inversión en inmueble o empresa, residencia y naturalización'),
 cards=[('scale', 'No existe una ley de “visa dorada”', 'El nombre lo usa el mercado. La ley prevé una autorización de residencia para quien invierte (Ley n.º 13.445/2017 y resoluciones del Consejo Nacional de Inmigración, CNIg).'),
        ('id-card', 'Residencia no es ciudadanía', 'Invertir permite solicitar la residencia. La nacionalidad brasileña depende de la naturalización.'),
        ('book-open-check', 'La naturalización tiene requisitos', 'Por regla general, 4 años de residencia, capacidad de comunicarse en portugués y ausencia de condena penal (Ley n.º 13.445/2017, art. 65).')],
 path_eyebrow='El camino', path_h2='De la inversión al <em>pasaporte</em>',
 path=[('wallet', 'Inversión', 'Inmueble urbano o empresa brasileña, con recursos propios del exterior'),
       ('stamp', 'Residencia', 'Solicitud de autorización de residencia en MigranteWeb'),
       ('refresh-cw', 'Plazo indeterminado', 'Renovación, si se cumplen las condiciones'),
       ('book-open-check', 'Naturalización', '4 años de residencia, o 1 año en los casos del art. 66'),
       ('globe', 'Pasaporte', 'Se emite a quien ya es brasileño')],
 stats=[('R$ 1 millón', 'inmueble urbano, regla general'), ('R$ 700.000', 'inmueble en el Norte y el Nordeste'),
        ('R$ 500.000', 'inversión en una empresa'), ('R$ 150.000', 'empresa de innovación, ciencia y tecnología')],
 stats_note='Montos mínimos de las Resoluciones Normativas CNIg n.º 36/2018 (inmueble) y n.º 13/2017 (empresa), con sus modificaciones. Carácter informativo: verificamos la norma vigente en la fecha de su solicitud.',
 services=[('house', 'Inversión inmobiliaria', 'Residencia para quien compra un inmueble urbano, terminado o en construcción.'),
           ('building-2', 'Inversión en empresa', 'Residencia para socios o accionistas de una empresa brasileña.'),
           ('file-search', 'Revisión antes de invertir', 'Matrícula del inmueble, gravámenes y documentos del vendedor, o la situación de la empresa.'),
           ('users', 'Familiares', 'Extensión de la residencia al cónyuge o pareja y a los hijos, cuando proceda.'),
           ('refresh-cw', 'Renovación', 'Renovación y residencia por plazo indeterminado.'),
           ('book-open-check', 'Naturalización', 'Requisitos, cómputo del plazo y solicitud ante el Ministerio de Justicia y Seguridad Pública.')],
 svc_note='El Decreto n.º 12.657/2025 modificó el art. 151 del Decreto n.º 9.199/2017, y los requisitos de la solicitud pasan a fijarse por acto conjunto de los Ministerios de Justicia y Seguridad Pública y de Relaciones Exteriores. También atendemos otras solicitudes de visa y de autorización de residencia.',
 step_word=STEP['es'],
 steps=[('message-circle', 'Primera conversación', 'Su objetivo, nacionalidad, familia e inversión.'),
        ('file-signature', 'Alcance por escrito', 'Qué haremos y el honorario, antes de empezar.'),
        ('clipboard-check', 'Documentos', 'Lista, apostilla y traducción jurada, cuando sean necesarias.'),
        ('send', 'Solicitud y seguimiento', 'Presentamos y seguimos el trámite. Los plazos dependen de los organismos públicos.')],
 photo=('/img/dupla.jpg', 'Paulo César Silva Filho y Heloísa G. Bento Ferreira, abogados del despacho'),
 who='Inversionistas, ejecutivos y familias que piensan vivir en Brasil, incluidos quienes llegan a la región por proyectos de minería, tierras raras, energía e industria.',
 box=['Nacionalidad y situación migratoria actual', 'Pasaporte y, si lo tiene, su número de contribuyente brasileño (CPF)', 'La inversión que considera, con montos', 'Familiares que se incluirían'],
 scope='Ejercemos derecho brasileño. No prometemos resultados, aprobación ni plazos, y no prestamos asesoría de inversión, tributaria ni contable. Contenido informativo.')

# ================================================================ imóvel
P_COMMON_PT = dict(
 lang='pt', fam='prop', msg=LP_PT_MSG,
 title='Advogado imobiliário em Poços de Caldas | Contrato de aluguel e compra de imóvel',
 desc='Vai se mudar para Poços de Caldas por causa de projetos de mineração, terras raras, energia ou indústria? Advogados revisam o contrato de aluguel ou de compra do seu imóvel antes da assinatura, com relatório escrito claro.',
 crumb='Advogado imobiliário em Poços de Caldas',
 knows=["Direito imobiliário", "Contratos de locação", "Compra e venda de imóveis", "Análise de documentação imobiliária", "Condomínios"],
 nav=[('#risks', 'POR QUE IMPORTA', False), ('#services', 'SERVIÇOS', False), ('#process', 'COMO FUNCIONA', False), ('#faq', 'DÚVIDAS', False), ('/', 'O ESCRITÓRIO', False), ('#contact', 'CONTATO', True)],
 eyebrow='Direito imobiliário · Poços de Caldas-MG · On-line e presencial',
 h1='Vai morar em Poços de Caldas? <em>Entenda o contrato antes de assinar.</em>',
 lead='Para quem chega de outros estados ou do exterior, inclusive para projetos de mineração, terras raras, energia e indústria. Analisamos o contrato de aluguel ou de compra e explicamos tudo em um relatório escrito.',
 cta1='Enviar meu contrato', cta2='Como funciona',
 chips=['Relatório escrito, em linguagem clara', 'Advogados inscritos na OAB', 'On-line ou presencial'],
 risks_eyebrow='Por que importa', risks_h2='Contrato de imóvel tem <em>armadilhas</em>',
 svc_eyebrow='Serviços', svc_h2='Como podemos <em>ajudar</em>',
 proc_eyebrow='Como funciona', proc_h2='Dos seus documentos a uma <em>resposta clara</em>',
 who_eyebrow='Para quem é', box_h='O que enviar',
 band_h2='Tem um contrato para analisar? <em>Envie antes de assinar.</em>',
 band_p='Mande uma mensagem pelo WhatsApp ou por e-mail. Respondemos em horário comercial.', band_btn='Falar pelo WhatsApp',
 faq_eyebrow='Dúvidas', faq_h2='Perguntas de quem <em>está chegando</em>', faq=FAQ_PT,
 ct_h2='Converse com os advogados ou <em>tire suas dúvidas.</em>',
 ct_p='Envie uma mensagem pelo WhatsApp ou por e-mail com o contrato ou um breve resumo da sua situação. Respondemos com o que precisamos e com a forma de ajudar.',
 foot='')

P_PT = dict(P_COMMON_PT,
 art=('house', ['key-round', 'file-text', 'scale'], 'Ilustração: imóvel, chave, contrato e balança da justiça'),
 cards=[('file-search', 'Contrato padrão esconde riscos', 'Modelos prontos trazem multa, reajuste e garantia que vale negociar antes de assinar.'),
        ('key-round', 'Propriedade depende do registro', 'Pagar e assinar não basta: o imóvel passa a ser seu com o registro no cartório (Código Civil, art. 1.245).'),
        ('scale', 'Aluguel tem lei própria', 'A Lei do Inquilinato (Lei nº 8.245/1991) regula garantia, reajuste, rescisão e a venda do imóvel alugado.')],
 path_eyebrow='Na compra', path_h2='O imóvel só é seu <em>depois do registro</em>',
 path=[('file-text', 'Proposta e contrato', 'Minuta da compra ou compromisso de compra e venda'),
       ('file-search', 'Análise jurídica', 'Contrato, matrícula e documentos do vendedor'),
       ('file-signature', 'Assinatura', 'Com as cláusulas ajustadas'),
       ('scroll-text', 'Escritura pública', 'Exigida na maioria das compras (Código Civil, art. 108)'),
       ('key-round', 'Registro', 'No Cartório de Registro de Imóveis (Código Civil, art. 1.245)')],
 stats=[('1', 'só uma modalidade de garantia por contrato de aluguel'),
        ('3 meses', 'limite da caução em dinheiro'),
        ('2 a 3 dias', 'úteis para o relatório, em geral'),
        ('3 idiomas', 'português, inglês e espanhol, com intérprete quando necessário')],
 stats_note='Lei do Inquilinato (Lei nº 8.245/1991), art. 37, parágrafo único, e art. 38, § 2º; Código Civil, arts. 108 e 1.245. O prazo do relatório conta dos documentos completos e do pagamento. Conteúdo informativo.',
 services=[('file-text', 'Contrato de aluguel', 'Garantia, caução, reajuste, multa e rescisão.'),
           ('handshake', 'Contrato de compra', 'Compromisso de compra e venda, pagamentos, multas e escritura.'),
           ('file-search', 'Documentação do imóvel', 'Matrícula, ônus, dívidas, condomínio e documentos do vendedor.'),
           ('building-2', 'Imóvel na planta', 'Contratos com construtoras, atraso na entrega e distrato.'),
           ('users', 'Condomínio', 'Convenção, taxas, assembleias e conflitos com vizinhos.'),
           ('briefcase', 'Outras demandas', 'Consumidor, trabalho, família e sucessões.')],
 svc_note='Também atuamos em visto, residência por investimento e naturalização: veja a <a href="%s">página específica</a>.' % VPT,
 step_word=STEP['pt'],
 steps=[('send', 'Envie os documentos', 'Por WhatsApp ou e-mail; fotos servem.'),
        ('file-signature', 'Escopo por escrito', 'Escopo e valor confirmados antes de começar.'),
        ('file-check', 'Relatório escrito', 'Riscos e ajustes recomendados, em geral em 2 a 3 dias úteis.'),
        ('message-circle', 'Próximos passos', 'Apoio na negociação, na assinatura e no registro.')],
 photo=('/img/escritorio-1.jpg', 'Paulo César Silva Filho e Heloísa G. Bento Ferreira no escritório, em Poços de Caldas'),
 who='Profissionais, famílias e equipes de RH que chegam a Poços de Caldas, inclusive para projetos de mineração, terras raras, energia e indústria.',
 box=['A minuta do contrato (PDF ou fotos)', 'Na compra, a matrícula do imóvel, se tiver', 'Documento de identidade e CPF', 'Dados do locador ou do vendedor'],
 scope='Atuamos em direito brasileiro. Não prestamos consultoria tributária ou contábil. Conteúdo informativo.')

P_EN = dict(P_PT,
 lang='en', msg=LP_MSG,
 title='Real Estate Lawyer in Poços de Caldas, Brazil | Property Contract Review in English',
 desc='Moving to Poços de Caldas for mining, rare earths or industrial projects? Brazilian attorneys review your lease or purchase contract and explain it in English, with a clear written report.',
 crumb='Real estate lawyer in Poços de Caldas',
 knows=["Real estate law", "Lease agreements", "Purchase and sale of property", "Property due diligence", "Condominium law", "Consumer law", "Labor law", "Family and succession law"],
 nav=[('#risks', 'WHY IT MATTERS', False), ('#services', 'SERVICES', False), ('#process', 'HOW IT WORKS', False), ('#faq', 'FAQ', False), ('/en/', 'THE FIRM', False), ('#contact', 'CONTACT', True)],
 eyebrow='Real estate law · Poços de Caldas, Minas Gerais, Brazil',
 h1='Renting or buying property in Poços de Caldas? <em>Understand the contract before you sign.</em>',
 lead='For professionals and families relocating to Poços de Caldas, including for mining, rare earths, energy and industrial projects. Brazilian attorneys review your lease or purchase contract and explain it in a written report in English.',
 cta1='Send us your contract', cta2='How it works',
 chips=['Written report in English', 'Attorneys registered with the Brazilian Bar Association (OAB)', 'Online or in person, with an interpreter if needed'],
 art=('house', ['key-round', 'file-text', 'scale'], 'Illustration: a house, a key, a contract and the scales of justice'),
 risks_eyebrow='Why it matters', risks_h2='Property contracts in Brazil work <em>differently</em>',
 cards=[('languages', 'Everything is in Portuguese', 'Contracts, notaries, registries and courts work in Portuguese. We explain what each clause really asks of you.'),
        ('key-round', 'Ownership comes with registration', 'Signing and paying are not enough: you own the property once the title is registered (Civil Code, art. 1,245).'),
        ('scale', 'Rentals have their own law', 'The Tenancy Law (Law No. 8,245/1991) governs guarantees, rent adjustment, termination and the sale of a leased property.')],
 path_eyebrow='When you buy', path_h2='The property is yours <em>only after registration</em>',
 path=[('file-text', 'Offer and contract', 'Draft purchase agreement (compromisso de compra e venda)'),
       ('file-search', 'Legal review', 'Contract, title registration (matrícula) and seller documents'),
       ('file-signature', 'Signing', 'With the clauses adjusted'),
       ('scroll-text', 'Public deed', 'Required for most purchases (escritura pública; Civil Code, art. 108)'),
       ('key-round', 'Registration', 'At the Real Estate Registry Office (Civil Code, art. 1,245)')],
 stats=[('1', 'type of guarantee allowed per lease'),
        ('3 months', 'maximum cash security deposit'),
        ('2 to 3 days', 'business days for the report, as a rule'),
        ('3 languages', 'Portuguese, English and Spanish, with an interpreter if needed')],
 stats_note='Tenancy Law (Law No. 8,245/1991), art. 37, sole paragraph, and art. 38, § 2; Civil Code, arts. 108 and 1,245. Report time counts from complete documents and payment. For information only.',
 svc_eyebrow='Services', svc_h2='How we can <em>help you</em>',
 services=[('file-text', 'Lease review', 'Guarantees, deposit, adjustment, penalty and termination clauses.'),
           ('handshake', 'Purchase contract review', 'Purchase agreement, payment schedule, penalties and deed.'),
           ('file-search', 'Property due diligence', 'Title registration (matrícula), liens, debts, condominium and seller documents.'),
           ('building-2', 'Off-plan purchases', 'Developer contracts, delivery delays and termination (distrato).'),
           ('users', 'Condominium matters', 'Rules, fees, assemblies and disputes with neighbors.'),
           ('briefcase', 'Related needs', 'Consumer, employment, family and succession matters.')],
 svc_note='We also handle visas, residence by investment and naturalization: see <a href="%s">our dedicated page</a>.' % VEN,
 proc_eyebrow='How it works', proc_h2='From your documents to a <em>clear answer</em>',
 step_word=STEP['en'],
 steps=[('send', 'Send your documents', 'By WhatsApp or e-mail; photos are fine.'),
        ('file-signature', 'Scope in writing', 'Scope and fee confirmed before any work starts.'),
        ('file-check', 'Report in English', 'Risks and recommended changes, usually in 2 to 3 business days.'),
        ('message-circle', 'Next steps', 'Support with negotiation, signing and registration.')],
 photo=('/img/escritorio-1.jpg', 'Paulo César Silva Filho and Heloísa G. Bento Ferreira at the firm in Poços de Caldas'),
 who_eyebrow='Who this is for',
 who='Engineers, executives, consultants, their families and HR or relocation teams arriving in Poços de Caldas for mining, rare earths, energy and industrial projects.',
 box_h='What to send us',
 box=['The contract draft (PDF or photos)', 'For a purchase, the title registration certificate (matrícula), if you have it', 'Passport and, if you have one, your Brazilian taxpayer ID (CPF)', 'Landlord or seller details'],
 scope='We practice Brazilian law and do not give tax or accounting advice. The Portuguese contract governs; our English report explains it and is not a sworn translation. For information only.',
 band_h2='Have a contract to review? <em>Send it before you sign.</em>',
 band_p='Message us on WhatsApp or by e-mail, in English or Portuguese. We reply during office hours, Brasília time (UTC−3).', band_btn='Message us on WhatsApp',
 faq_eyebrow='FAQ', faq_h2='Frequent questions from <em>newcomers</em>', faq=FAQ,
 ct_h2='Talk to the attorneys or <em>ask a question.</em>',
 ct_p='Send us a WhatsApp message or an e-mail with your contract or a short description of your situation, in English or Portuguese. We will reply with what we need and how we can help.',
 foot='Learn more about the firm: <a href="/en/">Bento &amp; Silva Filho Advogados</a> · <a href="%s">Residence by investment and Brazilian citizenship</a>' % VEN)

P_ES = dict(PROP_ES,
 lead='Para profesionales y familias que se trasladan a Poços de Caldas, incluidos quienes llegan por proyectos de minería, tierras raras, energía e industria. Abogados brasileños revisan su contrato de alquiler o de compra y se lo explican en un informe escrito.',
 chips=['Informe escrito en lenguaje claro', 'Abogados inscritos en el Colegio de Abogados de Brasil (OAB)', 'En línea o presencial, con intérprete si es necesario'],
 art=('house', ['key-round', 'file-text', 'scale'], 'Ilustración: una casa, una llave, un contrato y la balanza de la justicia'),
 cards=[('languages', 'Todo está en portugués', 'Contratos, notarías, registros y tribunales trabajan en portugués. Le explicamos qué le exige realmente cada cláusula.'),
        ('key-round', 'La propiedad depende del registro', 'Firmar y pagar no basta: el inmueble es suyo cuando el título se inscribe en el registro (Código Civil, art. 1.245).'),
        ('scale', 'El alquiler tiene su propia ley', 'La Ley de Inquilinato (Ley n.º 8.245/1991) regula garantías, reajuste, rescisión y la venta del inmueble alquilado.')],
 path_eyebrow='En la compra', path_h2='El inmueble es suyo <em>solo después del registro</em>',
 path=[('file-text', 'Oferta y contrato', 'Borrador del compromiso de compraventa (compromisso de compra e venda)'),
       ('file-search', 'Revisión jurídica', 'Contrato, matrícula del inmueble y documentos del vendedor'),
       ('file-signature', 'Firma', 'Con las cláusulas ajustadas'),
       ('scroll-text', 'Escritura pública', 'Exigida en la mayoría de las compras (Código Civil, art. 108)'),
       ('key-round', 'Registro', 'En el Registro de la Propiedad Inmueble (Código Civil, art. 1.245)')],
 stats=[('1', 'sola modalidad de garantía por contrato de alquiler'),
        ('3 meses', 'límite del depósito en garantía en dinero'),
        ('2 a 3 días', 'hábiles para el informe, por lo general'),
        ('3 idiomas', 'portugués, inglés y español, con intérprete si es necesario')],
 stats_note='Ley de Inquilinato (Ley n.º 8.245/1991), art. 37, párrafo único, y art. 38, § 2.º; Código Civil, arts. 108 y 1.245. El plazo del informe se cuenta desde los documentos completos y el pago. Contenido informativo.',
 services=[('file-text', 'Contrato de alquiler', 'Garantías, depósito, reajuste, multas y rescisión.'),
           ('handshake', 'Contrato de compraventa', 'Compromiso de compraventa, pagos, multas y escritura.'),
           ('file-search', 'Documentación del inmueble', 'Matrícula, gravámenes, deudas, condominio y documentos del vendedor.'),
           ('building-2', 'Inmuebles en construcción', 'Contratos con constructoras, retrasos en la entrega y resolución (distrato).'),
           ('users', 'Condominio', 'Reglamento, cuotas, asambleas y conflictos con vecinos.'),
           ('briefcase', 'Otras necesidades', 'Consumo, trabajo, familia y sucesiones.')],
 svc_note='También atendemos visas, residencia por inversión y naturalización: vea <a href="%s">nuestra página específica</a>.' % VES,
 step_word=STEP['es'],
 steps=[('send', 'Envíe sus documentos', 'Por WhatsApp o correo electrónico; sirven fotos.'),
        ('file-signature', 'Alcance por escrito', 'Alcance y honorario confirmados antes de empezar.'),
        ('file-check', 'Informe escrito', 'Riesgos y cambios recomendados, en general en 2 a 3 días hábiles.'),
        ('message-circle', 'Próximos pasos', 'Apoyo en la negociación, la firma y el registro.')],
 photo=('/img/escritorio-1.jpg', 'Paulo César Silva Filho y Heloísa G. Bento Ferreira en el despacho, en Poços de Caldas'),
 who='Ingenieros, ejecutivos, consultores, sus familias y equipos de recursos humanos que llegan a Poços de Caldas por proyectos de minería, tierras raras, energía e industria.',
 box=['El borrador del contrato (PDF o fotos)', 'En una compra, la matrícula del inmueble, si la tiene', 'Pasaporte y, si lo tiene, su número de contribuyente brasileño (CPF)', 'Datos del arrendador o del vendedor'],
 scope='Ejercemos derecho brasileño y no prestamos asesoría tributaria ni contable. El contrato en portugués es el que rige; nuestro informe lo explica y no es una traducción jurada. Contenido informativo.')

for _L in (V_PT, V_EN, V_ES, P_PT, P_EN, P_ES):
    _L['faq'] = [(q, gloss(a, _L['lang'])) for q, a in _L['faq']]
    write(URLS[_L['fam']][_L['lang']].strip('/') + '/index.html', vrender(_L))
