# Generador del sitio Brujxs — bilingüe ES/EN, multi-tab.
# Editar aquí y correr: python3 build.py  (escribe index/manifiesto/manada/rituales/merch/boletos.html)
import html as H

def b(es, en):
    return f'<span class="es">{es}</span><span class="en">{en}</span>'

DEFS = '''<svg width="0" height="0" aria-hidden="true"><defs>
  <radialGradient id="moon" cx="38%" cy="35%">
    <stop offset="0%" stop-color="#ffffff"/><stop offset="55%" stop-color="#e8e6f5"/><stop offset="100%" stop-color="#b9b0e0"/>
  </radialGradient>
  <radialGradient id="moonshade" cx="30%" cy="28%">
    <stop offset="62%" stop-color="#1d0e2c" stop-opacity="0"/><stop offset="100%" stop-color="#1d0e2c" stop-opacity=".30"/>
  </radialGradient>
  <radialGradient id="fireglow" cx="50%" cy="60%">
    <stop offset="0%" stop-color="#e24d8b" stop-opacity=".5"/><stop offset="45%" stop-color="#9887ef" stop-opacity=".22"/><stop offset="100%" stop-color="#9887ef" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="sun" cx="50%" cy="100%">
    <stop offset="0%" stop-color="#ffe9c4"/><stop offset="60%" stop-color="#f5a35c"/><stop offset="100%" stop-color="#d9754a" stop-opacity="0"/>
  </radialGradient>
</defs></svg>'''

TABS = [
    ("inicio.html", "Inicio", "Home"),
    ("rituales.html", "Rituales", "Rituals"),
    ("manifiesto.html", "Manifiesto", "Manifesto"),
    ("manada.html", "El equipo", "The team"),
    ("radio.html", "Radio", "Radio"),
    ("merch.html", "Merch", "Merch"),
    ("boletos.html", "Boletos", "Tickets"),
]

def nav(active):
    cur = ' aria-current="page"'
    links = "".join(
        f'<a href="{href}"{cur if href == active else ""}>{b(es, en)}</a>'
        for href, es, en in TABS
    )
    return f'''<nav class="tabs">
  <div class="brand-col">
    <a class="brand" href="inicio.html" aria-label="Brujxs Collective"><img src="logo.png" alt=""></a>
    <button class="lang-btn nav-lang" onclick="bxToggle()" aria-label="Switch language">ES / EN</button>
  </div>
  {links}
</nav>'''

FOOTER = f'''<footer>
  <svg class="dawn" viewBox="0 0 1440 300" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    <circle cx="720" cy="300" r="190" fill="url(#sun)"/>
    <path d="M0 300 L0 250 L50 190 L100 252 L145 210 L190 254 L245 185 L300 252 L350 215 L400 255 L455 190 L510 253 L560 214 L610 255 L665 188 L720 252 L775 212 L830 254 L885 186 L940 252 L990 215 L1040 255 L1095 190 L1150 253 L1200 212 L1250 254 L1305 188 L1360 250 L1440 230 L1440 300 Z" fill="#3a1a28" opacity=".85"/>
    <text x="720" y="120" text-anchor="middle" fill="#3a1a28" font-family="Michroma" font-size="13" letter-spacing="6">EL FUEGO SE APAGA AL AMANECER</text>
  </svg>
  <div style="background:#d98a55">
    <div class="foot-in">
      <a class="ig" href="https://www.instagram.com/brujxsc/">@brujxsc</a>
      <p>{b("Brujxs Collective — colectivo independiente, sin patrocinios. Boletos e info únicamente por nuestro Instagram oficial.",
           "Brujxs Collective — independent collective, no sponsors. Tickets and info only through our official Instagram.")}</p>
    </div>
  </div>
</footer>'''

PJAX = """<script id="bx-pjax">
(function () {
  if (window === window.top) {
    var pg = location.pathname.split("/").pop() || "inicio.html";
    location.replace("index.html?p=" + encodeURIComponent(pg) + location.hash);
    return;
  }
  function runScripts(root) {
    (root.tagName === "SCRIPT" ? [root] : Array.from(root.querySelectorAll ? root.querySelectorAll("script") : [])).forEach(function (old) {
      if (old.id === "bx-pjax") { old.remove(); return; }
      var s = document.createElement("script");
      if (old.src) { s.src = old.src; } else { s.textContent = "(function(){\\n" + old.textContent + "\\n})();"; }
      old.replaceWith(s);
    });
  }
  function swapTo(html, url, push) {
    var doc = new DOMParser().parseFromString(html, "text/html");
    document.title = doc.title;
    var dock = document.querySelector(".mix-dock");
    var incoming = doc.querySelector(".mix-dock"); if (incoming) incoming.remove();
    Array.from(document.body.children).forEach(function (el) { if (el !== dock) el.remove(); });
    var added = [];
    Array.from(doc.body.children).forEach(function (el) {
      var node = document.importNode(el, true);
      document.body.insertBefore(node, dock);
      added.push(node);
    });
    added.forEach(runScripts);
    window.scrollTo(0, 0);
    if (push) history.pushState({ bx: 1 }, "", url);
  }
  function load(url, push) {
    fetch(url).then(function (r) { return r.ok ? r.text() : Promise.reject(); })
      .then(function (html) { swapTo(html, url, push); })
      .catch(function () { location.href = url; });
  }
  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button !== 0) return;
    var a = e.target.closest ? e.target.closest("a") : null;
    if (!a || a.target || a.hasAttribute("download")) return;
    var href = a.getAttribute("href") || "";
    if (href.charAt(0) === "#") return;
    if (a.hostname !== location.hostname) { a.target = "_blank"; a.rel = "noopener"; return; }
    if (!/(\\.html$|\\/$)/.test(a.pathname)) return;
    e.preventDefault();
    load(a.href, true);
  });
  window.addEventListener("popstate", function () { load(location.href, false); });
  history.replaceState({ bx: 1 }, "", location.href);
})();

  (function(){
    if(window.__bxLb) return; window.__bxLb=true;
    var ov=document.createElement('div'); ov.id='bx-lb';
    ov.innerHTML='<img alt="">';
    document.body.appendChild(ov);
    var im=ov.querySelector('img');
    document.addEventListener('click',function(e){
      var img=e.target.closest('.ph img, .gal img');
      if(img){ im.src=img.src; ov.classList.add('open'); document.body.style.overflow='hidden'; return; }
      if(e.target===ov||e.target===im){ ov.classList.remove('open'); im.src=''; document.body.style.overflow=''; }
    });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape'){ ov.classList.remove('open'); document.body.style.overflow=''; } });
  })();
  (function(){
    if(window.__bxMb) return; window.__bxMb=true;
    var mb=document.createElement('div'); mb.id='bx-mb';
    document.body.appendChild(mb);
    function close(){ mb.classList.remove('open'); mb.innerHTML=''; document.body.style.overflow=''; }
    document.addEventListener('click',function(e){
      var mem=e.target.closest('.member');
      if(mem && !e.target.closest('a')){
        var pic=mem.querySelector('img.pic'), mi=mem.querySelector('.mi');
        mb.innerHTML='<div class="mb-card">'+(pic?'<img src="'+pic.getAttribute('src')+'" alt="">':'')+(mi?mi.outerHTML:'')+'</div>';
        mb.classList.add('open'); document.body.style.overflow='hidden';
        return;
      }
      if(e.target===mb) close();
    });
    document.addEventListener('keydown',function(e){ if(e.key==='Escape') close(); });
  })();
</script>"""

MIXDOCK = ""

ORG_JSONLD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"PerformingGroup",
"name":"Brujxs Collective",
"description":"Brujxs Collective es un colectivo de DJs y organizador de eventos de m\u00fasica electr\u00f3nica en Cuernavaca, Morelos. Lo integran talentos de la escena local y organiza fiestas, raves y eventos privados.",
"genre":["Techno","Tech House","Psytrance"],
"areaServed":["Cuernavaca","Morelos","Ciudad de M\u00e9xico"],
"url":"https://brujxs.netlify.app/",
"sameAs":["https://www.instagram.com/brujxsc/","https://www.mixcloud.com/josearkaos/"]}
</script>"""

EVENT_JSONLD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"MusicEvent",
"name":"Electronic Woods",
"description":"Electronic Woods es una fiesta de m\u00fasica electr\u00f3nica de Brujxs Collective: rave en el bosque cerca de Cuernavaca, Morelos, del atardecer al amanecer, con dos escenarios, fuego ritual, performers y arte UV. La ubicaci\u00f3n exacta se comparte con el boleto.",
"startDate":"2027-02-20T17:00:00-06:00",
"endDate":"2027-02-21T12:00:00-06:00",
"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
"eventStatus":"https://schema.org/EventScheduled",
"location":{"@type":"Place","name":"Bosque \u2014 ubicaci\u00f3n con boleto","address":{"@type":"PostalAddress","addressLocality":"Cuernavaca","addressRegion":"Morelos","addressCountry":"MX"}},
"organizer":{"@type":"PerformingGroup","name":"Brujxs Collective","url":"https://brujxs.netlify.app/"},
"performer":{"@type":"PerformingGroup","name":"Brujxs Collective"},
"offers":[{"@type":"Offer","name":"Preventa","price":"150","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://brujxs.netlify.app/boletos.html"},
{"@type":"Offer","name":"Puerta","price":"200","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://brujxs.netlify.app/boletos.html"}]}
</script>"""

