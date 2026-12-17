# Complemento do gerador (executado por en.py, compartilha o mesmo espaço de nomes).
# Gera: home em espanhol, landing imobiliária em espanhol e a landing de residência por investimento e cidadania (PT, EN, ES).
from urllib.parse import quote

exec(open(os.path.join(ROOT, '.src', 'dados_home.py'), encoding='utf-8').read())

ES_MSG = quote('Hola, encontré su sitio web y me gustaría agendar una consulta.')
LP_ES_MSG = quote('Hola, me voy a mudar a Poços de Caldas y me gustaría ayuda para revisar un contrato de un inmueble.')
VISA_PT_MSG = quote('Olá, gostaria de uma orientação inicial sobre residência por investimento e naturalização brasileira.')
VISA_EN_MSG = quote('Hello, I would like an initial assessment about residence by investment and Brazilian naturalization.')
VISA_ES_MSG = quote('Hola, me gustaría una orientación inicial sobre residencia por inversión y naturalización brasileña.')

LEGAL_ES = ('Despacho en sociedad de los abogados Paulo César Silva Filho, OAB/MG 210.883, titular de Paulo Cesar Filho Sociedade Individual de Advocacia '
            '(CNPJ, registro fiscal de empresas, n.º 66.440.951/0001-90; registro OAB/MG n.º 22.728), y Heloísa G. Bento Ferreira, OAB/MG 225.014 y OAB/SP 463.498. '
            'La sociedad unipersonal de abogados se constituye y rige conforme a los arts. 15 a 17 de la Ley n.º 8.906/1994 (Estatuto de la Abogacía), '
            'los arts. 37 a 43 del Reglamento General y el Provimento n.º 170/2016 del Consejo Federal de la OAB. Identificación divulgada conforme al art. 44 del '
            'Código de Ética y Disciplina de la OAB (Resolución CFOAB n.º 02/2015) y a los arts. 1, 3 y 4 del Provimento n.º 205/2021. '
            'Contenido meramente informativo: no sustituye el análisis individual de cada caso ni crea relación abogado-cliente, '
            'que solo existe tras la contratación pactada por escrito. OAB: Ordem dos Advogados do Brasil, el Colegio de Abogados de Brasil.')

def footer_es(extra_line):
    return footer(extra_line).replace('Poços de Caldas, Minas Gerais, Brazil', 'Poços de Caldas, Minas Gerais, Brasil').replace('Privacy policy (Portuguese)', 'Política de privacidad (en portugués)').replace(LEGAL_EN, LEGAL_ES)

def fab_es(msg):
    f = FAB.replace(PT_MSG, msg).replace('Agende pelo WhatsApp', 'Escríbanos por WhatsApp').replace('Agendar atendimento pelo WhatsApp', 'Agendar consulta por WhatsApp')
    return f + '\n'

COMMON_JS_ES = COMMON_JS.replace("'Open menu'", "'Abrir menú'").replace("'Close menu'", "'Cerrar menú'").replace("idioma:'en'", "idioma:'es'")

CT = {
 'pt': dict(eyebrow='Contato', btn='Chamar no WhatsApp', social='Redes sociais', addr='Endereço', map='Ver no mapa', hours='Horário',
            h=u'Segunda a quinta, das 9h às 18h<br>Sexta, das 9h às 17h<br><small>Intervalo de almoço das 12h às 13h30 · horário de Brasília</small>',
            city='Poços de Caldas-MG', ph1='(35) 98805-6692', ph2='(19) 98268-4698', n1='Dr. Paulo César', n2='Dr.ª Heloísa'),
 'en': dict(eyebrow='Contact', btn='Message us on WhatsApp', social='Social media', addr='Address', map='View on map', hours='Office hours',
            h='Monday to Thursday, 9 am to 6 pm<br>Friday, 9 am to 5 pm<br><small>Lunch break 12 pm to 1:30 pm · Brasília time (UTC−3)</small>',
            city='Poços de Caldas, Minas Gerais', ph1='+55 35 98805-6692', ph2='+55 19 98268-4698', n1='Paulo César', n2='Heloísa'),
 'es': dict(eyebrow='Contacto', btn='Escríbanos por WhatsApp', social='Redes sociales', addr='Dirección', map='Ver en el mapa', hours='Horario',
            h='Lunes a jueves, de 9 a 18 h<br>Viernes, de 9 a 17 h<br><small>Descanso para el almuerzo de 12 a 13:30 h · hora de Brasilia (UTC−3)</small>',
            city='Poços de Caldas, Minas Gerais', ph1='+55 35 98805-6692', ph2='+55 19 98268-4698', n1='Paulo César', n2='Heloísa'),
}
def contact_gen(lang, h2, intro, msg):
    c = CT[lang]
    return f'''<section id="contact" class="section contact on-dark">
  <div class="wrap">
    <div class="stack" style="gap:16px">
      <div class="eyebrow">{c['eyebrow']}</div>
      <h2>{h2}</h2>
      <p>{intro}</p>
      <div class="btns">
        <a class="btn btn-gold" href="{WA}?text={msg}" data-track="whatsapp_contato">
          {WA_SVG}
          {c['btn']}
        </a>
      </div>
    </div>
    <div class="info">
      <div><div class="label">WhatsApp</div><a href="https://wa.me/5535988056692" data-track="whatsapp_paulo">{c['ph1']}</a> · {c['n1']}<br><a href="https://wa.me/5519982684698" data-track="whatsapp_heloisa">{c['ph2']}</a> · {c['n2']}</div>
      <div><div class="label">E-mail</div><a href="mailto:contato@bentosilvafilho.com.br" data-track="email">contato@bentosilvafilho.com.br</a></div>
      <div><div class="label">{c['social']}</div><a href="https://www.instagram.com/bentosilvafilhoadv/" target="_blank" rel="noopener">Instagram @bentosilvafilhoadv</a><br><a href="https://www.facebook.com/bentosilvafilhoadv" target="_blank" rel="noopener">Facebook</a><br><a href="https://www.linkedin.com/company/bentosilvafilhoadv/" target="_blank" rel="noopener">LinkedIn</a></div>
      <div><div class="label">{c['addr']}</div>Av. Dr. David Benedito Ottoni, 645, sala 02<br>Jardim dos Estados · {c['city']}<br><a class="map-link" href="https://www.google.com/maps/search/?api=1&query=Av.+Dr.+David+Benedito+Ottoni,+645,+Po%C3%A7os+de+Caldas+MG" target="_blank" rel="noopener" data-track="mapa">{c['map']}</a></div>
      <div><div class="label">{c['hours']}</div>{c['h']}</div>
    </div>
  </div>
</section>'''

