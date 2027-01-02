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
  <radialGradient id="eclipseglow" cx="50%" cy="50%">
    <stop offset="38%" stop-color="#ff9a3c" stop-opacity="0"/>
    <stop offset="46%" stop-color="#ffb84d" stop-opacity=".5"/>
    <stop offset="50%" stop-color="#ffe9c4" stop-opacity=".95"/>
    <stop offset="54%" stop-color="#ff9a3c" stop-opacity=".4"/>
    <stop offset="72%" stop-color="#e24d8b" stop-opacity=".1"/>
    <stop offset="100%" stop-color="#e24d8b" stop-opacity="0"/>
  </radialGradient>
</defs></svg>'''

TABS = [
    ("inicio.html", "Inicio", "Home"),
    ("rituales.html", "Rituales", "Rituals"),
    ("manada.html", "El equipo", "The team"),
    ("manifiesto.html", "Manifiesto", "Manifesto"),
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
  function syncTop() {
    try {
      var pg = (location.pathname.split("/").pop() || "inicio").replace(/\\.html$/, "") || "inicio";
      var q = (pg === "inicio" || pg === "index") ? "" : "?p=" + pg;
      parent.history.replaceState(null, "", parent.location.pathname.replace(/[^/]*$/, "") + (q || "") + location.hash);
    } catch (e) {}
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
    syncTop();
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
    if (!/(\\.html$|\\/$|^\\/[a-z0-9-]+$)/.test(a.pathname)) return;
    e.preventDefault();
    load(a.href, true);
  });
  window.addEventListener("popstate", function () { load(location.href, false); });
  history.replaceState({ bx: 1 }, "", location.href);
  syncTop();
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
"description":"Brujxs Collective es un colectivo de artistas y organizador de eventos de m\u00fasica electr\u00f3nica en Morelos, Morelos. Lo integran talentos de la escena local y organiza fiestas, raves y eventos privados.",
"genre":["Techno","Tech House","Psytrance"],
"areaServed":["Cuernavaca","Morelos","Ciudad de M\u00e9xico"],
"url":"https://brujxs.mx/",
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
"organizer":{"@type":"PerformingGroup","name":"Brujxs Collective","url":"https://brujxs.mx/"},
"performer":{"@type":"PerformingGroup","name":"Brujxs Collective"},
"offers":[{"@type":"Offer","name":"Preventa","price":"150","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://brujxs.mx/boletos.html"},
{"@type":"Offer","name":"Puerta","price":"200","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://brujxs.mx/boletos.html"}]}
</script>"""

BRUJO_JSONLD = """<script type="application/ld+json">
{"@context":"https://schema.org","@type":"MusicEvent",
"name":"Brujo \u00b7 A Dream Techno Party",
"description":"Brujo es la fiesta techno de Brujxs Collective en el centro de Cuernavaca: una noche de techno mexicano con DJs de la escena de Morelos y performance en vivo. Solo +18.",
"startDate":"2027-01-16T21:00:00-06:00",
"endDate":"2027-01-17T03:00:00-06:00",
"eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode",
"eventStatus":"https://schema.org/EventScheduled",
"image":"https://brujxs.mx/brujo-flyer.jpg",
"location":{"@type":"Place","name":"Garden Haus Social Club","address":{"@type":"PostalAddress","streetAddress":"Blvd. Benito Ju\u00e1rez 302","addressLocality":"Cuernavaca","addressRegion":"Morelos","addressCountry":"MX"}},
"organizer":{"@type":"PerformingGroup","name":"Brujxs Collective","url":"https://brujxs.mx/"},
"performer":[{"@type":"MusicGroup","name":"Jacky"},{"@type":"MusicGroup","name":"Hikur"},{"@type":"MusicGroup","name":"Zagal"},{"@type":"MusicGroup","name":"Ponna"},{"@type":"MusicGroup","name":"Emix"}],
"offers":[{"@type":"Offer","name":"Preventa Brujo","price":"70","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://www.passline.com/eventos/brujo-a-dream-techno-party"},
{"@type":"Offer","name":"Puerta","price":"100","priceCurrency":"MXN","availability":"https://schema.org/InStock","url":"https://brujxs.mx/brujo.html"}]}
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
<meta property="og:image" content="https://brujxs.mx/{"brujo-flyer.jpg" if fname=="brujo.html" else "og-cover.jpg"}">
<meta property="og:image:width" content="{"1121" if fname=="brujo.html" else "1200"}">
<meta property="og:image:height" content="{"1400" if fname=="brujo.html" else "630"}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:card" content="summary_large_image">
{ORG_JSONLD}
{EVENT_JSONLD if fname in ("inicio.html", "boletos.html") else ""}
{BRUJO_JSONLD if fname in ("inicio.html", "boletos.html", "brujo.html") else ""}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Michroma&family=Space+Grotesk:wght@400;500;700&family=UnifrakturMaguntia&display=swap" rel="stylesheet">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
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
    <p style="margin:0 0 12vh"><a class="col-cta bx-cta-hero" href="rituales.html">{b("Próximos rituales","Upcoming rituals")}</a></p>
    <h1 class="logo-h"><img src="logo.png" alt="BRUJXS COLLECTIVE" width="2170" height="725"></h1>
    <p class="kicker" style="margin-top:16px">{b("Colectivo de artistas y música electrónica — Morelos · México",
                         "artist collective & electronic music — Morelos · Mexico")}</p>
    <p class="tagline">Rituals for a new generation</p>
    <div class="next-strip">
      <span class="lbl">{b("Próximo ritual", "Next ritual")}</span>
      <span class="ev"><b>Brujo</b> — {b("16 ene · Garden Haus, centro de Cuernavaca", "Jan 16 · Garden Haus, downtown Cuernavaca")}</span>
      <a href="brujo.html">{b("Boletos", "Tickets")}</a>
    </div>
    <div class="next-strip" style="margin-top:14px;border-top:0;padding-top:0">
      <span class="lbl">{b("Rituales pasados", "Past rituals")}</span>
      <a href="ritual-casa-calavera.html">Casa Calavera</a>
      <a href="ritual-aquelarre-2.html">Aquelarre II</a>
      <a href="ritual-electronic-jungle-2.html">Electronic Jungle vol. 2</a>
      <a href="ritual-aquelarre-1.html">Aquelarre I</a>
      <a href="rituales.html">{b("ver todos →","see all →")}</a>
    </div>
  </div>
</header>

<section id="vision">
  <div class="in">
    <h2>{b("El aquelarre", "The coven")}</h2>
    <p class="lead">{b("Somos un colectivo independiente de artistas — DJs, dancers y artistas visuales — y eventos de música electrónica del norte de Morelos. Sin patrocinios, sin marcas: cada ritual se levanta con las manos del equipo, del atardecer al amanecer, y la pista cuida a la pista.",
                       "We are an independent collective of artists — DJs, dancers and visual artists — from northern Morelos, Mexico. No sponsors, no brands: every ritual is raised by the team's own hands, from sunset to sunrise, and the dancefloor takes care of the dancefloor.")}</p>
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
      <a class="door" href="boletos.html"><b>{b("Boletos","Tickets")}</b><span>Brujo — {b("16 ene","Jan 16")} · Electronic Woods — {b("20 feb","Feb 20")}</span></a>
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
    img = f'<img class="pic" src="{pic}" alt="{name} \u00b7 Brujxs Collective, colectivo de artistas de Morelos" loading="lazy">' if pic else SIG
    lks = "".join(f'<a class="lk" href="{href}">{label}</a>' for label, href in links)
    lks = f'<div class="links">{lks}</div>' if lks else ""
    return f'''<li class="member">{img}<div class="mi"><h3>{name}</h3><p class="role">{b(role_es, role_en)}</p>{lks}</div></li>'''

manada = f'''<div class="page-head">
  <h1>{b("El equipo", "The team")}</h1>
  <p class="lead">{b("Brujxs Collective es un colectivo de artistas y organizador de eventos de música electrónica en Morelos, México. Lo integran talentos de la escena local: DJs, performers, arte y producción.",
                     "Brujxs Collective is a artist collective and electronic music event organizer in Morelos, Mexico. Local scene talent: DJs, performers, art and production.")}</p>
