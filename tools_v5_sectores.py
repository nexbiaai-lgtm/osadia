#!/usr/bin/env python3
"""Crea sectores.html (soluciones por sector) y la enlaza en menú, pie, inicio, sitemap y llms.txt."""
import re, json, glob, urllib.parse
from sectores_data import SECTORES, ICONS, icon

s = open('web.html', encoding='utf-8').read()
head, rest = s.split('<main>', 1)
foot = rest.split('</main>', 1)[1]
URL = 'https://www.crecemia.es/sectores.html'
TITLE = 'Agentes de IA y automatizaciones por sector en Granada | Crecemia'
DESC = 'Qué agentes de IA y automatizaciones podemos montar en clínicas, inmobiliarias, laboratorios, academias, gimnasios, talleres, restaurantes y más. Lo vemos a fondo en una consultoría gratis.'
head = re.sub(r'<title>[^<]*</title>', f'<title>{TITLE}</title>', head)
head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + DESC, head)
head = re.sub(r'(og:description" content=")[^"]*', lambda m: m.group(1) + DESC, head)
head = re.sub(r'(og:title" content=")[^"]*', lambda m: m.group(1) + TITLE, head)
head = head.replace('https://www.crecemia.es/web.html', URL)
for typ in ('Service', 'FAQPage', 'BreadcrumbList'):
    head = re.sub(r'<script type="application/ld\+json">\{"@context": "https://schema.org", "@type": "' + typ + r'".*?</script>', '', head, flags=re.S)
FAQ = [('¿Tengo que contratarlo todo?', 'No. Lo normal es empezar por lo que más tiempo o clientes te está costando, medirlo y añadir lo siguiente cuando funciona.'),
       ('¿Funciona con los programas que ya uso?', 'En la mayoría de casos sí. En la consultoría vemos qué usas (agenda, CRM, programa de gestión) y cómo conectarlo.'),
       ('¿Y si mi sector no aparece?', 'Casi cualquier negocio que atiende llamadas, mensajes o papeles repetidos puede automatizar parte del trabajo. Cuéntanos el tuyo.'),
       ('¿Qué pasa con los datos de mis clientes?', 'Firmamos el contrato de encargado del tratamiento que pide el RGPD y usamos servidores en la Unión Europea.')]
ld = [{"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Inicio", "item": "https://www.crecemia.es/"},
        {"@type": "ListItem", "position": 2, "name": "Sectores", "item": URL}]},
      {"@context": "https://schema.org", "@type": "ItemList", "name": "Soluciones de IA por sector", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": x['n'], "url": f"{URL}#{x['id']}"} for i, x in enumerate(SECTORES)]},
      {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}]
head = head.replace('</head>', ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld) + '\n</head>', 1)
head = head.replace('<a href="web.html" class="active" aria-current="page">', '<a href="web.html">')
foot = foot.replace('<a href="web.html" class="active" aria-current="page">', '<a href="web.html">')

SHORT = {'laboratorios':'Laboratorios','academias':'Academias','gimnasios':'Gimnasios','talleres':'Talleres','restaurantes':'Restaurantes','fisio-estetica':'Fisio y estética','despachos':'Asesorías','alojamientos':'Alojamientos'}
CHECK = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def panel(x, first):
    wa = 'https://wa.me/34620762842?text=' + urllib.parse.quote(f"Hola, tengo un negocio del sector {x['n'].lower()} y quiero ver qué podéis automatizar")
    dol = ''.join(f'<li>{d}</li>' for d in x['dolor'])
    ag = ''.join(f'<div class="sx-agent"><h4>{t}</h4><p>{p}</p></div>' for t, p in x['agentes'])
    ta = ''.join(f'<li>{CHECK}<span>{t}</span></li>' for t in x['tareas'])
    mk = ''.join(f'<li>{m}</li>' for m in x['mkt'])
    return f'''<article class="sx-panel{' on' if first else ''}" id="{x['id']}" aria-label="{x['n']}">
  <div class="sx-top">
    <div><span class="sx-ic">{icon(x['ic'])}</span><h2>{x['n']}</h2><p class="sx-h">{x['h']}</p></div>
    <div class="sx-dolor"><b>Lo que solemos encontrar</b><ul>{dol}</ul></div>
  </div>
  <div class="sx-cols">
    <div class="sx-col sx-col-ag"><h3><span>1</span>Agentes de IA que te podemos montar</h3>{ag}</div>
    <div class="sx-col"><h3><span>2</span>Tareas que automatizamos</h3><ul class="sx-tasks">{ta}</ul></div>
    <div class="sx-col sx-col-mk"><h3><span>3</span>Para traerte más clientes</h3><ul class="sx-mk">{mk}</ul>
      <div class="sx-cta"><a class="btn btn-accent btn-cta" href="contacto.html">Ver qué encaja en mi negocio</a><a class="sx-wa" href="{wa}" target="_blank" rel="noopener">o escríbenos por WhatsApp</a></div></div>
  </div>
</article>'''

