"""Baut die drei Sprachseiten aus einer Vorlage: / (EN), /fr/, /de/, dazu die Weiterleitung /en/ -> /. Layout seit 12.12.2026: Swiss editorial grid.

Aufruf im Repo-Ordner:  python tools/build_pages.py
Seit 12.12.2026 (Abend) ist Nachtblau die Hauptseite (assets/style.css + assets/theme-night.css, auch auf
Impressum/Datenschutz/Workspace). Die gruene Fassung bleibt als Alternative unter /green/ (noindex).
Vorerst kein Logo und kein Tab-Symbol (Ephraim 12.12.2026), daher <link rel="icon" href="data:,">.
Texte stehen unten in TEXT. Buchungslink: BOOKING_URL setzen, dann neu bauen.
Kein Skript auf der Seite, keine Dritt-Ressourcen (CSP default-src 'none').
"""
import hashlib
import html
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://ephraim-e-stiefel.github.io/"
MAIL = "ephraim.e.stiefel@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ephraim-e-stiefel-218512229/"
UPDATED = "15.12.2026"

# Cache-Busting: GitHub Pages laesst Browser style.css 10 Min. cachen. Ohne Versionsnummer zeigte ein Handy
# am 12.12.2026 das neue HTML mit der alten CSS (kaputtes Layout). Die Nummer folgt dem Dateiinhalt.
CSS_VER = hashlib.sha1((ROOT / "assets" / "style.css").read_bytes()).hexdigest()[:8]
NIGHT_CSS = ROOT / "assets" / "theme-night.css"
NIGHT_VER = hashlib.sha1(NIGHT_CSS.read_bytes()).hexdigest()[:8] if NIGHT_CSS.exists() else "0"
STATIC_PAGES = ["impressum.html", "privacy.html", "workspace.html"]  # handgeschrieben, nur der CSS-Link wird angepasst

# Google-Kalender-Terminplan. Solange leer, oeffnet der Knopf eine Mail mit Betreff "Termin".
BOOKING_URL = "https://calendar.app.google/MesAZ9YCL9pASjjz5"

PATHS = {"en": "", "fr": "fr/", "de": "de/"}
ORDER = ["en", "fr", "de"]
NAMES = {"en": "English", "fr": "Français", "de": "Deutsch"}

NO_ICON = '<link rel="icon" href="data:,">'  # leeres Tab-Symbol, verhindert auch die Anfrage nach /favicon.ico
CSP = ("default-src 'none'; img-src 'self' data:; style-src 'self'; font-src 'self'; base-uri 'none'; form-action 'none'")