</div>

<section id="colectivo" style="padding-top:30px">
  <div class="in">
    <ul class="pack">
      {member("Ponna", "DJ · productor · promotor & booker — psytrance · tech house · techno",
                        "DJ · producer · promoter & booker — psytrance · tech house · techno",
              "m-pona.jpg", [("Instagram", "https://www.instagram.com/ponna.dj/"),
                             ("Linktree", "https://linktr.ee/pons6"),
                             ("YouTube", "https://youtu.be/9k8yLqQ2vUA")])}
      {member("Lexit", "DJ · productora — indie dance", "DJ · producer — indie dance",
              "m-lexit.jpg", [("Instagram", "https://www.instagram.com/dj_lexit/")])}
      {member("Daybo", "DJ · productor — techno", "DJ · producer — techno",
              "m-daybo.jpg", [("Instagram", "https://www.instagram.com/daybo.ofc/")])}
      {member("Jacky", "DJ · productora & designer", "DJ · producer & designer", "m-jacky.jpg",
              [("Instagram", "https://www.instagram.com/jacky_musicproducer/"), ("Linktree", "https://linktr.ee/Jacky_")])}
      {member("Arkaos", "DJ · promotor & booker — techno · minimal · dub · folktronica",
                              "DJ · promoter & booker — techno · minimal · dub · folktronica",
              "m-jose.jpg", [("Instagram", "https://www.instagram.com/josearkanos/"),
                             ("Mixcloud", "https://www.mixcloud.com/josearkaos/"),
                             ("Farias Lab", "https://lab-ribodesign-ccg-unam.netlify.app")])}
      {member("Poison",
              "Lea · modelo, bailarina profesional y artista escénica — más de 20 años de experiencia en la danza y el movimiento. Combina la expresión artística, la estética visual y la presencia escénica para crear performances dinámicos que conectan el movimiento, la música y la emoción.",
              "Lea · model, professional dancer & performing artist — over 20 years of experience in dance and movement. She combines artistic expression, visual aesthetics and stage presence to create dynamic performances connecting movement, music and emotion.",
              "m-poison.jpg",
              [("Instagram", "https://www.instagram.com/lea.zehla/")])}
      {member("Raukko", "Jaime · DJ & VJ · artista visual", "Jaime · DJ & VJ · visual artist", "m-raukko.jpg",
              [("Instagram", "https://www.instagram.com/raukko.mx/"), ("SoundCloud", "https://soundcloud.com/raukkomx"), ("Personal", "https://www.instagram.com/jaimemunguia/")])}
      {member("Cindie", "DJ Multi-Performer — funkie house · indie dance · tech house. Artista multifacética que combina DJ set con vocales en vivo. Interpretación de danza electrónica y show de fuego en compañía de su flama gemela DJ Psy-AN.", "DJ multi-performer — funkie house · indie dance · tech house. Multifaceted artist blending DJ sets with live vocals. Electronic dance performance and fire show alongside her twin flame DJ Psy-AN.", "m-cindy.jpg",
              [("Instagram", "https://www.instagram.com/cindysfraz/"), ("DJ Psy-AN", "https://www.instagram.com/djpsyan/")])}
      {member("Lorenzana", "Oscar · productor & audio",
                               "Oscar · producer & audio",
              "m-oscar.jpg", [("Instagram", "https://www.instagram.com/oxkarl/"),
                     ("Altazor", "https://www.instagram.com/proyectoaltazor/")])}
      {member("Lida", "DJ — tech house", "DJ — tech house", "m-lida.jpg")}
      {member("Hikuri", "DJ", "DJ", "m-hikuri.jpg", [("Instagram", "https://www.instagram.com/hikur_ik/"), ("Mixcloud", "https://www.mixcloud.com/Hikurik/")])}
      {member("MASH", "Mashaal · DJ — downtempo · dub · tribal house · ethnic fusion · científica", "Mashaal · DJ — downtempo · dub · tribal house · ethnic fusion · scientist", "m-mashaal.jpg",
              (("Instagram", "https://www.instagram.com/darwish.luna.solar/"), ("Sohail Lab", "https://www.sohaillab.com")))}
      {member("Fuentes", "Carlos · DJ", "Carlos · DJ", "m-fuentes.jpg",
              [("Instagram", "https://www.instagram.com/charlieftes/")])}
      {member("Citlally", "Performer", "Performer", "m-citlali.jpg",
              [("Instagram", "https://www.instagram.com/villaloboscitlally/")])}
      {member("DJ Psy-AN", "Performer · fuego & poi · DJ — flama gemela de Cindie", "Performer · fire & poi · DJ — Cindie's twin flame",
              "m-bueno.jpg", [("Instagram", "https://www.instagram.com/djpsyan/"), ("Cindie", "https://www.instagram.com/cindysfraz/")])}
      {member("Majo (nemal_huili)", "Bruja de las pociones y preparados · producción, venue & comida", "Witch of potions & brews · production, venue & food", "m-majo.jpg",
              [("Instagram", "https://www.instagram.com/nemal_huili/")])}
      {member("Zhao", "Luis · performer & video mapping", "Luis · performer & video mapping", "m-zhao.jpg",
              [("Instagram", "https://www.instagram.com/zhao_interactive/")])}
      {member("Emix", "DJ — techno experimental · deep house", "DJ — experimental techno · deep house", "m-emix.jpg")}
      {member("Erin", "Desarrollo digital y arte UV — construye a Brujxs en la pantalla durante el día y, al caer la noche, raya la piel con tinta y trazos que cobran vida en la oscuridad · Arte en línea 👾",
                       "Digital development & UV art — builds Brujxs on screen by day and, when night falls, paints skin with ink and strokes that come alive in the dark · Art online 👾", "m-erin.jpg")}
      {member("Zagal", "DJ — minimal techno · deep techno", "DJ — minimal techno · deep techno", "m-zagal.jpg")}
      {member("Space Boy", "Daniel · arquitecto de la fiesta · instalaciones · fotografía", "Daniel · party architect · installations · photography", "m-daniel.jpg",
              (("Instagram", "https://www.instagram.com/daniel.q.l_/"), ("Doma Taller", "https://domataller.com.mx")))}
    </ul>
  </div>