CHEV = '<svg class="sx-chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 9l6 6 6-6"/></svg>'
OPTS = ''.join(f'<li role="option" class="sx-opt{" on" if i == 0 else ""}" data-id="{x["id"]}" aria-selected="{"true" if i == 0 else "false"}" tabindex="-1">{icon(x["ic"])}<span>{x["n"]}</span></li>' for i, x in enumerate(SECTORES))
TABS = f'''<div class="sx-pick">
  <h2 class="sx-pick-t">Elige tu sector</h2>
  <p class="sx-pick-s">Y descubre en 30 segundos todo lo que podrías dejar de hacer a mano.</p>
  <div class="sx-dd">
    <button type="button" class="sx-dd-btn" aria-haspopup="listbox" aria-expanded="false" aria-controls="sx-list"><span class="sx-dd-cur">{icon(SECTORES[0]["ic"])}<span>{SECTORES[0]["n"]}</span></span><span class="sx-dd-hint">Cambiar</span>{CHEV}</button>
    <ul class="sx-dd-list" id="sx-list" role="listbox" aria-label="Sectores">{OPTS}<li class="sx-opt sx-opt-other"><a href="contacto.html">{icon("chat")}<span>Mi sector no está: cuéntanoslo</span></a></li></ul>
  </div>
</div>'''
PANELS = '\n'.join(panel(x, i == 0) for i, x in enumerate(SECTORES))