def render(L):
    """Landing genérica. L: dicionário com os textos (ver as definições abaixo)."""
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
    hdr = header(L['nav'], fam, lang)
    faq_html = '\n'.join('      <details><summary>%s</summary><p>%s</p></details>' % (html.escape(q), a if '<a ' in a else html.escape(a)) for q, a in L['faq'])
    wa = lambda label, track: f'<a class="btn btn-gold" href="{WA}?text={L["msg"]}" data-track="{track}">{WA_SVG} {label}</a>'
    cards = '\n'.join('      <div class="area"><h3>%s</h3><p>%s</p></div>' % c for c in L['cards'])
    services = '\n'.join('      <div class="area"><h3>%s</h3><p>%s</p></div>' % c for c in L['services'])
    steps = '\n'.join('      <li><h3>%s</h3><p>%s</p></li>' % c for c in L['steps'])
    chips = '\n'.join('        <li>%s</li>' % c for c in L['chips'])
    who = '\n'.join('        <p>%s</p>' % p for p in L['who'])
    box = '\n'.join('          <li>%s</li>' % li for li in L['box'])
    svc_note = ('\n    <p class="scope">%s</p>' % L['svc_note']) if L.get('svc_note') else ''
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
    <img class="mono" src="/img/monograma.png" alt="Bento &amp; Silva Filho" width="340" height="340">
  </div>
</section>

<section id="risks" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['risks_eyebrow']}</div>
      <h2>{L['risks_h2']}</h2>
    </div>
    <div class="cards3">
{cards}
    </div>
  </div>
</section>

<section id="services" class="section areas">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['svc_eyebrow']}</div>
      <h2>{L['svc_h2']}</h2>
    </div>
    <div class="grid-areas">
{services}
    </div>{svc_note}
  </div>
</section>

<section id="process" class="section">
  <div class="wrap">
    <div class="stack">
      <div class="eyebrow">{L['proc_eyebrow']}</div>
      <h2>{L['proc_h2']}</h2>
    </div>
    <ol class="steps">
{steps}
    </ol>
    <div class="two">
      <div class="plain">
        <div class="eyebrow" style="margin-bottom:10px">{L['who_eyebrow']}</div>
{who}
      </div>
      <div class="box">
        <h3>{L['box_h']}</h3>
        <ul>
{box}
        </ul>
      </div>
    </div>
    <p class="scope">{L['scope']}</p>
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

# ================================================================ landing imobiliária em espanhol
VISA_ES_URL = URLS['visa']['es']
FAQ_ES = [
 ('¿Pueden los extranjeros comprar inmuebles en Brasil?',
  'Sí. Las personas y empresas extranjeras pueden, por regla general, comprar inmuebles urbanos, como departamentos, casas y terrenos en la ciudad, en las mismas condiciones básicas que los brasileños. La compra de inmuebles rurales por extranjeros tiene límites especiales (Ley n.º 5.709/1971). También se necesita un CPF, el número de contribuyente brasileño.'),
 ('¿Necesito un CPF para alquilar o comprar?',
  'En la práctica, sí. Los contratos de alquiler y de compraventa, las cuentas de servicios y el registro de la propiedad normalmente exigen el CPF, que emite la Receita Federal (administración tributaria federal). Si todavía no lo tiene, avísenos y le indicaremos los pasos antes de que firme cualquier documento.'),
 ('¿Qué garantía puede pedir el arrendador?',
  'Según la Ley de Inquilinato (Ley n.º 8.245/1991), el arrendador de un inmueble residencial puede exigir una sola modalidad de garantía: fiador, depósito en garantía en dinero (limitado a tres meses de alquiler), seguro de fianza o título de capitalización. Quien llega sin conocidos en la ciudad suele recurrir al seguro de fianza o al depósito. Revisamos las condiciones, incluidos el reajuste, la multa y la rescisión.'),
 ('¿Puede mi contrato estar en español o en inglés?',
  'Un contrato privado redactado en otro idioma puede ser válido entre las partes, pero para usarlo ante tribunales o registros brasileños debe ir acompañado de una traducción jurada al portugués. Las escrituras y los registros inmobiliarios siempre están en portugués. Por eso trabajamos sobre el texto en portugués y le damos una explicación escrita. Nuestro informe es un análisis jurídico, no una traducción oficial.'),
 ('¿Cuándo me convierto en propietario del inmueble que compro?',
  'No al firmar ni al pagar. En Brasil, la propiedad inmueble se transfiere con la inscripción del título en el Registro de la Propiedad Inmueble (Cartório de Registro de Imóveis; Código Civil, art. 1.245), y la mayoría de las compras requiere escritura pública (Código Civil, art. 108). Un compromiso de compraventa (compromisso de compra e venda), por sí solo, no lo convierte en propietario. Por eso revisamos la matrícula del inmueble y los documentos del vendedor antes de que pague.'),
 ('Todavía estoy en el exterior. ¿Se puede hacer todo a distancia?',
  'En buena parte, sí: recibimos los documentos por correo electrónico o WhatsApp y atendemos en línea. Algunos actos, como firmar la escritura o registrar el inmueble, pueden exigir su presencia o la de un apoderado en Brasil. Un poder otorgado en el exterior suele requerir apostilla y traducción jurada (tradução juramentada). Le explicamos las opciones para su caso.'),
 ('¿Ayudan con visas y permisos de residencia?',
  'Sí. Atendemos solicitudes de visa y de autorización de residencia, incluidas la residencia por inversión y la naturalización brasileña, que están en <a href="%s">nuestra página específica</a>. No prestamos asesoría tributaria ni contable.' % VISA_ES_URL),
 ('¿Cómo se fijan los honorarios?',
  'Confirmamos por escrito el alcance del trabajo y el honorario antes de empezar, y no se inicia nada sin su aprobación. Envíenos el contrato o los documentos que tenga y le diremos qué hace falta.'),
]