# Aufbau seit 2.12.2026 (Coaching Laurent 30.11.): oben Herausforderung, Loesung, Nutzen aus Kundensicht.
# Texte aus den One-Pagern (AIS-OS projects/geschaeftsstrategie/one-pager/). Keine Preise, keine versprochenen Zahlen.
# Seit 12.12.2026 auf LinkedIn-Linie: "Transformation Partner | Digital Strategy & AI", keine Firmengroesse,
# keine Region ausser Genf als Standort, kein "KMU" als Einschraenkung. Umsetzung als eine Karte, Betreuung nach Bedarf.
TEXT = {
    "en": {
        "title": "Ephraim Stiefel: transformation partner, digital strategy and AI",
        "desc": "Transformation partner for digital strategy and AI. I help companies earn more from the way they already work, with data and AI where it actually pays off. First call is free.",
        "skip": "Skip to content", "nav_label": "Sections", "lang_label": "Language",
        "nav": ["Challenge", "Solution", "Value", "About"],
        "book_short": "Book a call",
        "badge_free": "First call is free", "badge_lang": "English | French | German",
        "h1": "Transformation partner.", "h1_accent": "Digital strategy and AI.",
        "lead": "I help companies earn more from the way they already work, with data and AI where it actually pays off.",
        "btn_start": "Start a conversation", "btn_mail": "Send an email",
        "hero_small": "30 minutes, booked directly in my calendar.",
        "photo_alt": "Portrait of Ephraim Stiefel",
        "photo_role": "Transformation partner", "photo_place": "Geneva",
        "ch_label": "The challenge", "ch_h2": "Where does AI pay off in your company?",
        "ch_p": ["AI is changing how companies work. Most leaders know that. The real question is a different one: where does it pay off in your company, where do you start, and what rules apply to your data?",
                 "In Switzerland, lack of know-how is the number one obstacle SMEs name (ZKB 2026). The software is not what is missing."],
        "so_label": "The solution", "so_h2": "Understand. Change what pays off. Keep it running.",
        "so_p": "I start by understanding how your business runs. Where does time get lost, and where is there profit potential to unlock? Sometimes it sits in a process, sometimes in pricing and margins or in data you already have but barely use. Then I change what needs changing and make sure it keeps working. Data and AI are my main tools, not the goal.",
        "offers": [
            ("Diagnostic", "In one to two weeks, an opportunity map of your company: where time, cost and margin can be gained, on the cost side and on the revenue side, each opportunity with an estimated value, and a clear recommendation on where to start. The starting point for every project."),
            ("Implementation", "The solution that fits what we found: automating recurring processes, an AI assistant that knows your company, or other data solutions for margin and profit growth. Built on your existing systems."),
            ("Ongoing support, when needed", "Once it runs, I stay available: updates, new tasks, questions from your team. As much as you need, when you need it."),
        ],
        "so_note": "Your existing systems stay in place. Nothing reaches your customers without a person on your team checking it first.",
        "va_label": "What you gain", "va_h2": "What changes for you.",
        "values": [
            ("More profit, not only lower costs", "You see where margin is made and where it leaks, and how to grow it."),
            ("Time for expert work", "Less time on the repetitive work around the work. More time for what needs your team's expertise."),
            ("Measured results", "We agree at the start what counts, time saved or margin for example, and measure it before and after."),
            ("Everything stays with you", "Your tools and your accounts. No new software to run, no data on my side."),
        ],
        "va_note": "",
        "ab_label": "About", "ab_h2": "Ephraim Stiefel, Geneva",
        "ab_p": "I started in audit at PwC. Today I drive digital and AI projects at dsm-firmenich, an international group, Master's in Business Analytics and machine learning research at the University of Geneva on the side. My own work runs every day on an AI system I built myself. That is the approach I bring to companies: digital strategy, process optimization and AI, measured by results.",
        "cv": [("Focus", "Digital strategy, process optimization, AI"),
               ("Today", "Digital and AI projects at dsm-firmenich"), ("Started in", "Audit at PwC"),
               ("Languages", "English, French, German")],
        "linkedin": "LinkedIn profile",
        "ct_label": "Contact", "ct_h2": "Let's see what is worth doing in your company.",
        "ct_p": "The first call is free: 30 minutes, in English, French or German. Book it directly in my calendar.",
        "ct_p2": "Prefer to write? The email opens with three short questions. Answer as much as you like.",
        "legal": "Legal notice", "privacy": "Privacy", "updated": "Updated",
        "mail_subject": "Conversation request (website)",
        "mail_body": "Hello Ephraim,\r\n\r\n1. What does your company do, and how many people work there?\r\n2. Where does the most time go today, or where do things get stuck?\r\n3. What would a good result look like for you?\r\n\r\n",
        "book_subject": "Book a 30-minute call",
    },
    "fr": {
        "title": "Ephraim Stiefel : partenaire de transformation, stratégie digitale et IA",
        "desc": "Partenaire de transformation en stratégie digitale et IA, à Genève. J'aide les entreprises à tirer davantage de leur fonctionnement actuel, avec les données et l'IA là où elles rapportent vraiment. Premier échange offert.",
        "skip": "Aller au contenu", "nav_label": "Sections", "lang_label": "Langue",
        "nav": ["Défi", "Solution", "Avantages", "À propos"],
        "book_short": "Prendre rendez-vous",
        "badge_free": "Premier échange offert", "badge_lang": "Français | English | Deutsch",
        "h1": "Partenaire de transformation.", "h1_accent": "Stratégie digitale et IA.",
        "lead": "J'aide les entreprises à tirer davantage de leur fonctionnement actuel, avec les données et l'IA là où elles rapportent vraiment.",
        "btn_start": "Réserver un premier échange", "btn_mail": "Écrire un e-mail",
        "hero_small": "30 minutes, à réserver directement dans mon agenda.",
        "photo_alt": "Portrait d'Ephraim Stiefel",
        "photo_role": "Partenaire de transformation", "photo_place": "Genève",
        "ch_label": "Le défi", "ch_h2": "Où l'IA peut-elle vraiment vous rapporter ?",
        "ch_p": ["L'IA change la façon dont les entreprises travaillent, la plupart des dirigeants le savent. La vraie question est ailleurs : où est-elle utile dans votre entreprise ? Par où commencer ? Et quelles règles appliquer à vos données ?",
                 "En Suisse, les PME citent le manque de savoir-faire comme l'obstacle numéro un (ZKB 2026). Ce n'est pas le logiciel qui manque."],
        "so_label": "La solution", "so_h2": "Comprendre. Agir là où ça rapporte. Faire durer.",
        "so_p": "Je commence par comprendre le fonctionnement de votre entreprise. Où se perd le temps, et où se cache un potentiel de profit inexploité ? Parfois dans un processus, parfois dans les prix et les marges, ou dans des données dont vous disposez déjà sans vraiment vous en servir. Ensuite, je mets en œuvre ce qui en vaut la peine et je veille à ce que cela fonctionne dans la durée. Les données et l'IA sont mes principaux outils, pas une fin en soi.",
        "offers": [
            ("Diagnostic", "En une à deux semaines, une cartographie des opportunités de votre entreprise : où gagner du temps et améliorer la marge, côté coûts comme côté revenus. Chaque piste est chiffrée, avec une recommandation claire sur le point de départ. C'est la première étape de tout projet."),
            ("Mise en œuvre", "Selon ce que le diagnostic a montré : automatiser des processus récurrents, mettre en place un assistant IA qui connaît votre entreprise, ou développer d'autres solutions basées sur les données pour améliorer la marge et le profit. Le tout s'appuie sur vos systèmes existants."),
            ("Accompagnement à la demande", "Une fois la solution en place, je reste à vos côtés : mises à jour, nouvelles tâches, questions de votre équipe. Selon vos besoins, quand vous le souhaitez."),
        ],
        "so_note": "Vos systèmes existants restent en place. Rien ne part chez vos clients sans qu'une personne de votre équipe l'ait vérifié.",
        "va_label": "Ce que vous y gagnez", "va_h2": "Ce qui change pour vous.",
        "values": [
            ("Plus de profit, pas seulement moins de coûts", "Vous voyez où se crée la marge, où elle se perd et comment l'augmenter."),
            ("Du temps pour votre cœur de métier", "Moins de temps pour les tâches répétitives, plus pour ce qui demande le savoir-faire de votre équipe."),
            ("Des résultats mesurés", "Nous définissons dès le départ ce qui compte, par exemple le temps gagné ou la marge, et nous le mesurons avant et après."),
            ("Tout reste chez vous", "Vos outils, vos comptes. Aucun nouveau logiciel à gérer, aucune donnée stockée chez moi."),
        ],
        "va_note": "",
        "ab_label": "À propos", "ab_h2": "Ephraim Stiefel, Genève",
        "ab_p": "J'ai débuté dans l'audit chez PwC. Aujourd'hui, je mène des projets digitaux et d'IA chez dsm-firmenich, un groupe international. En parallèle, j'effectue un master en Business Analytics à l'Université de Genève, où je fais aussi de la recherche en machine learning. Au quotidien, je travaille avec un système d'IA que j'ai construit moi-même. C'est cette approche que j'apporte aux entreprises : stratégie digitale, optimisation des processus et IA, jugées sur les résultats.",
        "cv": [("Domaines", "Stratégie digitale, optimisation des processus, IA"),
               ("Aujourd'hui", "Projets digitaux et d'IA chez dsm-firmenich"), ("Débuts", "Audit chez PwC"),
               ("Langues", "Français, allemand, anglais")],
        "linkedin": "Profil LinkedIn",
        "ct_label": "Contact", "ct_h2": "Voyons ensemble ce qui vaut la peine chez vous.",
        "ct_p": "Le premier échange est offert : 30 minutes, en français, en anglais ou en allemand. Réservez-le directement dans mon agenda.",
        "ct_p2": "Vous préférez écrire ? L'e-mail s'ouvre avec trois courtes questions. Quelques mots suffisent.",
        "legal": "Mentions légales", "privacy": "Protection des données", "updated": "Mise à jour",
        "mail_subject": "Demande d'échange (site web)",
        "mail_body": "Bonjour Monsieur Stiefel,\r\n\r\n1. Que fait votre entreprise et combien de personnes y travaillent ?\r\n2. Où perdez-vous le plus de temps aujourd'hui, ou qu'est-ce qui bloque ?\r\n3. À quoi ressemblerait un bon résultat pour vous ?\r\n\r\n",
        "book_subject": "Premier échange de 30 minutes",
    },
    "de": {
        "title": "Ephraim Stiefel: Transformationspartner für Digitalstrategie und KI",
        "desc": "Transformationspartner für Digitalstrategie und KI in Genf. Ich helfe Unternehmen, mehr aus ihren bestehenden Abläufen herauszuholen, mit Daten und KI dort, wo es sich wirklich rechnet. Das Erstgespräch ist kostenlos.",
        "skip": "Zum Inhalt", "nav_label": "Abschnitte", "lang_label": "Sprache",
        "nav": ["Herausforderung", "Lösung", "Nutzen", "Über mich"],
        "book_short": "Termin buchen",
        "badge_free": "Erstgespräch kostenlos", "badge_lang": "Deutsch | Français | English",
        "h1": "Transformationspartner.", "h1_accent": "Digitalstrategie und KI.",
        "lead": "Ich helfe Unternehmen, mehr aus ihren bestehenden Abläufen herauszuholen, mit Daten und KI dort, wo es sich wirklich rechnet.",
        "btn_start": "Erstgespräch buchen", "btn_mail": "E-Mail schreiben",
        "hero_small": "30 Minuten. Den Termin wählen Sie direkt in meinem Kalender.",
        "photo_alt": "Porträt von Ephraim Stiefel",
        "photo_role": "Transformationspartner", "photo_place": "Genf",
        "ch_label": "Die Herausforderung", "ch_h2": "Wo lohnt sich KI in Ihrem Unternehmen?",
        "ch_p": ["KI verändert, wie Unternehmen arbeiten. Das wissen die meisten Führungskräfte. Offen ist meist etwas anderes: Wo bringt sie Ihrem Unternehmen konkret etwas? Womit fangen Sie an? Und welche Regeln gelten für Ihre Daten?",
                 "In der Schweiz nennen KMU fehlendes Know-how als Hindernis Nummer eins (ZKB 2026). An der Software liegt es nicht."],
        "so_label": "Die Lösung", "so_h2": "Verstehen. Umsetzen, was sich lohnt. Dranbleiben.",
        "so_p": "Zuerst schaue ich mir an, wie Ihr Unternehmen arbeitet. Wo geht Zeit verloren, und wo liegt Gewinnpotenzial brach? Manchmal steckt es in einem Ablauf, manchmal in Preisen und Margen oder in Daten, die vorhanden sind, aber kaum genutzt werden. Dann setze ich um, was sich lohnt, und sorge dafür, dass es im Alltag funktioniert. Daten und KI sind dabei meine wichtigsten Werkzeuge, nicht das Ziel.",
        "offers": [
            ("KI-Check", "In ein bis zwei Wochen eine Opportunity Map Ihres Unternehmens: wo Sie Zeit sparen und mehr Marge erzielen können, auf der Kosten- wie auf der Umsatzseite. Jede Chance mit geschätztem Wert, dazu eine klare Empfehlung, wo Sie anfangen. Damit beginnt jedes Projekt."),
            ("Umsetzung", "Je nachdem, was der KI-Check zeigt: die Automatisierung wiederkehrender Abläufe, ein KI-Assistent, der Ihr Unternehmen kennt, oder eine andere Datenlösung für mehr Marge und Gewinn. Aufgebaut auf den Systemen, die Sie bereits nutzen."),
            ("Betreuung nach Bedarf", "Wenn alles läuft, bleibe ich Ihr Ansprechpartner: für Updates, neue Aufgaben und Fragen aus Ihrem Team. In dem Umfang, den Sie brauchen."),
        ],
        "so_note": "Ihre bestehenden Systeme bleiben. Nichts geht an Ihre Kunden, ohne dass jemand aus Ihrem Team es vorher geprüft hat.",
        "va_label": "Ihr Nutzen", "va_h2": "Was sich für Sie ändert.",
        "values": [
            ("Mehr Gewinn, nicht nur tiefere Kosten", "Sie sehen, wo Marge entsteht, wo sie verloren geht und wie Sie sie steigern."),
            ("Mehr Zeit fürs Kerngeschäft", "Weniger Zeit für Routinearbeit, mehr Zeit für das, wofür es das Fachwissen Ihres Teams braucht."),
            ("Messbare Ergebnisse", "Wir legen zu Beginn fest, was zählt, etwa gesparte Zeit oder Marge, und messen es vorher und nachher."),
            ("Alles bleibt bei Ihnen", "Ihre Werkzeuge, Ihre Konten. Sie müssen keine neue Software betreiben, und Ihre Daten liegen nicht bei mir."),
        ],
        "va_note": "",
        "ab_label": "Über mich", "ab_h2": "Ephraim Stiefel, Genf",
        "ab_p": "Angefangen habe ich in der Wirtschaftsprüfung bei PwC. Heute treibe ich bei dsm-firmenich, einem internationalen Konzern, Digital- und KI-Projekte voran. Daneben studiere ich Business Analytics (Master) an der Universität Genf und forsche dort im Bereich Machine Learning. Meine eigene Arbeit organisiere ich jeden Tag mit einem KI-System, das ich selbst gebaut habe. Diesen Ansatz bringe ich in Unternehmen ein: Digitalstrategie, Prozessoptimierung und KI, gemessen an Ergebnissen.",
        "cv": [("Schwerpunkte", "Digitalstrategie, Prozessoptimierung, KI"),
               ("Heute", "Digital- und KI-Projekte bei dsm-firmenich"), ("Einstieg", "Wirtschaftsprüfung bei PwC"),
               ("Sprachen", "Deutsch, Französisch, Englisch")],
        "linkedin": "LinkedIn-Profil",
        "ct_label": "Kontakt", "ct_h2": "Schauen wir, was sich in Ihrem Unternehmen lohnt.",
        "ct_p": "Das Erstgespräch ist kostenlos: 30 Minuten, auf Deutsch, Französisch oder Englisch. Den Termin buchen Sie direkt in meinem Kalender.",
        "ct_p2": "Sie schreiben lieber? Dann öffnet sich eine Nachricht mit drei kurzen Fragen. Ein paar Stichworte genügen.",
        "legal": "Impressum", "privacy": "Datenschutz", "updated": "Stand",
        "mail_subject": "Gesprächsanfrage (Website)",
        "mail_body": "Guten Tag Herr Stiefel,\r\n\r\n1. Was macht Ihr Unternehmen, und wie viele Mitarbeitende hat es?\r\n2. Wo geht heute am meisten Zeit verloren, oder wo stockt es?\r\n3. Wie sähe ein gutes Ergebnis für Sie aus?\r\n\r\n",
        "book_subject": "Erstgespräch, 30 Minuten",
    },
}