JS = '''<script>(function(){var IC='''+json.dumps(ICONS)+''';
var opts=[].slice.call(document.querySelectorAll(".sx-opt[data-id]")),dd=document.querySelector(".sx-dd"),btn=document.querySelector(".sx-dd-btn"),cur=document.querySelector(".sx-dd-cur"),ps=[].slice.call(document.querySelectorAll(".sx-panel"));
document.documentElement.classList.add("sx-js");
function show(id){opts.forEach(function(o){var on=o.dataset.id===id;o.classList.toggle("on",on);o.setAttribute("aria-selected",on?"true":"false");if(on)cur.innerHTML=o.innerHTML});ps.forEach(function(p){p.classList.toggle("on",p.id===id)})}
function open(v){dd.classList.toggle("open",v);btn.setAttribute("aria-expanded",v?"true":"false");if(v){var o=dd.querySelector(".sx-opt.on");o&&o.focus()}}
btn.addEventListener("click",function(){open(!dd.classList.contains("open"))});
document.addEventListener("click",function(e){if(!dd.contains(e.target))open(false)});
dd.addEventListener("keydown",function(e){var l=opts,i=l.indexOf(document.activeElement);if(e.key==="Escape"){open(false);btn.focus()}else if(e.key==="ArrowDown"){e.preventDefault();if(!dd.classList.contains("open"))open(true);else l[Math.min(i+1,l.length-1)].focus()}else if(e.key==="ArrowUp"){e.preventDefault();i>0&&l[i-1].focus()}else if((e.key==="Enter"||e.key===" ")&&i>-1){e.preventDefault();l[i].click()}});
opts.forEach(function(o){o.addEventListener("click",function(){show(o.dataset.id);open(false);btn.focus();history.replaceState(null,"","#"+o.dataset.id);var t=document.getElementById(o.dataset.id);if(t&&t.getBoundingClientRect().top>innerHeight*.6)t.scrollIntoView({behavior:"smooth",block:"start"})})});
var F=[["tooth","Cita confirmada por WhatsApp","Clínica dental · 23:14"],["home","Visita agendada para el sábado","Inmobiliaria · 21:40"],["flask","Indicaciones de ayuno enviadas","Laboratorio · 07:52"],["wrench","Aviso: tu coche ya está listo","Taller · 18:05"],["utensils","Reserva para 6 a las 21:30","Restaurante · 16:22"],["dumbbell","Sesión de prueba reservada","Gimnasio · 22:08"],["cap","Alumno colocado en nivel B1","Academia · 20:31"],["briefcase","Documentación del trimestre completa","Asesoría · 09:12"],["bed","Instrucciones de llegada en inglés","Alojamiento · 01:47"],["leaf","Hueco de las 17:00 recolocado","Fisioterapia · 12:36"],["star","Reseña de 5 estrellas pedida","Clínica dental · 19:20"]];
var fl=document.querySelector(".sx-feed");if(fl){var i=0,rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches;function add(){var f=F[i++%F.length],li=document.createElement("li");li.innerHTML='<span class="sx-fi"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'+IC[f[0]]+'</svg></span><span><b>'+f[1]+'</b><small>'+f[2]+'</small></span><span class="sx-ok">✓</span>';fl.insertBefore(li,fl.firstChild);while(fl.children.length>4)fl.removeChild(fl.lastChild)}for(var k=0;k<4;k++)add();if(!rm)setInterval(add,2200)}
document.querySelectorAll(".sx-stats [data-n]").forEach(function(b){var t=+b.dataset.n,t0=null;function st(ts){if(!t0)t0=ts;var p=Math.min((ts-t0)/1400,1);b.textContent=Math.round(t*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(st)}requestAnimationFrame(st)});
var h=location.hash.slice(1);if(h&&document.getElementById(h)){show(h);var w=document.querySelector(".sx-wrap");if(w)setTimeout(function(){w.scrollIntoView()},60)}
})();</script>'''

main = f'''<main>
<div class="wrap page-hero">
  <div class="breadcrumb"><a href="/">Inicio</a><span>/</span><span>Sectores</span></div>
  <div class="sx-hero"><div>
  <h1>Lo que la IA puede hacer <span class="hl-hand">en tu sector</span></h1>
  <p class="lead">Cada negocio pierde tiempo en cosas distintas. Elige el tuyo y mira qué agentes de IA te podemos montar, qué tareas dejarías de hacer a mano y cómo te traemos más clientes.</p>
  <div class="sx-stats"><div><b data-n="10">0</b><span>sectores</span></div><div><b data-n="31">0</b><span>agentes de IA</span></div><div><b data-n="60">0</b><span>tareas automatizables</span></div></div>
  </div>
  <div class="sx-live" aria-hidden="true"><div class="sx-live-top"><span class="sx-dot"></span><b>Tus agentes, trabajando ahora</b><span class="sx-ex">Ejemplo</span></div><ul class="sx-feed"></ul></div>
  </div>
</div>
<section class="sx-sec">
  <div class="wrap sx-wrap">
    <div class="sx-note"><span class="sx-note-ic">{icon("chat")}</span><p><b>Esto es un punto de partida.</b> En la consultoría gratuita de 15 minutos vemos tu caso a fondo: qué te quita más tiempo, qué programas usas y por dónde merece la pena empezar. Te proponemos solo lo que tenga sentido para ti.</p></div>
    {TABS}
    {PANELS}
  </div>
</section>
<section class="band-light">
  <div class="wrap">
    <div class="section-head"><h2>Cómo pasamos de la lista a tu negocio</h2></div>
    <div class="rs-grid" style="grid-template-columns:repeat(4,1fr)">
      <div class="rs-card"><span class="rs-num">01</span><h3>Consultoría de 15 minutos</h3><p>Nos cuentas cómo trabajas y dónde se te va el tiempo. Gratis y sin compromiso.</p></div>
      <div class="rs-card"><span class="rs-num">02</span><h3>Propuesta a tu medida</h3><p>Elegimos 2 o 3 cosas con más impacto y te damos un precio cerrado.</p></div>
      <div class="rs-card"><span class="rs-num">03</span><h3>Lo montamos y lo probamos</h3><p>Lo entrenamos con la información real de tu negocio antes de que hable con nadie.</p></div>
      <div class="rs-card"><span class="rs-num">04</span><h3>Medimos y ampliamos</h3><p>Cuando funciona, vemos qué añadir después. Tú decides el ritmo.</p></div>
    </div>
  </div>
</section>
<section id="faq">
  <div class="wrap">
    <div class="section-head"><h2>Preguntas frecuentes</h2></div>
    <div class="rs-grid" style="grid-template-columns:repeat(2,1fr)">{''.join(f'<div class="rs-card"><h3>{q}</h3><p>{a}</p></div>' for q, a in FAQ)}</div>
  </div>
</section>
<section>
  <div class="wrap">
    <div class="final-cta">
      <h2>¿Tu sector no aparece?</h2>
      <p>Si en tu negocio se repiten llamadas, mensajes o papeles, casi seguro que hay algo que automatizar. Cuéntanoslo en 15 minutos.</p>
      <div class="cta-row" style="justify-content:center;">
        <a class="btn btn-accent btn-cta" href="contacto.html">Reservar consultoría gratis</a>
        <a class="btn btn-ghost" style="border-color:rgba(255,255,255,0.35);color:#fff;" href="https://wa.me/34620762842" target="_blank" rel="noopener">Escribir por WhatsApp</a>
      </div>
    </div>
  </div>
</section>
</main>{JS}'''
out = head + main + foot
out = out.replace('<a href="sectores.html">Sectores</a>', '<a href="sectores.html" class="active" aria-current="page">Sectores</a>', 1)
open('sectores.html', 'w', encoding='utf-8').write(out)