PROP_ES = dict(
 lang='es', fam='prop', msg=LP_ES_MSG,
 title='Abogado inmobiliario en Poços de Caldas, Brasil | Revisión de contratos en español',
 desc='¿Se muda a Poços de Caldas por proyectos de minería, tierras raras o industria? Abogados brasileños revisan su contrato de alquiler o de compra y se lo explican en un informe escrito claro.',
 crumb='Abogado inmobiliario en Poços de Caldas',
 knows=["Derecho inmobiliario", "Contratos de alquiler", "Compraventa de inmuebles", "Revisión de documentos de inmuebles", "Condominios", "Derecho del consumidor", "Derecho laboral", "Familia y sucesiones"],
 nav=[('#risks', 'POR QUÉ IMPORTA', False), ('#services', 'SERVICIOS', False), ('#process', 'CÓMO FUNCIONA', False), ('#faq', 'PREGUNTAS', False), ('/es/', 'EL DESPACHO', False), ('#contact', 'CONTACTO', True)],
 eyebrow='Derecho inmobiliario · Poços de Caldas, Minas Gerais, Brasil',
 h1='¿Alquila o compra un inmueble en Poços de Caldas? <em>Entienda el contrato antes de firmar.</em>',
 lead='Apoyo jurídico para profesionales extranjeros, ingenieros, ejecutivos y familias que se trasladan a Poços de Caldas, incluidos quienes se suman a proyectos de minería, tierras raras, energía e industria de la región. Abogados brasileños revisan su contrato de alquiler o de compra y se lo explican en un informe escrito claro.',
 cta1='Enviar mi contrato', cta2='Cómo funciona',
 chips=['Informe escrito en lenguaje claro', 'Abogados brasileños inscritos en la OAB', 'En línea o presencial, con intérprete si es necesario', 'Alcance y honorarios confirmados por escrito antes de empezar'],
 risks_eyebrow='Por qué importa', risks_h2='Los contratos inmobiliarios en Brasil <em>funcionan distinto</em>',
 cards=[('Todo está en portugués', 'Su contrato de alquiler o de compra estará redactado en portugués, y los tribunales, notarías y registros brasileños trabajan en portugués. Una traducción informal puede perder matices jurídicos. Le explicamos qué significa realmente cada cláusula y qué le exige.'),
        ('La propiedad depende del registro', 'Comprar un inmueble no termina al firmar ni al pagar. La propiedad se transfiere con la inscripción del título en el Registro de la Propiedad Inmueble (Cartório de Registro de Imóveis), y la mayoría de las compras requiere escritura pública (Código Civil, arts. 1.245 y 108). Revisamos los documentos antes de que comprometa dinero.'),
        ('El alquiler tiene su propia ley', 'Los arrendamientos residenciales se rigen por la Ley n.º 8.245/1991 (Ley de Inquilinato, «Lei do Inquilinato»), que regula garantías, depósito, reajuste, rescisión y qué ocurre si el inmueble se vende durante el contrato. Los formularios estándar suelen incluir cláusulas que conviene negociar.')],
 svc_eyebrow='Servicios', svc_h2='Cómo podemos <em>ayudarle</em>',
 services=[('Revisión de contratos de alquiler', 'Alquileres residenciales, vivienda ofrecida por la empresa, garantías, depósito, reajuste, multas y cláusulas de rescisión.'),
           ('Revisión de contratos de compraventa', 'Compromiso de compraventa, calendario de pagos, multas, escritura y financiación, con cambios recomendados.'),
           ('Revisión de la documentación del inmueble', 'Matrícula, gravámenes, deudas, situación del condominio y fiscal, y documentos del vendedor.'),
           ('Inmuebles en construcción y lanzamientos', 'Contratos con constructoras, retrasos en la entrega, cobros adicionales y resolución del contrato (distrato).'),
           ('Condominios', 'Reglamento interno, cuotas del condominio, asambleas y conflictos con el condominio o los vecinos.'),
           ('Otras necesidades jurídicas', 'Conflictos de consumo, contratos de trabajo según la ley laboral brasileña, testamentos y sucesión de bienes en Brasil, y derecho de familia.')],
 svc_note=None,
 proc_eyebrow='Cómo funciona', proc_h2='De sus documentos a una <em>respuesta clara</em>',
 steps=[('Envíe sus documentos', 'Por WhatsApp o correo electrónico. Los originales en portugués sirven, y se aceptan fotos legibles.'),
        ('Alcance y honorarios por escrito', 'Le decimos qué hace falta y confirmamos el alcance y el honorario antes de iniciar cualquier trabajo.'),
        ('Informe escrito', 'Un abogado analiza los documentos y entrega un informe con un resumen de riesgos y cambios recomendados, normalmente de 2 a 3 días hábiles después de recibir los documentos completos y el pago.'),
        ('Preguntas y próximos pasos', 'Respondemos sus preguntas, apoyamos la negociación si lo desea y lo orientamos hasta la firma y el registro.')],
 who_eyebrow='A quién va dirigido',
 who=['Ingenieros, geólogos, ejecutivos, consultores y personal técnico que se trasladan a Poços de Caldas por proyectos de minería, tierras raras, energía e industria, sus familias, y equipos de RR. HH. o de movilidad que necesitan una explicación independiente del contrato antes de que el recién llegado lo firme.',
      'Ya sea un alquiler para el primer año, la compra de una vivienda o una inversión, el objetivo es el mismo: que sepa qué está firmando y qué hacer si algo sale mal.'],
 box_h='Qué enviarnos',
 box=['El borrador del contrato (PDF o fotos legibles)', 'En una compra: la matrícula del inmueble, si la tiene', 'Los datos de su pasaporte y su CPF, si ya lo tiene', 'Datos del arrendador o del vendedor y los mensajes con la inmobiliaria', '¿No sabe qué tiene? Envíenos lo que tenga y le diremos qué más hace falta.'],
 scope='Alcance: ejercemos derecho brasileño. No prestamos asesoría tributaria ni contable. Para visas, residencia por inversión y naturalización, vea <a href="%s">nuestra página específica</a>. El contrato en portugués es el documento que rige; nuestro informe es una explicación del mismo, no una traducción oficial ni jurada.' % VISA_ES_URL,
 band_h2='¿Tiene un contrato para revisar? <em>Envíelo antes de firmar.</em>',
 band_p='Escríbanos por WhatsApp o por correo electrónico, en español, inglés o portugués. Respondemos en horario de oficina, hora de Brasilia (UTC−3).',
 band_btn='Escríbanos por WhatsApp',
 faq_eyebrow='Preguntas frecuentes', faq_h2='Preguntas frecuentes de quienes <em>están llegando</em>', faq=FAQ_ES,
 ct_h2='Envíe su contrato o <em>consúltenos.</em>',
 ct_p='Envíenos un mensaje por WhatsApp o un correo electrónico con su contrato o una breve descripción de su situación, en español, inglés o portugués. Le responderemos con lo que necesitamos y cómo podemos ayudarle.',
 foot='Más sobre el despacho: <a href="/es/">Bento &amp; Silva Filho Advogados</a> · <a href="%s">Residencia por inversión y ciudadanía brasileña</a>' % VISA_ES_URL,
)

