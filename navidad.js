/* Campaña de Navidad de Crecemia: prueba gratis de 15 días + animaciones.
   Se apaga sola a partir del 7 de enero de 2027. */
(function () {
  var FIN = new Date(2027, 0, 7, 0, 0, 0);
  if (new Date() >= FIN) return;

  var WA = 'https://wa.me/34656354855?text=' + encodeURIComponent('Hola, quiero la prueba gratis de Navidad de 15 días para mi negocio');
  var esInicio = /^\/(index\.html)?$/.test(location.pathname);
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  function ev(n) { try { if (typeof window.clarity === 'function') window.clarity('event', n); } catch (e) {} }

  var css = '' +
    '.xm-bar{position:relative;z-index:60;background:linear-gradient(90deg,#7A1E2C,#B3263A 50%,#7A1E2C);color:#fff;font:600 15px/1.35 Inter,system-ui,sans-serif;text-align:center;padding:12px 44px 14px;overflow:hidden}' +
    '.xm-bar a{color:#fff;font-weight:800;text-decoration:underline;text-underline-offset:3px;white-space:nowrap}' +
    '.xm-bar b{font-weight:800}' +
    '.xm-x{position:absolute;right:8px;top:50%;transform:translateY(-50%);width:36px;height:36px;border:0;border-radius:50%;background:rgba(255,255,255,.15);color:#fff;font-size:20px;line-height:1;cursor:pointer}' +
    '.xm-lights{position:absolute;left:0;right:0;bottom:0;height:6px;display:flex;justify-content:space-around;pointer-events:none}' +
    '.xm-lights i{width:7px;height:7px;border-radius:50%;margin-top:-1px;animation:xmTw 1.6s infinite ease-in-out}' +
    '.xm-lights i:nth-child(4n+1){background:#FFD54F;animation-delay:0s}.xm-lights i:nth-child(4n+2){background:#81E6A8;animation-delay:.4s}.xm-lights i:nth-child(4n+3){background:#7CC6FF;animation-delay:.8s}.xm-lights i:nth-child(4n){background:#FF8A9B;animation-delay:1.2s}' +
    '@keyframes xmTw{0%,100%{opacity:.35;transform:scale(.8)}50%{opacity:1;transform:scale(1.15);box-shadow:0 0 8px currentColor}}' +
    '#xm-snow{position:fixed;inset:0;pointer-events:none;z-index:40}' +
    '.xm-promo{max-width:880px;margin:0 auto 30px;padding:0 16px}' +
    '.xm-card{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);gap:22px;align-items:center;background:linear-gradient(135deg,#7A1E2C,#B3263A);color:#fff;border-radius:24px;padding:26px 28px;box-shadow:0 24px 60px -28px rgba(122,30,44,.7);overflow:hidden;text-align:left}' +
    '.xm-card:before{content:"";position:absolute;inset:0;background:radial-gradient(circle at 85% 20%,rgba(255,255,255,.18),transparent 45%);pointer-events:none}' +
    '.xm-gift{width:86px;height:86px;animation:xmB 2.4s infinite ease-in-out}' +
    '@keyframes xmB{0%,100%{transform:translateY(0) rotate(-3deg)}50%{transform:translateY(-6px) rotate(3deg)}}' +
    '.xm-card h2{margin:0 0 6px;font:800 clamp(1.35rem,3vw,1.8rem)/1.15 Inter,system-ui,sans-serif;color:#fff}' +
    '.xm-card p{margin:0 0 14px;color:#FFE3E7;font:500 1rem/1.5 Inter,system-ui,sans-serif}' +
    '.xm-card ul{list-style:none;margin:0 0 16px;padding:0;display:flex;flex-wrap:wrap;gap:8px 16px;font:600 .92rem Inter,system-ui,sans-serif}' +
    '.xm-card li:before{content:"✓ ";color:#FFD54F;font-weight:800}' +
    '.xm-ctas{display:flex;flex-wrap:wrap;gap:10px;align-items:center}' +
    '.xm-btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 22px;border-radius:999px;background:#fff;color:#7A1E2C;font:800 1rem Inter,system-ui,sans-serif;text-decoration:none;box-shadow:0 10px 24px rgba(0,0,0,.2)}' +
    '.xm-btn:hover{transform:translateY(-1px)}' +
    '.xm-alt{color:#fff;font:700 .95rem Inter,system-ui,sans-serif}' +
    '.xm-small{display:block;margin-top:10px;font:500 .78rem Inter,system-ui,sans-serif;color:#FFC9D1}' +
    '@media (max-width:640px){.xm-bar{font-size:13.5px;padding:10px 40px 12px}.xm-card{grid-template-columns:1fr;text-align:center;padding:22px 18px}.xm-gift{margin:0 auto;width:72px;height:72px}.xm-card ul,.xm-ctas{justify-content:center}}' +
    '@media (prefers-reduced-motion:reduce){.xm-lights i,.xm-gift{animation:none}}';
  var st = document.createElement('style'); st.textContent = css; document.head.appendChild(st);

  var GIFT = '<svg class="xm-gift" viewBox="0 0 64 64" aria-hidden="true"><rect x="8" y="26" width="48" height="32" rx="4" fill="#fff"/><rect x="5" y="18" width="54" height="11" rx="3" fill="#FFE3E7"/><rect x="28" y="18" width="8" height="40" fill="#FFD54F"/><path d="M32 18c-4-9-15-10-15-3 0 4 7 4 15 3zm0 0c4-9 15-10 15-3 0 4-7 4-15 3z" fill="#FFD54F"/></svg>';

  function bar() {
    try { if (sessionStorage.getItem('xm-cerrado') === '1') return; } catch (e) {}
    var b = document.createElement('div');
    b.className = 'xm-bar'; b.setAttribute('role', 'region'); b.setAttribute('aria-label', 'Oferta de Navidad');
    b.innerHTML = '🎄 <b>Regalo de Navidad:</b> tu asistente de IA configurado para tu negocio, <b>15 días gratis</b>. ' +
      '<a href="' + (esInicio ? '#xm-oferta' : WA) + '"' + (esInicio ? '' : ' target="_blank" rel="noopener"') + '>Lo quiero</a>' +
      '<button type="button" class="xm-x" aria-label="Cerrar aviso">×</button><span class="xm-lights" aria-hidden="true">' + new Array(25).join('<i></i>') + '</span>';
    document.body.insertBefore(b, document.body.firstChild);
    b.querySelector('a').addEventListener('click', function () { ev('navidad-barra'); });
    b.querySelector('.xm-x').addEventListener('click', function () { b.remove(); try { sessionStorage.setItem('xm-cerrado', '1'); } catch (e) {} });
  }

  function promo() {
    if (!esInicio) return;
    var form = document.getElementById('hvForm');
    if (!form) return;
    var after = (form.nextElementSibling && form.nextElementSibling.classList.contains('hero-wa')) ? form.nextElementSibling : form;
    var s = document.createElement('section');
    s.className = 'xm-promo'; s.id = 'xm-oferta'; s.setAttribute('aria-labelledby', 'xm-t');
    s.innerHTML = '<div class="xm-card">' + GIFT + '<div>' +
      '<h2 id="xm-t">Por Navidad, prueba la IA en tu negocio 15 días gratis</h2>' +
      '<p>Te dejamos un asistente de IA ya configurado con la información de tu empresa: atiende WhatsApp o llamadas, responde dudas y apunta citas. Lo pruebas con tus clientes reales y decides después.</p>' +
      '<ul><li>Configurado por nosotros</li><li>15 días sin pagar nada</li><li>Sin compromiso</li></ul>' +
      '<div class="xm-ctas"><a class="xm-btn" href="' + WA + '" target="_blank" rel="noopener">🎁 Quiero mi prueba gratis</a>' +
      '<a class="xm-alt" href="#hvForm">o pide que te llamemos</a></div>' +
      '<small class="xm-small">Plazas limitadas. Válido para solicitudes hasta el 6 de enero de 2027.</small>' +
      '</div></div>';
    after.insertAdjacentElement('afterend', s);
    s.querySelector('.xm-btn').addEventListener('click', function () { ev('navidad-prueba'); });
  }

  function snow() {
    if (reduce) return;
    var c = document.createElement('canvas'); c.id = 'xm-snow'; c.setAttribute('aria-hidden', 'true');
    document.body.appendChild(c);
    var x = c.getContext('2d'), W, H, dpr = Math.min(2, window.devicePixelRatio || 1), F = [];
    function size() { W = innerWidth; H = innerHeight; c.width = W * dpr; c.height = H * dpr; x.setTransform(dpr, 0, 0, dpr, 0, 0); }
    size(); addEventListener('resize', size);
    var n = W < 700 ? 28 : 55;
    for (var i = 0; i < n; i++) F.push({ x: Math.random() * W, y: Math.random() * H, r: 1 + Math.random() * 2.6, s: .3 + Math.random() * .8, d: Math.random() * 6.28 });
    var run = true, stopAt = Date.now() + 45000; // nieva 45 s y para, para no molestar
    document.addEventListener('visibilitychange', function () { run = !document.hidden; if (run) requestAnimationFrame(t); });
    function t() {
      if (!run) return;
      x.clearRect(0, 0, W, H);
      var fading = Date.now() > stopAt, alive = 0;
      for (var i = 0; i < F.length; i++) {
        var f = F[i]; f.y += f.s; f.d += .01; f.x += Math.sin(f.d) * .35;
        if (f.y > H + 5) { if (fading) continue; f.y = -5; f.x = Math.random() * W; }
        alive++;
        x.beginPath(); x.arc(f.x, f.y, f.r, 0, 6.28); x.fillStyle = 'rgba(200,190,240,.75)'; x.fill();
      }
      if (fading && !alive) { c.remove(); return; }
      requestAnimationFrame(t);
    }
    requestAnimationFrame(t);
  }

  function go() { bar(); promo(); snow(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
})();