# Menú (después de Desarrollo web... no: antes de Blog), pie, inicio, sitemap, llms
for f in glob.glob('*.html'):
    x = open(f, encoding='utf-8').read(); o = x
    hdr = x.split('</header>')[0]
    if 'href="sectores.html"' not in hdr and 'id="site-menu"' in hdr:
        x = x.replace('<a href="blog.html">Blog</a>\n', '<a href="sectores.html">Sectores</a>\n<a href="blog.html">Blog</a>\n', 1)
        x = x.replace('<a href="blog.html" class="active" aria-current="page">Blog</a>\n', '<a href="sectores.html">Sectores</a>\n<a href="blog.html" class="active" aria-current="page">Blog</a>\n', 1)
    if '<li><a href="sectores.html">' not in x:
        x = x.replace('<li><a href="publicidad-online.html">Publicidad online</a></li>', '<li><a href="publicidad-online.html">Publicidad online</a></li><li><a href="sectores.html">Por sectores</a></li>', 1)
    if f == 'sectores.html':
        x = x.replace('<a href="sectores.html">Sectores</a>\n', '<a href="sectores.html" class="active" aria-current="page">Sectores</a>\n', 1)
    if x != o: open(f, 'w', encoding='utf-8').write(x)

sm = open('sitemap.xml').read()
if 'sectores.html' not in sm:
    sm = sm.replace('</urlset>', '  <url><loc>https://www.crecemia.es/sectores.html</loc><lastmod>2026-11-30</lastmod><changefreq>monthly</changefreq><priority>0.8</priority></url>\n</urlset>')
    open('sitemap.xml', 'w').write(sm)
ll = open('llms.txt', encoding='utf-8').read()
if 'sectores.html' not in ll:
    ll = ll.replace('- [Publicidad online](https://www.crecemia.es/publicidad-online.html): campañas de Google Ads y Meta Ads.',
                    '- [Publicidad online](https://www.crecemia.es/publicidad-online.html): campañas de Google Ads y Meta Ads.\n- [Sectores](https://www.crecemia.es/sectores.html): agentes de IA y automatizaciones por sector (clínicas dentales, inmobiliarias, laboratorios, academias, gimnasios, talleres, restaurantes, fisioterapia y estética, asesorías, alojamientos turísticos).')
    open('llms.txt', 'w', encoding='utf-8').write(ll)
print('ok', len(SECTORES))