# ================================================================ landing: residência por investimento e cidadania
V = lambda l: URLS['visa'][l]
VISA_PT = dict(
 lang='pt', fam='visa', msg=VISA_PT_MSG,
 title='Cidadania brasileira e visto de investidor (golden visa) | Bento & Silva Filho',
 desc='Como funciona a residência por investimento no Brasil e como ela se relaciona com a naturalização e o passaporte brasileiro. Advogados explicam etapas, prazos e riscos, sem promessa de resultado.',
 crumb='Residência por investimento e cidadania brasileira',
 knows=["Direito migratório", "Autorização de residência por investimento", "Naturalização brasileira", "Investimento imobiliário por estrangeiros", "Investimento estrangeiro em empresa brasileira"],
 nav=[('#risks', 'RESIDÊNCIA', False), ('#services', 'CAMINHOS', False), ('#process', 'COMO FUNCIONA', False), ('#faq', 'DÚVIDAS', False), ('/', 'O ESCRITÓRIO', False), ('#contact', 'CONTATO', True)],
 eyebrow='Migração e nacionalidade · Residência por investimento e naturalização',
 h1='Passaporte brasileiro e “golden visa”: <em>entenda o caminho real antes de investir.</em>',
 lead='O Brasil não vende passaporte nem cidadania. O que existe é a autorização de residência para o estrangeiro que investe em imóvel ou em empresa no país e, depois de anos de residência, a possibilidade de pedir a naturalização, que é o que leva ao passaporte brasileiro. Advogados explicam cada etapa, os prazos e os riscos, para que você decida com informação clara.',
 cta1='Pedir orientação inicial', cta2='Como funciona',
 chips=['Sem promessa de resultado', 'Advogados inscritos na OAB', 'On-line ou presencial', 'Escopo e honorários confirmados por escrito antes de começar'],
 risks_eyebrow='Residência e cidadania', risks_h2='Investir dá <em>residência</em>, não cidadania',
 cards=[('Não há lei chamada “golden visa”', 'A expressão é usada pelo mercado. Na lei brasileira, a Lei de Migração (Lei nº 13.445/2017) e resoluções do Conselho Nacional de Imigração (CNIg) permitem a autorização de residência para o estrangeiro que investe em imóvel ou em empresa no Brasil. É autorização de residência, não um programa de cidadania.'),
        ('O passaporte vem com a naturalização', 'O passaporte brasileiro é emitido a quem é brasileiro. O investidor primeiro obtém a residência e, mais tarde, pode pedir a naturalização, se cumprir as condições da lei. O investimento, por si só, não concede a naturalização.'),
        ('A naturalização tem requisitos próprios', 'A naturalização ordinária exige capacidade civil, residência no Brasil por no mínimo quatro anos, capacidade de comunicação em língua portuguesa e ausência de condenação penal ou reabilitação, nos termos da lei (Lei nº 13.445/2017, art. 65). O prazo pode cair para um ano nas hipóteses do art. 66, como ter filho brasileiro, cônjuge ou companheiro brasileiro, ter prestado ou poder prestar serviço relevante ao Brasil ou recomendar-se por capacidade profissional, científica ou artística.')],
 svc_eyebrow='Caminhos', svc_h2='Como podemos <em>ajudar</em>',
 services=[('Residência por investimento imobiliário', 'Autorização de residência para pessoa física que adquire imóvel urbano, pronto ou em construção. O valor mínimo geral é de R$ 1 milhão (nas regiões Norte e Nordeste o mínimo pode ser até 30% menor, ou seja, R$ 700 mil), conforme a Resolução Normativa CNIg nº 36/2018, com alterações. O pedido é feito no sistema MigranteWeb, do Ministério da Justiça e Segurança Pública.'),
           ('Residência por investimento em empresa', 'Investimento em empresa brasileira, como sócio ou acionista, com valor mínimo geral de R$ 500 mil (R$ 150 mil para empresas de inovação, ciência e tecnologia), conforme a Resolução Normativa CNIg nº 13/2017, com alterações.'),
           ('Análise do imóvel ou da empresa', 'Antes de investir: conferência da matrícula, ônus, dívidas e documentos do vendedor, ou da situação societária e fiscal da empresa.'),
           ('Familiares', 'Análise da possibilidade de estender a residência a cônjuge ou companheiro e filhos, conforme as regras vigentes.'),
           ('Renovação e prazo indeterminado', 'Renovação da autorização inicial e posterior pedido de residência por prazo indeterminado, quando preenchidas as condições.'),
           ('Naturalização', 'Conferência dos requisitos, da contagem do prazo de residência, da prova de língua portuguesa e dos antecedentes criminais, e apresentação do pedido ao Ministério da Justiça e Segurança Pública (Portaria nº 623/2020, do Ministério da Justiça e Segurança Pública).')],
 svc_note='Os valores e as condições constam de normas que podem mudar. O Decreto nº 12.657/2025 alterou o art. 151 do Decreto nº 9.199/2017, e os requisitos do pedido de residência para investimento passam a constar de ato conjunto dos Ministérios da Justiça e Segurança Pública e das Relações Exteriores. Segundo apuramos, as resoluções do CNIg citadas ainda são a referência usada para valores e procedimentos. Conferimos o texto aplicável na data do seu pedido, e os números acima têm caráter informativo. Também atendemos outros pedidos de visto e de autorização de residência.',
 proc_eyebrow='Como funciona', proc_h2='Do seu objetivo a um <em>plano claro</em>',
 steps=[('Avaliação inicial', 'Ouvimos o seu objetivo (residência, naturalização ou ambos), a sua nacionalidade, a situação da família e o investimento que você considera.'),
        ('Escopo e honorários por escrito', 'Confirmamos o que será feito e o valor antes de qualquer trabalho.'),
        ('Estratégia e documentos', 'Listamos os documentos, que em geral precisam de apostila e tradução juramentada quando emitidos no exterior, e analisamos o investimento.'),
        ('Pedido e acompanhamento', 'Preparamos e apresentamos o pedido e acompanhamos o andamento, informando exigências e decisões. Os prazos dependem dos órgãos públicos, e não prometemos nenhum.')],
 who_eyebrow='Para quem é',
 who=['Investidores e executivos estrangeiros, profissionais que vão se mudar para o Brasil e famílias que querem entender como funcionam a residência e, no longo prazo, a nacionalidade brasileira, inclusive quem é atraído à região por projetos de mineração, terras raras, energia e indústria.',
      'Seja qual for o objetivo, o primeiro passo é saber o que a lei realmente permite, o que ela exige ao longo dos anos e o que ela não oferece.'],
 box_h='O que enviar',
 box=['Sua nacionalidade e a sua situação migratória atual', 'Passaporte e, se já tiver, o CPF', 'O investimento que você considera (imóvel ou empresa), com valores e documentos, se houver', 'Familiares que seriam incluídos', 'Dúvidas sobre prazos e objetivos'],
 scope='Atuação: direito brasileiro. Não prometemos resultado, aprovação ou prazo, que dependem dos órgãos públicos. Não prestamos consultoria de investimento, tributária ou contábil, e a decisão de investir é sua. As regras e os valores mínimos podem mudar, por isso confirmamos a norma vigente na data do pedido. Esta página tem caráter exclusivamente informativo.',
 band_h2='Pensa em investir no Brasil? <em>Conheça o caminho antes.</em>',
 band_p='Envie uma mensagem pelo WhatsApp ou por e-mail. Respondemos em horário comercial.',
 band_btn='Falar pelo WhatsApp',
 faq_eyebrow='Dúvidas', faq_h2='Perguntas frequentes sobre <em>residência e cidadania</em>',
 faq=[
  ('O Brasil tem “golden visa”?', 'Não há, na lei, um programa com esse nome. Existe a autorização de residência para quem investe em imóvel (Resolução Normativa CNIg nº 36/2018) ou em empresa brasileira (Resolução Normativa CNIg nº 13/2017), que o mercado chama de “golden visa”. Ela dá residência, não cidadania.'),
  ('Posso obter passaporte brasileiro investindo?', 'Não diretamente. O passaporte brasileiro é emitido a brasileiros. O investidor primeiro obtém a residência e pode, depois, pedir a naturalização se cumprir as condições legais. O investimento, sozinho, não torna ninguém cidadão.'),
  ('Em quanto tempo posso pedir a naturalização?', 'Em regra, a naturalização ordinária exige residência no Brasil por no mínimo quatro anos, além das demais condições do art. 65 da Lei nº 13.445/2017. O prazo pode ser reduzido para um ano nas hipóteses do art. 66, como ter filho brasileiro ou cônjuge ou companheiro brasileiro. Analisamos como o seu prazo seria contado.'),
  ('Preciso falar português?', 'Sim. Uma das condições é a capacidade de se comunicar em língua portuguesa, consideradas as condições do naturalizando (Lei nº 13.445/2017, art. 65, III). A forma de comprovação segue as regras do Ministério da Justiça e Segurança Pública sobre o procedimento de naturalização (Portaria nº 623/2020).'),
  ('Terei de abrir mão da minha nacionalidade atual?', 'As condições do art. 65 não incluem renunciar à nacionalidade de origem. Mas a possibilidade de mantê-la depende da lei do seu país, que você deve conferir antes de pedir.'),
  ('Minha família pode ser incluída?', 'Em alguns casos, a autorização de residência pode ser estendida a familiares nos termos da regulamentação. As condições variam conforme o caminho escolhido e o grau de parentesco, e analisamos o seu caso antes de você investir.'),
  ('Vocês garantem a aprovação?', 'Não. Os pedidos são decididos pelos órgãos públicos, e ninguém pode prometer aprovação ou prazos. O nosso papel é explicar as regras, preparar corretamente os documentos e acompanhar o processo.'),
  ('De onde deve vir o dinheiro?', 'O investimento deve ser feito com recursos próprios do investidor, de origem externa (Decreto nº 9.199/2017, art. 151), com comprovação documental da transferência e da origem. Antes de qualquer remessa, conferimos o que precisa ser documentado para que o investimento possa ser provado.'),
  ('Como são definidos os honorários?', 'Confirmamos por escrito o escopo do trabalho e o valor antes de começar, e nada é iniciado sem a sua aprovação.'),
 ],
 ct_h2='Converse com os advogados ou <em>tire suas dúvidas.</em>',
 ct_p='Envie uma mensagem pelo WhatsApp ou por e-mail com um breve resumo do que você pretende, em português, inglês ou espanhol. Respondemos com o que precisamos e com a forma de ajudar.',
 foot='',
)

