from html import escape
from pathlib import Path
from content import PAPERS, CV, TALKS, EMAIL, ORCID, ZBMATH, SPIE, VISITS

base = Path(__file__).resolve().parents[1]
root = base / 'dist' if (base / 'dist').is_dir() else base
SITE_URL = 'https://federicothiella.github.io'
PAGES = {'it': 'index.html', 'en': 'en/index.html'}
ICONS = {
  "doc": '<path d="M5 3h9l5 5v13H5z M14 3v6h5 M8 13h8 M8 16h6"/>',
  "mail": '<rect x="2.5" y="5" width="19" height="14" rx="1.2"/><path d="m3.5 6 8.5 7 8.5-7"/>',
  "book": '<path d="M3 4.5c3-.7 6.3-.3 9 1.5 2.7-1.8 6-2.2 9-1.5v14c-3-.7-6.3-.3-9 1.5-2.7-1.8-6-2.2-9-1.5z M12 6v14"/>',
  "cap": '<path d="m2 9 10-5 10 5-10 5z M6 11v5c4 3.5 8 3.5 12 0v-5 M22 9v7"/>',
  "talk": '<path d="M2 4h20 M4 4v13h16V4 M12 17v3 M8 22l4-3 4 3 M7 13l4-4 3 2 3-4"/>',
  "place": '<path d="M19.5 10c0 5.3-7.5 11-7.5 11S4.5 15.3 4.5 10a7.5 7.5 0 1 1 15 0z"/><circle cx="12" cy="10" r="2.5"/>',
  "download": '<path d="M12 3v12m-5-5 5 5 5-5 M4 16v4h16v-4"/>',
}
def icon(key):
    return f'<svg aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.45" stroke-linejoin="round" stroke-linecap="round">{ICONS[key]}</svg>'

def build(lang):
    en=lang=="en"
    def t(it,english):
        return english if en else it
    prefix="../" if en else ""
    other=prefix + PAGES[t('en', 'it')]
    canonical = f'{SITE_URL}/{PAGES[lang]}'
    alternates = '\n'.join(
        f'<link rel="alternate" hreflang="{language}" href="{SITE_URL}/{path}">'
        for language, path in PAGES.items()
    )
    pdf=f'{prefix}assets/Federico-Thiella-CV-{lang.upper()}.pdf'
    home=t('Profilo','Profile')
    pubs=t('Pubblicazioni','Publications')
    talks=t('Seminari','Talks')
    visits=t('Visite','Visits')
    switch=f'<a lang="{t("en","it")}" hreflang="{t("en","it")}" class="language" href="{other}?lang={t("en","it")}" aria-label="{t("English version","Versione italiana")}">{t("EN","IT")}</a>'
    nav=''.join(f'<a href="#{key}">{label}</a>' for key,label in [('profilo',home),('pubblicazioni',pubs),('curriculum','Curriculum'),('seminari',talks),('visite',visits)])
    papers=[]
    for idx,title,date_it,date_en,it,eng in PAPERS:
        title=escape(title)
        papers.append(f'''<article class="paper">
  <div class="meta"><span class="tag">Preprint</span><span>{t(date_it,date_en)}</span></div>
  <h3 lang="en"><a href="https://arxiv.org/abs/{idx}">{title}</a></h3>
  <div class="paper-links"><a href="https://arxiv.org/abs/{idx}">arXiv:{idx}</a><span aria-hidden="true">/</span><a aria-label="PDF · {title}" href="https://arxiv.org/pdf/{idx}">PDF</a></div>
  <details><summary>{t('Sintesi','Summary')}</summary><p>{t(it,eng)}</p></details>
</article>''')
    chrono=[]
    for dateit,dateen,degreeit,degreeen,inst_it,inst_en,details_it,details_en in CV:
        details = ''.join(f'<p class=details>{escape(line)}</p>' for line in t(details_it,details_en).splitlines())
        chrono.append(f'<article class="entry"><div class="date">{t(dateit,dateen)}</div><h3>{t(degreeit,degreeen)}</h3><p>{t(inst_it,inst_en)}</p>{details}</article>')
    events=[]
    for iso,it,en_date,title,inst_it,inst_en,link in TALKS:
        inst=escape(t(inst_it,inst_en))
        if link:
            inst=f'<a class="subtle-link" href="{link}">{inst}</a>'
        events.append(f'<article class="entry"><time class="date" datetime="{iso}">{t(it,en_date)}</time><h3 lang="en">{escape(title)}</h3><p>{inst}</p></article>')
    def section(key,symbol,title,side,body):
        return f'<section id="{key}" class="chapter"><div class="chapter-grid wrap"><div class="chapter-intro">{icon(symbol)}<h2>{title}</h2>{side}</div><div class="records">{body}</div></div></section>'
    pubsection=section('pubblicazioni','book',t('Pubblicazioni<br> e preprint','Publications<br> and preprints'),'', ''.join(papers))
    cvsection=section('curriculum','cap','Curriculum',f'<a class="resource" href="{pdf}" download>{icon("download")} {t("CV sintetico","Short CV")} <span>PDF</span></a>', ''.join(chrono))
    org=f'<aside class="organize"><b>{t("Organizzazione","Seminar organisation")}</b><p>{t("Co-organizzo","I co-organise")} <a href="{SPIE}">S.P.I.E. Dini</a>, {t("il ciclo di seminari dei dottorandi in Matematica dell’Università di Firenze.","the mathematics PhD seminar series at the University of Florence.")}</p></aside>'
    talksection=section('seminari','talk',talks,'',''.join(events)+org)
    visit_entries=[]
    for date_it,date_en,institution,details_it,details_en,link in VISITS:
        resource=f'<a class="small-link" href="{link}">{t("Scheda del dottorato","Doctoral programme record")}</a>' if link else ''
        visit_entries.append(f'<article class="entry"><div class="date">{t(date_it,date_en)}</div><h3>{institution}</h3><p>{t(details_it,details_en)}</p>{resource}</article>')
    visitsection=section('visite','place',t('Periodi di visita','Research visits'),'', ''.join(visit_entries))
    dept=t('Dipartimento di Matematica e Informatica “Ulisse Dini”','Department of Mathematics and Computer Science “Ulisse Dini”')
    description=t('Federico Thiella, dottorando in Matematica a Firenze. Ricerca in geometria complessa non kähleriana, varietà LVMB e geometria torica.','Federico Thiella, PhD student in mathematics in Florence. Research in non-Kähler complex geometry, LVMB manifolds and toric geometry.')
    return f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Federico Thiella · {t('Geometria complessa','Complex geometry')}</title>