def e(s):
    return html.escape(s, quote=True)


def fr_typo(v):
    """Franzoesische Typografie (seit 15.12.2026): geschuetztes Leerzeichen vor : ; ! ? und in « », damit
    das Zeichen nie allein am Zeilenanfang steht. Wirkt auf alle FR-Texte, auch Mail-Betreff und -Text."""
    if isinstance(v, str):
        v = re.sub(r" ([:;!?])", "\u00a0\\1", v)
        return v.replace("« ", "«\u00a0").replace(" »", "\u00a0»")
    if isinstance(v, (list, tuple)):
        return type(v)(fr_typo(x) for x in v)
    return v


def mailto(subject, body=None):
    url = f"mailto:{MAIL}?subject={quote(subject, safe='')}"
    if body:
        url += "&body=" + quote(body, safe="")
    return url


def rel(frm, to):
    """Relativer Link von Sprachseite frm zur Sprachseite to."""
    up = "../" if PATHS[frm] else ""
    return (up + PATHS[to]) or "./"


# Seit 12.12.2026 (Abend): Layout "Swiss editorial grid" mit technischen Annotationen.
# Texte unveraendert. Bewegung nur per CSS (Scroll-Timelines mit @supports, sonst statisch), kein Skript.
# Rein dekorative Zusaetze (Nummern, Koordinaten, "Nr. 1", Fig. 01) tragen aria-hidden.
STAT = {"en": "No. 1", "fr": "N° 1", "de": "Nr. 1"}
COORD = "GVA 46.2044° N / 6.1432° E"