VISA_EN = dict(
 lang='en', fam='visa', msg=VISA_EN_MSG,
 title='Brazil Golden Visa and Brazilian Citizenship Lawyer | Bento & Silva Filho',
 desc='How residence by investment works in Brazil and how it relates to naturalization and a Brazilian passport. Brazilian attorneys explain the steps, timelines and risks, with no promises of results.',
 crumb='Residence by investment and Brazilian citizenship',
 knows=["Immigration law", "Residence by investment", "Brazilian naturalization", "Real estate investment by foreigners", "Foreign investment in Brazilian companies"],
 nav=[('#risks', 'RESIDENCE', False), ('#services', 'ROUTES', False), ('#process', 'HOW IT WORKS', False), ('#faq', 'FAQ', False), ('/en/', 'THE FIRM', False), ('#contact', 'CONTACT', True)],
 eyebrow='Immigration and nationality · Residence by investment and naturalization',
 h1='Brazilian passport and “golden visa”: <em>understand the real path before you invest.</em>',
 lead='Brazil does not sell passports or citizenship. What exists is a residence authorization for foreigners who invest in real estate or in a Brazilian company and, after years of residence, the possibility of applying for naturalization, which is what leads to a Brazilian passport. Brazilian attorneys explain each step, the timelines and the risks, so you can decide with clear information.',
 cta1='Ask for an initial assessment', cta2='How it works',
 chips=['No promise of results', 'Brazilian attorneys, OAB registered', 'Online or in person, calls with an interpreter if needed', 'Scope and fee confirmed in writing first'],
 risks_eyebrow='Residence and citizenship', risks_h2='Investing gives you <em>residence</em>, not citizenship',
 cards=[('There is no statute called “golden visa”', 'The term is used by the market. In Brazilian law, the Migration Law (Law No. 13,445/2017) and resolutions of the National Immigration Council (Conselho Nacional de Imigração, CNIg) allow a residence authorization for foreigners who invest in real estate or in a company in Brazil. It is a residence authorization, not a citizenship program.'),
        ('A passport comes with naturalization', 'A Brazilian passport is issued to Brazilian citizens. An investor first obtains residence and may later apply for naturalization, if the legal conditions are met. Investing does not, by itself, grant naturalization.'),
        ('Naturalization has its own conditions', 'Ordinary naturalization requires civil capacity, residence in Brazil for at least four years, the ability to communicate in Portuguese, and no criminal conviction, or rehabilitation from one, as the law provides (Law No. 13,445/2017, art. 65). The period can be reduced to one year in the cases of art. 66, such as having a Brazilian child, a Brazilian spouse or partner, having rendered or being able to render relevant service to Brazil, or being recommended by professional, scientific or artistic ability.')],
 svc_eyebrow='Routes', svc_h2='How we can <em>help you</em>',
 services=[('Residence by real estate investment', 'Residence authorization for individuals who buy urban real estate, built or under construction. The general minimum is R$ 1 million (in the North and Northeast the minimum may be up to 30% lower, that is, R$ 700,000), under CNIg Normative Resolution No. 36/2018, as amended. Applications are filed through MigranteWeb, the Ministry of Justice and Public Security system.'),
           ('Residence by investment in a company', 'Investment in a Brazilian company as a shareholder or partner, with a general minimum of R$ 500,000 (R$ 150,000 for innovation, science and technology companies), under CNIg Normative Resolution No. 13/2017, as amended.'),
           ('Property or company due diligence', 'Before you invest: review of the property registration (matrícula), liens, debts and the seller\'s documents, or of the company\'s corporate and tax standing.'),
           ('Family members', 'Analysis of whether the residence can be extended to your spouse or partner and children, under the rules in force.'),
           ('Renewal and indefinite residence', 'Renewal of the initial authorization and the later request for residence for an indefinite period (permanent residence), when its conditions are met.'),
           ('Naturalization', 'Checking the requirements, how the residence period is counted, proof of Portuguese and criminal-record documents, and filing the request with the Ministry of Justice and Public Security (Ordinance (Portaria) No. 623/2020 of the Ministry of Justice and Public Security).')],
 svc_note='Amounts and conditions are set by norms that can change. Decree No. 12,657/2025 amended art. 151 of Decree No. 9,199/2017, so the requirements for investment-based residence are now to be set by a joint act of the Ministries of Justice and Public Security and of Foreign Affairs. As far as we could verify, the CNIg resolutions cited above are still the reference for amounts and procedures. We check the text that applies on the date of your application, and the figures above are informative. We also handle other visa and residence-authorization applications.',
 proc_eyebrow='How it works', proc_h2='From your goal to a <em>clear plan</em>',
 steps=[('Initial assessment', 'We listen to your goal (residence, naturalization or both), your nationality, your family situation and the investment you are considering.'),
        ('Scope and fee in writing', 'We confirm what we will do and the fee before any work starts.'),
        ('Strategy and documents', 'We list the documents, which usually need an apostille and a sworn translation (tradução juramentada) when issued abroad, and review the investment.'),
        ('Application and follow-up', 'We prepare and file the request and follow its progress, informing you of requirements and decisions. Timelines depend on public authorities, and we do not promise any.')],
 who_eyebrow='Who this is for',
 who=['Foreign investors and executives, professionals relocating to Brazil and families who want to understand how residence and, in the long term, Brazilian nationality work, including people drawn to the region by mining, rare earths, energy and industrial projects.',
      'Whatever your goal, the first step is to know what the law really allows, what it requires from you over the years and what it does not offer.'],
 box_h='What to send us',
 box=['Your nationality and current immigration status', 'Passport details and, if you have one, your Brazilian CPF', 'The investment you are considering (property or company), with amounts and documents if you have them', 'Family members who would be included', 'Questions about timing and goals'],
 scope='Scope: we practice Brazilian law. We do not promise results, approval or timelines, which depend on public authorities. We do not give investment, tax or accounting advice, and the decision to invest is yours. Rules and minimum amounts can change, so we confirm the norm in force at the time of your application. This page is for information only.',
 band_h2='Thinking about investing in Brazil? <em>Understand the path first.</em>',
 band_p='Message us on WhatsApp or by e-mail. We reply during office hours, Brasília time (UTC−3).',
 band_btn='Message us on WhatsApp',
 faq_eyebrow='FAQ', faq_h2='Frequent questions about <em>residence and citizenship</em>',
 faq=[
  ('Does Brazil have a golden visa?', 'There is no program with that name in the law. There is a residence authorization for foreigners who invest in real estate (CNIg Normative Resolution No. 36/2018) or in a Brazilian company (CNIg Normative Resolution No. 13/2017), which the market calls a “golden visa”. It grants residence, not citizenship.'),
  ('Can I get a Brazilian passport by investing?', 'Not directly. Brazilian passports are issued to Brazilian citizens. An investor first obtains residence and may later apply for naturalization if the legal conditions are met. Investment alone does not make you a citizen.'),
  ('How long until I can apply for naturalization?', 'As a rule, ordinary naturalization requires residence in Brazil for at least four years, together with the other conditions of art. 65 of Law No. 13,445/2017. The period may be reduced to one year in the cases of art. 66, such as having a Brazilian child or a Brazilian spouse or partner. We analyze how your own period would be counted.'),
  ('Do I have to speak Portuguese?', 'Yes. One of the conditions is the ability to communicate in Portuguese, considering the applicant\'s circumstances (Law No. 13,445/2017, art. 65, III). The way to prove it follows the Ministry of Justice and Public Security rules on the naturalization procedure (Portaria No. 623/2020).'),
  ('Will I have to give up my current nationality?', 'The conditions of art. 65 do not include renouncing your nationality of origin. However, whether you can keep it depends on the law of your home country, which you should check before applying.'),
  ('Can my family be included?', 'In some cases, the residence authorization can be extended to family members under the regulations. The conditions vary by route and by family relationship, so we analyze your case before you invest.'),
  ('Can you guarantee approval?', 'No. Applications are decided by public authorities, and nobody can promise approval or timelines. Our role is to explain the rules, prepare the documents correctly and follow the process.'),
  ('Where does the money have to come from?', 'The investment must be made with the investor\'s own funds, of foreign origin (Decree No. 9,199/2017, art. 151), with documentary proof of the transfer and of the source of the funds. Before you transfer anything, we check what has to be documented so the investment can be proved.'),
  ('How are fees set?', 'We confirm the scope of work and the fee in writing before starting, and no work begins without your approval.'),
 ],
 ct_h2='Talk to the attorneys or <em>ask your questions.</em>',
 ct_p='Send us a WhatsApp message or an e-mail with a short description of what you have in mind, in English or Portuguese. We will reply with what we need and how we can help.',
 foot='Learn more about the firm: <a href="/en/">Bento &amp; Silva Filho Advogados</a> · <a href="/en/%s/">Renting or buying property in Poços de Caldas</a>' % LP_SLUG,
)