<meta name="description" content="{description}"><meta name="theme-color" content="#faf9f6">
<link rel="canonical" href="{canonical}">
{alternates}
<script src="{prefix}assets/language.js"></script>
<link rel="icon" href="{prefix}assets/favicon.png" type="image/png">
<link rel="stylesheet" href="{prefix}assets/style.css">
<script src="{prefix}assets/site.js" defer></script>
<noscript><style>@media(max-width:760px){{.menu-btn{{display:none}}#mobile-nav[hidden]{{display:flex!important}}}}</style></noscript>
</head><body>
<a class="skip" href="#profilo">{t("Vai al contenuto","Skip to content")}</a>
<header><div class="wrap bar">
<a class="brand" href="#profilo" aria-label="Federico Thiella"><span class="monogram" aria-hidden="true">ft.</span><span>Federico Thiella</span></a>
<nav aria-label="{t('Sezioni','Sections')}">{nav}</nav>
<div class="tools">{switch}<button class="menu-btn" type="button" aria-controls="mobile-nav" aria-expanded="false" aria-label="Menu"><span></span><span></span><span></span></button></div>
</div><nav id="mobile-nav" class="mobile-nav" aria-label="{t('Sezioni su mobile','Mobile sections')}" hidden>{nav}</nav></header>
<main>
<section class="intro" id="profilo"><div class="wrap hero">
<div class="bio"><p class="kicker"><i></i>{t("Geometria complessa","Complex geometry")}</p>
<h1>Federico <em>Thiella</em></h1>
<p class="position">{t("Dottorando in Matematica","PhD student in Mathematics")}</p>
<p class="university">{t("Università degli Studi di Firenze","University of Florence")}</p>
</div>
<div class="research"><p class="blurb">{t("Studio varietà complesse non kähleriane. Mi interessano in particolare le varietà LVMB, le metriche hermitiane speciali e la geometria torica.","I study non-Kähler complex geometry. My research focuses on LVMB manifolds, special Hermitian metrics and toric geometry.")}</p>
<div class="actions"><a class="btn primary" href="#curriculum">{icon("doc")}Curriculum vitae</a><a class="btn secondary" href="mailto:{EMAIL}">{icon("mail")}{t("Contattami","Email me")}</a></div></div>

</div></section>
{pubsection}{cvsection}{talksection}{visitsection}
</main>
<footer><div class="wrap foot">
<div><div class="footer-name">Federico Thiella</div><p>{dept}<br>{t("Università degli Studi di Firenze","University of Florence")}</p></div>
<div class="foot-contact">
<a href="mailto:{EMAIL}">{EMAIL}</a>
<div class="foot-profiles">
<a href="{ORCID}" rel="me"><img src="{prefix}assets/orcid.svg" width="16" height="16" alt="">ORCID</a>
<a href="{ZBMATH}" rel="me"><img src="{prefix}assets/zbmath.svg" width="16" height="16" alt="">zbMATH Open</a>
</div>
<a class="toplink" href="#profilo">{t("Torna al profilo","Back to profile")}</a>
</div>
</div></footer>
</body></html>'''

if __name__ == '__main__':
    for lang, path in PAGES.items():
        (root / path).write_text(build(lang), encoding='utf-8')

    (root / 'robots.txt').write_text(
        f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n',
        encoding='utf-8',
    )
    urls = '\n'.join(f'  <url><loc>{SITE_URL}/{path}</loc></url>' for path in PAGES.values())
    (root / 'sitemap.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n',
        encoding='utf-8',
    )
