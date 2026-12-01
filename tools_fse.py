#!/usr/bin/env python3
"""Publicidad obligatoria de la subvención FSE+ (Junta de Andalucía, línea 2, medida B):
franja en el inicio, sección completa en el inicio y logos en el pie de todas las páginas."""
import glob, re

TXT = ('Daniel Mata Jiménez ha recibido una subvención de la Consejería de Empleo, Empresa y Trabajo Autónomo '
       'de la Junta de Andalucía, financiada por la Unión Europea con cargo al Programa FSE+ Andalucía 2021-2027, '
       'para el fomento del trabajo autónomo en Andalucía. Línea 2 de subvención para inicio de actividad económica '
       'o profesional, destinada a hombres trabajadores autónomos menores de 30 años.')

LOGOS = ('<div class="fse-logos">'
         '<img src="fse-ue-cofinanciado.png" width="514" height="120" alt="Cofinanciado por la Unión Europea" loading="lazy">'
         '<img src="fse-ministerio-fondos-europeos.png" width="865" height="120" alt="Ministerio de Trabajo y Economía Social. Fondos Europeos" loading="lazy">'
         '<img src="fse-junta-andalucia.png" width="365" height="120" alt="Junta de Andalucía. Consejería de Empleo, Empresa y Trabajo Autónomo" loading="lazy">'
         '</div>')

STRIP = ('<div class="fse-strip"><div class="wrap">'
         '<img src="fse-ue-cofinanciado.png" width="514" height="120" alt="Cofinanciado por la Unión Europea">'
         '<p>Daniel Mata Jiménez ha recibido una subvención de la Junta de Andalucía, cofinanciada por la Unión Europea (FSE+), '
         'para el inicio de su actividad como trabajador autónomo. <a href="#ayuda-fse">Más información</a></p>'
         '</div></div>\n')

SECTION = f'''<section class="fse-sec" id="ayuda-fse" aria-labelledby="fse-t">
  <div class="wrap">
    <h2 id="fse-t">Subvención para el fomento del trabajo autónomo en Andalucía</h2>
    <p class="fse-lead">{TXT}</p>
    <div class="fse-cols">
      <div><h3>La operación</h3><p>Puesta en marcha de la actividad profesional de Daniel Mata Jiménez como trabajador autónomo en Granada: servicios de inteligencia artificial, desarrollo web, redes sociales y publicidad online para negocios locales, bajo la marca Crecemia.</p></div>
      <div><h3>Objetivos</h3><p>Iniciar y consolidar una actividad por cuenta propia, mantener el alta como trabajador autónomo y acercar la digitalización y la inteligencia artificial a pymes y autónomos de Andalucía.</p></div>
      <div><h3>Resultados</h3><p>Alta como trabajador autónomo e inicio de la actividad, lanzamiento de la web crecemia.es y prestación de servicios a los primeros clientes de la provincia de Granada.</p></div>
    </div>
    {LOGOS}
  </div>
</section>
'''

FOOT = ('<div class="fse-foot">' + LOGOS +
        '<p>Daniel Mata Jiménez ha recibido una subvención de la Junta de Andalucía, financiada por la Unión Europea con cargo al Programa FSE+ Andalucía 2021-2027, '
        'para el fomento del trabajo autónomo en Andalucía (Línea 2, medida B). <a href="/#ayuda-fse">Más información</a></p></div>\n')

CSS = '''
/* v9: publicidad subvención FSE+ */
.fse-strip{background:#fff;border-bottom:1px solid #EEE7FD;}
.fse-strip .wrap{display:flex;align-items:center;gap:18px;padding-block:14px;}
.fse-strip img{height:44px;width:auto;flex:none;}
.fse-strip p{margin:0;font-size:.9rem;line-height:1.5;color:#3C3478;}
.fse-strip a{color:#4B3AA6;font-weight:600;white-space:nowrap;}
.fse-sec{padding:56px 0;background:#fff;border-top:1px solid #EEE7FD;}
.fse-sec h2{margin:0 0 12px;color:#1E1650;font-size:clamp(1.4rem,2.6vw,1.9rem);}
.fse-lead{margin:0 0 26px;max-width:78ch;color:#3C3478;line-height:1.6;}
.fse-cols{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-bottom:30px;}
.fse-cols h3{margin:0 0 6px;font-size:1rem;color:#4B3AA6;}
.fse-cols p{margin:0;color:#4A4470;line-height:1.55;font-size:.95rem;}
.fse-logos{display:flex;flex-wrap:wrap;align-items:center;gap:18px 34px;}
.fse-logos img{height:52px;width:auto;}
.fse-foot{margin-top:28px;padding:20px 22px;background:#fff;border-radius:16px;}
.fse-foot .fse-logos img{height:40px;}
.fse-foot p{margin:12px 0 0;font-size:.8rem;line-height:1.5;color:#4A4470;}
.fse-foot a{color:#4B3AA6;font-weight:600;}
@media (max-width:760px){
  .fse-strip .wrap{flex-direction:column;align-items:flex-start;gap:10px;}
  .fse-strip img{height:38px;}
  .fse-cols{grid-template-columns:1fr;gap:18px;}
  .fse-logos{gap:14px 22px;}
  .fse-logos img{height:40px;}
  .fse-foot .fse-logos img{height:32px;}
}
'''

# Inicio: franja tras el hero y sección completa al final del main
h = open('index.html', encoding='utf-8').read()
if 'class="fse-strip"' not in h:
    h = h.replace('<section class="rv-wrap" id="resenas"', STRIP + '<section class="rv-wrap" id="resenas"', 1)
if 'id="ayuda-fse"' not in h:
    h = h.replace('\n</main>', '\n' + SECTION + '</main>', 1)
open('index.html', 'w', encoding='utf-8').write(h)

# Pie en todas las páginas
n = 0
for f in glob.glob('*.html'):
    x = open(f, encoding='utf-8').read()
    if '<footer>' not in x or 'class="fse-foot"' in x:
        continue
    y = x.replace('    <div class="footer-bottom">', FOOT + '    <div class="footer-bottom">', 1)
    if y == x:
        y = x.replace('</footer>', FOOT + '</footer>', 1)
    if 'src="img/' in FOOT:
        y = y.replace('<div class="fse-foot">' + LOGOS, '<div class="fse-foot">' + LOGOS.replace('src="img/', 'src="/img/'), 1)
    open(f, 'w', encoding='utf-8').write(y); n += 1

s = open('styles.css', encoding='utf-8').read()
if '/* v9: publicidad subvención FSE+ */' not in s:
    open('styles.css', 'a', encoding='utf-8').write(CSS)
print('pie en', n, 'páginas')