def page(lang, green=False):
    t = TEXT[lang]
    if lang == "fr":
        t = {k: fr_typo(v) for k, v in t.items()}
    up = ("../" if PATHS[lang] else "") + ("../" if green else "")
    mail = e(mailto(t["mail_subject"], t["mail_body"]))
    book = e(BOOKING_URL or mailto(t["book_subject"]))
    book_attr = ' rel="noopener"' if BOOKING_URL else ""
    ids = ["challenge", "solution", "value", "about"]
    colon = "\u00a0: " if lang == "fr" else ": "  # FR: geschuetztes Leerzeichen vor dem Doppelpunkt

    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PATHS[l]}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    theme_color = "#070b14"
    extra_head = f'\n<link rel="stylesheet" href="{up}assets/theme-night.css?v={NIGHT_VER}">'
    if green:  # alte gruene Fassung als Alternative: nicht indexieren, Canonical bleibt die Hauptseite
        alts = '<meta name="robots" content="noindex">'
        theme_color = "#143d32"
        extra_head = ""
    langs = []
    for l in ORDER:
        if l == lang:
            langs.append(f'<span aria-current="page" title="{NAMES[l]}">{l.upper()}</span>')
        else:
            langs.append(f'<a href="{rel(lang, l)}" hreflang="{l}" lang="{l}" title="{NAMES[l]}">{l.upper()}</a>')
    menu = "".join(f'<a href="#{i}"><i aria-hidden="true">0{n}</i>{e(name)}</a>'
                   for n, (i, name) in enumerate(zip(ids, t["nav"]), 1))

    def head(n, label):
        return (f'<div class="sec-head rv"><span class="idx" aria-hidden="true">0{n}</span>'
                f'<p class="label">{e(label)}</p></div>')

    ch1, ch2 = t["ch_p"]
    offers = "\n".join(
        f'        <li class="step rv"><span class="step-n" aria-hidden="true">0{n}</span>'
        f'<div><h3>{e(h)}</h3><p>{e(p)}</p></div></li>'
        for n, (h, p) in enumerate(t["offers"], 1))
    values = "\n".join(
        f'      <li class="col rv d{n}"><span class="col-n" aria-hidden="true">{chr(64 + n)}</span>'
        f'<h3>{e(h)}</h3><p>{e(p)}</p></li>'
        for n, (h, p) in enumerate(t["values"], 1))
    cv = "\n".join(f'        <li class="rv d{n}"><b>{e(k)}</b><span>{e(v)}</span></li>'
                   for n, (k, v) in enumerate(t["cv"], 1))

    def buttons():
        # Hauptknopf "Start a conversation" = Buchungslink (Laurent 30.11.), Mail als zweiter Weg.
        return (f'<a class="btn book" href="{book}"{book_attr}>{e(t["btn_start"])}</a>\n'
                f'        <a class="btn btn-ghost" href="{mail}">{e(t["btn_mail"])}</a>')

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="theme-color" content="{theme_color}">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{PATHS[lang]}">
{alts}
{NO_ICON}
<link rel="preload" href="{up}assets/fonts/publicsans-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/style.css?v={CSS_VER}">{extra_head}
</head>
<body class="home">
<a class="skip" href="#main">{e(t["skip"])}</a>

