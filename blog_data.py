# -*- coding: utf-8 -*-
"""Datos del blog de Crecemia. Cada artículo nuevo se añade a NEW_POSTS (con su cuerpo en HTML)
y luego se ejecuta tools_blog.py, que genera la página del artículo, la portada del blog,
el feed RSS y el sitemap."""

# Secciones del "periódico" y su color de portada
SECTIONS = {
    'Curiosidades': 'cur',
    'Redes sociales': 'redes',
    'Publicidad': 'ads',
    'SEO y GEO': 'geo',
    'IA y automatización': 'ia',
    'Webs': 'web',
    'Sectores': 'sector',
}

# Artículos que ya existían (la página no se regenera; solo se listan)
OLD_POSTS = [
    dict(slug='blog-ia-empresas-espana-datos', title='Cuántas empresas usan IA en España: datos 2025-2026', date='2026-11-18', min=5, section='IA y automatización', word='IA en España',
         desc='Qué porcentaje de empresas españolas usa inteligencia artificial según el INE, cuánto ha crecido y qué significa para una pyme de Granada.'),
    dict(slug='blog-que-es-el-geo', title='Qué es el GEO y cómo conseguir que ChatGPT recomiende tu negocio', date='2026-11-18', min=6, section='SEO y GEO', word='GEO',
         desc='El GEO es el posicionamiento en inteligencia artificial. Te explicamos qué es, por qué importa ya en España y qué hacer para que ChatGPT o Google te recomienden.'),
    dict(slug='blog-chatbot-whatsapp-negocio', title='Chatbot de WhatsApp para tu negocio: cuándo compensa y cuándo no', date='2026-11-18', min=5, section='IA y automatización', word='WhatsApp',
         desc='Qué hace un chatbot de WhatsApp para una pyme, qué datos hay sobre cómo prefieren contactar los clientes y cómo saber si a tu negocio le compensa.'),
    dict(slug='blog-recepcionista-virtual-ia', title='Recepcionista virtual con IA: qué es, qué hace y qué no', date='2026-11-18', min=5, section='IA y automatización', word='Llamadas',
         desc='Qué es una recepcionista virtual con IA, cómo atiende llamadas en tu número de siempre y en qué casos conviene más una persona. Con datos honestos.'),
    dict(slug='blog-inteligencia-artificial-granada', title='Inteligencia artificial en Granada: qué puede hacer hoy una pyme granadina', date='2026-11-18', min=5, section='IA y automatización', word='Granada',
         desc='Granada se ha convertido en un polo de inteligencia artificial. Qué significa para los negocios de la ciudad y qué pueden automatizar hoy.'),
    dict(slug='blog-cuanto-cuesta-un-chatbot', title='Cuánto cuesta un chatbot para tu empresa en 2026', date='2026-11-18', min=4, section='IA y automatización', word='Precios',
         desc='Precio de un chatbot para WhatsApp y web en 2026: qué incluye, de qué depende y cuánto cuesta con nosotros. Precios orientativos y sin letra pequeña.'),
    dict(slug='blog-seo-local-granada', title='SEO local en Granada: cómo salir en Google Maps y en el mapa de resultados', date='2026-11-18', min=6, section='SEO y GEO', word='Google Maps',
         desc='Guía de SEO local para negocios de Granada: los tres factores con los que Google ordena los resultados locales y qué hacer en tu ficha, tu web y tus reseñas.'),
    dict(slug='blog-pagina-web-granada-precio', title='Página web para tu negocio en Granada: qué debe tener y cuánto cuesta', date='2026-11-18', min=5, section='Webs', word='Tu web',
         desc='Qué tiene que tener la web de una pyme en Granada para conseguir clientes, cuánto cuesta y por qué casi todas las empresas ya tienen una pero pocas reservan solas.'),
    dict(slug='blog-ia-clinicas-dentales', title='IA para clínicas dentales: menos llamadas, menos huecos en la agenda', date='2026-11-18', min=5, section='Sectores', word='Clínicas',
         desc='Cómo usar la IA en una clínica dental: recepcionista de voz, recordatorios por WhatsApp, citas online y avisos. Qué automatizar primero y qué dejar a la recepción.'),
    dict(slug='blog-reservas-restaurante-whatsapp', title='Reservas automáticas para restaurantes: WhatsApp, teléfono y web sin descolgar', date='2026-11-18', min=4, section='Sectores', word='Reservas',
         desc='Cómo automatizar las reservas de un restaurante o bar por WhatsApp, teléfono y web, con lista de espera y recordatorios, para no perder mesas en hora punta.'),
    dict(slug='blog-automatizar-facturas-pyme', title='Automatizar facturas en una pyme: qué se puede hacer y qué pasa con Verifactu', date='2026-11-18', min=5, section='IA y automatización', word='Facturas',
         desc='Cómo automatizar la entrada de facturas, los cobros y los recordatorios en una pyme, y qué fechas de Verifactu están vigentes hoy según el BOE.'),
]

# Datos cortos para la cinta "¿Sabías que...?" de la portada (con su fuente)
FACTS = [
    ('El 54 % de los usuarios de redes en España busca información en ellas antes de comprar online.', 'IAB Spain 2026'),
    ('Google Ads arrancó en octubre de 2000 con unos 350 anunciantes.', 'Search Engine Land'),
    ('Instagram ya es la red social que más españoles usan de forma habitual: el 57,9 %.', 'CNMC'),
    ('Las marcas publican un 30 % menos en redes que hace un año, y su interacción ha subido un 29 %.', 'IAB Spain 2026'),
    ('Más de la mitad de los usuarios con smartphone entra en redes varias veces al día.', 'CNMC'),
    ('En Google Ads, la media de clics por cada 100 veces que sale un anuncio de búsqueda es de 6,6.', 'WordStream by LocaliQ 2026'),
    ('Cuando Google muestra un resumen con IA, el primer resultado recibe un 58 % menos de clics.', 'Ahrefs 2026'),
    ('El 40 % de los españoles prevé usar asistentes de IA para sus compras de Navidad y Reyes (el 29 % el año pasado).', 'KPMG y Appinio 2026'),
    ('El 87 % de los usuarios de redes en España ve imprescindible que se etiquete el contenido hecho con IA.', 'IAB Spain 2026'),
    ('Google ha programado tres actualizaciones principales de su buscador en tres meses: noviembre, diciembre y enero.', 'Search Engine Roundtable y PPC Land'),
    ('Entre el 2 y el 10 de enero las compras online de regalos en España se sitúan entre un 12 % y un 15 % por encima de la media del año.', 'Udora y Admitad 2026'),
]

L = lambda url, txt: f'<a href="{url}" target="_blank" rel="noopener">{txt}</a>'

S_IAB26 = 'https://ppc.land/spains-social-media-users-jump-to-7-2-platforms-but-42-quit-at-least-one/'
S_CNMC = 'https://www.cnmc.es/node/420468'
S_COMSCORE = 'https://www.marketingdirecto.com/anunciantes-general/publicaciones/espana-lider-en-consumo-de-redes-sociales-comscore-revela-el-impacto-de-las-redes-e-influencers'
S_IAB25 = 'https://www.modaes.com/back-stage/radiografia-de-las-redes-sociales-en-espana-caen-x-y-facebook-frente-al-liderazgo-de-whatsapp'
S_OBS26 = 'https://www.marketingdirecto.com/anunciantes-general/publicaciones/marcas-espanolas-reducen-volumen-publicaciones-disparan-703-eficiencia-redes-sociales'
S_DR27 = 'https://datareportal.com/reports/digital-2027-spain'
S_SEL = 'https://searchengineland.com/google-adwords-turns-15-a-look-back-at-the-origins-of-a-60-billion-business-234579'
S_WPN = 'https://www.webpronews.com/adwords-turns-15-google-celebrates-with-stat-heavy-timeline-infographic/'
S_SEP = 'https://www.searchenginepeople.com/?p=92255'
S_TWG = 'https://business.google.com/es/think/search-and-video/tendencias-de-busqueda-aprendizajes-de-marketing/'
S_WS26 = 'https://www.wordstream.com/blog/2026-google-ads-benchmarks'
S_SEJ_CTR = 'https://www.searchenginejournal.com/what-a-good-ctr-for-google-ads/492785/'
S_SEJ_CPL = 'https://www.searchenginejournal.com/what-is-a-good-ctr-for-google-ads/'
S_FB26 = 'https://searchengineland.com/facebook-ad-costs-fall-as-traffic-and-lead-performance-improvements-report-488433'
S_RELAUD = 'https://www.relevantaudience.com/general-topics/history-of-google-ads/'
S_GMODOIA = 'https://blog.google/intl/es-es/productos/la-busqueda-de-google-el-modo-ia-llega-a-espana/'
S_AHREFS_AIO = 'https://ahrefs.com/es/blog/ai-overviews-reduce-clicks-update/'
S_SEER_AIO = 'https://searchengineland.com/google-ai-overviews-ctr-recovery-study-475566'
S_WHITESPARK = 'https://whitespark.ca/blog/case-study-the-prevalence-of-ai-overviews-in-local-search/'
S_BRIGHTLOCAL = 'https://www.brightlocal.com/research/local-ai-visibility-study/'
S_KPMG_GQ26 = 'https://euroweeklynews.com/2026/11/16/spains-christmas-shoppers-are-turning-to-ai-to-find-gifts-and-hunt-down-bargains/'
S_GOOGLE_NAV26 = 'https://business.google.com/es/think/consumer-insights/holiday-shopping-spain-2026/'
S_YOUGOV_BF26 = 'https://yougov.com/es-es/informes/55738-el-papel-de-la-ia-en-el-black-friday-y-el-cyber-monday-de-2026'
S_MD_IANAV26 = 'https://www.marketingdirecto.com/anunciantes-general/publicaciones/que-regalar-esta-navidad-cada-vez-mas-espanoles-preguntan-ia'