</section>'''

# ============================================================ RITUALES
# ============================================================ RITUALES (lista + páginas por ritual)
_RIT_BODY = """%%RITCARDS%%
"""

def ph(src, cap_es, cap_en, alt):
    return f'<div class="ph"><img src="{src}" alt="{alt}" loading="lazy"><span>{b(cap_es,cap_en)}</span></div>'

from galerias import RITUALES

def rit_cards(upcoming=False):
    out=[]
    for r in RITUALES:
        if bool(r.get("link")) != upcoming: continue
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
    <style>
      .rtabs{{display:flex;gap:10px;margin:18px 0 26px}}
      .rtab{{font:inherit;letter-spacing:.08em;text-transform:uppercase;font-size:.85em;padding:10px 22px;border-radius:999px;cursor:pointer;background:transparent;color:#cfc6f5;border:1px solid rgba(152,135,239,.35)}}
      .rtab.on{{background:rgba(152,135,239,.18);color:#fff;border-color:rgba(152,135,239,.8)}}
    </style>
    <div class="rtabs" role="tablist">
      <button class="rtab on" id="rtab-fut" onclick="bxRT('fut')">{b("Próximos","Upcoming")}</button>
      <button class="rtab" id="rtab-pas" onclick="bxRT('pas')">{b("Pasados","Past")}</button>
    </div>
    <div id="rit-fut">
      <div class="rit-grid">
{rit_cards(upcoming=True)}
      </div>
    </div>
    <div id="rit-pas" hidden>
      <div class="rit-reel">
        <video src="aq2-reel.mp4" poster="aq2-reel-poster.jpg" autoplay muted loop playsinline controls preload="metadata"></video>
        <p class="reel-credit">Aquelarre II · {b("reel de","reel by")} <a class="lk" href="https://www.instagram.com/il_harryvidaurri" target="_blank" rel="noopener">Harry Vidaurri</a></p>
      </div>
      <div class="rit-grid">
{rit_cards()}
      </div>
      <p class="ph-credit">{b("El archivo crece conforme el equipo elige fotos de cada ritual.","The archive grows as the team picks photos from each ritual.")}</p>
    </div>
    <script>
      window.bxRT = function(t){{
        document.getElementById('rit-fut').hidden = t!=='fut';
        document.getElementById('rit-pas').hidden = t!=='pas';
        document.getElementById('rtab-fut').classList.toggle('on', t==='fut');
        document.getElementById('rtab-pas').classList.toggle('on', t==='pas');
        var v=document.querySelector('#rit-pas video'); if(v) t==='pas' ? v.play() : v.pause();
      }};
    </script>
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
        <h3>Raukko <span>— Demon Fire on Aries Vol. 1 · SoundCloud</span></h3>
        <iframe class="sc" title="Raukko — Demon Fire on Aries Vol. 1" loading="lazy" src="https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Fraukkomx%2Fdemon-fire-on-aries-vol1&color=%239887ef&auto_play=false&hide_related=true&show_comments=false&visual=false"></iframe>
      </div>
      <div class="radio-card">
        <h3>Raukko <span>— Valenzuelos After Vol. 1 · SoundCloud</span></h3>
        <iframe class="sc" title="Raukko — Valenzuelos After Vol. 1" loading="lazy" src="https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Fraukkomx%2Fvalenzuelosafter1&color=%239887ef&auto_play=false&hide_related=true&show_comments=false&visual=false"></iframe>
      </div>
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
      <img src="merch-1.jpg" alt="Playera y gorra Brujxs Collection en el bosque — ropa del colectivo de artistas de Morelos" loading="lazy">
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
  <p class="lead">{b("Canales oficiales: Passline para Brujo y nuestro Instagram para Electronic Woods. Sin reventa, sin terceros.",
                     "Official channels: Passline for Brujo and our Instagram for Electronic Woods. No resale, no third parties.")}</p>
</div>

<section id="tickets" style="padding-top:30px">
  <div class="in">
    <div class="tix-card">
      <h3>Brujo · A Dream Techno Party</h3>
      <p class="meta">{b("Sábado 16 de enero · Garden Haus Social Club, centro de Cuernavaca · desde las 9 pm · solo +18",
                         "Saturday, January 16 · Garden Haus Social Club, downtown Cuernavaca · from 9 pm · 18+ only")}</p>
      <div class="tix-prices">
        <div><b>$70 <small>MXN</small></b><span>{b("Preventa — Passline","Presale — Passline")}</span></div>
        <div><b>$100 <small>MXN</small></b><span>{b("Puerta","Door")}</span></div>
      </div>
      <p class="tix-note">{b("Techno mexicano toda la noche: Jacky, Hikur, Zagal, Ponna y Emix, con el performance en vivo de Poison y Zhao.",
                             "Mexican techno all night: Jacky, Hikur, Zagal, Ponna & Emix, with a live performance by Poison & Zhao.")}</p>
      <a class="col-cta" href="https://www.passline.com/eventos/brujo-a-dream-techno-party">{b("Comprar en Passline","Buy on Passline")}</a>
      &nbsp; <a class="lk" href="brujo.html">{b("Ver el evento →","See the event →")}</a>
    </div>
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

brujo = f"""<div class="page-head">
  <h1>Brujo <span style="opacity:.65">· A Dream Techno Party</span></h1>
  <p class="lead">{b("La noche techno de Brujxs en el centro de Cuernavaca. Sábado 16 de enero · Garden Haus Social Club · desde las 9 pm, DJs a partir de las 10 pm · solo +18.",
                     "The Brujxs techno night in downtown Cuernavaca. Saturday, January 16 · Garden Haus Social Club · from 9 pm, DJs from 10 pm · 18+ only.")}</p>
</div>

<section style="padding-top:16px">
  <div class="in">
    <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:26px;align-items:start">
      <img src="brujo-flyer.jpg" alt="Flyer de Brujo, A Dream Techno Party de Brujxs Collective en Garden Haus Social Club, Cuernavaca" style="width:100%;border-radius:18px;border:1px solid rgba(152,135,239,.22)">
      <div>
        <div class="tix-card" style="margin-top:0">
          <h3>{b("La noche","The night")}</h3>
          <p class="meta">{b("Puro talento de la escena de Morelos tocando techno mexicano toda la noche.",
                             "Pure Morelos-scene talent playing Mexican techno all night.")}</p>
          <p class="tix-note" style="font-size:1.05em;line-height:1.9"><b>Jacky</b> · <b>Hikur</b> · <b>Zagal</b> · <b>Ponna</b> · <b>Emix</b><br>
          {b("Performance en vivo:","Live performance:")} <b>Poison</b> &amp; <b>Zhao</b></p>
          <div class="tix-prices">
            <div><b>$70 <small>MXN</small></b><span>{b("Preventa — Passline","Presale — Passline")}</span></div>
            <div><b>$100 <small>MXN</small></b><span>{b("Puerta","Door")}</span></div>
          </div>
          <p class="tix-note">📍 Garden Haus Social Club — Blvd. Benito Juárez 302, Centro, Cuernavaca.<br>
          {b("Si vienes de la CDMX, estamos a una hora: trae a tu crew y hazlo plan de fin de semana.",
             "Coming from Mexico City? We're an hour away: bring your crew and make it a weekend plan.")}</p>
          <a class="col-cta" href="https://www.passline.com/eventos/brujo-a-dream-techno-party">{b("Comprar boletos en Passline","Buy tickets on Passline")}</a>
        </div>
      </div>
    </div>
  </div>
</section>

<section id="passline" style="padding-top:34px">
  <div class="in">
    <h2>{b("Boletos","Tickets")}</h2>
    <p class="lead">{b("Compra tu preventa aquí mismo, sin salir del sitio. Boletos oficiales vía Passline.",
                       "Buy your presale right here, without leaving the site. Official tickets via Passline.")}</p>
    <link rel="preconnect" href="https://www.passline.com">
    <link rel="dns-prefetch" href="https://www.passline.com">
    <div id="pl-box" style="position:relative;border-radius:18px;overflow:hidden;border:1px solid rgba(152,135,239,.25);background:#0a0618;min-height:860px">
      <div id="pl-skel" style="position:absolute;inset:0;display:flex;flex-direction:column;gap:14px;align-items:center;justify-content:center;color:#9887ef;font-size:15px;letter-spacing:.08em">
        <span style="width:34px;height:34px;border:3px solid rgba(152,135,239,.25);border-top-color:#9887ef;border-radius:50%;animation:plspin 1s linear infinite"></span>
        {b("Cargando boletos…","Loading tickets…")}
      </div>
      <style>@keyframes plspin{{to{{transform:rotate(360deg)}}}}</style>
    </div>
    <script>
    (function(){{
      var box=document.getElementById('pl-box');
      if(!box) return;
      function mount(){{
        if(box.dataset.on) return; box.dataset.on='1';
        var f=document.createElement('iframe');
        f.src='https://www.passline.com/eventos/brujo-a-dream-techno-party';
        f.title='Boletos Brujo — Passline';
        f.style.cssText='width:100%;height:860px;border:0;display:block;background:#0a0618;position:relative;z-index:1';
        f.setAttribute('allow','payment');
        f.onload=function(){{var sk=document.getElementById('pl-skel'); if(sk) sk.remove();}};
        box.appendChild(f);
      }}
      if('IntersectionObserver' in window){{
        var io=new IntersectionObserver(function(e){{ if(e[0].isIntersecting){{ mount(); io.disconnect(); }} }},{{rootMargin:'1200px'}});
        io.observe(box);
      }}
      setTimeout(mount,2500);
    }})();
    </script>
    <p class="tix-note" style="margin-top:12px">{b("¿No carga el módulo? Compra directo en","Module not loading? Buy directly on")} <a class="lk" href="https://www.passline.com/eventos/brujo-a-dream-techno-party">Passline</a>.</p>
    <img src="brujo-lineup.jpg" alt="Line-up de Brujo: Jacky, Hikur, Zagal, Ponna, Emix, Poison y Zhao" loading="lazy" style="width:100%;max-width:640px;display:block;margin:34px auto 0;border-radius:18px;border:1px solid rgba(152,135,239,.22)">
  </div>
</section>"""

ew = f"""<section style="padding-top:90px">
  <div class="in">
    <img src="flyer-preview.jpg" alt="Flyer de Electronic Woods II, rave en el bosque de Brujxs Collective" style="width:100%;max-width:720px;display:block;margin:0 auto;border-radius:18px;border:1px solid rgba(152,135,239,.22)">
    <div class="tix-card" style="max-width:720px;margin:26px auto 0">
      <h3>Electronic Woods II</h3>
      <p class="meta">{b("Sábado 20 de febrero · en el bosque · del atardecer al amanecer · cupo limitado a 200 brujxs",
                         "Saturday, February 20 · in the forest · sunset to sunrise · capacity limited to 200 brujxs")}</p>
      <div class="tix-prices">
        <div><b>$150 <small>MXN</small></b><span>{b("Preventa","Presale")}</span></div>
        <div><b>$200 <small>MXN</small></b><span>{b("Puerta","Door")}</span></div>
      </div>
      <p class="tix-note">{b("El ritual vuelve al bosque, ahora del atardecer al amanecer. Dos escenarios, fuego ritual, performers, mapping y arte UV. La ubicación exacta se comparte con tu boleto.",
                             "The ritual returns to the forest, now from sunset to sunrise. Two stages, ritual fire, performers, mapping and UV art. The exact location is shared with your ticket.")}</p>
      <p class="tix-note">{b("¿Cómo se vive una fiesta en el bosque? Mira la galería de","What's a forest party like? See the gallery of")} <a class="lk" href="ritual-electronic-jungle-2.html">Electronic Jungle vol. 2</a>.</p>
      <a class="col-cta" id="ew-passline" href="boletos.html">{b("Boletos — muy pronto en Passline","Tickets — coming soon on Passline")}</a>
    </div>
  </div>
</section>"""

PAGES = [
    ("inicio.html", "Brujxs Collective · Colectivo de artistas de Morelos", "Brujxs Collective · artist collective in Morelos",
     "Colectivo de artistas de Morelos, Morelos. Fiestas de techno, tech house y psytrance, raves en el bosque y booking de DJs en Morelos y CDMX.", landing),
    ("manifiesto.html", "Manifiesto | Brujxs Collective · Cuernavaca", "Manifesto | Brujxs Collective",
     "Metas, visión y el Decreto del Bosque de Brujxs Collective, colectivo de música electrónica de Cuernavaca, Morelos.", manifiesto),
    ("manada.html", "DJs de techno en Cuernavaca | Brujxs Collective", "Techno DJs in Cuernavaca | Brujxs Collective",
     "Conoce a Brujxs Collective: el colectivo de artistas, danza y performance de la escena electrónica de Cuernavaca, Morelos.", manada + BOOKING),
    ("rituales.html", "Fiestas de música electrónica en Cuernavaca | Brujxs", "Electronic music parties in Cuernavaca | Brujxs",
     "Así se viven las fiestas y raves de Brujxs Collective en Cuernavaca y cerca de CDMX: fotos, videos y recaps de cada ritual.", rituales),
    ("radio.html", "Sets de techno para escuchar | Brujxs Radio", "Techno sets to listen to | Brujxs Radio",
     "Sets de techno, tech house y psytrance de lxs DJs de Brujxs Collective, colectivo de música electrónica de Cuernavaca.", radio),
    ("merch.html", "Merch | Brujxs Collective · Cuernavaca", "Merch | Brujxs Collective",
     "Brujxs Collection — la ropa del colectivo de artistas de Morelos. Ropa para almas libres.", merch),
    ("boletos.html", "Electronic Woods · Rave en el bosque cerca de CDMX", "Electronic Woods · Forest rave near CDMX",
     "Electronic Woods: fiesta de música electrónica de Brujxs Collective en el bosque, Cuernavaca, Morelos. Sábado 20 de febrero, del atardecer al amanecer. Preventa $150.", boletos + BOOKING),
    ("ew.html", "Electronic Woods II · Rave en el bosque | Brujxs Collective", "Electronic Woods II · Forest rave | Brujxs Collective",
     "Electronic Woods II: la rave en el bosque de Brujxs Collective, cerca de Cuernavaca y CDMX. Sábado 20 de febrero, del atardecer al amanecer. Preventa $150.", ew),
    ("brujo.html", "Brujo · Fiesta techno en Cuernavaca | Brujxs Collective", "Brujo · Techno party in Cuernavaca | Brujxs Collective",
     "Brujo, A Dream Techno Party: la fiesta techno de Brujxs Collective en Garden Haus Social Club, centro de Cuernavaca. Sábado 16 de enero, 9 pm, +18. Preventa $70 en Passline.", brujo + BOOKING),
]

SHELL = f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
<title>Brujxs Collective · Colectivo de artistas de Morelos</title>
<meta name="description" content="Colectivo de artistas de Morelos, Morelos. Fiestas de techno, tech house y psytrance, raves en el bosque y booking de DJs en Morelos y CDMX.">
<meta property="og:site_name" content="Brujxs Collective">
<meta property="og:title" content="Brujxs Collective · Colectivo de artistas de Morelos">
<meta property="og:description" content="Colectivo de artistas de Morelos, Morelos. Fiestas, raves y booking.">
<meta property="og:type" content="website">
<meta property="og:image" content="https://brujxs.mx/og-cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="favicon-32.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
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
  if (p && /^[a-z0-9-]+(\\.html)?$/.test(p)) document.getElementById("stage").src = p + location.hash;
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