<header class="top">
  <div class="wrap">
    <a class="brand" href="./">Ephraim Stiefel</a>
    <nav class="menu" aria-label="{e(t["nav_label"])}">{menu}</nav>
    <nav class="lang" aria-label="{e(t["lang_label"])}">{"".join(langs)}</nav>
    <a class="btn btn-sm book" href="{book}"{book_attr}>{e(t["book_short"])}</a>
  </div>
  <span class="progress" aria-hidden="true"></span>
</header>

<main id="main">

<section class="hero">
  <div class="grid-bg" aria-hidden="true"></div>
  <div class="wrap">
    <div class="meta in in1">
      <p class="badge"><strong>{e(t["badge_free"])}</strong><span aria-hidden="true">/</span><strong>{e(t["badge_lang"])}</strong></p>
      <span class="coord" aria-hidden="true">{COORD}</span>
    </div>
    <h1><span class="line"><span>{e(t["h1"])}</span></span> <span class="line accent"><span>{e(t["h1_accent"])}</span></span></h1>
    <div class="hero-grid">
      <div class="hero-copy in in4">
        <p class="lead">{e(t["lead"])}</p>
        <div class="cta">
        {buttons()}
        </div>
        <p class="small">{e(t["hero_small"])}</p>
      </div>
      <figure class="photo in in5">
        <div class="frame"><img src="{up}assets/ephraim-stiefel-portrait.jpg" width="400" height="400" alt="{e(t["photo_alt"])}" fetchpriority="high"></div>
        <figcaption><span class="fig" aria-hidden="true">Fig. 01</span><b>Ephraim Stiefel</b><span>{e(t["photo_role"])}</span><span>{e(t["photo_place"])}</span></figcaption>
      </figure>
    </div>
  </div>
