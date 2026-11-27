"""Render the Fabularia preview from its curated editorial selection."""

from datetime import date
from html import escape
import json
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
POSTS = json.loads((ROOT / "editorial.json").read_text())
SITE = "https://tuwebentresdias.github.io/revista-fabularia/"
ORIGINAL = "https://revistafabulariava.wordpress.com/"
EMAIL = "contacto.fabularia@gmail.com"
PHONE = "+5493735419022"
PHONE_LABEL = "+54 9 3735 41-9022"
FACEBOOK = "https://www.facebook.com/revistafabularia/"
INSTAGRAM = "https://www.instagram.com/revistafabularia/"
MONTHS = ("enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre").split()
CATEGORIES = ("Entrevistas", "Música", "Literatura", "Comunidad")


def date_label(post):
    stamp = date.fromisoformat(post["date"])
    return f"{stamp.day} de {MONTHS[stamp.month - 1]} de {stamp.year}"


def picture(post, base="", eager=False):
    priority = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img src="{base}assets/{post["slug"]}.webp" alt="{escape(post["alt"])}" {priority}>'


def card(post, base=""):
    return f'''
    <article class="story" data-category="{escape(post["category"])}">
      <a class="story-media" href="{base}notas/{post["slug"]}/" tabindex="-1" aria-hidden="true">{picture(post, base)}</a>
      <div class="story-copy">
        <div class="story-meta"><span>{post["category"]}</span><time datetime="{post["date"]}">{date_label(post)}</time></div>
        <h3><a href="{base}notas/{post["slug"]}/">{escape(post["title"])}</a></h3>
        <p>{escape(post["deck"])}</p>
      </div>
    </article>'''


def page(title, description, contents, *, base="", path="", image="antonella-gomez"):
    return f'''<!DOCTYPE html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <meta name="theme-color" content="#18382d">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta property="og:type" content="website">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{SITE}{path}">
  <meta property="og:image" content="{SITE}assets/{image}.webp">
  <link rel="icon" type="image/png" href="{base}assets/fabularia.png">
  <link rel="stylesheet" href="{base}assets/site.css">
  <script defer src="{base}assets/site.js"></script>
</head>
<body>
  <a class="skip" href="#contenido">Ir al contenido</a>
  <div class="topline"><div class="shell"><span>Revista de Arte &amp; Cultura</span><span>Villa Ángela · Chaco</span></div></div>
  <header class="site-header">
    <div class="shell header-inner">
      <a class="brand" href="{base or "./"}"><img src="{base}assets/fabularia.png" width="36" height="36" alt="">Fabularia</a>
      <nav aria-label="Navegación principal">
        <a href="{base}#archivo">Archivo</a><a href="{base}#revista">La revista</a><a class="nav-cta" href="{base}#publicidad">Anunciá <span class="arrow" aria-hidden="true">↗</span></a>
      </nav>
    </div>
  </header>
  <main id="contenido">{contents}
  </main>
  <footer class="site-footer" id="contacto">
    <div class="shell footer-grid">
      <div><a class="brand" href="{base or "./"}"><img src="{base}assets/fabularia.png" width="36" height="36" alt="">Fabularia</a>
      <p>Revista de Arte &amp; Cultura.<br>Hecha en Villa Ángela, Chaco.</p></div>
      <div><h2>Explorá</h2><a href="{base}#archivo">Archivo de notas</a><a href="{base}#revista">Quiénes somos</a><a href="{base}#publicidad">Publicidad y prensa</a></div>
      <div><h2>Contacto</h2><a href="mailto:{EMAIL}">{EMAIL}</a><a href="tel:{PHONE}">{PHONE_LABEL}</a><div class="footer-social"><a href="{INSTAGRAM}">Instagram <span class="arrow" aria-hidden="true">↗</span></a><a href="{FACEBOOK}">Facebook <span class="arrow" aria-hidden="true">↗</span></a></div></div>
    </div>
    <div class="shell colophon"><span>Revista Fabularia</span><a href="{ORIGINAL}">WordPress original <span class="arrow" aria-hidden="true">↗</span></a></div>
  </footer>
</body>
</html>
'''