VISA_ES = dict(
 lang='es', fam='visa', msg=VISA_ES_MSG,
 title='Visa dorada y ciudadanía brasileña: abogados | Bento & Silva Filho',
 desc='Cómo funciona la residencia por inversión en Brasil y cómo se relaciona con la naturalización y el pasaporte brasileño. Abogados explican etapas, plazos y riesgos, sin promesas de resultado.',
 crumb='Residencia por inversión y ciudadanía brasileña',
 knows=["Derecho migratorio", "Residencia por inversión", "Naturalización brasileña", "Inversión inmobiliaria de extranjeros", "Inversión extranjera en empresas brasileñas"],
 nav=[('#risks', 'RESIDENCIA', False), ('#services', 'VÍAS', False), ('#process', 'CÓMO FUNCIONA', False), ('#faq', 'PREGUNTAS', False), ('/es/', 'EL DESPACHO', False), ('#contact', 'CONTACTO', True)],
 eyebrow='Migración y nacionalidad · Residencia por inversión y naturalización',
 h1='Pasaporte brasileño y “visa dorada”: <em>conozca el camino real antes de invertir.</em>',
 lead='Brasil no vende pasaportes ni ciudadanía. Lo que existe es una autorización de residencia para el extranjero que invierte en un inmueble o en una empresa brasileña y, tras años de residencia, la posibilidad de solicitar la naturalización, que es lo que lleva al pasaporte brasileño. Abogados brasileños explican cada etapa, los plazos y los riesgos, para que usted decida con información clara.',
 cta1='Solicitar una orientación inicial', cta2='Cómo funciona',
 chips=['Sin promesas de resultado', 'Abogados brasileños inscritos en la OAB', 'En línea o presencial, con intérprete si es necesario', 'Alcance y honorarios confirmados por escrito antes de empezar'],
 risks_eyebrow='Residencia y ciudadanía', risks_h2='Invertir da <em>residencia</em>, no ciudadanía',
 cards=[('No existe una ley llamada “visa dorada”', 'La expresión la usa el mercado. En el derecho brasileño, la Ley de Migración (Ley n.º 13.445/2017) y resoluciones del Consejo Nacional de Inmigración (Conselho Nacional de Imigração, CNIg) permiten una autorización de residencia para el extranjero que invierte en un inmueble o en una empresa en Brasil. Es una autorización de residencia, no un programa de ciudadanía.'),
        ('El pasaporte llega con la naturalización', 'El pasaporte brasileño se emite a quienes son brasileños. El inversionista primero obtiene la residencia y, más adelante, puede solicitar la naturalización si cumple las condiciones legales. La inversión, por sí sola, no otorga la naturalización.'),
        ('La naturalización tiene requisitos propios', 'La naturalización ordinaria exige capacidad civil, residencia en Brasil por al menos cuatro años, capacidad de comunicarse en portugués y ausencia de condena penal o, en su caso, rehabilitación conforme a la ley (Ley n.º 13.445/2017, art. 65). El plazo puede reducirse a un año en los casos del art. 66, como tener un hijo brasileño, un cónyuge o pareja brasileños, haber prestado o poder prestar un servicio relevante a Brasil o recomendarse por su capacidad profesional, científica o artística.')],
 svc_eyebrow='Vías', svc_h2='Cómo podemos <em>ayudarle</em>',
 services=[('Residencia por inversión inmobiliaria', 'Autorización de residencia para personas físicas que adquieren un inmueble urbano, terminado o en construcción. El mínimo general es de R$ 1 millón (en las regiones Norte y Nordeste el mínimo puede ser hasta un 30% menor, es decir, R$ 700.000), según la Resolución Normativa CNIg n.º 36/2018, con sus modificaciones. La solicitud se presenta en MigranteWeb, el sistema del Ministerio de Justicia y Seguridad Pública.'),
           ('Residencia por inversión en una empresa', 'Inversión en una empresa brasileña como socio o accionista, con un mínimo general de R$ 500.000 (R$ 150.000 para empresas de innovación, ciencia y tecnología), según la Resolución Normativa CNIg n.º 13/2017, con sus modificaciones.'),
           ('Revisión del inmueble o de la empresa', 'Antes de invertir: revisión de la matrícula, gravámenes, deudas y documentos del vendedor, o de la situación societaria y tributaria de la empresa.'),
           ('Familiares', 'Análisis de si la residencia puede extenderse al cónyuge o pareja y a los hijos, según las reglas vigentes.'),
           ('Renovación y plazo indeterminado', 'Renovación de la autorización inicial y posterior solicitud de residencia por plazo indeterminado (residencia permanente), cuando se cumplan las condiciones.'),
           ('Naturalización', 'Revisión de los requisitos, del cómputo del plazo de residencia, de la prueba de portugués y de los antecedentes penales, y presentación de la solicitud ante el Ministerio de Justicia y Seguridad Pública (Portaria n.º 623/2020 del Ministerio de Justicia y Seguridad Pública).')],
 svc_note='Los montos y las condiciones constan en normas que pueden cambiar. El Decreto n.º 12.657/2025 modificó el art. 151 del Decreto n.º 9.199/2017, de modo que los requisitos de la residencia por inversión pasan a fijarse en un acto conjunto de los Ministerios de Justicia y Seguridad Pública y de Relaciones Exteriores. Hasta donde pudimos verificar, las resoluciones del CNIg citadas siguen siendo la referencia de montos y procedimientos. Verificamos el texto aplicable en la fecha de su solicitud, y las cifras anteriores tienen carácter informativo. También atendemos otras solicitudes de visa y de autorización de residencia.',
 proc_eyebrow='Cómo funciona', proc_h2='De su objetivo a un <em>plan claro</em>',
 steps=[('Evaluación inicial', 'Escuchamos su objetivo (residencia, naturalización o ambas), su nacionalidad, su situación familiar y la inversión que está considerando.'),
        ('Alcance y honorarios por escrito', 'Confirmamos qué haremos y el honorario antes de iniciar cualquier trabajo.'),
        ('Estrategia y documentos', 'Listamos los documentos, que normalmente requieren apostilla y traducción jurada cuando se emiten en el exterior, y revisamos la inversión.'),
        ('Solicitud y seguimiento', 'Preparamos y presentamos la solicitud y seguimos su trámite, informándole de requisitos y decisiones. Los plazos dependen de los organismos públicos y no prometemos ninguno.')],
 who_eyebrow='A quién va dirigido',
 who=['Inversionistas y ejecutivos extranjeros, profesionales que se mudan a Brasil y familias que quieren entender cómo funcionan la residencia y, a largo plazo, la nacionalidad brasileña, incluidas las personas atraídas a la región por proyectos de minería, tierras raras, energía e industria.',
      'Sea cual sea su objetivo, el primer paso es saber qué permite realmente la ley, qué exige a lo largo de los años y qué no ofrece.'],
 box_h='Qué enviarnos',
 box=['Su nacionalidad y su situación migratoria actual', 'Datos del pasaporte y, si ya lo tiene, su CPF', 'La inversión que está considerando (inmueble o empresa), con montos y documentos, si los tiene', 'Familiares que serían incluidos', 'Preguntas sobre plazos y objetivos'],
 scope='Alcance: ejercemos derecho brasileño. No prometemos resultados, aprobación ni plazos, que dependen de los organismos públicos. No prestamos asesoría de inversión, tributaria ni contable, y la decisión de invertir es suya. Las reglas y los montos mínimos pueden cambiar, por lo que confirmamos la norma vigente al momento de su solicitud. Esta página tiene carácter exclusivamente informativo.',
 band_h2='¿Piensa invertir en Brasil? <em>Conozca primero el camino.</em>',
 band_p='Escríbanos por WhatsApp o por correo electrónico. Respondemos en horario de oficina, hora de Brasilia (UTC−3).',
 band_btn='Escríbanos por WhatsApp',
 faq_eyebrow='Preguntas frecuentes', faq_h2='Preguntas frecuentes sobre <em>residencia y ciudadanía</em>',
 faq=[
  ('¿Brasil tiene una visa dorada?', 'En la ley no existe un programa con ese nombre. Existe una autorización de residencia para quienes invierten en un inmueble (Resolución Normativa CNIg n.º 36/2018) o en una empresa brasileña (Resolución Normativa CNIg n.º 13/2017), que el mercado llama “visa dorada”. Otorga residencia, no ciudadanía.'),
  ('¿Puedo obtener el pasaporte brasileño invirtiendo?', 'No directamente. El pasaporte brasileño se emite a ciudadanos brasileños. El inversionista primero obtiene la residencia y puede después solicitar la naturalización si cumple las condiciones legales. La inversión, por sí sola, no hace ciudadano a nadie.'),
  ('¿Cuánto tiempo pasa hasta poder pedir la naturalización?', 'Por regla general, la naturalización ordinaria exige residencia en Brasil por al menos cuatro años, además de las demás condiciones del art. 65 de la Ley n.º 13.445/2017. El plazo puede reducirse a un año en los casos del art. 66, como tener un hijo brasileño o un cónyuge o pareja brasileños. Analizamos cómo se computaría su plazo.'),
  ('¿Tengo que hablar portugués?', 'Sí. Una de las condiciones es la capacidad de comunicarse en portugués, consideradas las condiciones del solicitante (Ley n.º 13.445/2017, art. 65, III). La forma de acreditarlo sigue las reglas del Ministerio de Justicia y Seguridad Pública sobre el procedimiento de naturalización (Portaria n.º 623/2020 del Ministerio de Justicia y Seguridad Pública).'),
  ('¿Tendré que renunciar a mi nacionalidad actual?', 'Las condiciones del art. 65 no incluyen renunciar a la nacionalidad de origen. Sin embargo, la posibilidad de conservarla depende de la ley de su país, que debe consultar antes de solicitar.'),
  ('¿Se puede incluir a mi familia?', 'En algunos casos, la autorización de residencia puede extenderse a familiares según la reglamentación. Las condiciones varían según la vía elegida y el parentesco, y analizamos su caso antes de que invierta.'),
  ('¿Garantizan la aprobación?', 'No. Las solicitudes las resuelven los organismos públicos, y nadie puede prometer aprobación ni plazos. Nuestro papel es explicar las reglas, preparar correctamente los documentos y seguir el trámite.'),
  ('¿De dónde debe provenir el dinero?', 'La inversión debe hacerse con fondos propios del inversionista, de origen externo (Decreto n.º 9.199/2017, art. 151), con prueba documental de la transferencia y de su origen. Antes de cualquier envío, verificamos qué debe documentarse para poder probar la inversión.'),
  ('¿Cómo se fijan los honorarios?', 'Confirmamos por escrito el alcance del trabajo y el honorario antes de empezar, y no se inicia nada sin su aprobación.'),
 ],
 ct_h2='Hable con los abogados o <em>consúltenos.</em>',
 ct_p='Envíenos un mensaje por WhatsApp o un correo electrónico con una breve descripción de lo que tiene en mente, en español, inglés o portugués. Le responderemos con lo que necesitamos y cómo podemos ayudarle.',
 foot='Más sobre el despacho: <a href="/es/">Bento &amp; Silva Filho Advogados</a> · <a href="%s">Alquilar o comprar un inmueble en Poços de Caldas</a>' % URLS['prop']['es'],
)