</section>

<section id="challenge" class="zone-soft">
  <div class="wrap">
    {head(1, t["ch_label"])}
    <div class="split">
      <h2 class="rv">{e(t["ch_h2"])}</h2>
      <div>
        <p class="rv d1">{e(ch1)}</p>
        <div class="stat rv d2"><span class="stat-n" aria-hidden="true">{STAT[lang]}</span><p>{e(ch2)}</p></div>
      </div>
    </div>
  </div>
</section>

<section id="solution" class="zone-dark">
  <div class="wrap">
    {head(2, t["so_label"])}
    <div class="pin-grid">
      <div class="pin">
        <h2 class="rv">{e(t["so_h2"])}</h2>
        <p class="rv d1">{e(t["so_p"])}</p>
      </div>
      <ol class="steps">
{offers}
      </ol>
    </div>
    <p class="note rv">{e(t["so_note"])}</p>
  </div>
</section>

<section id="value">
  <div class="wrap">
    {head(3, t["va_label"])}
    <h2 class="rv">{e(t["va_h2"])}</h2>
    <ul class="cols">
{values}
    </ul>{f'''
    <p class="note rv">{e(t["va_note"])}</p>''' if t["va_note"] else ""}
  </div>
</section>

<section id="about" class="zone-soft">
  <div class="wrap">
    {head(4, t["ab_label"])}
    <div class="about">
      <div>
        <h2 class="rv">{e(t["ab_h2"])}</h2>
        <p class="rv d1">{e(t["ab_p"])}</p>
        <p class="rv d2"><a class="arrow" href="{LINKEDIN}" rel="noopener">{e(t["linkedin"])}</a></p>
      </div>
      <ul class="cv">
{cv}
      </ul>
    </div>
  </div>