def homepage():
    lead = POSTS[0]
    categories = "".join(
        f'<button type="button" data-filter="{escape(label)}" aria-pressed="{str(label == "Todas").lower()}">{label}</button>'
        for label in ("Todas", *CATEGORIES)
    )
    subjects = quote("Consulta por publicidad en Revista Fabularia")
    message = quote("Hola, Fabularia. Quisiera consultar por publicidad. Mi marca o proyecto es: ")
    whatsapp = f"https://wa.me/{PHONE[1:]}?text={message}"
    content = f'''
    <div class="shell">
      <section class="hero" aria-labelledby="portada">
        <div class="hero-copy">
          <p class="label light"><span class="dot"></span> Revista Fabularia</p>
          <h1 id="portada">Historias que<br>nacen <em>acá.</em></h1>
          <p class="hero-deck">Arte, cultura y voces del Chaco. Una revista hecha en Villa Ángela para descubrir lo que pasa cerca.</p>
          <a class="button orange" href="#archivo">Explorá el archivo <span aria-hidden="true">↓</span></a>
        </div>
        <a class="hero-photo" href="notas/{lead["slug"]}/">
          {picture(lead, eager=True)}
          <div class="hero-caption"><div><span class="label">Del archivo · Entrevista</span><strong>Antonella Gómez</strong><span class="photo-credit">Foto de Dana Rigueras</span></div><span class="round-arrow" aria-hidden="true">↗</span></div>
        </a>
      </section>
      <section class="archive" id="archivo" aria-labelledby="archivo-title">
        <div class="section-intro" data-reveal>
          <p class="label"><span class="dot"></span> 2018–2020</p>
          <h2 id="archivo-title">Archivo <em>Fabularia</em></h2>
          <p>Volvé a las entrevistas, los encuentros y los proyectos que la revista retrató en Chaco.</p>
        </div>
        <div class="filters" aria-label="Filtrar notas por tema" hidden>{categories}</div>
        <p class="sr-only" role="status" id="resultados"></p>
        <div class="story-grid">{"".join(card(p) for p in POSTS[1:])}</div>
        <a class="text-link archive-more" href="{ORIGINAL}">Ver todo el archivo original <span class="arrow" aria-hidden="true">↗</span></a>
      </section>
      <section class="about" id="revista" aria-labelledby="revista-title" data-reveal>
        <div class="about-mark"><img src="assets/fabularia.png" width="192" height="192" alt="" loading="lazy"></div>
        <div class="about-copy">
          <p class="label"><span class="dot"></span> La revista</p>
          <h2 id="revista-title">Una mirada desde <em>Villa Ángela.</em></h2>
          <p>Fabularia nació como una revista digital de Villa Ángela para contar lo que pasa en la ciudad a través de las personas que la habitan. En sus páginas conviven artistas, emprendimientos y proyectos de la comunidad chaqueña.</p>
          <a class="text-link" href="{ORIGINAL}que-es-fabularia/">Conocé la historia de la revista <span class="arrow" aria-hidden="true">↗</span></a>
        </div>
      </section>
      <section class="advertise" id="publicidad" aria-labelledby="publicidad-title" data-reveal>
        <div>
          <p class="label light"><span class="dot"></span> Publicidad · Contenido · Prensa</p>
          <h2 id="publicidad-title">Anunciá en <em>Fabularia.</em></h2>
          <p>Si tenés una marca, un emprendimiento o una actividad cultural, contanos qué querés difundir. Escribinos para consultar por publicidad o conversar sobre contenido y prensa.</p>
          <div class="action-row">
            <a class="button orange" href="{whatsapp}">Consultar por WhatsApp <span class="arrow" aria-hidden="true">↗</span></a>
            <a class="text-link pale" href="mailto:{EMAIL}?subject={subjects}&amp;body={message}">Escribir por correo <span class="arrow" aria-hidden="true">↗</span></a>
          </div>
        </div>
        <span class="ad-letter" aria-hidden="true">F</span>
      </section>
    </div>'''
    return page("Revista Fabularia · Arte y cultura en Chaco",
                "Revista de arte y cultura hecha en Villa Ángela, Chaco. Explorá sus entrevistas y notas, y consultá por publicidad, contenido y prensa.", content)


def article(post):
    base = "../../"
    credit = escape(post["credit"])
    photo_label = f"Fotografía: {credit}" if credit else "Imagen publicada en Revista Fabularia"
    related = [p for p in POSTS if p != post]
    related.sort(key=lambda p: p["category"] != post["category"])
    body = f'''
    <article class="shell article-page">
      <a class="text-link back" href="{base}#archivo"><span class="arrow" aria-hidden="true">←</span> Volver al archivo</a>
      <header class="article-head">
        <p class="label"><span class="dot"></span> {post["category"]} · Archivo</p>
        <h1>{escape(post["title"])}</h1>
        <p>{escape(post["deck"])}</p>
        <div class="byline"><span>{escape(post["author"])}</span><time datetime="{post["date"]}">{date_label(post)}</time></div>
      </header>
      <figure class="article-figure">{picture(post, base, eager=True)}<figcaption>{photo_label}</figcaption></figure>
      <div class="article-body">
        <p>{escape(post["intro"])}</p><p>{escape(post["detail"])}</p>
        <a class="button orange" href="{post["source"]}">Leer la nota completa <span class="arrow" aria-hidden="true">↗</span></a>
      </div>
    </article>
    <section class="shell related" aria-labelledby="related-title">
      <h2 id="related-title">Más del archivo</h2>
      <div class="story-grid">{"".join(card(p, base) for p in related[:3])}</div>
    </section>'''
    return page(f'{post["title"]} · Revista Fabularia', post["deck"], body,
                base=base, path=f'notas/{post["slug"]}/', image=post["slug"])


if __name__ == "__main__":
    (ROOT / "index.html").write_text(homepage(), encoding="utf-8")
    for post in POSTS:
        directory = ROOT / "notas" / post["slug"]
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "index.html").write_text(article(post), encoding="utf-8")