S_MUYPYMES_IA26 = 'https://www.muypymes.com/2026/12/09/mitad-empresas-invierte-ia-quedarse-atras'
S_CEIM_IA26 = 'https://www.eldiariodemadrid.es/economia/empresas/inteligencia-artificial-pymes-productividad-estudio-ceim-madrid/20261201114528148458.html'
S_HOLDED26 = 'https://emprendedores.es/gestion/holded-informe-emprende-2026/'

S_FEATURED_ACT = 'https://seroundtable.com/google-ads-featured-actions-42655.html'
S_FEATURED_ACT2 = 'https://ppc.land/googles-search-app-pins-its-own-contact-banner-over-advertisers-pages/'
S_GA_IP27 = 'https://ppc.land/google-ads-gets-european-visitor-ip-addresses-from-analytics-in-2027/'
S_AI_MATCH = 'https://ppc.land/google-lets-exact-and-phrase-match-ads-into-its-ai-answers/'
S_PMAX_IMG = 'https://developers.google.com/ads/blog/posts/2026/10/upcoming-changes-to-image-extraction-in'

S_TC_IGIA = 'https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/'
S_META_IA = 'https://about.fb.com/news/2024/04/metas-approach-to-labeling-ai-generated-content-and-manipulated-media/'
S_META_ADSIA = 'https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/'
S_IAB_RRSS26 = 'https://iabspain.es/iab-spain-presenta-estudio-rrss-2026/'
S_CE_ART50 = 'https://digital-strategy.ec.europa.eu/en/faqs/transparency-obligations-under-article-50-ai-act'
S_ART50 = 'https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-50'

S_SEL_CORE_DIC26 = 'https://searchengineland.com/google-december-2026-core-update-rollout-is-now-complete-504537'
S_SER_CORE_DIC26 = 'https://www.seroundtable.com/google-december-2026-core-update-done-42784.html'
S_SER_PRE_DIC26 = 'https://www.seroundtable.com/google-december-2026-core-update-42615.html'
S_PPC_CORE_ENE27 = 'https://ppc.land/google-schedules-a-third-core-update-in-three-months-this-time-on-freshness/'
S_G_CORE_DOC = 'https://developers.google.com/search/updates/core-updates'

S_WEBLOY_REB27 = 'https://ecommerce-news.es/las-promociones-de-navidad-y-black-friday-se-comen-a-las-rebajas-de-enero/'
S_HIRETAIL_REB27 = 'https://hiretail.es/analisis-y-estudios/las-promociones-de-navidad-y-black-friday-se-comen-a-las-rebajas-de-enero/'
S_UDORA_REYES27 = 'https://radiolider.com/las-compras-online-de-regalos-creceran-hasta-un-12-en-reyes/'
S_MERCA2_REB27 = 'https://www.merca2.es/2026/12/27/rebajas-enero-2027-calendario-2591345/'
S_DEMOCRATA_30D = 'https://www.democrata.es/actualidad/rebajas-de-enero-de-2027-la-regla-de-los-30-dias-que-permite-descubrir-si-un-descuento-es-real/'
S_CEC_REBAJAS = 'https://portal-cec.consumo.gob.es/sites/default/files/documentos/NI_Rebajas_2025.pdf'
S_BOE_LOCM = 'https://www.boe.es/buscar/act.php?id=BOE-A-1996-1072'