</section>

<section id="contact" class="zone-ink">
  <div class="wrap">
    {head(5, t["ct_label"])}
    <h2 class="big">{e(t["ct_h2"])}</h2>
    <div class="contact-grid">
      <div class="rv">
        <p>{e(t["ct_p"])}</p>
        <p>{e(t["ct_p2"])}</p>
      </div>
      <div class="rv d1">
        <div class="cta">
        {buttons()}
        </div>
        <p class="small"><a href="mailto:{MAIL}">{MAIL}</a></p>
      </div>
    </div>
  </div>
</section>

</main>

<footer class="zone-ink">
  <div class="wrap">
    <span>© 2026 Ephraim Stiefel</span>
    <nav aria-label="{e(t["legal"])}">
      <a href="{up}impressum.html#{lang}">{e(t["legal"])}</a>
      <a href="{up}privacy.html#{lang}">{e(t["privacy"])}</a>
    </nav>
    <span>{e(t["updated"])}{colon}{UPDATED}</span>
  </div>
</footer>
</body>
</html>
"""


REDIRECT_EN = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta http-equiv="refresh" content="0; url=../">
<meta name="robots" content="noindex">
<link rel="canonical" href="{SITE}">
<title>Ephraim Stiefel</title>
</head>
<body>
<p>This page has moved: <a href="../">ephraim-e-stiefel.github.io</a></p>
</body>
</html>
"""


