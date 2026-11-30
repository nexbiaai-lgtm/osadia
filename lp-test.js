/* Crecemia — formulario de las landings de Google Ads:
   test de 5 preguntas (diagnóstico del negocio) + resultado al momento + solicitud cualificada con cita.
   Uso: <aside class="card" id="lpTest" data-kind="agencia|chatbot|voz|web"></aside> + <script src="lp-test.js?v=1" defer></script> */
(function(){
  var FORM_URL = 'https://script.google.com/macros/s/AKfycbwBwdnmp4AiEegJpMe1Bm5X-_4w2oKefZ5P_nXAc6L6V8eXDIES44zWcyA5Tt35Fbkx/exec';
  var box = document.getElementById('lpTest');
  if (!box) return;
  var KIND = box.getAttribute('data-kind') || 'agencia';

  // ---------- Preguntas (p = puntos de "negocio digital": 0 nada, 3 muy avanzado; r = recomendaciones que activa) ----------
  var SECTOR = { id: 'sector', q: '¿A qué se dedica tu negocio?', o: [
    { t: 'Clínica o salud' }, { t: 'Restaurante u hostelería' }, { t: 'Inmobiliaria' },
    { t: 'Tienda o comercio' }, { t: 'Despacho o gestoría' }, { t: 'Otro sector' } ] };
  var EQUIPO = { id: 'equipo', q: '¿Cuántas personas sois?', o: [
    { t: 'Solo yo' }, { t: '2 a 5' }, { t: '6 a 20' }, { t: 'Más de 20' } ] };

  var TESTS = {
    agencia: { titulo: '¿Qué puedes automatizar en tu negocio?', preguntas: [ SECTOR, EQUIPO,
      { id: 'canal', q: '¿Por dónde te llegan más clientes?', o: [
        { t: 'Por teléfono', p: 0, r: ['voz'] }, { t: 'Por WhatsApp', p: 1, r: ['chatbot'] },
        { t: 'Por la web o Google', p: 2, r: ['seo'] }, { t: 'Por redes sociales', p: 2, r: ['redes'] },
        { t: 'Boca a boca', p: 0, r: ['seo', 'web'] } ] },
      { id: 'tiempo', q: '¿Qué te quita más tiempo?', o: [
        { t: 'Contestar llamadas y mensajes', p: 0, r: ['voz', 'chatbot'] }, { t: 'Dar y confirmar citas', p: 0, r: ['citas'] },
        { t: 'Presupuestos y facturas', p: 1, r: ['papeleo'] }, { t: 'Publicar en redes', p: 1, r: ['redes'] },
        { t: 'Conseguir clientes nuevos', p: 1, r: ['seo', 'web'] } ] },
      { id: 'herramientas', q: '¿Qué usáis ahora para organizaros?', o: [
        { t: 'Todo a mano o en papel', p: 0, r: ['papeleo'] }, { t: 'Excel y WhatsApp', p: 1, r: ['papeleo'] },
        { t: 'Un programa de gestión', p: 2 }, { t: 'Ya usamos algo de IA', p: 3 } ] } ] },

    chatbot: { titulo: '¿Cuántos clientes se te escapan por WhatsApp?', preguntas: [ SECTOR, EQUIPO,
      { id: 'volumen', q: '¿Cuántos WhatsApps recibís al día?', o: [
        { t: 'Menos de 10', p: 2 }, { t: 'Entre 10 y 30', p: 1, r: ['chatbot'] },
        { t: 'Entre 30 y 100', p: 0, r: ['chatbot'] }, { t: 'Más de 100', p: 0, r: ['chatbot', 'papeleo'] } ] },
      { id: 'respuesta', q: '¿Cuánto tardáis en contestar?', o: [
        { t: 'Al momento', p: 3 }, { t: 'Unas horas', p: 1, r: ['chatbot'] },
        { t: 'Al día siguiente', p: 0, r: ['chatbot'] }, { t: 'Alguno se queda sin contestar', p: 0, r: ['chatbot'] } ] },
      { id: 'preguntan', q: '¿Qué os preguntan más?', o: [
        { t: 'Precios y horarios', p: 1, r: ['chatbot'] }, { t: 'Citas o reservas', p: 1, r: ['citas'] },
        { t: 'Si su pedido o resultado está listo', p: 1, r: ['voz'] }, { t: 'Un poco de todo', p: 1, r: ['chatbot', 'voz'] } ] } ] },

    voz: { titulo: '¿Cuántas llamadas se te quedan sin coger?', preguntas: [ SECTOR, EQUIPO,
      { id: 'volumen', q: '¿Cuántas llamadas recibís al día?', o: [
        { t: 'Menos de 10', p: 2 }, { t: 'Entre 10 y 30', p: 1, r: ['voz'] },
        { t: 'Entre 30 y 80', p: 0, r: ['voz'] }, { t: 'Más de 80', p: 0, r: ['voz', 'chatbot'] } ] },
      { id: 'perdidas', q: '¿Cuántas se quedan sin coger?', o: [
        { t: 'Casi ninguna', p: 3 }, { t: 'Alguna al día', p: 1, r: ['voz'] },
        { t: 'Muchas en horas punta', p: 0, r: ['voz'] }, { t: 'Todas las de fuera de horario', p: 0, r: ['voz', 'chatbot'] } ] },
      { id: 'motivo', q: '¿Para qué os llaman sobre todo?', o: [
        { t: 'Pedir o cambiar una cita', p: 1, r: ['citas'] }, { t: 'Preguntar precios u horarios', p: 1, r: ['voz'] },
        { t: 'Saber si su pedido o resultado está listo', p: 1, r: ['voz'] }, { t: 'De todo un poco', p: 1, r: ['voz', 'chatbot'] } ] } ] },

    web: { titulo: '¿Tu web te trae clientes?', preguntas: [ SECTOR, EQUIPO,
      { id: 'tieneweb', q: '¿Tenéis página web?', o: [
        { t: 'No tenemos', p: 0, r: ['web'] }, { t: 'Sí, pero está anticuada', p: 1, r: ['web'] },
        { t: 'Sí, pero no trae clientes', p: 1, r: ['web', 'seo'] }, { t: 'Sí, y funciona bien', p: 3, r: ['seo'] } ] },
      { id: 'google', q: '¿Sales en Google cuando buscan lo que haces en Granada?', o: [
        { t: 'No', p: 0, r: ['seo'] }, { t: 'A veces', p: 1, r: ['seo'] },
        { t: 'Sí, en Google Maps', p: 2 }, { t: 'No lo sé', p: 0, r: ['seo'] } ] },
      { id: 'objetivo', q: '¿Qué quieres que consiga la web?', o: [
        { t: 'Que me llamen o escriban', p: 1, r: ['chatbot'] }, { t: 'Reservas o citas online', p: 1, r: ['citas'] },
        { t: 'Enseñar mis trabajos y precios', p: 1, r: ['web'] }, { t: 'Vender online', p: 1, r: ['web'] } ] } ] }
  };

  var RECS = {
    voz:     { t: 'Recepcionista de voz con IA', d: 'Coge todas las llamadas, también fuera de horario, y te deja apuntado quién llamó y qué quería.' },
    chatbot: { t: 'Chatbot de WhatsApp', d: 'Contesta al momento precios, horarios y dudas, y te pasa la conversación cuando hace falta una persona.' },
    citas:   { t: 'Citas y recordatorios automáticos', d: 'El cliente reserva solo y recibe el recordatorio: menos huecos vacíos y menos llamadas para confirmar.' },
    web:     { t: 'Web pensada para captar clientes', d: 'Rápida, clara en el móvil y con un botón para llamar, escribir o reservar.' },
    seo:     { t: 'Salir en Google y en Maps en Granada', d: 'Ficha de Google cuidada y web optimizada para que te encuentren cuando buscan lo que haces.' },
    papeleo: { t: 'Automatizar presupuestos y facturas', d: 'Que los datos pasen solos de un programa a otro y dejes de copiar y pegar.' },
    redes:   { t: 'Redes sociales sin quitarte tiempo', d: 'Publicaciones planificadas y respuestas automáticas a los mensajes.' }
  };
  var DEFAULT_RECS = { agencia: ['chatbot', 'voz', 'seo'], chatbot: ['chatbot', 'citas', 'voz'], voz: ['voz', 'citas', 'chatbot'], web: ['web', 'seo', 'chatbot'] };

  var CUANDO = { id: 'cuando', q: '¿Cuándo te gustaría empezar?', o: [{ t: 'Esta semana' }, { t: 'Este mes' }, { t: 'En 1 a 3 meses' }, { t: 'Solo estoy mirando' }] };
  var INVERSION = { id: 'inversion', q: '¿Cuánto podrías invertir al mes?', sub: 'Es orientativo, para proponerte algo que encaje. Sin permanencia.', o: [
    { t: 'Menos de 100 €' }, { t: 'Entre 100 y 300 €' }, { t: 'Entre 300 y 600 €' }, { t: 'Más de 600 €' }, { t: 'Aún no lo sé' }] };
  var DIAS = ['Hoy', 'Mañana', 'Pasado mañana', 'Esta semana'];
  var FRANJAS = ['Mañana · 10-12 h', 'Mediodía · 12-14 h', 'Tarde · 16-19 h'];

  var test = TESTS[KIND] || TESTS.agencia;
  var steps = test.preguntas.concat(['resultado', CUANDO, INVERSION, 'datos']);
  var answers = {}, score = 0, recs = [], cur = 0, dia = '', franja = '';

  // ---------- Estilos ----------
  var css = '' +
    '.lt-top{display:flex;align-items:center;justify-content:space-between;gap:12px}' +
    '.lt-bar{height:6px;background:#EFE8FF;border-radius:99px;overflow:hidden;margin:10px 0 2px}.lt-bar i{display:block;height:100%;background:#6A3DD8;border-radius:99px;transition:width .3s}' +
    '.lt-back{background:none;border:0;color:#6B5F8A;font:600 14px Inter,sans-serif;cursor:pointer;padding:4px 0}' +
    '.lt-q{font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:22px;line-height:1.2;margin:14px 0 4px}' +
    '.lt-sub{font-size:14px;color:#6B5F8A;margin:0 0 4px}' +
    '.lt-opts{display:grid;gap:10px;margin:16px 0 4px}.lt-opts.two{grid-template-columns:1fr 1fr}' +
    '.lt-opts button{font:600 15px Inter,sans-serif;padding:14px;border-radius:14px;border:1.5px solid #E1D6FA;background:#FBF9FF;color:#1D0E45;cursor:pointer;text-align:left;transition:border-color .15s,background .15s}' +
    '.lt-opts button:hover,.lt-opts button[aria-pressed=true]{border-color:#6A3DD8;background:#F3EDFF}' +
    '.lt-opts button:focus-visible{outline:3px solid #C6A9FF;outline-offset:2px}' +
    '.lt-level{border-radius:16px;padding:16px;margin:14px 0 6px;background:#F3EDFF}' +
    '.lt-level b{display:block;font-family:"Bricolage Grotesque",Inter,sans-serif;font-size:20px;color:#4B3AA6}' +
    '.lt-meter{height:10px;border-radius:99px;background:linear-gradient(90deg,#F4B4B4,#FFE08A,#9BE3B4);position:relative;margin:12px 0 4px}' +
    '.lt-meter i{position:absolute;top:-4px;width:18px;height:18px;border-radius:50%;background:#fff;border:3px solid #4B3AA6;transform:translateX(-50%)}' +
    '.lt-recs{list-style:none;padding:0;margin:12px 0 0;display:grid;gap:10px}' +
    '.lt-recs li{padding-left:34px;position:relative}.lt-recs li b{display:block}.lt-recs li span{font-size:14px;color:#4A3D6B}' +
    '.lt-recs li:before{content:attr(data-n);position:absolute;left:0;top:0;width:24px;height:24px;border-radius:50%;background:#6A3DD8;color:#fff;font:700 13px/24px Inter,sans-serif;text-align:center}' +
    '.lt-mini{font-size:13px;font-weight:700;color:#6B5F8A;margin:14px 0 6px;text-transform:uppercase;letter-spacing:.05em}' +
    '.lt-chips{display:flex;flex-wrap:wrap;gap:8px}.lt-chips button{font:600 14px Inter,sans-serif;padding:10px 12px;border-radius:999px;border:1.5px solid #E1D6FA;background:#FBF9FF;color:#1D0E45;cursor:pointer}' +
    '.lt-chips button[aria-pressed=true]{border-color:#6A3DD8;background:#F3EDFF}' +
    '@media (max-width:420px){.lt-opts.two{grid-template-columns:1fr}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  function esc(s){ return String(s).replace(/[&<>"]/g, function(c){ return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  var TOTAL_Q = steps.length - 1; // la pantalla de datos no cuenta como pregunta

  function header(){
    var pct = Math.round(cur / (steps.length - 1) * 100);
    var label = cur < test.preguntas.length ? 'Pregunta ' + (cur + 1) + ' de ' + test.preguntas.length
      : steps[cur] === 'resultado' ? 'Tu resultado' : steps[cur] === 'datos' ? 'Último paso' : 'Casi listo';
    return '<div class="lt-top"><div class="step">' + label + '</div>' + (cur > 0 ? '<button type="button" class="lt-back" data-back>← Atrás</button>' : '') + '</div>' +
      '<div class="lt-bar" aria-hidden="true"><i style="width:' + Math.max(6, pct) + '%"></i></div>';
  }

  function computeResult(){
    score = 0; var counts = {}, max = 0;
    test.preguntas.forEach(function(p){
      var a = answers[p.id]; if (!a) return;
      if (typeof a.p === 'number') { score += a.p; max += 3; }
      (a.r || []).forEach(function(k){ counts[k] = (counts[k] || 0) + 1; });
    });
    recs = Object.keys(counts).sort(function(a, b){ return counts[b] - counts[a]; });
    DEFAULT_RECS[KIND].forEach(function(k){ if (recs.indexOf(k) < 0) recs.push(k); });
    recs = recs.slice(0, 3);
    var ratio = max ? score / max : 0;
    var level = ratio < 0.34 ? { t: 'Vas por detrás', d: 'Tu negocio depende de que alguien esté pendiente del teléfono y del ordenador. Es justo donde la IA te quita más trabajo.' }
      : ratio < 0.67 ? { t: 'A medio camino', d: 'Ya tienes parte hecha, pero hay tareas repetitivas que se pueden quitar de encima esta misma semana.' }
      : { t: 'Bien encaminado', d: 'Vas por delante de la mayoría. Lo siguiente es conectar lo que ya usas para que funcione solo.' };
    return { ratio: ratio, level: level };
  }

  function render(){
    var s = steps[cur], h = header();
    if (s === 'resultado'){
      var r = computeResult();
      h += '<h2 class="lt-q" id="lt-h">Tu resultado: ' + esc(r.level.t) + '</h2>' +
        '<div class="lt-level"><div class="lt-meter" aria-hidden="true"><i style="left:' + Math.round(8 + r.ratio * 84) + '%"></i></div>' +
        '<p class="lt-sub" style="margin:8px 0 0;color:#4A3D6B">' + esc(r.level.d) + '</p></div>' +
        '<div class="lt-mini">Lo que más te conviene</div><ol class="lt-recs">' +
        recs.map(function(k, i){ return '<li data-n="' + (i + 1) + '"><b>' + esc(RECS[k].t) + '</b><span>' + esc(RECS[k].d) + '</span></li>'; }).join('') + '</ol>' +
        '<button type="button" class="go" data-next>Quiero que me lo expliquéis gratis →</button>' +
        '<p class="or">Son 15 minutos por teléfono y sin compromiso.</p>';
    } else if (s === 'datos'){
      h += '<h2 class="lt-q" id="lt-h">¿Cuándo te llamamos?</h2><p class="lt-sub">Te explicamos tu resultado y qué haríamos primero. 15 minutos, gratis.</p>' +
        '<form id="lead" novalidate>' +
        '<div class="lt-mini">Día</div><div class="lt-chips" data-group="dia">' + DIAS.map(function(d){ return '<button type="button" aria-pressed="' + (d === dia) + '">' + d + '</button>'; }).join('') + '</div>' +
        '<div class="lt-mini">Franja</div><div class="lt-chips" data-group="franja">' + FRANJAS.map(function(f){ return '<button type="button" aria-pressed="' + (f === franja) + '">' + f + '</button>'; }).join('') + '</div>' +
        '<label class="field"><span>Tu nombre</span><input name="nombre" id="fName" autocomplete="name" required></label>' +
        '<label class="field"><span>Nombre de tu negocio</span><input name="empresa" autocomplete="organization"></label>' +
        '<label class="field"><span>Teléfono o WhatsApp</span><input name="telefono" type="tel" inputmode="tel" autocomplete="tel" placeholder="6XX XX XX XX" required></label>' +
        '<input class="hp" name="url_trap" tabindex="-1" autocomplete="off" aria-hidden="true">' +
        '<button class="go" id="go" type="submit">Reservar mi llamada gratis →</button>' +
        '<p class="err" id="err" role="alert" hidden></p>' +
        '<p class="legal">Responsable: Daniel Mata Jiménez (Crecemia). Usamos tus respuestas, tu nombre y tu teléfono solo para preparar y hacer esta llamada. Puedes ejercer tus derechos escribiendo a info@crecemia.es. <a href="privacidad.html">Política de privacidad</a>.</p>' +
        '</form>';
    } else {
      var two = s.o.length >= 4 && s.o.every(function(o){ return o.t.length <= 26; });
      h += (cur === 0 ? '<p class="lt-sub" style="margin-top:12px">' + esc(test.titulo) + ' Responde 5 preguntas y te damos tu resultado al momento.</p>' : '') +
        '<h2 class="lt-q" id="lt-h">' + esc(s.q) + '</h2>' + (s.sub ? '<p class="lt-sub">' + esc(s.sub) + '</p>' : '') +
        '<div class="lt-opts' + (two ? ' two' : '') + '">' + s.o.map(function(o, i){
          var on = answers[s.id] && answers[s.id].t === o.t;
          return '<button type="button" data-opt="' + i + '" aria-pressed="' + !!on + '">' + esc(o.t) + '</button>'; }).join('') + '</div>' +
        (cur === 0 ? '<p class="or">o llámanos al <a href="tel:+34620762842"><b>620 76 28 42</b></a></p>' : '');
    }
    box.innerHTML = h;
    var hd = document.getElementById('lt-h'); if (hd && cur > 0){ hd.setAttribute('tabindex', '-1'); hd.focus({ preventScroll: true }); }
    if (cur > 0 && box.getBoundingClientRect().top < 0) box.scrollIntoView({ behavior: 'smooth', block: 'start' });
    wire();
  }

  function wire(){
    var back = box.querySelector('[data-back]'); if (back) back.onclick = function(){ cur = Math.max(0, cur - 1); render(); };
    var next = box.querySelector('[data-next]'); if (next) next.onclick = function(){ cur++; render(); };
    [].forEach.call(box.querySelectorAll('[data-opt]'), function(b){
      b.onclick = function(){ var s = steps[cur]; answers[s.id] = s.o[+b.getAttribute('data-opt')]; cur++; render(); };
    });
    [].forEach.call(box.querySelectorAll('.lt-chips'), function(g){
      [].forEach.call(g.querySelectorAll('button'), function(b){
        b.onclick = function(){
          [].forEach.call(g.querySelectorAll('button'), function(x){ x.setAttribute('aria-pressed', 'false'); });
          b.setAttribute('aria-pressed', 'true');
          if (g.getAttribute('data-group') === 'dia') dia = b.textContent; else franja = b.textContent;
        };
      });
    });
    var form = document.getElementById('lead');
    if (form){
      form.addEventListener('submit', submit);
      form.addEventListener('input', function(){ var er = document.getElementById('err'); if (er) er.hidden = true; });
    }
  }

  function resumen(){
    var parts = test.preguntas.map(function(p){ return answers[p.id] ? answers[p.id].t : '—'; });
    var r = computeResult();
    return '[' + KIND + '] ' + parts.join(' · ') + ' || Nivel: ' + r.level.t + ' (' + Math.round(r.ratio * 100) + '/100)' +
      ' || Recomendado: ' + recs.map(function(k){ return RECS[k].t; }).join(', ') +
      ' || Empezar: ' + (answers.cuando ? answers.cuando.t : '—') + ' || Inversión: ' + (answers.inversion ? answers.inversion.t : '—');
  }

  function submit(e){
    e.preventDefault();
    var form = e.target, err = document.getElementById('err');
    var name = form.nombre.value.trim(), biz = form.empresa.value.trim(), tel = form.telefono.value.replace(/[^0-9+]/g, '');
    if (!name || tel.replace(/\D/g, '').length < 9){ err.textContent = 'Pon tu nombre y un teléfono de al menos 9 cifras para poder llamarte.'; err.hidden = false; return; }
    err.hidden = true;
    var btn = document.getElementById('go'); btn.disabled = true; btn.textContent = 'Enviando…';
    var q = new URLSearchParams(location.search);
    var data = { tipo: 'Landing Google Ads · test', nombre: name, empresa: biz, contacto: tel, email: '', sitio: '',
      dia: dia || 'Sin elegir', franja: franja || 'Sin elegir', servicio: resumen(),
      pagina: location.pathname.split('/').pop(), url_trap: form.url_trap.value,
      utm: [q.get('utm_campaign'), q.get('utm_term'), q.get('gclid') ? 'gclid' : ''].filter(Boolean).join(' | ') };
    function go(){
      try { if (window.nexbiaConversion) window.nexbiaConversion('landing'); } catch(x) {}
      try { sessionStorage.setItem('crecemia-lead', name.split(' ')[0]); } catch(x) {}
      setTimeout(function(){ location.href = 'gracias.html'; }, 400);
    }
    function fail(){
      btn.disabled = false; btn.textContent = 'Reservar mi llamada gratis →';
      err.innerHTML = 'No se ha podido enviar. <a href="https://wa.me/34620762842?text=' + encodeURIComponent('Hola, soy ' + name + (biz ? ' (' + biz + ')' : '') + '. He hecho el test de la web y quiero la llamada gratis. Mi teléfono: ' + tel) + '" target="_blank" rel="noopener"><b>Escríbenos por WhatsApp →</b></a>';
      err.hidden = false;
    }
    fetch(FORM_URL, { method: 'POST', mode: 'no-cors', body: new URLSearchParams(data) }).then(go).catch(fail);
  }

  render();
})();