def fix_ext(html):
    return html.replace('<a class="lk" href="https://', '<a class="lk" target="_blank" rel="noopener" href="https://').replace('<a class="col-cta" href="https://', '<a class="col-cta" target="_blank" rel="noopener" href="https://')

def page(fname, title_es, title_en, desc, body):
    return f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title_es}</title>
<meta name="description" content="{H.escape(desc)}">
<meta property="og:site_name" content="Brujxs Collective">
<meta property="og:title" content="{H.escape(title_es)}">
<meta property="og:description" content="{H.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:image" content="https://brujxs.netlify.app/logo.png">
<meta name="twitter:card" content="summary_large_image">
{ORG_JSONLD}
{EVENT_JSONLD if fname in ("inicio.html", "boletos.html") else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Michroma&family=Space+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<script>
document.documentElement.lang = localStorage.getItem('bx-lang') || 'es';
function bxToggle() {{
  var n = document.documentElement.lang === 'es' ? 'en' : 'es';
  document.documentElement.lang = n;
  try {{ localStorage.setItem('bx-lang', n); }} catch (e) {{}}
}}
</script>
</head>
<body>
{nav(fname)}
{DEFS}
{fix_ext(body)}
{FOOTER}
{PJAX}
</body>
</html>'''

# ============================================================ LANDING
HERO_SKY = '''<svg class="sky" viewBox="0 0 1440 900" preserveAspectRatio="xMidYMax slice" aria-hidden="true">
    <g fill="#efeff4">
      <circle class="st" cx="120" cy="90" r="1.4"/><circle class="st" style="animation-delay:1s" cx="310" cy="150" r="1"/>
      <circle class="st" style="animation-delay:2s" cx="520" cy="70" r="1.6"/><circle class="st" style="animation-delay:.5s" cx="700" cy="180" r="1"/>
      <circle class="st" style="animation-delay:1.6s" cx="860" cy="60" r="1.3"/><circle class="st" style="animation-delay:2.4s" cx="240" cy="260" r="1"/>
      <circle class="st" style="animation-delay:.9s" cx="430" cy="310" r="1.2"/><circle class="st" style="animation-delay:3s" cx="640" cy="280" r="1"/>
      <circle class="st" style="animation-delay:1.3s" cx="90" cy="420" r="1.1"/><circle class="st" style="animation-delay:2.8s" cx="380" cy="470" r="1"/>
      <circle class="st" style="animation-delay:.2s" cx="960" cy="320" r="1.2"/><circle class="st" style="animation-delay:1.9s" cx="1350" cy="110" r="1.4"/>
      <circle class="st" style="animation-delay:2.2s" cx="1180" cy="90" r="1"/><circle class="st" style="animation-delay:.7s" cx="1400" cy="330" r="1"/>
      <circle class="st" style="animation-delay:1.1s" cx="1060" cy="150" r="1.1"/><circle class="st" style="animation-delay:3.4s" cx="780" cy="90" r="1"/>
      <circle class="st" style="animation-delay:2.6s" cx="170" cy="180" r="1"/><circle class="st" style="animation-delay:.4s" cx="1240" cy="260" r="1.2"/>
    </g>
    <g class="moong" transform="translate(1080,250)">
      <circle r="185" fill="#efeff4" opacity=".035"/>
      <circle r="148" fill="#efeff4" opacity=".05"/>
      <circle r="115" fill="#c9bcff" opacity=".09"/>
      <circle r="90" fill="url(#moon)"/>
      <!-- cráteres -->
      <g fill="#b9b0e0" opacity=".5">
        <circle cx="-32" cy="-16" r="12"/>
        <circle cx="16" cy="-40" r="7"/>
        <circle cx="36" cy="12" r="14"/>
        <circle cx="-6" cy="38" r="8"/>
        <circle cx="-48" cy="24" r="5"/>
        <circle cx="54" cy="-22" r="4"/>
        <circle cx="8" cy="4" r="5" opacity=".7"/>
      </g>
      <!-- sombra suave del borde -->
      <circle r="90" fill="url(#moonshade)"/>
      <!-- anillo-sigilo fino -->
      <circle r="106" fill="none" stroke="#efeff4" stroke-width="1" opacity=".3"/>
      <line x1="0" y1="-118" x2="0" y2="-96" stroke="#efeff4" stroke-width="1.4" opacity=".5"/>
      <circle cy="-107" r="2" fill="#efeff4" opacity=".6"/>
      <g class="witch" fill="#0d0820" stroke="#0d0820" transform="translate(-34,-6) scale(1.15)">
        <line x1="-38" y1="16" x2="40" y2="-4" stroke-width="3" stroke-linecap="round"/>
        <line x1="-38" y1="16" x2="-52" y2="8" stroke-width="2"/>
        <line x1="-38" y1="16" x2="-54" y2="16" stroke-width="2"/>
        <line x1="-38" y1="16" x2="-52" y2="24" stroke-width="2"/>
        <path d="M-10 12 Q-18 2 -8 -10 Q0 -16 6 -12 Q2 -4 4 2 Q14 -2 26 2 Q14 8 4 8 Q-2 12 -10 12 Z" stroke="none"/>
        <circle cx="9" cy="-16" r="4.5" stroke="none"/>
        <path d="M2 -18 L18 -22 L10 -34 Z" stroke="none"/>
        <line x1="0" y1="-17" x2="20" y2="-21" stroke-width="2" stroke-linecap="round"/>
      </g>
    </g>
    <ellipse cx="400" cy="760" rx="480" ry="60" fill="#9887ef" opacity=".06"/>
    <ellipse cx="1000" cy="800" rx="520" ry="70" fill="#338ced" opacity=".05"/>
    <path d="M0 900 L0 780 L40 700 L80 780 L110 720 L150 790 L190 690 L230 785 L270 730 L300 790 L340 680 L385 785 L420 735 L455 790 L500 700 L545 788 L580 740 L615 790 L660 695 L705 786 L740 730 L775 790 L820 685 L865 786 L900 738 L935 790 L980 700 L1025 788 L1060 735 L1095 790 L1140 690 L1185 786 L1220 730 L1255 790 L1300 695 L1345 788 L1380 740 L1440 780 L1440 900 Z" fill="#120b26" opacity=".85"/>
    <path d="M0 900 L0 840 L60 740 L120 845 L170 770 L220 850 L280 735 L340 848 L395 780 L450 852 L510 745 L570 850 L625 785 L680 853 L740 740 L800 850 L855 780 L910 852 L970 748 L1030 851 L1085 782 L1140 853 L1200 742 L1260 850 L1315 785 L1370 852 L1440 800 L1440 900 Z" fill="#0a0618"/>
  </svg>'''

landing = f'''<header class="hero">
  <img class="hero-bg" src="woods-pano.jpg" alt="" aria-hidden="true">
  {HERO_SKY}
  <canvas id="aq" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none" aria-hidden="true"></canvas>
  <div class="hero-in">
    <p class="kicker">{b("Colectivo de DJs y música electrónica — Cuernavaca · Tepoztlán · México",
                         "DJ collective & electronic music — Cuernavaca · Tepoztlán · Mexico")}</p>
    <h1 class="logo-h"><img src="logo.png" alt="BRUJXS COLLECTIVE" width="2170" height="725"></h1>
    <p class="tagline">Rituals for a new generation</p>
    <div class="next-strip">
      <span class="lbl">{b("Próximo ritual", "Next ritual")}</span>
      <span class="ev"><b>Electronic Woods</b> — {b("20 feb · en el bosque", "Feb 20 · in the forest")}</span>
      <a href="boletos.html">{b("Boletos", "Tickets")}</a>
    </div>
  </div>
</header>

<section id="vision">
  <div class="in">
    <h2>{b("El aquelarre", "The coven")}</h2>
    <p class="lead">{b("Somos un colectivo independiente de DJs y eventos de música electrónica: dancers y artistas visuales del norte de Morelos. Sin patrocinios, sin marcas: cada ritual se levanta con las manos del equipo, del atardecer al amanecer, y la pista cuida a la pista.",
                       "We are an independent collective of DJs, dancers and visual artists from northern Morelos, Mexico. No sponsors, no brands: every ritual is raised by the team's own hands, from sunset to sunrise, and the dancefloor takes care of the dancefloor.")}</p>
    <p class="mantra">{b("Manada · Fuego · Bosque · Música · Presencia",
                         "Pack · Fire · Forest · Music · Presence")}</p>
  </div>
</section>

<section id="doors" style="padding-top:0">
  <div class="in">
    <div class="doors">
      <a class="door" href="manifiesto.html"><b>{b("Manifiesto","Manifesto")}</b><span>{b("Metas, visión y el Decreto del Bosque","Goals, vision & the Forest Decree")}</span></a>
      <a class="door" href="manada.html"><b>{b("El equipo","The team")}</b><span>{b("DJs, performers y quién hace qué","DJs, performers & who does what")}</span></a>
      <a class="door" href="rituales.html"><b>{b("Rituales","Rituals")}</b><span>{b("Las fiestas: pasadas y por venir, con archivo visual","The parties: past & upcoming, with photo archive")}</span></a>
      <a class="door" href="merch.html"><b>Merch</b><span>{b("La Brujxs Collection — ropa para almas libres","The Brujxs Collection — clothing for free souls")}</span></a>
      <a class="door" href="boletos.html"><b>{b("Boletos","Tickets")}</b><span>Electronic Woods — {b("20 feb","Feb 20")}</span></a>
    </div>
  </div>
</section>
'''

# El aquelarre animado del landing: fogata + manada bailando + chispas (canvas)
ANIM_JS = r'''<script>
(function () {
  var c = document.getElementById('aq');
  if (!c || !c.getContext) return;
  var x = c.getContext('2d'), W = 0, H = 0, raf = 0;
  var rm = window.matchMedia ? matchMedia('(prefers-reduced-motion: reduce)') : { matches: false };

  function size() {
    var dpr = Math.min(2, window.devicePixelRatio || 1);
    W = c.clientWidth; H = c.clientHeight;
    c.width = W * dpr; c.height = H * dpr;
    x.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  size(); addEventListener('resize', function () { size(); if (rm.matches) frame(4200); });

  var N = 9, dancers = [], sparks = [], i;
  for (i = 0; i < N; i++) dancers.push({
    a: (i / N) * Math.PI * 2 + Math.random() * 0.4,
    ph: Math.random() * 6.28,
    r0: 0.92 + Math.random() * 0.3,
    sw: (Math.random() < 0.5 ? -1 : 1) * (0.25 + Math.random() * 0.35)
  });
  for (i = 0; i < 16; i++) sparks.push({ seed: Math.random() * 10, sp: 0.5 + Math.random() * 0.9, col: ['#e24d8b', '#9887ef', '#ffe3c2'][i % 3] });

  function scene() {
    var s = Math.max(0.5, Math.min(1.15, W / 1440));
    return { s: s, fx: W * 0.72, fy: H * 0.84, rx: 150 * s, ry: 36 * s };
  }

  function flame(S, t, w, h, col, alpha, ph) {
    var k = 1 + 0.09 * Math.sin(t * 7 + ph) + 0.05 * Math.sin(t * 13 + ph * 2);
    var sk = 0.12 * Math.sin(t * 5 + ph);
    x.save(); x.translate(S.fx, S.fy); x.transform(1, 0, sk, 1, 0, 0); x.scale(1, k);
    x.globalAlpha = alpha; x.fillStyle = col; x.beginPath();
    x.moveTo(0, 0);
    x.bezierCurveTo(-w, -h * 0.28, -w * 0.55, -h * 0.62, 0, -h);
    x.bezierCurveTo(w * 0.55, -h * 0.62, w, -h * 0.28, 0, 0);
    x.fill(); x.restore(); x.globalAlpha = 1;
  }

  function drawDancer(d, S, t) {
    var ang = d.a + Math.sin(t * d.sw) * 0.35;
    var px = S.fx + Math.cos(ang) * S.rx * d.r0;
    var py = S.fy + Math.sin(ang) * S.ry * d.r0;
    var depth = (Math.sin(ang) + 1) / 2;
    var sc = S.s * (0.72 + 0.5 * depth);
    var bob = Math.sin(t * 2.1 + d.ph) * 3 * sc;
    var arm = Math.sin(t * 2.1 + d.ph);
    var step = Math.sin(t * 2.1 + d.ph + 1.3) * 3;
    x.save(); x.translate(px, py + bob); x.scale(sc, sc);
    x.strokeStyle = x.fillStyle = '#07040f'; x.lineCap = 'round';
    x.lineWidth = 3;
    x.beginPath(); x.moveTo(0, -14); x.lineTo(-4 + step * 0.5, 0); x.moveTo(0, -14); x.lineTo(4 + step * 0.5, 0); x.stroke();
    x.lineWidth = 6;
    x.beginPath(); x.moveTo(0, -13); x.lineTo(0, -26); x.stroke();
    x.lineWidth = 2.6;
    x.beginPath(); x.moveTo(0, -23); x.quadraticCurveTo(-8, -27, -11, -33 - arm * 5); x.stroke();
    x.beginPath(); x.moveTo(0, -23); x.quadraticCurveTo(8, -27, 11, -33 + arm * 5); x.stroke();
    x.beginPath(); x.arc(0, -31.5, 4.4, 0, 6.3); x.fill();
    x.restore();
    return Math.sin(ang);
  }

  function frame(now) {
    var t = now / 1000, S = scene(), j;
    x.clearRect(0, 0, W, H);

    var g = x.createRadialGradient(S.fx, S.fy - 22 * S.s, 0, S.fx, S.fy - 22 * S.s, 240 * S.s);
    g.addColorStop(0, 'rgba(226,77,139,0.30)');
    g.addColorStop(0.45, 'rgba(152,135,239,0.15)');
    g.addColorStop(1, 'rgba(152,135,239,0)');
    x.fillStyle = g;
    x.beginPath(); x.ellipse(S.fx, S.fy - 16 * S.s, 250 * S.s, 155 * S.s, 0, 0, 6.3); x.fill();

    var order = dancers.map(function (d) {
      return { d: d, z: Math.sin(d.a + Math.sin(t * d.sw) * 0.35) };
    }).sort(function (a, b) { return a.z - b.z; });

    for (j = 0; j < order.length; j++) if (order[j].z < 0) drawDancer(order[j].d, S, t);

    flame(S, t, 34 * S.s, 96 * S.s, '#9887ef', 0.5, 0);
    flame(S, t, 22 * S.s, 70 * S.s, '#e24d8b', 0.8, 2);
    flame(S, t, 11 * S.s, 42 * S.s, '#ffe3c2', 1, 4);

    x.strokeStyle = '#0a0618'; x.lineWidth = 6 * S.s; x.lineCap = 'round';
    x.beginPath(); x.moveTo(S.fx - 26 * S.s, S.fy + 2 * S.s); x.lineTo(S.fx + 18 * S.s, S.fy + 8 * S.s); x.stroke();
    x.beginPath(); x.moveTo(S.fx - 18 * S.s, S.fy + 8 * S.s); x.lineTo(S.fx + 26 * S.s, S.fy + 2 * S.s); x.stroke();

    for (j = 0; j < sparks.length; j++) {
      var p = sparks[j];
      var life = (t * 0.14 * p.sp + p.seed) % 1;
      var sy = S.fy - 30 * S.s - life * 170 * S.s;
      var sx = S.fx + Math.sin(life * 9 + p.seed * 7) * 16 * S.s;
      x.globalAlpha = Math.max(0, 0.9 * (1 - life));
      x.fillStyle = p.col;
      x.beginPath(); x.arc(sx, sy, 1.7 * S.s * (1 - life * 0.5) + 0.4, 0, 6.3); x.fill();
    }
    x.globalAlpha = 1;

    for (j = 0; j < order.length; j++) if (order[j].z >= 0) drawDancer(order[j].d, S, t);

    if (!rm.matches) raf = requestAnimationFrame(frame);
  }

  function go() {
    cancelAnimationFrame(raf);
    if (rm.matches) frame(4200);
    else raf = requestAnimationFrame(frame);
  }
  if (rm.addEventListener) rm.addEventListener('change', go);
  go();
})();
</script>'''
landing = landing + "\n" + ANIM_JS

# ============================================================ MANIFIESTO
manifiesto = f'''<div class="page-head">
  <h1>{b("Manifiesto", "Manifesto")}</h1>
  <p class="lead">{b("Por qué existimos, hacia dónde vamos y las reglas del bosque.",
                     "Why we exist, where we are going, and the rules of the forest.")}</p>
</div>

<section id="metas">
  <div class="in">
    <h2>{b("Metas y visión", "Goals & vision")}</h2>
    <p class="lead">{b("Creemos que una fiesta puede ser un ritual: un espacio que la misma comunidad levanta, cuida y desarma sin dejar rastro. Nuestra visión es una escena electrónica independiente en el norte de Morelos — del atardecer al amanecer, con el bosque como templo y la música como hechizo.",
                       "We believe a party can be a ritual: a space the community itself raises, protects and takes down without a trace. Our vision is an independent electronic scene in northern Morelos — from sunset to sunrise, with the forest as temple and music as the spell.")}</p>
    <ol class="decree">
      <li><b>{b("Independencia","Independence")}</b><p>{b("Sin patrocinios ni marcas. Cada ritual se financia con la pista y se levanta con las manos del equipo.","No sponsors, no brands. Every ritual is funded by the dancefloor and raised by the team's own hands.")}</p></li>
      <li><b>{b("Arte local","Local art")}</b><p>{b("DJs, performers, mapping y arte UV de la región. El escenario es del equipo, no de un cartel de bookings.","Local DJs, performers, mapping and UV art. The stage belongs to the team, not to a booking cartel.")}</p></li>
      <li><b>{b("Pista segura","A safe dancefloor")}</b><p>{b("Todos cuidamos de todos. La fiesta sólo funciona si cada quien llega y regresa completo.","Everyone takes care of everyone. The party only works if each of us arrives and returns whole.")}</p></li>
      <li><b>{b("Del atardecer al amanecer","From sunset to sunrise")}</b><p>{b("El fuego se enciende con el sol que cae y se apaga con el que sale. El ciclo completo es el ritual.","The fire is lit as the sun goes down and put out as it rises. The full cycle is the ritual.")}</p></li>
    </ol>
  </div>
</section>

<section id="decreto" style="padding-top:20px">
  <div class="in">
    <h2>{b("El Decreto del Bosque", "The Forest Decree")}</h2>
    <p class="lead">{b("Se lee en la entrada de cada ritual, se vive en la pista.",
                       "Read at the entrance of every ritual, lived on the dancefloor.")}</p>
    <ol class="decree">
      <li><b>{b("Cuida al equipo","Protect the team")}</b><p>{b("Todos cuidamos de todos. Si ves a alguien mal, no es problema de alguien más: es tuyo.","Everyone takes care of everyone. If you see someone struggling, it is not someone else's problem: it is yours.")}</p></li>
      <li><b>{b("Inclusión radical","Radical inclusion")}</b><p>{b("No hay lista VIP en el bosque. Quien llega con respeto, pertenece.","There is no VIP list in the forest. Whoever arrives with respect, belongs.")}</p></li>
      <li><b>{b("No dejes rastro","Leave no trace")}</b><p>{b("El bosque nos presta la pista. Lo que entra contigo, sale contigo.","The forest lends us the dancefloor. What comes in with you, leaves with you.")}</p></li>
      <li><b>{b("Expresión radical","Radical expression")}</b><p>{b("Baila, píntate, brilla. Nadie vino a juzgar.","Dance, paint yourself, glow. Nobody came to judge.")}</p></li>
      <li><b>{b("Consentimiento siempre","Consent, always")}</b><p>{b("Pregunta antes. Un no es un no, en la pista y fuera de ella.","Ask first. No means no, on the dancefloor and off it.")}</p></li>
      <li><b>{b("Participa, no observes","Participate, don't spectate")}</b><p>{b("No hay público: hay ritual. Todos somos parte del hechizo.","There is no audience: there is a ritual. We are all part of the spell.")}</p></li>
      <li><b>{b("Autosuficiencia con generosidad","Self-reliance with generosity")}</b><p>{b("Trae lo que necesitas, comparte lo que sobra.","Bring what you need, share what is left over.")}</p></li>
      <li><b>{b("Presencia","Presence")}</b><p>{b("El momento es aquí, entre los árboles. El teléfono puede esperar al amanecer.","The moment is here, among the trees. The phone can wait until sunrise.")}</p></li>
    </ol>
    <p class="mantra">Rituals for a new generation 🌲🐺</p>
  </div>
</section>'''

# ============================================================ LA MANADA
SIG = '''<div class="sig" aria-hidden="true"><svg width="70" height="70" viewBox="0 0 70 70" fill="none" stroke="currentColor" stroke-width="1.5">
  <circle cx="35" cy="35" r="26" opacity=".6"/><line x1="35" y1="4" x2="35" y2="24"/>
  <line x1="18" y1="18" x2="52" y2="52" opacity=".45"/><line x1="52" y1="18" x2="18" y2="52" opacity=".45"/>
  <circle cx="35" cy="35" r="2.5" fill="currentColor" stroke="none"/></svg></div>'''

def member(name, role_es, role_en, pic=None, links=()):
    img = f'<img class="pic" src="{pic}" alt="{name} \u00b7 Brujxs Collective, colectivo de DJs en Cuernavaca" loading="lazy">' if pic else SIG
    lks = "".join(f'<a class="lk" href="{href}">{label}</a>' for label, href in links)
    lks = f'<div class="links">{lks}</div>' if lks else ""
    return f'''<li class="member">{img}<div class="mi"><h3>{name}</h3><p class="role">{b(role_es, role_en)}</p>{lks}</div></li>'''

manada = f'''<div class="page-head">
  <h1>{b("El equipo", "The team")}</h1>
  <p class="lead">{b("Brujxs Collective es un colectivo de DJs y organizador de eventos de música electrónica en Cuernavaca, Morelos. Lo integran talentos de la escena local: DJs, performers, arte y producción.",
                     "Brujxs Collective is a DJ collective and electronic music event organizer in Cuernavaca, Morelos. Local scene talent: DJs, performers, art and production.")}</p>
</div>

<section id="colectivo" style="padding-top:30px">
  <div class="in">
    <ul class="pack">
      {member("Ponna", "DJ · productor · promotor & booker — psytrance · tech house · techno",
                        "DJ · producer · promoter & booker — psytrance · tech house · techno",
              "m-pona.jpg", [("Instagram", "https://www.instagram.com/ponna.dj/"),
                             ("Linktree", "https://linktr.ee/pons6"),
                             ("YouTube", "https://youtu.be/9k8yLqQ2vUA")])}
      {member("Lida", "DJ — tech house", "DJ — tech house", "m-lida.jpg")}
      {member("MASH", "Mashaal · DJ — downtempo · dub · tribal house · ethnic fusion · científica", "Mashaal · DJ — downtempo · dub · tribal house · ethnic fusion · scientist", "m-mashaal.jpg",
              (("Instagram", "https://www.instagram.com/darwish.luna.solar/"), ("Sohail Lab", "https://www.sohaillab.com")))}
      {member("Lexit", "DJ · productora — indie dance", "DJ · producer — indie dance",
              "m-lexit.jpg", [("Instagram", "https://www.instagram.com/dj_lexit/")])}
      {member("Daybo", "DJ · productor — techno", "DJ · producer — techno",
              "m-daybo.jpg", [("Instagram", "https://www.instagram.com/daybo.ofc/")])}
      {member("Arkaos", "DJ · promotor & booker — techno · minimal · dub · folktronica",
                              "DJ · promoter & booker — techno · minimal · dub · folktronica",
              "m-jose.jpg", [("Instagram", "https://www.instagram.com/josearkanos/"),
                             ("Mixcloud", "https://www.mixcloud.com/josearkaos/"),
                             ("Farias Lab", "https://lab-ribodesign-ccg-unam.netlify.app")])}
      {member("DJ Lorenzana", "Oscar · DJ · productor & audio",
                               "Oscar · DJ · producer & audio",
              "m-oscar.jpg", [("Instagram", "https://www.instagram.com/oxkarl/"),
                     ("Altazor", "https://www.instagram.com/proyectoaltazor/")])}
      {member("Raukko", "Jaime · DJ & VJ · artista visual", "Jaime · DJ & VJ · visual artist", "m-raukko.jpg",
              [("Instagram", "https://www.instagram.com/raukko.mx/"), ("Personal", "https://www.instagram.com/jaimemunguia/")])}
      {member("Fuentes", "Carlos · DJ", "Carlos · DJ", "m-fuentes.jpg",
              [("Instagram", "https://www.instagram.com/charlieftes/")])}
      {member("Jacky", "DJ · productora & designer", "DJ · producer & designer", "m-jacky.jpg",
              [("Instagram", "https://www.instagram.com/jacky_musicproducer/"), ("Linktree", "https://linktr.ee/Jacky_")])}
      {member("Hikuri", "DJ", "DJ", "m-hikuri.jpg", [("Instagram", "https://www.instagram.com/hikur_ik/"), ("Mixcloud", "https://www.mixcloud.com/Hikurik/")])}
      {member("Cindie", "DJ Multi-Performer — funkie house · indie dance · tech house. Artista multifacética que combina DJ set con vocales en vivo. Interpretación de danza electrónica y show de fuego en compañía de su flama gemela DJ Psy-AN.", "DJ multi-performer — funkie house · indie dance · tech house. Multifaceted artist blending DJ sets with live vocals. Electronic dance performance and fire show alongside her twin flame DJ Psy-AN.", "m-cindy.jpg",
              [("Instagram", "https://www.instagram.com/cindysfraz/")])}
      {member("Poison",
              "Lea · modelo, bailarina profesional y artista escénica — más de 20 años de experiencia en la danza y el movimiento. Combina la expresión artística, la estética visual y la presencia escénica para crear performances dinámicos que conectan el movimiento, la música y la emoción.",
              "Lea · model, professional dancer & performing artist — over 20 years of experience in dance and movement. She combines artistic expression, visual aesthetics and stage presence to create dynamic performances connecting movement, music and emotion.",
              "m-poison.jpg",
              [("Instagram", "https://www.instagram.com/lea.zehla/")])}
      {member("Citlally", "Performer", "Performer", "m-citlali.jpg",
              [("Instagram", "https://www.instagram.com/villaloboscitlally/")])}
      {member("Zhao", "Luis · performer & video mapping", "Luis · performer & video mapping", "m-zhao.jpg",
              [("Instagram", "https://www.instagram.com/zhao_interactive/")])}
      {member("Bueno", "Performer · fuego & poi · DJ", "Performer · fire & poi · DJ",
              "m-bueno.jpg", [("Instagram", "https://www.instagram.com/bueno8888/")])}
      {member("Majo (nemal_huili)", "Bruja de las pociones y preparados · producción, venue & comida", "Witch of potions & brews · production, venue & food", "m-majo.jpg",
              [("Instagram", "https://www.instagram.com/nemal_huili/")])}
      {member("Daniel Quesada", "Arquitecto de la fiesta · estructuras para los eventos", "Party architect · structures for the events", "m-daniel.jpg",
              (("Instagram", "https://www.instagram.com/daniel.q.l_/"), ("Doma Taller", "https://domataller.com.mx")))}
      {member("Erin", "Desarrollo digital y arte UV — construye a Brujxs en la pantalla durante el día y, al caer la noche, raya la piel con tinta y trazos que cobran vida en la oscuridad · Arte en línea 👾",
                       "Digital development & UV art — builds Brujxs on screen by day and, when night falls, paints skin with ink and strokes that come alive in the dark · Art online 👾", "m-erin.jpg")}
      {member("Emix", "DJ — techno experimental · deep house", "DJ — experimental techno · deep house", "m-emix.jpg")}
      {member("Zagal", "DJ — minimal techno · deep techno", "DJ — minimal techno · deep techno", "m-zagal.jpg")}
    </ul>
    <p class="lead" style="margin-top:26px;font-size:13px">{b("Dancers & performers: Zhao, Bueno, Poison, Cindie, Citlali. Géneros provisionales — cada quien corrige el suyo; faltan fotos y links de Instagram y música de varios.",
       "Dancers & performers: Zhao, Bueno, Poison, Cindie, Citlali. Genres are provisional — everyone corrects their own; several photos and Instagram/music links still missing.")}</p>
  </div>
</section>'''

# ============================================================ RITUALES
# ============================================================ RITUALES (lista + páginas por ritual)
_RIT_BODY = """%%RITCARDS%%
"""

def ph(src, cap_es, cap_en, alt):
    return f'<div class="ph"><img src="{src}" alt="{alt}" loading="lazy"><span>{b(cap_es,cap_en)}</span></div>'

RITUALES = [
 dict(slug="electronic-woods-2", title="Electronic Woods II", date="20 feb 2027", cover="flyer-preview.jpg",
      desc_es="El próximo ritual: rave en el bosque, luna llena.", desc_en="The next ritual: forest rave, full moon.",
      link="boletos.html", photos=[], vids=[], credit=None),
 dict(slug="aquelarre-2", title="Aquelarre II", date="18 dic 2026", cover="aq2-03.jpg",
      desc_es="Segundo aniversario del aquelarre.", desc_en="Second anniversary of the coven.",
      photos=[
        ("aq2-01.jpg","La cabina en el aro","The booth in the ring","DJ de Brujxs Collective en el aro de neón, Aquelarre II Cuernavaca"),
        ("aq2-02.jpg","El aro y la pista","The ring and the floor","Aro de neón y pista reflejada en el espejo, Aquelarre II"),
        ("aq2-03.jpg","Retrato en el aro","Portrait in the ring","Retrato de DJ en el aro de neón, fiesta de techno en Cuernavaca"),
        ("aq2-04.jpg","El lobo UV de Arkanida","Arkanida's UV wolf","Mural UV del lobo de Brujxs pintado por Arkanida"),
        ("aq2-05.jpg","DJ Lorenzana & invitado","DJ Lorenzana & guest","DJ Lorenzana y un invitado en la cabina del Aquelarre II"),
        ("aq2-06.jpg","DJ Lorenzana","DJ Lorenzana","DJ Lorenzana de Brujxs Collective mezclando en Aquelarre II"),
        ("aq2-07.jpg","La dancer de plata","The silver dancer","Dancer con capucha metálica en luz roja, Aquelarre II"),
        ("aq2-08.jpg","Cuerpo entero","Full body","Dancer de Brujxs en el aro de neón, cuerpo entero"),
        ("aq2-09.jpg","El visor","The visor","Retrato con visor cyber en rojo y azul, Aquelarre II"),
        ("aq2-10.jpg","En los decks","On the decks","DJs en los decks del Aquelarre II con Traktor"),
        ("aq2-11.jpg","Erin pintando UV","Erin painting UV","Erin de Brujxs Collective pintando arte UV en plena fiesta"),
        ("aq2-12.jpg","La cabina a través del aro","The booth through the ring","La cabina vista a través del aro de neón, Aquelarre II"),
        ("aq2-13.jpg","La pista","The floor","Pista de baile del Aquelarre II en rojo y azul"),
        ("aq2-14.jpg","La encapuchada","The hooded one","DJ encapuchada en el aro de neón, Aquelarre II"),
        ("aq2-15.jpg","En la proyección","In the projection","Performer bajo la proyección de video mapping, Aquelarre II"),
        ("gal-aquelarre.jpg","Arkaos & Pona","Arkaos & Pona","Arkaos y Ponna, DJs de Brujxs Collective, en Aquelarre II"),
        ("gal-cabina.jpg","La cabina","The booth","Cabina de DJ en Aquelarre II, Cuernavaca"),
      ],
      vids=["aq2-reel.mp4"],
      credit=('Fotos: Dominik Warlop · Hug the Hyena — Reel: <a class="lk" href="https://www.instagram.com/il_harryvidaurri" target="_blank" rel="noopener">Harry Vidaurri</a>','Photos: Dominik Warlop · Hug the Hyena — Reel: <a class="lk" href="https://www.instagram.com/il_harryvidaurri" target="_blank" rel="noopener">Harry Vidaurri</a>')),
 dict(slug="casa-calavera", title="Casa Calavera takeover", date="19 dic 2026 · Tepoztlán", cover="gal-calavera2.jpg",
      desc_es="Takeover del colectivo en Casa Calavera.", desc_en="Collective takeover at Casa Calavera.",
      photos=[
        ("gal-calavera2.jpg","B2B en Casa Calavera","B2B at Casa Calavera","Arkaos y DJ de Brujxs en b2b durante el takeover de Casa Calavera, Tepoztlán"),
        ("gal-calavera1.jpg","La cabina del venue","The venue booth","DJ de Brujxs Collective con playera de la colección en Casa Calavera, Tepoztlán"),
        ("cc6.jpg","La casa completa","The whole house","El salón de Casa Calavera con DJ de Brujxs al fondo, Tepoztlán"),
        ("cc3.jpg","Polaroids y sigilos","Polaroids & sigils","Pared de polaroids con el sticker de Brujxs en Casa Calavera"),
        ("cc5.jpg","El guardián","The guardian","Calavera con audífonos en el atrapasueños de Casa Calavera"),
        ("cc4.jpg","Entre la madera","In the woodwork","Posando en la estructura de madera de Casa Calavera, Tepoztlán"),
      ],
      vids=["1Ovnx1uaeEwNRvJvEy_rgdfyzMhFI5nYP","1PKZCN27hHjBF7MaNCiKFs-BE7S2-5-_q","1wj2dFYlTbLsOPzWt4T2EAGuHcp2KVbQv","1vzDgrCA1CKSMWgMGfMCerN9s4JEQRkEe","1c2QopuTeffWlXrbj5uhNFZLEOQTKsWh3"], credit=None),
 dict(slug="electronic-jungle-2", title="Electronic Jungle 2", date="21 nov 2026", cover="ej2-3.jpg",
      desc_es="La selva electrónica, segunda edición.", desc_en="The electronic jungle, second edition.",
      photos=[
        ("ej2-3.jpg","La cabina del jardín","The garden booth","DJs de Brujxs mezclando en el jardín de Electronic Jungle 2"),
        ("ej2-1.jpg","Set de día","Daytime set","DJ de Brujxs con chamarra de luchadores en Electronic Jungle 2"),
        ("ej2-2.jpg","Pintura UV","UV paint","Arte UV en la cara, Electronic Jungle 2 de Brujxs Collective"),
        ("ej2-7.jpg","Poi de fuego","Fire poi","Corazón de luz con poi en la noche de Electronic Jungle 2"),
        ("ej2-4.jpg","La gorra Brujxs","The Brujxs cap","Gorra de Brujxs Collection en Electronic Jungle 2"),
        ("ej2-5.jpg","Actitud","Attitude","Retrato con gorra Brujxs en el jardín, Electronic Jungle 2"),
        ("ej2-6.jpg","El campamento","The camp","Casas de campaña bajo los árboles en Electronic Jungle 2"),
        ("woods-pano.jpg","La panorámica","The panorama","Vista panorámica de Electronic Jungle 2: mapping, fogata y pista en el bosque"),
        ("gal-mapping.jpg","El mapping","The mapping","Video mapping en Electronic Jungle 2, rave en el bosque de Morelos"),
        ("gal-bosque.jpg","El claro, al anochecer","The clearing at dusk","El claro del bosque al anochecer, Electronic Jungle 2"),
      ],
      vids=["1QXVjJv4MNQvxOFmZ6P5yyK15mIAzgfJm","1AdbdLVrrVHyTDCzEU1FWsm6zvGOiWWbm","1yrXp_6cqjhPpeRccVS4NFPWdSQmKtv3t","1phYxcGRXGBH64t54pZwrn9bgg84lEp-p","1c1Z4ULrPVqP0vztztDMfgnNXjcbwFPzU","1X9_6hv2ZexHMmor_bGX4gwzWSptE3q5N"], credit=None),
 dict(slug="house-room-3", title="The House Room vol. 3", date="31 oct 2026 · Halloween", cover="hr3d.jpg",
      desc_es="Halloween edition.", desc_en="Halloween edition.",
      photos=[
        ("hr3d.jpg","El enmascarado","The masked one","DJ enmascarado de Brujxs en The House Room vol. 3, foto de LAG"),
        ("gal-hr3b.jpg","El circo del House Room","House Room circus","Disfraces de circo frente al cartel de The House Room vol. 3"),
      ],
      vids=["1GfwakjIpLYEYzEmlZGEgcDP0FCNRoIbM","1DNt7NB7fmXxy6IFDXAhJ-FBVa8ogrC_G","1osKSlzuHAwV9fXphO_Nt9fWmzspvkAhM","1VxOrf1aYiTBDv9CayNx7jqrzlxgHkzz2","1pA1M2oKEn0JjdpWgGK72HvXETHXpE1O3","1GYETuS71RW3qzdILmGZB_AnYIJz8Ck7L"], credit=None),
 dict(slug="house-room-2", title="The House Room vol. 2", date="2 oct 2026", cover="hr2-2.jpg",
      desc_es="La segunda del House Room.", desc_en="House Room round two.",
      photos=[
        ("hr2-2.jpg","En la cabina","In the booth","DJ de Brujxs en The House Room vol. 2 con neón"),
        ("hr2-3.jpg","B2B","B2B","DJs en los decks de The House Room vol. 2"),
        ("hr2-1.jpg","Poison","Poison","Lea Poison con antifaz antes de The House Room vol. 2"),
        ("hr2-4.jpg","Brujas y neón verde","Witches & green neon","Vasos de neón verde en la barra de The House Room vol. 2"),
      ],
      vids=["1pEeshUW7qjKQrVQ0zviJ3udkK9cb7gq_","1uV0GwFNp4FwTZuoEp1opRB0g7VodSYeh","1P_PksCLG2doNAgxKmeE1U-8nyJA2HGV2","18f1QP68XGcao8DLV4K05Sb-HCaVfh_ip","1LncHghgthD92nnN_JDbigxzHFKFskgCV","1GHw319bObAFX7wH7E-mayene1U7eej8U"], credit=None),
 dict(slug="house-room-1", title="The House Room vol. 1", date="18 jul 2026", cover="hr1-2.jpg",
      desc_es="Donde empezó el House Room.", desc_en="Where the House Room began.",
      photos=[
        ("hr1-2.jpg","La residente","The resident","DJ de Brujxs en la cabina de The House Room vol. 1"),
        ("hr1-1.jpg","Pintura y glitter","Paint & glitter","Arte UV en la piel en The House Room vol. 1"),
      ],
      vids=["1Nl2EpddDYBNhT5ScWxad10fBjt95XM47","1KqD-D-OQAg-F8EUHYGwRzvbMmOKscguI","1KgmztXTLigEQWK8TlFAE5tX4rTBfvvMN","1BiggWHleviYbu8SG1FAnlZmV79Xoc4MR"], credit=None),
 dict(slug="secret-room", title="Aniversario Secret Room", date="13 jun 2026", cover="sr-4.jpg",
      desc_es="Colaboración con el colectivo Secret Room en su aniversario — Brujxs presente con sus performers Cindie y Bueno, con show de fuego y LEDs.", desc_en="A collab with the Secret Room collective at their anniversary — Brujxs was there with performers Cindie and Bueno, bringing a fire & LED show.",
      photos=[
        ("sr-4.jpg","El equipo en el sillón","The team on the couch","Integrantes de Brujxs en el aniversario del Secret Room"),
        ("sr-5.jpg","Ponchos","Ponchos","Pareja con poncho en el aniversario del Secret Room"),
        ("sr-1.jpg","Selfie del aquelarre","Coven selfie","Selfie en el aniversario del Secret Room"),
        ("sr-2.jpg","ÖDD","ÖDD","El letrero ÖDD en el aniversario del Secret Room"),
        ("sr-3.jpg","ÖDD en rojo","ÖDD in red","El letrero ÖDD en rojo y azul, Secret Room"),
      ],
      vids=["1QT_YfhgdI5EHs2BvaEx0zMtKwGMaiSWp","1iLEtFwzTBu93Dx_O0xm77gzTdTv_BB1X","1DQTN8Pk_rcrgMKX5SsSZFMaMknRNEj0b","1g3m6vskrIZfBwaz5UB0nQormIwyb0xR-"], credit=None),
 dict(slug="kucoolkan", title="KuCoolKan Party", date="16 may 2026", cover="kck-1.jpg",
      desc_es="Ritual para honrar a nuestros ancestros y a la serpiente emplumada — música prehispánica en vivo abriendo la noche.", desc_en="A ritual honoring our ancestors and the feathered serpent — live pre-Hispanic music opening the night.",
      photos=[
        ("kck-1.jpg","El penacho","The headdress","Penacho de plumas en la KuCoolKan Party de Brujxs"),
        ("kck-2.jpg","En los decks","On the decks","DJ de Brujxs mezclando en la KuCoolKan Party"),
      ],
      vids=["kck-maya.mp4|wide","1eCI9OdH2ZPtKH5G_sXVWXmTa4-ttNQPG","1TziUkyE68wSgEAi31jlFKvJGGdsjGr62","130JZM4P9gv53KJ-kimIn-7b7-20INU8s"], credit=None),
 dict(slug="spring-rave", title="Spring Rave", date="18 abr 2026", cover="spr-1.jpg",
      desc_es="El rave de primavera.", desc_en="The spring rave.",
      photos=[
        ("spr-1.jpg","Cara de tigre","Tiger face","Pintura facial naranja en el Spring Rave de Brujxs"),
        ("spr-2.jpg","DJ pintado","Painted DJ","DJ Lorenzana con pintura facial y en los brazos, Spring Rave"),
      ],
      vids=["1Z1ERsGMkZp-pvG2SvBQ_VYvW9l_z07gE","1krX11XCmHx6MDHBtBxTBD9D4IOjfG6yv","1aXkfWPWGbQ6vbuozG9-vwPLMUYvBiZzH","18t669-1EesomnTCi7p0Y-f2e8Ik3qLxT"], credit=None),
 dict(slug="guadaluparty", title="Guadaluparty", date="12 dic 2025", cover="https://drive.google.com/thumbnail?id=1hqS9cDC_R3MNtFq7YKBazJEUbNgOMUzT&sz=w600",
      desc_es="La fiesta guadalupana del colectivo.", desc_en="The collective's Guadalupe party.",
      photos=[], vids=["1m36_k3Ipmd5QGl0H5vyz6BAKs6DJi96K","1StR6ynWyEz6USF5OggMjg5M7evaHLZaQ","1f-hexS_sBjfP_f4OJuURInexsLyUEgW6","1hqS9cDC_R3MNtFq7YKBazJEUbNgOMUzT","1bsJrbKWWaD-1PmG3vMQM7qAVjAM5TO_o"], credit=None),
 dict(slug="electronic-jungle-1", title="Electronic Jungle I", date="27 jun 2025", cover="https://drive.google.com/thumbnail?id=1-H1cv_qhZ07jaDEUfq15uaZe7noQ66OD&sz=w600",
      desc_es="La primera selva electrónica.", desc_en="The first electronic jungle.",
      photos=[], vids=["1-H1cv_qhZ07jaDEUfq15uaZe7noQ66OD","1yiSWjrnnAYp-erHuzM6kYEse5Xv2LSU9","1PvSoX5zaBoKuwOVLPBn9UmSB-cq_QKIY","1Bh252jwMu0qlyAp6I-FiVc2sMlZ3cBUM"], credit=None),

 dict(slug="dancers", title="Sesión · Dancers", date="por Gabriel Rozycki", cover="gal-dancer1.jpg",
      desc_es="Las dancers del colectivo, en estudio.", desc_en="The collective's dancers, in studio.",
      photos=[
        ("gal-dancer1.jpg","Selva neón","Neon jungle","Dancer de Brujxs Collective entre plantas con luz UV violeta, foto de Gabriel Rozycki"),
        ("gal-dancer2.jpg","Trenzas rosas","Pink braids","Dancer con trenzas rosas y luz morada, por Gabriel Rozycki"),
        ("gal-dancer3.jpg","Turquesa y neón","Turquoise & neon","Dancer de Brujxs en azulejo turquesa con guantes de red rosas"),
        ("gal-dancer4.jpg","Encaje verde","Green lace","Retrato con encaje verde neón, dancer de Brujxs Collective"),
        ("gal-dancer5.jpg","Velo rosa","Pink veil","Dancer con velo de encaje rosa, sesión de Gabriel Rozycki"),
        ("gal-dancer6.jpg","Rosa y verde","Pink & green","Dancer de Brujxs con velo rosa y top verde neón"),
      ],
      vids=[], credit=("Fotos: Gabriel Rozycki","Photos: Gabriel Rozycki")),
 dict(slug="momentos", title="Momentos", date="varios rituales", cover="gal-cindie.jpg",
      desc_es="Instantes sueltos del equipo.", desc_en="Loose moments from the team.",
      photos=[
        ("gal-cindie.jpg","Cindie 💋","Cindie 💋","Cindie, DJ y performer de Brujxs Collective"),
        ("gal-djroja.jpg","Jacky · luz roja","Jacky · red light","Jacky, DJ y productora de Brujxs, en la cabina con luz roja"),
        ("gal-djbosque.jpg","Hikuri · bajo la carpa","Hikuri · under the tent","Hikuri, DJ de Brujxs, mezclando bajo la carpa"),
        ("gal-azul.jpg","Azul profundo","Deep blue","Pista de baile en azul profundo en una fiesta de Brujxs"),
      ],
      vids=[], credit=None),
]

def rit_cards():
    out=[]
    for r in RITUALES:
        href=r.get("link") or f"ritual-{r['slug']}.html"
        n=len(r["photos"]); nv=len(r.get("vids") or [])
        parts=[]
        if n: parts.append(f"{n} {b('fotos','photos')}")
        if nv: parts.append(f"{nv} {b('videos','videos')}")
        meta = b("próximo ritual ✶","next ritual ✶") if r.get("link") else " · ".join(parts)
        out.append(f"""<a class="rit" href="{href}">
          <img src="{r['cover']}" alt="{r['title']} — fiesta de Brujxs Collective" loading="lazy">
          <div class="ri"><h3>{r['title']}</h3><p>{r['date']} · {meta}</p></div></a>""")
    return "\n".join(out)

RITCARDS = f"""<section id="galeria" style="padding-top:20px">
  <div class="in">
    <h2>{b("Los rituales","The rituals")}</h2>
    <p class="lead">{b("Cada fiesta es un capítulo. Entra a su galería.","Every party is a chapter. Step into its gallery.")}</p>
    <div class="rit-reel">
      <video src="aq2-reel.mp4" poster="aq2-reel-poster.jpg" autoplay muted loop playsinline controls preload="metadata"></video>
      <p class="reel-credit">Aquelarre II · {b("reel de","reel by")} <a class="lk" href="https://www.instagram.com/il_harryvidaurri" target="_blank" rel="noopener">Harry Vidaurri</a></p>
    </div>
    <div class="rit-grid">
{rit_cards()}
    </div>
    <p class="ph-credit">{b("El archivo crece conforme el equipo elige fotos de cada ritual.","The archive grows as the team picks photos from each ritual.")}</p>
  </div>
</section>"""

def ritual_page_body(r):
    grid="".join(ph(*p) for p in r["photos"])
    gal=f'<div class="gal">{grid}</div>' if r["photos"] else ""
    def vcell(v):
        wide = v.endswith("|wide")
        v = v.replace("|wide","")
        cls = "vfr vfr-wide" if wide else "vfr"
        if v.endswith(".mp4"):
            return f'<div class="{cls}"><video src="{v}" controls playsinline preload="metadata" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover"></video></div>'
        return f'<div class="{cls}"><iframe src="https://drive.google.com/file/d/{v}/preview" loading="lazy" allow="autoplay; fullscreen" allowfullscreen></iframe></div>'
    vids="".join(vcell(v) for v in (r.get("vids") or []))
    vsec=f'<h2 style="margin-top:34px">{b("Videos","Videos")}</h2><div class="vgrid">{vids}</div>' if vids else ""
    cr=f'<p class="ph-credit">{b(*r["credit"])}</p>' if r.get("credit") else ""
    return f"""<div class="page-head">
  <h1>{r['title']}</h1>
  <p class="lead">{r['date']} — {b(r['desc_es'],r['desc_en'])}</p>
  <p><a class="lk" href="rituales.html">{b("← Todos los rituales","← All rituals")}</a></p>
</div>
<section style="padding-top:10px"><div class="in">{gal}{vsec}{cr}</div></section>"""

rituales = _RIT_BODY.replace("%%RITCARDS%%", RITCARDS)



# ============================================================ RADIO
radio = f'''<div class="page-head">
  <h1>Brujxs Radio</h1>
  <p class="lead">{b("La estación del equipo: sets de los residentes y música que nos prende, de aquí y de otros aquelarres.",
                     "The team's station: resident sets and music that lights our fire, from here and from other covens.")}</p>
</div>

<section id="radio" style="padding-top:30px">
  <div class="in">
    <h2>{b("Sets del equipo","Sets from the team")}</h2>
    <p class="lead">{b("Dale play y deja que corra.","Press play and let it run.")}</p>
    <div class="radio-list">
      <div class="radio-card">
        <h3>Arkaos <span>— Dance · Mixcloud</span></h3>
        <iframe class="mx" title="Arkaos — Dance" loading="lazy" src="https://player-widget.mixcloud.com/widget/iframe/?hide_cover=1&light=0&feed=%2Fjosearkaos%2Fdance%2F"></iframe>
      </div>
      <div class="radio-card">
        <h3>Arkaos <span>— Beloved · Mixcloud</span></h3>
        <iframe class="mx" title="Arkaos — Beloved" loading="lazy" src="https://player-widget.mixcloud.com/widget/iframe/?hide_cover=1&light=0&feed=%2Fjosearkaos%2Fbeloved%2F"></iframe>
      </div>
      <div class="radio-card">
        <h3>Ponna <span>— {b("set en vivo","live set")} · YouTube</span></h3>
        <iframe class="yt" id="ytp" title="Ponna — live set" src="https://www.youtube-nocookie.com/embed/9k8yLqQ2vUA?enablejsapi=1" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>
      </div>
      <div class="radio-card">
        <h3>Ponna <span>— 20,000 KiloHearts Please! · podcast</span></h3>
        <p style="color:var(--dim);font-size:14px;margin:0 0 14px">{b("El programa de Ponna sobre la escena electrónica nacional e internacional — en radiotonico.com y iVoox.",
           "Ponna's show on the national and international electronic scene — on radiotonico.com and iVoox.")}</p>
        <a class="col-cta" href="https://go.ivoox.com/sq/2115433">{b("Escuchar en iVoox","Listen on iVoox")}</a>
      </div>
    </div>

    <h2 style="margin-top:60px">{b("Brujxs recomienda","Brujxs recommends")}</h2>
    <p class="lead">{b("Música de artistas que queremos amplificar.","Music from artists we want to amplify.")}</p>
    <div class="radio-list" id="guest-list">
      <div class="radio-card">
        <h3>{b("Playlist del colectivo","Collective playlist")} <span>— Spotify</span></h3>
        <div id="spmount" style="border-radius:12px;overflow:hidden"></div>
      </div>
      <div class="radio-card">
        <h3>tINI <span>— RA.323 · Resident Advisor Podcast · SoundCloud</span></h3>
        <iframe class="sc" title="tINI — RA.323 Resident Advisor Podcast" loading="lazy" src="https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Fresident-advisor%2Fra323-tini&color=%239887ef&auto_play=false&hide_related=true&show_comments=false&visual=false"></iframe>
      </div>
      <div class="radio-card">
        <h3>Mira &amp; Chris <span>— Garbicz Festival 2023 · Wiese · SoundCloud</span></h3>
        <iframe class="sc" title="Mira &amp; Chris — Garbicz 2023 Wiese" loading="lazy" src="https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Fmira_chris%2Fmira-chris-garbicz-2023-wiese&color=%239887ef&auto_play=false&hide_related=true&show_comments=false&visual=false"></iframe>
      </div>
    </div>
    <script>
    (function(){{
      var players=[];
      function claim(me){{ players.forEach(function(p){{ if(p!==me){{ try{{ p.pause(); }}catch(e){{}} }} }}); }}
      var a=document.createElement('script'); a.src='https://w.soundcloud.com/player/api.js';
      a.onload=function(){{
        document.querySelectorAll('iframe.sc').forEach(function(f){{
          try{{
            var wg=SC.Widget(f);
            var me={{pause:function(){{ wg.pause(); }}}};
            players.push(me);
            wg.bind(SC.Widget.Events.PLAY,function(){{ claim(me); }});
          }}catch(e){{}}
        }});
      }};
      document.body.appendChild(a);
      var x=document.createElement('script'); x.src='https://widget.mixcloud.com/media/js/widgetApi.js';
      x.onload=function(){{
        document.querySelectorAll('iframe.mx').forEach(function(f){{
          try{{
            var wdg=Mixcloud.PlayerWidget(f);
            wdg.ready.then(function(){{
              var me={{pause:function(){{ wdg.pause(); }}}};
              players.push(me);
              wdg.events.play.on(function(){{ claim(me); }});
            }});
          }}catch(e){{}}
        }});
      }};
      document.body.appendChild(x);
      window.onSpotifyIframeApiReady=function(API){{
        var el=document.getElementById('spmount'); if(!el) return;
        API.createController(el,{{uri:'spotify:playlist:0Qt88u88OlmGo1S2O0p2Nh',width:'100%',height:352}},function(ctrl){{
          var me={{pause:function(){{ ctrl.pause(); }}}};
          players.push(me);
          ctrl.addListener('playback_update',function(e){{
            if(e&&e.data&&e.data.isPaused===false){{ claim(me); }}
          }});
        }});
      }};
      var sp=document.createElement('script'); sp.src='https://open.spotify.com/embed/iframe-api/v1'; sp.async=true;
      document.body.appendChild(sp);
      window.onYouTubeIframeAPIReady=function(){{
        if(!document.getElementById('ytp')||!window.YT) return;
        try{{
          var yp=null;
          var me={{pause:function(){{ try{{ yp&&yp.pauseVideo(); }}catch(e){{}} }}}};
          yp=new YT.Player('ytp',{{events:{{onStateChange:function(e){{ if(e.data===1){{ claim(me); }} }}}}}});
          players.push(me);
        }}catch(e){{}}
      }};
      var yt=document.createElement('script'); yt.src='https://www.youtube.com/iframe_api'; yt.async=true;
      document.body.appendChild(yt);
    }})();
    </script>
    <div class="radio-note">
      <b>{b("¿Tienes una rola para la radio?","Got a track for the radio?")}</b>
      <p>{b("Manda tu link de SoundCloud, Mixcloud, Bandcamp o YouTube por DM a @brujxsc y la colgamos aquí.",
            "Send your SoundCloud, Mixcloud, Bandcamp or YouTube link by DM to @brujxsc and we'll hang it here.")}</p>
    </div>
  </div>
</section>'''

# ============================================================ MERCH
merch = f'''<div class="page-head">
  <h1>Brujxs Collection</h1>
  <p class="lead">{b("El lobo también se viste. Ropa para almas libres, hecha por el colectivo.",
                     "The wolf gets dressed too. Clothing for free souls, made by the collective.")}</p>
</div>

<section id="coleccion" style="padding-top:30px">
  <div class="in">
    <div class="col-grid">
      <img src="col-lobo.jpg" alt="Brujxs Collection — wolf sigil artwork" loading="lazy">
      <div class="col-copy">
        <h3>{b("El lobo del sigilo","The sigil wolf")}</h3>
        <p>{b("Playeras y gorras con el emblema del equipo: el lobo dentro del círculo, fuego y humo. Instinto · conciencia · equilibrio · movimiento · libertad.",
              "Tees and caps with the team's emblem: the wolf inside the circle, fire and smoke. Instinct · awareness · balance · movement · freedom.")}</p>
        <p>{b("Pedidos y tallas por mensaje directo a @brujxsc.",
              "Orders and sizes by direct message to @brujxsc.")}</p>
        <a class="col-cta" href="https://www.instagram.com/brujxsc/">{b("Pedir por Instagram","Order via Instagram")}</a>
      </div>
    </div>
    <img class="col-merch" src="col-merch.jpg" alt="Brujxs Collection — black tees fresh off the press" loading="lazy">
    <div class="merch-shoot">
      <img src="merch-1.jpg" alt="Playera y gorra Brujxs Collection en el bosque — ropa del colectivo de DJs de Cuernavaca" loading="lazy">
      <img src="merch-2.jpg" alt="Gorra trucker negra con el logo Brujxs — merch del colectivo" loading="lazy">
      <img src="merch-3.jpg" alt="Gorra Brujxs vista desde atrás, trenza azul en el bosque" loading="lazy">
      <img src="merch-4.jpg" alt="Playeras y pósters Brujxs del lobo — merch del colectivo de Cuernavaca" loading="lazy">
      <img src="merch-5.jpg" alt="Playera Brujxs Collection en el bosque de Tepoztlán" loading="lazy">
      <img src="merch-6.jpg" alt="Póster Brujxs — arte glitch del colectivo" loading="lazy">
    </div>
  </div>
</section>'''

BOOKING = f"""<section id="booking" style="padding-top:0">
  <div class="in">
    <div class="official">
      <b>{b("Booking — DJ para tu evento en Morelos y CDMX","Booking — DJs for your event in Morelos & CDMX")}</b>
      <p>{b("Contrata a Brujxs Collective para tu fiesta privada, venue o festival: DJs de techno, tech house y psytrance, con danza, performance y producción. Escríbenos por DM a @brujxsc.",
            "Book Brujxs Collective for your private party, venue or festival: techno, tech house and psytrance DJs, with dance, performance and production. DM us at @brujxsc.")}</p>
      <a class="col-cta" href="https://www.instagram.com/brujxsc/">{b("Booking por Instagram DM","Booking via Instagram DM")}</a>
    </div>
  </div>
</section>"""

# ============================================================ BOLETOS
boletos = f'''<div class="page-head">
  <h1>{b("Boletos","Tickets")}</h1>
  <p class="lead">{b("El único canal oficial de boletos es nuestro Instagram. Sin reventa, sin terceros.",
                     "Our Instagram is the only official ticket channel. No resale, no third parties.")}</p>
</div>

<section id="tickets" style="padding-top:30px">
  <div class="in">
    <div class="tix-card">
      <h3>Electronic Woods</h3>
      <p class="meta">{b("Sábado 20 de febrero · en el bosque · del atardecer al amanecer · cupo limitado a 200 brujxs",
                         "Saturday, February 20 · in the forest · sunset to sunrise · capacity limited to 200 brujxs")}</p>
      <div class="tix-prices">
        <div><b>$150 <small>MXN</small></b><span>{b("Preventa","Presale")}</span></div>
        <div><b>$200 <small>MXN</small></b><span>{b("Puerta","Door")}</span></div>
      </div>
      <p class="tix-note">{b("Incluye dos escenarios, fuego ritual, performers, mapping, estaciones de arte UV y barra en sitio. La ubicación exacta se comparte con tu boleto.",
                             "Includes two stages, ritual fire, performers, mapping, UV art stations and an on-site bar. The exact location is shared with your ticket.")}</p>
      <a class="col-cta" href="https://www.instagram.com/brujxsc/">{b("Comprar por Instagram DM","Buy via Instagram DM")}</a>
    </div>
    <div class="official">
      <b>{b("Solo canales oficiales","Official channels only")}</b>
      <p>{b("Los boletos se consiguen únicamente por mensaje directo en @brujxsc. No compres boletos a terceros: no podremos reconocerlos en la entrada.",
            "Tickets are available only by direct message at @brujxsc. Don't buy from third parties: we won't be able to honor them at the door.")}</p>
    </div>
  </div>
</section>'''

PAGES = [
    ("inicio.html", "Brujxs Collective · Colectivo de DJs en Cuernavaca", "Brujxs Collective · DJ collective in Cuernavaca",
     "Colectivo de DJs de Cuernavaca, Morelos. Fiestas de techno, tech house y psytrance, raves en el bosque y booking de DJs en Morelos y CDMX.", landing),
    ("manifiesto.html", "Manifiesto | Brujxs Collective · Cuernavaca", "Manifesto | Brujxs Collective",
     "Metas, visión y el Decreto del Bosque de Brujxs Collective, colectivo de música electrónica de Cuernavaca, Morelos.", manifiesto),
    ("manada.html", "DJs de techno en Cuernavaca | Brujxs Collective", "Techno DJs in Cuernavaca | Brujxs Collective",
     "Conoce a Brujxs Collective: el colectivo de DJs, danza y performance de la escena electrónica de Cuernavaca, Morelos.", manada + BOOKING),
    ("rituales.html", "Fiestas de música electrónica en Cuernavaca | Brujxs", "Electronic music parties in Cuernavaca | Brujxs",
     "Así se viven las fiestas y raves de Brujxs Collective en Cuernavaca y cerca de CDMX: fotos, videos y recaps de cada ritual.", rituales),
    ("radio.html", "Sets de techno para escuchar | Brujxs Radio", "Techno sets to listen to | Brujxs Radio",
     "Sets de techno, tech house y psytrance de lxs DJs de Brujxs Collective, colectivo de música electrónica de Cuernavaca.", radio),
    ("merch.html", "Merch | Brujxs Collective · Cuernavaca", "Merch | Brujxs Collective",
     "Brujxs Collection — la ropa del colectivo de DJs de Cuernavaca. Ropa para almas libres.", merch),
    ("boletos.html", "Electronic Woods · Rave en el bosque cerca de CDMX", "Electronic Woods · Forest rave near CDMX",
     "Electronic Woods: fiesta de música electrónica de Brujxs Collective en el bosque, Cuernavaca, Morelos. Sábado 20 de febrero, del atardecer al amanecer. Preventa $150.", boletos + BOOKING),
]

SHELL = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Brujxs Collective · Colectivo de DJs en Cuernavaca</title>
<meta name="description" content="Colectivo de DJs de Cuernavaca, Morelos. Fiestas de techno, tech house y psytrance, raves en el bosque y booking de DJs en Morelos y CDMX.">
<meta property="og:site_name" content="Brujxs Collective">
<meta property="og:title" content="Brujxs Collective · Colectivo de DJs en Cuernavaca">
<meta property="og:description" content="Colectivo de DJs de Cuernavaca, Morelos. Fiestas, raves y booking.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://brujxs.netlify.app/logo.png">
{ORG_JSONLD}
{EVENT_JSONLD}
<style>
html,body{{margin:0;padding:0;height:100%;background:#0a0618}}
#stage{{position:fixed;inset:0;width:100%;height:100%;border:0;display:block}}
.mix-dock{{position:fixed;bottom:14px;right:14px;z-index:60;display:flex;align-items:center;gap:8px;padding:0 14px;height:48px;border-radius:24px;border:1px solid rgba(152,135,239,.55);background:#0d0a1f;color:#cfc6ff;cursor:pointer;box-shadow:0 6px 24px rgba(0,0,0,.55),0 0 14px rgba(152,135,239,.25);font:600 12px/1 system-ui,sans-serif;letter-spacing:.06em}}
.mix-dock .mb-ico{{display:inline-flex;align-items:center;justify-content:center;width:26px;height:26px;border-radius:50%;background:#9887ef;color:#0d0a1f;font-size:11px}}
.mix-dock.on{{box-shadow:0 6px 24px rgba(0,0,0,.55),0 0 22px rgba(152,135,239,.6);border-color:rgba(152,135,239,.9)}}
.mix-dock:active{{transform:scale(.97)}}
.mix-dock .mb-txt{{max-width:170px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
</style>
</head>
<body>
<iframe id="stage" src="inicio.html" title="Brujxs Collective"></iframe>
<script>
(function(){{
  var p = new URLSearchParams(location.search).get("p");
  if (p && /^[a-z0-9-]+\\.html$/.test(p)) document.getElementById("stage").src = p + location.hash;
}})();
</script>
{MIXDOCK}
</body>
</html>"""

with open("index.html", "w") as f:
    f.write(SHELL)
print("wrote index.html (shell)")

for _r in RITUALES:
    if not _r.get("link"):
        PAGES.append((f"ritual-{_r['slug']}.html",
            f"{_r['title']} · fotos | Brujxs Collective", f"{_r['title']} · photos | Brujxs Collective",
            f"Galería de {_r['title']}, fiesta de Brujxs Collective, colectivo de música electrónica de Cuernavaca.",
            ritual_page_body(_r)))

for fname, tes, ten, desc, body in PAGES:
    with open(fname, "w") as f:
        f.write(page(fname, tes, ten, desc, body))
    print("wrote", fname)