def visible_words(doc):
    body = re.split(r"<body[^>]*>", doc, maxsplit=1)[1]
    body = re.sub(r"<[^>]+>", " ", body)
    return len(html.unescape(body).split())


if __name__ == "__main__":
    for lang in ORDER:
        out = ROOT / "green" / PATHS[lang] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(lang, green=True), encoding="utf-8", newline="\n")
        print(f"green {lang}: {out.relative_to(ROOT)}")
    for lang in ORDER:
        out = ROOT / PATHS[lang] / "index.html"
        out.parent.mkdir(exist_ok=True)
        doc = page(lang)
        out.write_text(doc, encoding="utf-8", newline="\n")
        print(f"{lang}: {out.relative_to(ROOT)}  {visible_words(doc)} Woerter")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(REDIRECT_EN, encoding="utf-8", newline="\n")
    print("en/index.html -> Weiterleitung auf /")
    for name in STATIC_PAGES:
        p = ROOT / name
        txt = p.read_text(encoding="utf-8")
        new = re.sub(r'<link rel="(icon|apple-touch-icon)"[^>]*>\n', "", txt)
        new = re.sub(r'<link rel="stylesheet" href="assets/theme-night\.css[^"]*">\n', "", new)
        new = re.sub(r'<link rel="stylesheet" href="assets/style\.css(\?v=[0-9a-f]+)?">\n',
                     f'{NO_ICON}\n<link rel="stylesheet" href="assets/style.css?v={CSS_VER}">\n'
                     f'<link rel="stylesheet" href="assets/theme-night.css?v={NIGHT_VER}">\n', new)
        if new != txt:
            p.write_text(new, encoding="utf-8", newline="\n")
        print(f"{name}: kein Tab-Symbol, CSS ?v={CSS_VER}, Nachtblau ?v={NIGHT_VER}")