NEW_POSTS = [
 dict(slug='blog-curiosidades-redes-sociales-espana', date='2026-11-24', min=5, section='Curiosidades', word='¿Sabías que…?',
  title='12 curiosidades de las redes sociales en España que quizá no sabías (2026)',
  desc='Cuánta gente usa redes en España, cuál es la red más usada, cuántas veces al día entramos y por qué las marcas publican menos. Doce datos curiosos con su fuente.',
  keywords='curiosidades redes sociales España 2026',
  lead='Las redes sociales forman parte del día a día de casi todo el mundo, pero algunos datos sorprenden. Hemos reunido doce, todos con su fuente, y al final te contamos qué significan para un negocio.',
  body=f'''
<h2>Cuánta gente las usa</h2>
<ol class="facts">
<li><strong>Casi 9 de cada 10 internautas usan redes.</strong> En 2026, el 86 % de los españoles conectados de entre 12 y 75 años usa al menos una red social, unos 33,1 millones de personas, según el {L(S_IAB26, 'Estudio de Redes Sociales 2026 de IAB Spain')}.</li>
<li><strong>Más de 40 millones de perfiles.</strong> España tenía en octubre de 2026 unos 40,5 millones de identidades activas en redes, el 84,7 % de la población, según {L(S_DR27, 'DataReportal')}. No son personas únicas: una misma persona puede tener varias cuentas.</li>
<li><strong>Los mayores también están.</strong> Entre los internautas de 61 a 75 años, el 80 % tiene redes sociales, según el {L(S_IAB25, 'estudio de IAB Spain de 2025')}.</li>
</ol>
<h2>Qué redes ganan y cuáles pierden</h2>
<ol class="facts" start="4">
<li><strong>Instagram ya es la red más usada.</strong> El 57,9 % de los internautas la usa de forma habitual, por delante de Facebook (52 %), según el {L(S_CNMC, 'Panel de Hogares de la CNMC')} del último trimestre de 2025.</li>
<li><strong>TikTok no para de crecer.</strong> Llega ya al 31 % de los internautas, mientras X (antes Twitter) baja al 16,3 % ({L(S_CNMC, 'CNMC')}).</li>
<li><strong>WhatsApp sigue siendo el rey.</strong> Llega al 94 % de los usuarios de redes cada mes, y el 97 % de quienes lo usan lo abre a diario ({L(S_IAB26, 'IAB Spain 2026')}).</li>
<li><strong>Donde más tiempo pasamos no es donde crees.</strong> En el estudio de 2025, la plataforma en la que más tiempo pasaban los usuarios era Spotify, por delante de TikTok y WhatsApp ({L(S_IAB25, 'IAB Spain 2025')}).</li>
</ol>
<h2>Cuánto tiempo y para qué</h2>
<ol class="facts" start="8">
<li><strong>Varias veces al día.</strong> El 52,6 % de los usuarios con smartphone entra en redes varias veces cada día ({L(S_CNMC, 'CNMC')}).</li>
<li><strong>22 horas al mes.</strong> En junio de 2025, los españoles pasaron de media unas 22 horas al mes en redes, un 9 % más que un año antes, según {L(S_COMSCORE, 'Comscore')}.</li>
<li><strong>Las redes deciden compras.</strong> El 54 % de los usuarios busca información en redes antes de comprar online, seis puntos más que el año anterior ({L(S_IAB26, 'IAB Spain 2026')}).</li>
</ol>
<h2>Lo que hacen las marcas</h2>
<ol class="facts" start="11">
<li><strong>Publican menos… y les va mejor.</strong> Las marcas analizadas por el {L(S_OBS26, 'Observatorio de Marcas en Redes Sociales 2026 de IAB Spain')} bajaron de 1.722 a 1.208 publicaciones al año (un 30 % menos), y su interacción media subió del 0,91 % al 1,16 %.</li>
<li><strong>Pero se comparte menos.</strong> En ese mismo estudio, la viralidad orgánica de las marcas cayó un 23 % en un año: cada vez cuesta más que un contenido se mueva solo.</li>
</ol>
<h2>Qué significa para tu negocio</h2>
<p>Tus clientes están en redes, entran varias veces al día y más de la mitad mira lo que publicas antes de comprar. Lo que funciona ya no es publicar mucho, sino publicar mejor: vídeos cortos con un guion claro, constancia y responder rápido a quien te escribe.</p>
<p>Si quieres que alguien se encargue de eso, mira cómo trabajamos en <a href="redes-sociales.html">gestión de redes sociales</a>.</p>
''',
  faq=[('¿Cuál es la red social más usada en España?', 'Si hablamos de mensajería, WhatsApp. Como red social, Instagram: el 57,9 % de los internautas la usa de forma habitual, según la CNMC.'),
       ('¿Cuánta gente usa redes sociales en España?', 'El 86 % de los internautas de 12 a 75 años, unos 33,1 millones de personas, según IAB Spain 2026.')]),

 dict(slug='blog-historia-google-ads-curiosidades', date='2026-11-24', min=5, section='Curiosidades', word='Año 2000',
  title='Google Ads cumple 26 años: curiosidades del anuncio que cambió internet',
  desc='Cómo nació Google Ads en el año 2000 con 350 anunciantes, por qué al principio se pagaba por impresiones y qué datos tiene hoy. Historia y curiosidades con fuentes.',
  keywords='historia de Google Ads curiosidades AdWords',
  lead='Hoy casi cualquier negocio puede anunciarse en Google en una tarde. En el año 2000 era una novedad absoluta. Repasamos cómo empezó y qué ha cambiado.',
  body=f'''
<h2>Así empezó todo</h2>
<ol class="facts">
<li><strong>350 anunciantes.</strong> AdWords, el antiguo nombre de Google Ads, salió en octubre de 2000 tras una prueba de alrededor de un mes con unos 350 anunciantes ({L(S_SEL, 'Search Engine Land')}).</li>
<li><strong>No fue el primer intento.</strong> Unos meses antes, en agosto de 2000, Google ya vendía «Premium Sponsorships»: anuncios que gestionaba un equipo comercial y que se cobraban por cada mil impresiones ({L(S_SEL, 'Search Engine Land')}).</li>
<li><strong>Al principio no se pagaba por clic.</strong> Los primeros anuncios eran textos cortos a la derecha de los resultados, y se pagaba por las veces que se mostraban, no por los clics ({L(S_RELAUD, 'Relevant Audience')}). El modelo de pago por clic que conocemos llegó después.</li>
<li><strong>El lema de autoservicio.</strong> El 23 de octubre de 2000 Google anunció que cualquier anunciante podía comprar sus propios anuncios sin pasar por un comercial ({L(S_WPN, 'WebProNews')}).</li>
</ol>
<h2>De 20 millones de búsquedas a billones</h2>
<ol class="facts" start="5">
<li><strong>Un Google pequeño.</strong> En 2000, Google decía recibir más de 20 millones de búsquedas al día ({L(S_SEL, 'Search Engine Land')}).</li>
<li><strong>Un Google gigante.</strong> Hoy, según la propia Google, se hacen más de 5 billones de búsquedas al año ({L(S_TWG, 'Think with Google')}).</li>
<li><strong>Un millón de anunciantes.</strong> Al cumplir 15 años, en 2015, AdWords ya superaba el millón de anunciantes ({L(S_SEL, 'Search Engine Land')}).</li>
<li><strong>Cambio de nombre.</strong> En 2018, AdWords pasó a llamarse Google Ads, porque ya no eran solo anuncios de texto ({L(S_SEP, 'Search Engine People')}).</li>
</ol>
<h2>Y hoy, ¿qué resultados da?</h2>
<p>El estudio anual de {L(S_WS26, 'WordStream by LocaliQ')} analizó más de 13.000 campañas de búsqueda en Estados Unidos entre abril de 2025 y marzo de 2026. Las medias fueron:</p>
<ul>
<li><strong>6,64 %</strong> de clics por impresión ({L(S_SEJ_CTR, 'fuente')}).</li>
<li><strong>8,18 %</strong> de clics que acaban en contacto o venta.</li>
<li>Por primera vez en cinco años, el coste por contacto conseguido <strong>bajó</strong>.</li>
</ul>
<p>Son datos de Estados Unidos y cambian mucho según el sector, pero dejan clara una cosa: un anuncio de búsqueda llega a quien ya está buscando lo que vendes.</p>
<p>Si quieres probarlo en tu negocio, mira cómo montamos las campañas en <a href="publicidad-online.html">publicidad online</a>.</p>
''',
  faq=[('¿Cuándo se creó Google Ads?', 'En octubre de 2000, con el nombre de AdWords y unos 350 anunciantes. En 2018 pasó a llamarse Google Ads.'),
       ('¿Cuál es el CTR medio en Google Ads?', 'Según WordStream by LocaliQ (2026, Estados Unidos), la media de todos los sectores en anuncios de búsqueda es del 6,64 %.')]),

 dict(slug='blog-cuanto-cuesta-un-clic-google-meta-ads', date='2026-11-24', min=5, section='Publicidad', word='Coste por clic',
  title='Cuánto cuesta un clic en Google Ads y en Meta Ads: datos 2026 y qué esperar',
  desc='Clics por impresión, coste por clic y coste por contacto en Google Ads y en Facebook e Instagram según los datos de 2026. Qué cambia entre una y otra y cuál te conviene.',
  keywords='cuánto cuesta un clic Google Ads Meta Ads 2026',
  lead='Antes de invertir en anuncios, la pregunta es siempre la misma: ¿cuánto me va a costar cada cliente? Estos son los datos de referencia de 2026 y cómo leerlos.',
  body=f'''
<h2>Google Ads (anuncios de búsqueda)</h2>
<p>Según el informe 2026 de {L(S_WS26, 'WordStream by LocaliQ')}, con campañas de Estados Unidos:</p>
<div class="data-grid"><div><b>6,64 %</b><span>clics por impresión</span></div><div><b>5,42 $</b><span>coste medio por clic</span></div><div><b>8,18 %</b><span>de clics que se convierten</span></div><div><b>66,69 $</b><span>coste medio por contacto</span></div></div>
<p>Fuentes: {L(S_SEJ_CTR, 'clics y conversión')}, {L(S_SEJ_CPL, 'coste por contacto')}.</p>

<h2>Meta Ads (Facebook e Instagram)</h2>
<p>El mismo equipo analizó casi 1.800 campañas de Facebook en 2026 ({L(S_FB26, 'Search Engine Land')}):</p>
<div class="data-grid"><div><b>1,93 %</b><span>clics por impresión (campañas de tráfico)</span></div><div><b>0,60 $</b><span>coste por clic (tráfico)</span></div><div><b>8,54 %</b><span>conversión en campañas de captación</span></div><div><b>27,39 $</b><span>coste por contacto (captación)</span></div></div>

<h2>Cómo leer estos números</h2>
<ul>
<li><strong>Google cuesta más por clic, pero la persona ya está buscando.</strong> Si alguien escribe «dentista en Granada», tiene una necesidad ahora mismo.</li>
<li><strong>Meta es más barato y llega a más gente, pero hay que despertar el interés.</strong> Funciona muy bien con vídeo, ofertas claras y formularios dentro de la propia app.</li>
<li><strong>Son medias de Estados Unidos.</strong> En España y en ciudades como Granada los precios suelen ser distintos y cambian mucho según el sector y la competencia. Por eso lo primero es medir.</li>
<li><strong>Lo que importa es el coste por cliente, no por clic.</strong> Un clic barato que no llama no sirve de nada.</li>
</ul>
<h2>¿Cuál te conviene?</h2>
<p>Si vendes algo que la gente busca (un servicio urgente, una reserva, una cita), empieza por Google. Si tu producto entra por los ojos o quieres darte a conocer, Meta. Muchas veces lo mejor es combinar las dos.</p>
<p>Te ayudamos a decidirlo y a montarlo en <a href="publicidad-online.html">publicidad online</a>.</p>
''',
  faq=[('¿Cuánto cuesta un clic en Google Ads?', 'La media de 2026 en Estados Unidos es de 5,42 $ por clic según WordStream by LocaliQ, pero varía mucho por sector y país.'),
       ('¿Es más barato anunciarse en Facebook o en Google?', 'Por clic suele ser más barato Meta (0,60 $ de media en campañas de tráfico en 2026), pero en Google la persona ya está buscando lo que ofreces.')]),

 dict(slug='blog-publicar-menos-redes-sociales', date='2026-11-24', min=4, section='Redes sociales', word='Menos es más',
  title='Las marcas publican un 30 % menos en redes y consiguen más interacción: qué aprender',
  desc='El Observatorio de Marcas en Redes Sociales 2026 de IAB Spain muestra que las marcas publican menos y logran más interacción. Qué significa y cómo aplicarlo a un negocio pequeño.',
  keywords='cuántas veces publicar en redes sociales 2026',
  lead='Durante años, el consejo fue «publica todos los días». Los datos de 2026 dicen otra cosa: menos publicaciones, mejor pensadas, consiguen más.',
  body=f'''
<h2>Lo que dicen los datos</h2>
<p>El {L(S_OBS26, 'Observatorio de Marcas en Redes Sociales 2026 de IAB Spain')} analizó 196 marcas de 23 sectores. Tres cifras resumen el cambio:</p>
<div class="data-grid"><div><b>-30 %</b><span>publicaciones al año (de 1.722 a 1.208)</span></div><div><b>+29 %</b><span>interacción (del 0,91 % al 1,16 %)</span></div><div><b>-23 %</b><span>viralidad orgánica</span></div></div>
<p>Es decir: las marcas publican menos, cada publicación funciona mejor, pero es más difícil que algo se comparta solo.</p>

<h2>Por qué pasa</h2>
<ul>
<li><strong>Los algoritmos premian lo que retiene.</strong> Un vídeo que la gente ve hasta el final vale más que tres publicaciones que nadie mira.</li>
<li><strong>La gente busca antes de comprar.</strong> El 54 % de los usuarios consulta redes antes de comprar online ({L(S_IAB26, 'IAB Spain 2026')}), así que tu perfil funciona como un escaparate.</li>
<li><strong>Hay mucha más competencia por la atención.</strong> Por eso la viralidad «gratis» baja.</li>
</ul>

<h2>Cómo aplicarlo en un negocio pequeño</h2>
<ol>
<li><strong>Menos, pero con guion.</strong> Dos o tres vídeos cortos a la semana con un gancho en el primer segundo valen más que una foto diaria.</li>
<li><strong>Series que se repiten.</strong> «Pregunta del cliente de la semana», «un antes y un después»… La gente vuelve a por el siguiente capítulo.</li>
<li><strong>Contesta a todo.</strong> Los comentarios y los mensajes también cuentan como interacción, y son clientes.</li>
<li><strong>Empuja lo que funciona.</strong> Si un vídeo va bien solo, darle un pequeño presupuesto en anuncios lo lleva mucho más lejos.</li>
</ol>
<p>Si quieres un plan con guiones y vídeos pensados para crecer, mira nuestro <a href="redes-sociales.html#planes">plan de redes sociales</a>.</p>
''',
  faq=[('¿Cuántas veces hay que publicar en redes sociales?', 'No hay un número mágico. Los datos de 2026 muestran que las marcas que publican menos pero con mejor contenido consiguen más interacción.'),
       ('¿Por qué cada vez es más difícil hacerse viral?', 'Según IAB Spain, la viralidad orgánica de las marcas cayó un 23 % en un año por la competencia por la atención y los cambios de los algoritmos.')]),

 dict(slug='blog-ai-overviews-menos-clics-negocio', date='2026-12-03', min=5, section='SEO y GEO', word='Menos clics',
  title='AI Overviews y menos clics: cómo afecta a tu negocio la respuesta con IA de Google',
  desc='Los resúmenes con IA de Google reducen hasta un 58 % los clics al primer resultado. Qué dicen los estudios de 2026 y qué puede hacer un negocio local para seguir apareciendo.',
  keywords='AI Overviews clics negocio local 2026',
  lead='Cada vez más búsquedas en Google empiezan con un resumen hecho por inteligencia artificial. La persona lee la respuesta arriba del todo y muchas veces ya no baja a los enlaces. Te contamos qué dicen los últimos estudios y qué hacer si tienes un negocio.',
  body=f'''
<h2>Qué son los AI Overviews</h2>
<p>Son los resúmenes que Google genera con IA encima de los resultados normales. Junto a ellos, desde octubre de 2025 también está en España el {L(S_GMODOIA, 'Modo IA')}, una pestaña donde puedes conversar con el buscador. Según la propia Google, quienes lo usan escriben preguntas dos o tres veces más largas que en una búsqueda clásica.</p>
<p>Para el usuario es cómodo. Para quien tiene una web, significa que una parte de la gente se queda con la respuesta y no entra en ninguna página.</p>

<h2>Lo que dicen los datos</h2>
<p>Ahrefs comparó 300.000 búsquedas en Google Search Console, la mitad con resumen de IA y la mitad sin él, entre diciembre de 2023 y diciembre de 2025 ({L(S_AHREFS_AIO, 'estudio de Ahrefs, febrero de 2026')}):</p>
<div class="data-grid"><div><b>-58 %</b><span>clics al primer resultado cuando hay resumen de IA</span></div><div><b>-34,5 %</b><span>lo que medía el mismo estudio en abril de 2025</span></div><div><b>-19 %</b><span>clics incluso en el décimo resultado</span></div></div>
<p>Seer Interactive analizó 53 marcas y más de 5 millones de búsquedas hasta febrero de 2026 y encontró algo interesante ({L(S_SEER_AIO, 'Search Engine Land')}):</p>
<ul>
<li>Cuando no hay resumen de IA, los resultados orgánicos reciben alrededor de un <strong>3,3 %</strong> de clics.</li>
<li>Si hay resumen y tu página <strong>aparece citada</strong> dentro de él, ronda el <strong>2,1 %</strong>.</li>
<li>Si hay resumen y tu página <strong>no aparece</strong>, baja a un <strong>0,9 %</strong>.</li>
</ul>
<p>Dicho de otra forma: salir citado en la respuesta de la IA multiplica por más de dos los clics frente a no salir.</p>

<h2>¿Y en las búsquedas locales?</h2>
<p>Aquí hay buenas noticias para un negocio de barrio. Cuando alguien busca «fontanero en Granada» o «dentista cerca», Google sigue mostrando sobre todo el mapa con fichas. En un estudio de Whitespark de 2025, el mapa salía en el 93 % de las búsquedas con intención local y el resumen de IA solo en el 15 %, mientras que en preguntas informativas («cuánto cuesta una endodoncia») el resumen aparecía en el 92 % ({L(S_WHITESPARK, 'Whitespark')}).</p>
<p>Y cuando la IA sí recomienda negocios locales, tira mucho de tu ficha. BrightLocal analizó casi dos millones de citas en ChatGPT, el Modo IA y los AI Overviews ({L(S_BRIGHTLOCAL, 'BrightLocal, 2026')}):</p>
<div class="data-grid"><div><b>28,6 %</b><span>de las citas venían del Perfil de Empresa de Google</span></div><div><b>42 %</b><span>de las citas eran webs de los propios negocios</span></div><div><b>66 %</b><span>de las búsquedas en Google Maps mostraban el negocio, frente a un 32-38 % en las IA</span></div></div>

<h2>Qué puedes hacer desde hoy</h2>
<ol>
<li><strong>Cuida tu ficha de Google.</strong> Categorías correctas, horario al día, fotos reales, servicios descritos y respuesta a las reseñas. Es la fuente que más usa la IA para hablar de negocios locales.</li>
<li><strong>Responde preguntas concretas en tu web.</strong> Precios orientativos, plazos, zonas a las que das servicio, qué incluye cada servicio. Una sección de preguntas frecuentes bien escrita es lo que la IA suele citar.</li>
<li><strong>Escribe claro y arriba.</strong> La respuesta corta en la primera frase y el detalle después. Así es fácil de resumir y de citar.</li>
<li><strong>Datos estructurados.</strong> Marcar en el código tu dirección, horario, servicios y preguntas frecuentes ayuda a que los buscadores entiendan tu página.</li>
<li><strong>Mide más allá de las visitas.</strong> Si las visitas bajan pero suben las llamadas o los mensajes desde la ficha, vas bien. Mira también qué búsquedas te muestran en Search Console.</li>
</ol>
<p>El buscador cambia, pero la gente sigue buscando dónde comer, a quién llamar o qué clínica elegir. Lo que cambia es dónde tienes que estar para que te encuentren.</p>
<p>Si quieres que revisemos tu ficha y tu web para que Google y la IA te tengan en cuenta, mira nuestro servicio de <a href="seo.html">SEO y GEO</a>.</p>
''',
  faq=[('¿Los AI Overviews reducen las visitas a mi web?', 'En búsquedas informativas, sí: según Ahrefs, el primer resultado recibe un 58 % menos de clics cuando aparece un resumen de IA. En búsquedas locales el mapa con fichas sigue predominando.'),
       ('¿Cómo consigo que la IA de Google cite mi negocio?', 'Con una ficha de Google completa y al día, y una web que responda de forma clara a preguntas concretas. Según BrightLocal, el Perfil de Empresa y las webs de los negocios son las fuentes más citadas.')]),

 dict(slug='blog-compras-navidad-ia-web-negocio', date='2026-12-07', min=5, section='Webs', word='Navidad e IA',
  title='Compras de Navidad con IA: cómo preparar la web de tu negocio para 2026',
  desc='El 40 % de los españoles prevé usar asistentes de IA para comprar estas fiestas. Datos de 2026 y qué revisar en tu web y tu ficha antes de Navidad y Reyes.',
  keywords='compras de Navidad IA web negocio 2026',
  lead='Este año muchos regalos no empiezan en Google ni en una tienda, sino en una pregunta a ChatGPT o al Modo IA de Google: «¿qué le regalo a mi padre, que le gusta la cocina?». Repasamos los datos más recientes y lo que conviene revisar en tu web antes de Navidad y Reyes.',
  body=f'''
<h2>Cuánta gente comprará con ayuda de la IA</h2>
<p>El barómetro Golden Quarter de KPMG y Appinio, con 1.200 personas en España, da una idea del salto ({L(S_KPMG_GQ26, 'Euro Weekly News, noviembre de 2026')}):</p>
<div class="data-grid"><div><b>40 %</b><span>prevé usar asistentes de IA para compras u ocio de noviembre a enero (29 % el año pasado)</span></div><div><b>47 %</b><span>confía mucho o bastante en sus recomendaciones</span></div><div><b>62 %</b><span>de confianza entre quienes tienen de 25 a 34 años</span></div><div><b>1.067 €</b><span>de gasto medio previsto en compras y ocio en esas fechas</span></div></div>
<p>YouGov apunta en la misma dirección: entre quienes pensaban comprar en Black Friday y Cyber Monday, los que preveían usar IA pasaron del 33 % al 55 % en un año ({L(S_YOUGOV_BF26, 'YouGov, octubre de 2026')}).</p>

<h2>Para qué la usan</h2>
<p>Un estudio sobre IA y consumo navideño con 1.500 consumidores y 1.200 pymes, publicado el 1 de diciembre ({L(S_MD_IANAV26, 'MarketingDirecto')}), detalla los usos más habituales:</p>
<ul>
<li><strong>Buscar ideas de regalo:</strong> el 41,3 %.</li>
<li><strong>Encontrar ofertas o comprobar si un precio merece la pena:</strong> el 35,5 %.</li>
<li><strong>Comparar alternativas:</strong> el 70,6 % de quienes ya usan la IA para decidir sus compras.</li>
</ul>
<p>Dos cifras del mismo estudio llaman la atención: el 44 % de quienes compran con IA ha dejado de usar comparadores de precios o los usa mucho menos, y el 42 % no contrasta lo que le dice el asistente. Lo que recomiende la IA pesa, y mucho.</p>

<h2>Las empresas lo saben, pero pocas se mueven</h2>
<p>En ese estudio, el 87,3 % de los directivos cree que aparecer en las respuestas de la IA será fundamental. Sin embargo, solo el 12,2 % ha empezado a hacer algo y apenas un 2,6 % tiene una estrategia definida. Para un negocio pequeño eso es una oportunidad: todavía hay poca competencia.</p>

<h2>Lo que dice Google de estas fechas</h2>
<p>Con sus datos de búsquedas en España, Google destaca varios patrones útiles para cualquier tienda o servicio local ({L(S_GOOGLE_NAV26, 'Think with Google, octubre de 2026')}):</p>
<ul>
<li>En diciembre se mantiene el 95 % de los clics de noviembre, y el coste por clic en publicidad es un 15 % más bajo.</li>
<li>Las búsquedas de «cerca de mí» crecieron un 44 % en torno al Black Friday y un 37 % en el puente de diciembre de 2025.</li>
<li>Las búsquedas de envío rápido subieron un 50 % antes de Navidad y un 150 % antes de Reyes.</li>
<li>Tres de cada cuatro compradores dicen que los resúmenes y el Modo IA les ayudan a decidir antes, según una encuesta de Ipsos para Google en 25 países.</li>
</ul>

<h2>Qué revisar en tu web esta semana</h2>
<ol>
<li><strong>Precios y disponibilidad a la vista.</strong> Si un asistente no encuentra cuánto cuesta algo o si hay existencias, recomendará a otro.</li>
<li><strong>Fichas de producto que respondan preguntas.</strong> Para quién es, medidas, materiales, qué incluye. Escrito como lo preguntaría un cliente: «regalo para alguien que empieza a correr».</li>
<li><strong>Plazos de entrega y fechas límite.</strong> Indica hasta qué día llega antes de Nochebuena y antes de Reyes, y si se puede recoger en tienda.</li>
<li><strong>Horarios especiales de fiestas.</strong> En la web y en tu Perfil de Empresa de Google. Con tantas búsquedas «cerca de mí», un horario equivocado es una venta perdida.</li>
<li><strong>Página rápida en el móvil.</strong> Casi todas estas búsquedas se hacen desde el teléfono, y si la página tarda, la gente vuelve atrás.</li>
<li><strong>Ideas de regalo por presupuesto.</strong> Una página con «regalos de menos de 30 €» o «para amantes del vino» encaja muy bien con cómo pregunta la gente a la IA.</li>
</ol>
<p>Aún quedan semanas de compras hasta Reyes. Pequeños cambios hechos ahora pueden notarse este mismo mes.</p>
<p>Si tu web necesita un repaso para estar lista, mira cómo trabajamos en <a href="web.html">diseño de páginas web</a>.</p>
''',
  faq=[('¿Cuántos españoles usan la IA para las compras de Navidad?', 'Según el barómetro Golden Quarter 2026 de KPMG y Appinio, el 40 % prevé usar asistentes de IA para compras u ocio entre noviembre y enero, frente al 29 % del año anterior.'),
       ('¿Qué necesita mi web para que la IA recomiende mis productos?', 'Precios y disponibilidad visibles, fichas de producto que respondan preguntas concretas, plazos de entrega claros y horarios actualizados en la web y en tu ficha de Google.')]),

 dict(slug='blog-invertir-ia-pyme-por-donde-empezar', date='2026-12-14', min=5, section='IA y automatización', word='IA con cabeza',
  title='Invertir en IA en una pyme: cómo empezar sin hacerlo por miedo a quedarse atrás',
  desc='Casi la mitad de las empresas españolas invierte en IA para no quedarse atrás. Datos de diciembre de 2026 y cinco pasos para que una pyme empiece con cabeza.',
  keywords='invertir en IA pyme por dónde empezar 2026',
  lead='La inteligencia artificial está en todas las conversaciones de empresa, y eso empuja a muchos negocios a comprar herramientas antes de saber para qué las quieren. Los estudios publicados estas semanas lo confirman. Te contamos qué dicen y cómo empezar de forma ordenada.',
  body=f'''
<h2>Muchas empresas compran IA por presión</h2>
<p>El Barómetro IA: Empresa y Sostenibilidad 2026, publicado el 9 de diciembre, preguntó a empresas españolas por qué habían invertido en inteligencia artificial ({L(S_MUYPYMES_IA26, 'MuyPymes')}):</p>
<div class="data-grid"><div><b>48 %</b><span>invirtió en IA para no quedarse atrás frente a la competencia</span></div><div><b>18 %</b><span>partió de una necesidad que ya tenía identificada</span></div><div><b>33,6 %</b><span>de las empresas de 10 o más empleados usó IA a principios de 2026 (INE)</span></div><div><b>21,4 %</b><span>en las empresas de menos de 10 empleados (INE)</span></div></div>
<p>Dicho de otro modo: por cada empresa que empezó por un problema concreto, casi tres lo hicieron por miedo a perder el tren. Ahí suele estar el origen de muchas suscripciones que se pagan cada mes y casi nadie usa.</p>

<h2>Cuando se usa bien, se nota</h2>
<p>Las pymes que ya trabajan con IA hablan de resultados. Un informe de la Cátedra Adecco-CEU presentado por CEIM en Madrid el 1 de diciembre ({L(S_CEIM_IA26, 'El Diario de Madrid')}) recoge que:</p>
<ul>
<li>El <strong>86,6 %</strong> de las pymes consultadas cree que la IA mejora su productividad.</li>
<li>Casi la mitad dice que libera tiempo de su equipo para tareas de más valor.</li>
<li>Siete de cada diez prevén aumentar su inversión.</li>
<li>Sin embargo, solo <strong>una de cada cinco</strong> tiene una adopción avanzada.</li>
</ul>
<p>Las áreas donde más se nota son marketing y ventas, atención al cliente y tareas administrativas.</p>
<p>El Informe Emprende 2026 de Holded y Toluna, con 1.530 emprendedores y autónomos, pone cifras al tiempo ({L(S_HOLDED26, 'Emprendedores')}): quienes usan IA calculan que se ahorran de media <strong>13,3 horas a la semana</strong>. Los usos más habituales son crear contenido y marketing (47,8 %), analizar datos (31,7 %), gestión y administración (30,7 %) y atención al cliente (29,1 %). Las principales barreras que citan son el coste (37 %), la falta de conocimiento (28,6 %) y la dificultad técnica (27,3 %).</p>

<h2>Cinco pasos para empezar con cabeza</h2>
<ol>
<li><strong>Apunta qué te quita tiempo.</strong> Durante una semana, anota las tareas que se repiten: contestar las mismas preguntas por WhatsApp, coger el teléfono para dar citas, pasar facturas a mano, escribir publicaciones. Esa lista vale más que cualquier catálogo de herramientas.</li>
<li><strong>Elige un solo proceso.</strong> El que más se repite y menos riesgo tiene si algo falla. Para muchos negocios es la atención de mensajes o las reservas, porque pasan a diario y es fácil comprobar si funciona.</li>
<li><strong>Pon un número antes de empezar.</strong> Llamadas perdidas al día, horas dedicadas a responder, citas que no se presentan. Sin una cifra de partida, a los tres meses no sabrás si ha servido.</li>
<li><strong>Prueba con poco dinero y poco tiempo.</strong> Un piloto de cuatro a seis semanas, con un responsable claro en tu equipo, y revisando cada semana qué ha respondido bien y qué no.</li>
<li><strong>Decide con los datos.</strong> Si el número ha mejorado, amplía al siguiente proceso. Si no, ajusta o cambia. Así la inversión crece al ritmo de los resultados y no de las modas.</li>
</ol>

<h2>Lo que conviene evitar</h2>
<ul>
<li><strong>Contratar varias herramientas a la vez</strong> sin que hablen entre ellas. Acabas copiando datos de una a otra.</li>
<li><strong>Dejar la IA sin supervisión</strong> en lo que toca a clientes. Al principio, revisa respuestas y deja siempre una forma fácil de hablar con una persona.</li>
<li><strong>Olvidar la privacidad.</strong> Si la herramienta trata datos de clientes, comprueba dónde se guardan y qué dice tu política de privacidad.</li>
</ul>
<p>La IA da mejores resultados cuando resuelve algo que ya te duele. Empezar pequeño, medir y crecer es más lento que comprarlo todo de golpe, pero sale bastante más barato.</p>
<p>Si quieres que veamos juntos qué proceso de tu negocio conviene automatizar primero, mira nuestro servicio de <a href="automatizaciones.html">automatizaciones con IA</a>.</p>
''',
  faq=[('¿Por qué invierten en IA las empresas españolas?', 'Según el Barómetro IA: Empresa y Sostenibilidad 2026, el 48 % lo hizo para no quedarse atrás frente a la competencia y solo el 18 % partió de una necesidad ya identificada.'),
       ('¿Por dónde debe empezar una pyme con la IA?', 'Por un único proceso repetitivo y medible, como responder mensajes o gestionar reservas, con una cifra de partida y un piloto de pocas semanas antes de ampliar.')]),
 dict(slug='blog-novedades-google-ads-diciembre-2026', date='2026-12-17', min=5, section='Publicidad', word='Google Ads al día',
  title='Novedades de Google Ads en diciembre de 2026: lo que cambia para un pequeño negocio',
  desc='Botón de WhatsApp sobre tu web, IPs de Analytics en Google Ads desde febrero y anuncios en respuestas con IA. Qué revisar en tu cuenta este mes.',
  keywords='novedades Google Ads diciembre 2026 pequeño negocio',
  lead='Google ha movido varias piezas de su plataforma de anuncios en las primeras semanas de diciembre. Algunas se activan solas en tu cuenta, y una de ellas obliga a revisar el aviso de cookies antes del 1 de febrero. Te resumimos las cuatro que más afectan a un negocio pequeño y qué hacer con cada una.',
  body=f'''
<h2>Cuatro cambios en dos semanas</h2>
<div class="data-grid"><div><b>1 dic</b><span>Google presenta las «acciones destacadas» en anuncios de búsqueda</span></div><div><b>4 dic</b><span>Las imágenes de tu web se usan por defecto en campañas Performance Max nuevas</span></div><div><b>4 dic</b><span>Concordancia exacta y de frase pueden salir dentro de las respuestas con IA</span></div><div><b>1 feb 2027</b><span>Google Ads podrá usar las IPs que recoge Analytics en Europa</span></div></div>

<h2>1. Un botón de WhatsApp o llamada encima de tu web</h2>
<p>Google está probando una función llamada acciones destacadas (featured actions). Cuando alguien toca tu anuncio desde la app de Google, tu página se abre con una barra de Google arriba que ofrece una sola acción: llamar, escribir por WhatsApp o rellenar un formulario. Es Google quien decide cuál mostrar ({L(S_FEATURED_ACT, 'Search Engine Roundtable')}).</p>
<ul>
<li>Está en fase beta y de momento llega a un número limitado de anunciantes.</li>
<li>Se activa sola en las campañas que tienen alguna conversión de contacto (llamadas, mensajes o formularios) y que no miden las llamadas de la web con la etiqueta de Google.</li>
<li>Se desactiva desde Configuración de la cuenta, en el apartado de acciones destacadas, eligiendo «Desactivado» para cada tipo de acción ({L(S_FEATURED_ACT2, 'PPC Land')}).</li>
</ul>
<p>Para una peluquería, una clínica o un taller puede ser útil: el cliente tiene el botón a mano sin buscarlo. El problema llega si ya tienes tu propio botón de WhatsApp o un formulario mejor pensado, porque la barra de Google se pone por encima. Si te llegan contactos por esa vía, asegúrate de que alguien contesta rápido o de que un asistente responde fuera de horario.</p>

<h2>2. Performance Max usará fotos de tu web aunque lo tuvieras apagado</h2>
<p>Desde el 4 de diciembre, las campañas Performance Max que se crean nuevas tienen activada por defecto la extracción de imágenes: Google toma fotos de tu web para montar anuncios. Lo hace aunque en la cuenta tengas desactivadas las imágenes dinámicas. Las campañas que ya existían conservan su configuración ({L(S_PMAX_IMG, 'blog de desarrolladores de Google Ads')}).</p>
<p>Si en tu web hay fotos antiguas, de baja calidad o de productos que ya no vendes, revisa este ajuste en cada campaña nueva o limpia antes la web.</p>

<h2>3. Anuncios dentro de las respuestas con IA de Google</h2>
<p>Google confirmó el 4 de diciembre que las palabras clave en concordancia exacta y de frase ya pueden mostrar anuncios dentro de los resúmenes con IA y del Modo IA, siempre que la búsqueda tenga una intención de compra clara. Hasta ahora ese espacio quedaba para la concordancia amplia y las campañas automáticas ({L(S_AI_MATCH, 'PPC Land')}).</p>
<p>En España aún no te afecta de forma directa: los anuncios dentro de esas respuestas solo funcionan en inglés y en una lista de países donde no está el nuestro. Los anuncios encima o debajo de los resúmenes con IA sí funcionan en más de 200 países. Conviene tenerlo en el radar para 2027, porque cuando llegue al español cambiará dónde aparece tu anuncio y cuánto pagas por cada contacto.</p>

<h2>4. Desde febrero, tu aviso de cookies tiene que contarlo</h2>
<p>A partir del 1 de febrero de 2027, las direcciones IP que recoge Google Analytics de visitantes del Espacio Económico Europeo, Reino Unido y Suiza podrán pasar a la cuenta de Google Ads vinculada para medir y personalizar anuncios. Google lo comunicó por correo el 2 de diciembre ({L(S_GA_IP27, 'PPC Land')}).</p>
<p>Lo que pide Google a los anunciantes europeos:</p>
<ol class="facts">
<li>Que el aviso de cookies explique que la IP se usará para medir o personalizar anuncios, si es tu caso.</li>
<li>Que el consentimiento se pida antes de que se carguen las etiquetas publicitarias.</li>
<li>Que la señal de consentimiento llegue a Google mediante el modo de consentimiento o el marco TCF.</li>
<li>Que guardes registro de esos consentimientos.</li>
</ol>
<p>Si tu web tiene Analytics vinculado a Google Ads, enero es buen mes para revisar el banner de cookies y la política de privacidad.</p>

<h2>Qué revisar en tu cuenta este mes</h2>
<ul>
<li>Entra en Configuración de la cuenta y decide si quieres las acciones destacadas activas.</li>
<li>Comprueba la extracción de imágenes en cualquier Performance Max que crees a partir de ahora.</li>
<li>Pide a quien gestione tu web que revise el aviso de cookies y el modo de consentimiento antes del 1 de febrero.</li>
<li>Anota qué búsquedas te traen clientes: te servirá cuando los anuncios en respuestas con IA lleguen al español.</li>
</ul>
<p>Si prefieres que alguien vigile estos cambios por ti y ajuste tus campañas, cuéntanos tu caso en nuestro servicio de <a href="publicidad-online.html">publicidad en Google y Meta</a>.</p>
''',
  faq=[('¿Qué son las acciones destacadas de Google Ads?', 'Una barra de Google que aparece encima de tu web cuando alguien llega desde un anuncio en la app de Google, con un botón para llamar, escribir por WhatsApp o rellenar un formulario. Está en beta y se puede desactivar en la configuración de la cuenta.'),
       ('¿Qué cambia en Google Ads el 1 de febrero de 2027?', 'Google Ads podrá usar las direcciones IP que recoge Google Analytics de visitantes europeos para medir y personalizar anuncios, así que el aviso de cookies debe explicarlo y el consentimiento debe pedirse antes de cargar las etiquetas.')]),
 dict(slug='blog-etiqueta-ia-instagram-negocios', date='2026-12-21', min=5, section='Redes sociales', word='Hecho con IA',
  title='Etiqueta de IA en Instagram: qué cambia para tu negocio si publicas fotos hechas con IA',
  desc='Instagram y Facebook dejan de recomendar contenido realista hecho con IA si no lleva etiqueta. Qué marcar, qué no y qué pide la norma europea.',
  keywords='etiqueta de IA en Instagram negocios',
  lead='Desde el 2 de diciembre, una foto realista creada con IA y publicada sin avisar puede dejar de llegar a gente nueva en Instagram y Facebook. Si usas IA para tus publicaciones, te contamos qué hay que etiquetar, qué puedes publicar como siempre y qué dice la ley europea.',
  body=f'''
<h2>Qué ha cambiado en Instagram y Facebook</h2>
<p>Meta actualizó el 2 de diciembre sus normas sobre contenido hecho con IA. Las imágenes y los vídeos que parecen reales, y los audios que suenan como una voz auténtica, quedan fuera de las recomendaciones si no llevan etiqueta. En algunos casos la medida alcanza al perfil entero ({L(S_META_IA, 'Meta')}).</p>
<p>Las recomendaciones son la vía por la que te descubre quien todavía no te sigue. Para un negocio que quiere clientes nuevos, perderlas duele bastante. Estos son los detalles que ha recogido {L(S_TC_IGIA, 'TechCrunch')}:</p>
<ul>
<li><strong>Etiquetar no penaliza.</strong> Según Meta, la etiqueta es informativa y no reduce el alcance.</li>
<li><strong>Repetir sale caro.</strong> Los perfiles que publican a menudo contenido de este tipo sin avisar dejan de aparecer en recomendaciones.</li>
<li><strong>Te avisan.</strong> Instagram notifica al autor cuando una publicación puede quedar excluida, y también advierte antes de publicar si el archivo lleva señales técnicas de IA.</li>
<li><strong>Se puede arreglar.</strong> Basta con añadir la etiqueta o pedir una revisión si crees que se han equivocado.</li>
</ul>

<h2>Lo que piensan tus clientes</h2>
<div class="data-grid"><div><b>87 %</b><span>de los usuarios de redes en España ve imprescindible etiquetar el contenido generado con IA</span></div><div><b>2 dic 2026</b><span>Meta anuncia los límites de alcance para lo que no se etiqueta</span></div><div><b>2 ago 2026</b><span>empieza a aplicarse la obligación europea de transparencia</span></div></div>
<p>El primer dato es del {L(S_IAB_RRSS26, 'Estudio de Redes Sociales 2026 de IAB Spain')}. Dicho de otra forma: casi nueve de cada diez personas que ven tus publicaciones esperan que se lo digas.</p>

<h2>Qué tienes que etiquetar y qué no</h2>
<p>La regla de Instagram es sencilla: si alguien puede confundirlo con una foto o un vídeo auténtico, lleva etiqueta. Los dibujos, el arte digital y los retoques pequeños se libran. Llevado al día a día de un negocio, nosotros lo aplicaríamos así:</p>
<ol class="facts">
<li><strong>Etiqueta:</strong> un plato que nunca se cocinó, un salón «reformado» que solo existe en la pantalla o una clienta sonriente que no es una persona real.</li>
<li><strong>Etiqueta:</strong> un vídeo realista de tu local generado con IA o una voz clonada que lee el guion.</li>
<li><strong>Sin etiqueta:</strong> una foto tuya con más luz, mejor recorte o el color corregido.</li>
<li><strong>Sin etiqueta:</strong> una ilustración, un cartel con dibujos o un personaje animado que nadie tomaría por real.</li>
<li><strong>En la duda, etiqueta.</strong> Ponerla no te resta alcance y olvidarla sí puede hacerlo.</li>
</ol>

<h2>La ley europea también lo pide</h2>
<p>Al margen de lo que decida Instagram, el artículo 50 del Reglamento europeo de IA obliga a avisar cuando se publica una ultrasuplantación (deepfake): imagen, audio o vídeo creado o manipulado con IA que se parece a personas, objetos o lugares y podría pasar por auténtico. El aviso debe ser claro y verse, como tarde, la primera vez que alguien se encuentra con ese contenido ({L(S_ART50, 'texto del artículo 50')}).</p>
<p>La {L(S_CE_ART50, 'Comisión Europea')} aclara varios puntos que afectan a un negocio pequeño:</p>
<ul>
<li>La obligación se aplica desde el 2 de agosto de 2026 y alcanza a empresas y autónomos que usan IA en su actividad.</li>
<li>La marca invisible que añade la herramienta de IA no basta. El aviso tiene que poder verse u oírse sin hacer nada especial.</li>
<li>Lo generado antes de esa fecha no hay que etiquetarlo a posteriori, aunque se recomienda.</li>
<li>Las multas pueden llegar a 15 millones de euros o al 3 % de la facturación mundial, y en las pymes se puede tener en cuenta la proporcionalidad.</li>
</ul>
<p>Esto es información general. Si tienes un caso dudoso, consúltalo con un abogado.</p>

<h2>¿Y los anuncios?</h2>
<p>La novedad de diciembre habla del contenido orgánico, el que publicas sin pagar. En los anuncios, Meta ya pone una etiqueta a los que se crean o cambian mucho con sus propias herramientas de IA. Desde junio también detecta los hechos con herramientas de otras empresas y lo indica en el apartado de información del anuncio ({L(S_META_ADSIA, 'Meta')}).</p>

<h2>Qué hacer esta semana</h2>
<ul>
<li>Repasa tus últimas publicaciones y añade la etiqueta a las que tengan imágenes realistas hechas con IA.</li>
<li>Mira si tienes avisos pendientes de Instagram sobre alguna de ellas.</li>
<li>Pregunta a quien te lleva las redes qué piezas hace con IA y cómo las marca.</li>
<li>Guarda la IA para ideas, guiones, fondos ilustrados y montaje, y enseña con cámara lo que vendes: tu local, tu equipo y tus trabajos terminados.</li>
</ul>
<p>Si quieres unas redes con guiones propios, vídeos de verdad y la IA usada con cabeza, echa un vistazo a nuestro servicio de <a href="redes-sociales.html">redes sociales</a>.</p>
''',
  faq=[('¿Poner la etiqueta de IA en Instagram reduce el alcance?', 'Según Meta, no: la etiqueta es informativa y no afecta a la distribución. Lo que limita el alcance es publicar contenido realista hecho con IA sin etiquetarlo, porque deja de poder recomendarse a gente que no te sigue.'),
       ('¿Tengo que etiquetar una foto retocada con IA?', 'Instagram no lo exige si el retoque es pequeño. Si la imagen se ha creado con IA y puede confundirse con una foto auténtica, sí necesita la etiqueta.')]),
 dict(slug='blog-actualizacion-google-diciembre-2026', date='2026-12-28', min=5, section='SEO y GEO', word='Google cambia',
  title='Actualización de Google de diciembre de 2026: qué hacer si tu web ha bajado y qué llega en enero',
  desc='Google terminó el 18 de diciembre su actualización principal y ya anuncia otra para enero. Cómo revisar si te ha afectado y qué preparar en tu web.',
  keywords='actualización de Google diciembre 2026 core update pequeño negocio',
  lead='Si en las últimas semanas has notado que tu web aparece más arriba o más abajo en Google, puede que no sea casualidad. Google ha terminado una de sus grandes actualizaciones y ya ha avisado de la siguiente, prevista para enero. Te contamos qué ha cambiado, cómo comprobar si te ha tocado y qué tareas merece la pena hacer antes de que llegue la próxima.',
  body=f'''
<h2>Qué ha pasado en Google este diciembre</h2>
<p>Varias veces al año Google retoca a fondo la forma en que ordena los resultados. Lo llama core update o actualización principal, y suele mover posiciones en webs de todos los sectores. La de diciembre empezó el día 2 y quedó completada el 18, tras 16 días de despliegue ({L(S_SEL_CORE_DIC26, 'Search Engine Land')}).</p>
<div class="data-grid"><div><b>2 dic</b><span>empieza el despliegue de la actualización principal</span></div><div><b>8-9 dic</b><span>Google lanza además una actualización contra el spam</span></div><div><b>18 dic</b><span>la actualización de diciembre queda completada</span></div><div><b>Enero 2027</b><span>llega otra actualización principal, ya anunciada</span></div></div>
<p>En el mismo periodo, entre el 8 y el 9 de diciembre, Google sacó también una actualización contra el spam, y las herramientas que miden los cambios de posiciones registraron bastante movimiento a partir del día 11 ({L(S_SER_CORE_DIC26, 'Search Engine Roundtable')}). Llega muy seguida de la anterior, que se desplegó del 10 al 24 de noviembre.</p>

<h2>En qué se fija esta vez</h2>
<p>Lo nuevo es que Google avisó con antelación. El 24 de noviembre publicó en su panel de estado que en diciembre llegaría una actualización centrada en dos cosas ({L(S_SER_PRE_DIC26, 'Search Engine Roundtable')}):</p>
<ul>
<li><strong>Preguntas largas y complejas.</strong> Mejorar cómo entiende y ordena el contenido cuando alguien escribe una búsqueda detallada, del estilo de las que hacemos ya a los asistentes de IA.</li>
<li><strong>Resultados personalizados.</strong> Afinar lo que ve cada usuario que tiene activada la personalización.</li>
</ul>
<p>Afecta a todos los idiomas y países donde funciona el buscador, así que también a las búsquedas en español desde Granada o cualquier otro punto de España.</p>

<h2>Cómo saber si a tu web le ha afectado</h2>
<p>Google recomienda no sacar conclusiones con prisa. Su guía para propietarios de webs da estos pasos ({L(S_G_CORE_DOC, 'Google Search Central')}):</p>
<ol class="facts">
<li><strong>Espera una semana entera</strong> desde que termina la actualización. En este caso, mira los datos a partir del 26 de diciembre.</li>
<li><strong>Compara en Search Console</strong> la semana posterior con la semana anterior al 2 de diciembre, revisando tus páginas y búsquedas principales.</li>
<li><strong>Si la bajada es pequeña</strong>, por ejemplo de la posición 2 a la 4, no hace falta tocar nada drástico ni cambiar páginas que ya funcionan.</li>
<li><strong>Si la caída es grande y se mantiene</strong>, toca revisar la web entera con calma, mejor con la opinión de alguien de fuera, y empezar por las páginas que más han bajado.</li>
</ol>
<p>Ten en cuenta las fechas. Entre Navidad y Reyes cambia mucho lo que busca la gente, y una tienda de regalos o un restaurante pueden ver subidas y bajadas que no tienen nada que ver con Google.</p>

<h2>Lo que llega en enero: contenido actualizado</h2>
<p>El 16 de diciembre, con la de diciembre aún en marcha, Google anunció otra actualización principal para enero de 2027. No ha dado día. Según el aviso, mejorará cómo evalúa el contenido teniendo en cuenta, entre otras cosas, lo reciente que es, sobre todo en las preguntas largas y complejas ({L(S_PPC_CORE_ENE27, 'PPC Land')}).</p>
<p>Google no ha explicado qué entiende por contenido reciente. Para un negocio pequeño lo razonable es asegurarse de que lo que dice su web sigue siendo verdad:</p>
<ul>
<li>Horarios de 2027, incluidos festivos y cierres por vacaciones.</li>
<li>Precios y tarifas que hayan cambiado con el año nuevo.</li>
<li>Servicios que ya no ofreces y novedades que aún no aparecen en la web.</li>
<li>Fechas viejas en títulos como «guía 2025» o «ofertas de verano».</li>
<li>Los mismos datos en tu ficha de Google Business Profile, para que web y ficha coincidan.</li>
</ul>
<p>Cambiar la fecha de una página sin tocar su contenido no sirve de mucho. Google insiste en que lo que funciona son las mejoras reales pensadas para las personas y desaconseja los arreglos rápidos ({L(S_G_CORE_DOC, 'Google Search Central')}).</p>

<h2>Antes de que empiece: guarda tus datos</h2>
<p>Exporta ahora desde Search Console los clics, las impresiones y las páginas más visitadas de diciembre. Cuando Google anuncie que la actualización de enero ha terminado, tendrás con qué comparar y sabrás si los cambios vienen del algoritmo o de la temporada.</p>
<p>Si prefieres que alguien revise tu web, tus datos de Search Console y tu ficha de Google antes de enero, cuéntanoslo en nuestro servicio de <a href="seo.html">SEO y GEO</a>.</p>
''',
  faq=[('¿Cuándo terminó la actualización de Google de diciembre de 2026?', 'Empezó el 2 de diciembre y quedó completada el 18 de diciembre de 2026. Google recomienda esperar al menos una semana después antes de analizar los datos en Search Console.'),
       ('¿Qué cambia en la actualización de Google de enero de 2027?', 'Google ha anunciado que mejorará cómo evalúa el contenido, teniendo en cuenta también lo reciente que es, sobre todo en preguntas largas y complejas. No ha dado fecha concreta ni más detalles.')]),
 dict(slug='blog-rebajas-enero-2027-pequeno-comercio', date='2027-01-01', min=5, section='Sectores', word='Rebajas 2027',
  title='Rebajas de enero 2027 en el pequeño comercio: datos, normas y cómo vender también online',
  desc='Rebajas de enero 2027: qué se espera gastar, qué dice la norma de los 30 días y cómo preparar tu tienda física y online para vender más sin sustos.',
  keywords='rebajas de enero 2027 pequeño comercio tienda online precio anterior 30 días',
  lead='Enero llega con Reyes y rebajas casi pegados, y para una tienda de barrio son dos semanas que pueden salvar el invierno. Este año hay un matiz: parte del gasto se ha ido ya en Black Friday y Navidad. Repasamos los datos más recientes, lo que exige la ley a la hora de anunciar un descuento y unas cuantas tareas sencillas para que tu comercio aproveche el tirón, también en internet.',
  body=f'''
<h2>Qué se espera de estas rebajas</h2>
<p>Los informes publicados en los últimos días dibujan unas rebajas algo distintas a las de hace unos años. Según el Informe de Rebajas 2027 de Webloyalty, Black Friday, Cyber Monday y la campaña navideña se han llevado buena parte de las compras que antes la gente dejaba para enero ({L(S_WEBLOY_REB27, 'Ecommerce News')}). Aun así, quien compre por internet gastará de media 184 € por pedido, según ese mismo estudio.</p>
<div class="data-grid"><div><b>184 €</b><span>gasto medio previsto por compra online en rebajas</span></div><div><b>38 %</b><span>de los pedidos online irán a electrónica</span></div><div><b>+12-15 %</b><span>compras online del 2 al 10 de enero frente a la media del año</span></div><div><b>68-69 €</b><span>gasto medio por pedido de regalos de Reyes por internet</span></div></div>
<p>Por categorías, tras la electrónica vienen los viajes, con un 18 % de los pedidos previstos, y el hogar y el jardín, con un 15 %, que adelantan a la belleza ({L(S_HIRETAIL_REB27, 'Hi Retail')}). Si tienes una tienda de moda o de regalo, esto te dice que vas a competir con más cosas por el mismo bolsillo.</p>
<p>Los días previos a Reyes también cuentan. Con datos de Udora y Admitad, los pedidos online de regalos entre el 2 y el 5 de enero subirán entre un 8 % y un 10 %, y del 2 al 10 de enero las ventas se moverán entre un 12 % y un 15 % por encima de la media anual. Además, casi seis de cada diez pedidos de la campaña anterior se entregaron el mismo día ({L(S_UDORA_REYES27, 'Radio Líder')}). La gente compra tarde y lo quiere ya.</p>

<h2>Cuándo empiezan y qué dice la norma</h2>
<p>Desde 2012 cada comercio decide cuándo arrancan sus rebajas y cuánto duran. Las grandes cadenas no han dado aún fechas oficiales, pero lo habitual es que abran en web y app la tarde del 6 de enero y en tienda el día 7, con accesos anticipados para clientes registrados ({L(S_MERCA2_REB27, 'Merca2')}). Tú puedes empezar cuando te convenga.</p>
<p>Lo que sí está regulado es cómo se anuncia un descuento. El artículo 20 de la {L(S_BOE_LOCM, 'Ley de Ordenación del Comercio Minorista')}, tras su reforma de 2021, obliga a tomar como precio anterior el más bajo que haya tenido ese producto en los 30 días previos. Vale igual para la tienda física y para la online ({L(S_DEMOCRATA_30D, 'Demócrata')}). En la práctica:</p>
<ol class="facts">
<li><strong>Calcula el porcentaje bien.</strong> Si una chaqueta costaba 60 €, la tuviste a 50 € en diciembre y ahora la pones a 45 €, la rebaja que puedes anunciar es del 10 %.</li>
<li><strong>Muestra los dos precios</strong> en la etiqueta y en la ficha de la web: el anterior y el rebajado ({L(S_CEC_REBAJAS, 'Centro Europeo del Consumidor')}).</li>
<li><strong>Mantén la calidad y la garantía.</strong> No se pueden vender como rebajados artículos con defectos, y la garantía legal sigue siendo de tres años.</li>
<li><strong>Informa de los gastos de envío</strong> y de cualquier coste extra antes de que el cliente pague.</li>
<li><strong>Deja clara tu política de cambios.</strong> En tienda física no estás obligado a devolver el dinero si el producto está bien, pero debes avisar de tus condiciones. En la venta online el cliente tiene 14 días para desistir.</li>
</ol>

<h2>Cómo preparar tu comercio, en la calle y en internet</h2>
<p>No hace falta montar una gran campaña. Con unas pocas tareas bien hechas se nota:</p>
<ul>
<li><strong>Ficha de Google al día.</strong> Revisa el horario del 5, 6 y 7 de enero y añade una publicación anunciando cuándo empiezas. Mucha gente busca la tienda en el móvil antes de salir de casa.</li>
<li><strong>Una página de rebajas en tu web</strong> con los productos estrella, precios claros y un botón de WhatsApp o de reserva para recoger en tienda.</li>
<li><strong>Avisa primero a tus clientes.</strong> Un mensaje a tu lista o a tus seguidores con acceso un día antes funciona, y es justo lo que hacen las grandes cadenas.</li>
<li><strong>Entrega rápida o recogida en tienda.</strong> Si el cliente puede llevárselo hoy, tienes ventaja frente a muchos envíos por internet.</li>
<li><strong>Anuncios cortos y locales.</strong> Una campaña pequeña en Google o en Instagram limitada a unos kilómetros alrededor de tu tienda, activa solo los primeros días.</li>
<li><strong>Repasa los precios de diciembre</strong> antes de poner etiquetas, para que el precio anterior cumpla la regla de los 30 días.</li>
</ul>
<p>Si quieres que tus anuncios lleguen a la gente de tu zona justo cuando empiezan las rebajas, mira nuestro servicio de <a href="publicidad-online.html">publicidad en Google y Meta</a>.</p>
''',
  faq=[('¿Cuál es el precio anterior que debo poner en las rebajas?', 'El precio más bajo que haya tenido ese mismo producto en los 30 días anteriores a la rebaja, según el artículo 20 de la Ley de Ordenación del Comercio Minorista. Se aplica tanto en tienda física como en la tienda online.'),
       ('¿Cuándo puedo empezar las rebajas de enero de 2027 en mi tienda?', 'Cuando quieras. Desde 2012 cada comercio elige la fecha de inicio y la duración. Las grandes cadenas suelen empezar la tarde del 6 de enero en su web y el día 7 en tienda.')]),
]