# ================================================================ home em espanhol
def build_home_es():
    s = pt
    def R(old, new):
        nonlocal s
        if s.count(old) == 0:
            sys.exit('ES NÃO ENCONTRADO: ' + old[:90])
        s = s.replace(old, new)
    s = re.sub(r'<section id="artigos".*?</section>\n?', '', s, flags=re.S)
    s = re.sub(r'  // Artigos recentes.*?\n  fetch\(\'artigos/index\.json\'.*?\.catch\(function\(\)\{document\.getElementById\(\'artigos\'\)\.style\.display=\'none\';\}\);\n', '', s, flags=re.S)
    assert 'artigos/index.json' not in s
    head_end = s.index('</head>') + len('</head>\n')
    s = s[head_end:]
    s = s[s.index('<a class="skip"'):]
    s = re.sub(r'<a class="skip".*?</header>\n', '@HEADER@', s, flags=re.S)
    s = re.sub(r'<footer class="site-footer">.*?</footer>\n', '@FOOTER@', s, flags=re.S)
    s = re.sub(r'<div class="fab" id="fab">.*?</div>\n', '@FAB@', s, flags=re.S)
    R('<main>', '<main id="main">')
    R('<a class="btn btn-line" href="#atuacao">Áreas de atuação</a>', '<a class="btn btn-line" href="%s">Inmuebles en Brasil</a>' % URLS['prop']['es'])
    R('<section id="atuacao" class="section areas">', '<section id="practice" class="section areas">')
    newcomer = f'''<section class="cta-band on-dark" id="newcomers">
  <div class="wrap">
    <div>
      <h2>¿Se muda a Poços de Caldas? <em>Empiece por el contrato.</em></h2>
      <p>Para profesionales y familias que llegan a la región por proyectos de minería, tierras raras, energía e industria: revisión de contratos de alquiler y de compra, con un informe escrito. ¿Piensa en la residencia por inversión o en la ciudadanía brasileña? <a href="{URLS['visa']['es']}">Lea nuestra guía</a>.</p>
    </div>
    <a class="btn btn-gold" href="{URLS['prop']['es']}" data-track="lp_es_faixa">Guía para quienes llegan: inmuebles</a>
  </div>
</section>

'''
    R('<section id="depoimentos" class="section reviews on-dark">', newcomer + '<section id="reviews" class="section reviews on-dark">')
    R('<section id="advogados" class="section">', '<section id="attorneys" class="section">')
    s = s.replace('<blockquote>', '<blockquote lang="pt-BR">')
    for pt_t, en_t, es_t in TR:
        if pt_t in ('<h3>Dr. Paulo César Silva Filho</h3>',):
            pass
        R(pt_t, es_t)
    for pt_t, en_t, es_t in TR_OPT:
        s = s.replace(pt_t, es_t)
    s = re.sub(r'<section id="contato".*?</section>', '@CONTACT@', s, flags=re.S)
    s = s.replace("fetch('avaliacoes.json'", "fetch('/avaliacoes.json'")
    s = s.replace('src="img/', 'src="/img/')
    s = s.replace(PT_MSG, ES_MSG)
    nav_items = [('#about', 'EL DESPACHO', False), ('#practice', 'ÁREAS', False), (URLS['prop']['es'], 'INMUEBLES', False),
                 ('#reviews', 'OPINIONES', False), ('#attorneys', 'ABOGADOS', False), ('#contact', 'CONTACTO', True)]
    s = s.replace('@HEADER@', header(nav_items, 'home', 'es'))
    s = s.replace('@FOOTER@', footer_es('Guías: <a href="%s">Alquilar o comprar un inmueble en Poços de Caldas</a> · <a href="%s">Residencia por inversión y ciudadanía brasileña</a>' % (URLS['prop']['es'], URLS['visa']['es'])))
    s = s.replace('@FAB@', fab_es(ES_MSG))
    s = s.replace('@CONTACT@', contact_gen('es', 'Agende una consulta o <em>haga sus preguntas.</em>',
        'Atendemos en nuestra oficina de Poços de Caldas, Minas Gerais, y en línea. Envíenos un mensaje por WhatsApp o un correo electrónico describiendo brevemente su situación, en español, inglés o portugués, y le responderemos para coordinar un horario.', ES_MSG))
    s = s.replace('<section id="escritorio" class="section">', '<section id="about" class="section">')
    s = s.replace('href="#escritorio"', 'href="#about"').replace('href="#depoimentos"', 'href="#reviews"')
    s = s.replace('href="#inicio"', 'href="#top"').replace('id="inicio"', 'id="top"')
    s = s.replace('href="politica-de-privacidade.html', 'href="/politica-de-privacidade.html')
    title = 'Despacho de abogados en Poços de Caldas, Brasil | Bento & Silva Filho Advogados'
    desc = ('Despacho de abogados en Poços de Caldas, Minas Gerais. Apoyo jurídico en español para profesionales y familias extranjeras: '
            'contratos de alquiler y compraventa de inmuebles, consumo, familia y sucesiones, y derecho laboral.')
    ldo = dict(LD_ORG); ldo['url'] = SITE + '/es/'; ldo['availableLanguage'] = ["es", "en", "pt-BR"]
    hd = head(title, desc, SITE + '/es/', alts_list=alts('home'), extra_ld=ld(ldo), lang='es', locale='es_ES')
    return hd + '<body>\n' + s

# ================================================================ gravação
write('es/index.html', build_home_es())
write(URLS['prop']['es'].strip('/') + '/index.html', render(PROP_ES))
write(URLS['visa']['pt'].strip('/') + '/index.html', render(VISA_PT))
write(URLS['visa']['en'].strip('/') + '/index.html', render(VISA_EN))
write(URLS['visa']['es'].strip('/') + '/index.html', render(VISA_ES))

exec(compile(open(os.path.join(ROOT, '.src', 'visual.py'), encoding='utf-8').read(), 'visual.py', 'exec'))

sm = open(os.path.join(ROOT, 'sitemap.xml'), encoding='utf-8').read()
for fam in ('home', 'prop', 'visa'):
    for l in ('pt', 'en', 'es'):
        u = SITE + URLS[fam][l]
        if u not in sm and u != SITE + '/':
            sm = sm.replace('</urlset>', '<url><loc>%s</loc></url>\n</urlset>' % u)
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sm)
