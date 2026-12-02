"""Baut die drei Sprachseiten aus einer Vorlage: / (EN), /fr/, /de/, dazu die Weiterleitung /en/ -> /.

Aufruf im Repo-Ordner:  python tools/build_pages.py
Texte stehen unten in TEXT. Buchungslink: BOOKING_URL setzen, dann neu bauen.
Kein Skript auf der Seite, keine Dritt-Ressourcen (CSP default-src 'none').
"""
import html
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://ephraim-e-stiefel.github.io/"
MAIL = "ephraim.e.stiefel@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ephraim-e-stiefel-218512229/"
UPDATED = "02.12.2026"

# Google-Kalender-Terminplan. Solange leer, oeffnet der Knopf eine Mail mit Betreff "Termin".
BOOKING_URL = "https://calendar.app.google/MesAZ9YCL9pASjjz5"

PATHS = {"en": "", "fr": "fr/", "de": "de/"}
ORDER = ["en", "fr", "de"]
NAMES = {"en": "English", "fr": "Français", "de": "Deutsch"}

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' "
           "height='32' rx='6' fill='%23143d32'/%3E%3Ctext x='16' y='22' font-family='Arial,sans-serif' font-size='15' "
           "font-weight='700' text-anchor='middle' fill='%23ffffff'%3EES%3C/text%3E%3C/svg%3E")
CSP = ("default-src 'none'; img-src 'self' data:; style-src 'self'; base-uri 'none'; form-action 'none'")

# Aufbau seit 2.12.2026 (Coaching Laurent 30.11.): oben Herausforderung, Loesung, Nutzen aus Kundensicht.
# Texte aus den One-Pagern (AIS-OS projects/geschaeftsstrategie/one-pager/). Keine Preise, keine versprochenen Zahlen.
TEXT = {
    "en": {
        "title": "Ephraim Stiefel: transformation partner for SMEs",
        "desc": "Transformation partner for SMEs in Geneva and Vaud. I help owner-run companies grow their margins by changing how they work, with AI as the tool. First call is free.",
        "skip": "Skip to content", "nav_label": "Sections", "lang_label": "Language",
        "nav": ["Challenge", "Solution", "Value", "About"],
        "book_short": "Book a call",
        "badge_free": "First call is free", "badge_lang": "English | French | German",
        "h1": "Transformation partner for SMEs.", "h1_accent": "With AI as the tool.",
        "lead": "I help owner-run companies with 10 to 50 people in Geneva and Vaud grow their margins by changing how they work.",
        "btn_start": "Start a conversation", "btn_mail": "Send an email",
        "hero_small": "30 minutes, booked directly in my calendar.",
        "photo_alt": "Portrait of Ephraim Stiefel",
        "photo_role": "Transformation partner, Geneva",
        "ch_label": "Your challenge", "ch_h2": "Where does AI pay off in your company?",
        "ch_p": ["AI is changing how small companies work. Most owners know that. The real question is a different one: where does it pay off in your company, where do you start, and what rules apply to your data?",
                 "In Switzerland, lack of know-how is the number one obstacle SMEs name (ZKB 2026). The software is not what is missing."],
        "so_label": "My solution", "so_h2": "Understand. Change. Keep it running.",
        "so_p": "I help SMEs grow their margins by changing how they work. First I understand how your business runs. Then I change what pays off. Then I make sure it keeps working. AI is my main tool, not the goal.",
        "offers": [
            ("Diagnostic", "In one to two weeks, three concrete opportunities in your company with an estimated value, and a clear recommendation. The starting point for every project."),
            ("Process automation", "Incoming supplier invoices are read automatically, checked against the order and prepared for your accounting. Your team only handles the exceptions. Your accounting software stays in place."),
            ("Company AI assistant", "An AI that knows your documents, your products and the way you write. Set up in your own account, with clear rules."),
            ("Monthly care", "I keep everything up to date, add new tasks and answer your team's questions."),
        ],
        "so_note": "You decide after each step, and the price of each step is agreed in advance. Your existing systems stay in place. Nothing reaches your customers without a person on your team checking it first.",
        "va_label": "What you gain", "va_h2": "What changes for you.",
        "values": [
            ("Time for expert work", "Less time on the repetitive work around the work. More time for what needs your team's expertise."),
            ("Everything stays with you", "Your tools and your accounts. No new software to run, no data on my side."),
            ("Measured results", "Time per task before and after, and how much the team actually uses it."),
        ],
        "va_note": "No promised figures. What is realistic for your company comes out of the diagnostic.",
        "ab_label": "About", "ab_h2": "Ephraim Stiefel, Geneva",
        "ab_p": "I started in audit at PwC. Today I work on process and data projects at dsm-firmenich, an international group, and I am completing a Master's in Business Analytics at the University of Geneva. I run my own work every day on an AI system I built myself, and I bring the same approach to SMEs.",
        "cv": [("Today", "Process and data projects at dsm-firmenich"), ("Before", "Audit at PwC"),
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
        "title": "Ephraim Stiefel : partenaire de transformation pour les PME",
        "desc": "Partenaire de transformation pour les PME à Genève et dans le canton de Vaud. J'aide les entreprises à améliorer leurs marges en changeant leur façon de travailler, avec l'IA comme outil. Premier appel gratuit.",
        "skip": "Aller au contenu", "nav_label": "Sections", "lang_label": "Langue",
        "nav": ["Défi", "Solution", "Bénéfices", "À propos"],
        "book_short": "Prendre rendez-vous",
        "badge_free": "Premier appel gratuit", "badge_lang": "Français | English | Deutsch",
        "h1": "Partenaire de transformation pour les PME.", "h1_accent": "Avec l'IA comme outil.",
        "lead": "J'aide les PME de 10 à 50 personnes, à Genève et dans le canton de Vaud, à améliorer leurs marges en changeant leur façon de travailler.",
        "btn_start": "Démarrer un échange", "btn_mail": "Envoyer un e-mail",
        "hero_small": "30 minutes, à réserver directement dans mon agenda.",
        "photo_alt": "Portrait d'Ephraim Stiefel",
        "photo_role": "Partenaire de transformation, Genève",
        "ch_label": "Votre défi", "ch_h2": "Où l'IA rapporte-t-elle chez vous ?",
        "ch_p": ["L'IA change la façon dont les PME travaillent. La plupart des dirigeants le savent. La vraie question est ailleurs : où est-ce que ça rapporte chez vous, par où commencer, et avec quelles règles pour vos données ?",
                 "En Suisse, le manque de savoir-faire est l'obstacle numéro un cité par les PME (ZKB 2026). Ce n'est pas le logiciel qui manque."],
        "so_label": "Ma solution", "so_h2": "Comprendre. Changer. Faire durer.",
        "so_p": "J'aide les PME à améliorer leurs marges en changeant la façon dont elles travaillent. D'abord je comprends comment votre entreprise fonctionne. Ensuite je change ce qui rapporte. Puis je m'assure que ça tient dans la durée. L'IA est mon outil principal, pas une fin en soi.",
        "offers": [
            ("Diagnostic", "En une à deux semaines, trois opportunités concrètes chez vous, chiffrées, et une recommandation claire. Point de départ de tout projet."),
            ("Automatisation des processus", "Les factures fournisseurs sont lues automatiquement, comparées à la commande et préparées pour votre comptabilité. Votre équipe ne traite que les exceptions. Votre logiciel comptable reste en place."),
            ("IA d'entreprise", "Une IA qui connaît vos documents, vos produits et votre façon d'écrire. Installée dans votre propre compte, avec des règles claires."),
            ("Suivi mensuel", "Je garde le tout à jour, j'ajoute de nouvelles tâches et je réponds aux questions de votre équipe."),
        ],
        "so_note": "Vous décidez après chaque étape, et le prix de chaque étape est convenu à l'avance. Vos systèmes existants restent en place. Rien ne part chez vos clients sans qu'une personne de votre équipe l'ait vérifié.",
        "va_label": "Ce que vous y gagnez", "va_h2": "Ce qui change pour vous.",
        "values": [
            ("Du temps pour le métier", "Moins de temps pour le répétitif autour du travail. Plus pour ce qui demande le savoir-faire de votre équipe."),
            ("Tout reste chez vous", "Vos outils et vos comptes. Pas de nouveau logiciel à gérer, pas de données chez moi."),
            ("Des résultats mesurés", "Temps par tâche avant et après, et utilisation réelle par l'équipe."),
        ],
        "va_note": "Aucun chiffre promis. Ce qui est réaliste pour votre entreprise ressort du diagnostic.",
        "ab_label": "À propos", "ab_h2": "Ephraim Stiefel, Genève",
        "ab_p": "J'ai commencé dans l'audit chez PwC. Aujourd'hui, je mène des projets de processus et de données chez dsm-firmenich, un groupe international, et je termine un master en Business Analytics à l'Université de Genève. J'organise mon propre travail chaque jour avec un système d'IA que j'ai construit moi-même, et j'applique la même approche aux PME.",
        "cv": [("Aujourd'hui", "Projets de processus et de données chez dsm-firmenich"), ("Avant", "Audit chez PwC"),
               ("Langues", "Français, allemand, anglais")],
        "linkedin": "Profil LinkedIn",
        "ct_label": "Contact", "ct_h2": "Voyons ce qui vaut la peine chez vous.",
        "ct_p": "Le premier appel est gratuit : 30 minutes, en français, anglais ou allemand. Réservez-le directement dans mon agenda.",
        "ct_p2": "Vous préférez écrire ? L'e-mail s'ouvre avec trois courtes questions. Répondez-y autant que vous le souhaitez.",
        "legal": "Mentions légales", "privacy": "Protection des données", "updated": "Mise à jour",
        "mail_subject": "Demande d'échange (site web)",
        "mail_body": "Bonjour Ephraim,\r\n\r\n1. Que fait votre entreprise, et combien de personnes y travaillent ?\r\n2. Où part le plus de temps aujourd'hui, ou qu'est-ce qui bloque ?\r\n3. À quoi ressemblerait un bon résultat pour vous ?\r\n\r\n",
        "book_subject": "Rendez-vous de 30 minutes",
    },
    "de": {
        "title": "Ephraim Stiefel: Transformationspartner für KMU",
        "desc": "Transformationspartner für KMU in Genf und der Waadt. Ich helfe Firmen, ihre Marge zu steigern, indem wir ändern, wie sie arbeiten, mit KI als Werkzeug. Das erste Gespräch ist kostenlos.",
        "skip": "Zum Inhalt", "nav_label": "Abschnitte", "lang_label": "Sprache",
        "nav": ["Herausforderung", "Lösung", "Nutzen", "Über mich"],
        "book_short": "Termin buchen",
        "badge_free": "Erstes Gespräch kostenlos", "badge_lang": "Deutsch | Français | English",
        "h1": "Transformationspartner für KMU.", "h1_accent": "Mit KI als Werkzeug.",
        "lead": "Ich helfe inhabergeführten Firmen mit 10 bis 50 Personen in Genf und der Waadt, ihre Marge zu steigern, indem wir ändern, wie sie arbeiten.",
        "btn_start": "Gespräch starten", "btn_mail": "Mail schreiben",
        "hero_small": "30 Minuten, direkt in meinem Kalender gebucht.",
        "photo_alt": "Porträt von Ephraim Stiefel",
        "photo_role": "Transformationspartner, Genf",
        "ch_label": "Ihre Herausforderung", "ch_h2": "Wo lohnt sich KI in Ihrer Firma?",
        "ch_p": ["KI verändert, wie kleine Firmen arbeiten. Das wissen die meisten Inhaber. Die eigentliche Frage ist eine andere: Wo bringt es in Ihrer Firma etwas, wo fangen Sie an, und welche Regeln gelten für Ihre Daten?",
                 "In der Schweiz nennen KMU fehlendes Know-how als Hindernis Nummer eins (ZKB 2026). Es fehlt nicht an der Software."],
        "so_label": "Meine Lösung", "so_h2": "Verstehen. Ändern. Am Laufen halten.",
        "so_p": "Ich helfe KMU, ihre Marge zu steigern, indem wir ändern, wie sie arbeiten. Zuerst verstehe ich, wie Ihre Firma läuft. Dann ändere ich, was sich lohnt. Dann sorge ich dafür, dass es läuft. KI ist mein Hauptwerkzeug, nicht das Ziel.",
        "offers": [
            ("KI-Check", "In ein bis zwei Wochen drei konkrete Chancen in Ihrer Firma mit geschätztem Wert, und eine klare Empfehlung. Der Einstieg in jedes Projekt."),
            ("Prozessautomatisierung", "Eingehende Lieferantenrechnungen werden automatisch gelesen, mit der Bestellung abgeglichen und für die Buchhaltung vorbereitet. Ihr Team bearbeitet nur noch die Ausnahmen. Ihre Buchhaltungssoftware bleibt."),
            ("Firmen-KI", "Eine KI, die Ihre Dokumente, Ihre Produkte und Ihren Schreibstil kennt. Eingerichtet in Ihrem eigenen Konto, mit klaren Regeln."),
            ("Monatliche Betreuung", "Ich halte alles aktuell, ergänze neue Aufgaben und beantworte die Fragen Ihres Teams."),
        ],
        "so_note": "Sie entscheiden nach jedem Schritt, und der Preis jedes Schritts wird vorher vereinbart. Ihre bestehenden Systeme bleiben. Nichts geht an Ihre Kunden, ohne dass jemand aus Ihrem Team es vorher geprüft hat.",
        "va_label": "Ihr Nutzen", "va_h2": "Was sich für Sie ändert.",
        "values": [
            ("Zeit für Facharbeit", "Weniger Zeit für die wiederkehrende Arbeit rund um die Arbeit. Mehr Zeit für das, was das Fachwissen Ihres Teams braucht."),
            ("Alles bleibt bei Ihnen", "Ihre Werkzeuge und Ihre Konten. Keine neue Software zu betreiben, keine Daten bei mir."),
            ("Gemessene Ergebnisse", "Zeit pro Aufgabe vorher und nachher, und wie viel das Team es wirklich nutzt."),
        ],
        "va_note": "Keine versprochenen Zahlen. Was für Ihre Firma realistisch ist, zeigt der KI-Check.",
        "ab_label": "Über mich", "ab_h2": "Ephraim Stiefel, Genf",
        "ab_p": "Ich komme aus der Wirtschaftsprüfung bei PwC. Heute setze ich bei dsm-firmenich, einem internationalen Konzern, Prozess- und Datenprojekte um und schliesse einen Master in Business Analytics an der Universität Genf ab. Meine eigene Arbeit läuft jeden Tag über ein KI-System, das ich selbst gebaut habe. Diesen Ansatz bringe ich in KMU.",
        "cv": [("Heute", "Prozess- und Datenprojekte bei dsm-firmenich"), ("Davor", "Wirtschaftsprüfung bei PwC"),
               ("Sprachen", "Deutsch, Französisch, Englisch")],
        "linkedin": "LinkedIn-Profil",
        "ct_label": "Kontakt", "ct_h2": "Schauen wir, was sich in Ihrer Firma lohnt.",
        "ct_p": "Das erste Gespräch ist kostenlos: 30 Minuten, auf Deutsch, Französisch oder Englisch. Buchen Sie es direkt in meinem Kalender.",
        "ct_p2": "Lieber schreiben? Die Mail öffnet sich mit drei kurzen Fragen. Beantworten Sie so viel, wie Sie möchten.",
        "legal": "Impressum", "privacy": "Datenschutz", "updated": "Stand",
        "mail_subject": "Gesprächsanfrage (Website)",
        "mail_body": "Guten Tag Herr Stiefel,\r\n\r\n1. Was macht Ihre Firma, und wie viele Personen arbeiten dort?\r\n2. Wo geht heute am meisten Zeit verloren, oder wo stockt es?\r\n3. Wie sähe ein gutes Ergebnis für Sie aus?\r\n\r\n",
        "book_subject": "Termin 30 Minuten",
    },
}


def e(s):
    return html.escape(s, quote=True)


def mailto(subject, body=None):
    url = f"mailto:{MAIL}?subject={quote(subject, safe='')}"
    if body:
        url += "&body=" + quote(body, safe="")
    return url


def rel(frm, to):
    """Relativer Link von Sprachseite frm zur Sprachseite to."""
    up = "../" if PATHS[frm] else ""
    return (up + PATHS[to]) or "./"


def page(lang):
    t = TEXT[lang]
    up = "../" if PATHS[lang] else ""
    mail = e(mailto(t["mail_subject"], t["mail_body"]))
    book = e(BOOKING_URL or mailto(t["book_subject"]))
    book_attr = ' rel="noopener"' if BOOKING_URL else ""
    ids = ["challenge", "solution", "value", "about"]

    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PATHS[l]}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    langs = []
    for l in ORDER:
        if l == lang:
            langs.append(f'<span aria-current="page" title="{NAMES[l]}">{l.upper()}</span>')
        else:
            langs.append(f'<a href="{rel(lang, l)}" hreflang="{l}" lang="{l}" title="{NAMES[l]}">{l.upper()}</a>')
    menu = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(ids, t["nav"]))

    challenge = "\n".join(f"    <p>{e(p)}</p>" for p in t["ch_p"])
    offers = "\n".join(
        f'      <li class="card"><span class="num">0{n}</span><h3>{e(h)}</h3><p>{e(p)}</p></li>'
        for n, (h, p) in enumerate(t["offers"], 1))
    values = "\n".join(
        f'      <li class="card"><span class="mark"></span><h3>{e(h)}</h3><p>{e(p)}</p></li>' for h, p in t["values"])
    cv = "\n".join(f"        <li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in t["cv"])

    def buttons():
        # Hauptknopf "Start a conversation" = Buchungslink (Laurent 30.11.), Mail als zweiter Weg.
        return (f'<a class="btn book" href="{book}"{book_attr}>{e(t["btn_start"])}</a>\n'
                f'        <a class="btn btn-outline" href="{mail}">{e(t["btn_mail"])}</a>')

    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="canonical" href="{SITE}{PATHS[lang]}">
{alts}
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{up}assets/style.css">
</head>
<body>
<a class="skip" href="#main">{e(t["skip"])}</a>

<header class="top">
  <div class="wrap">
    <a class="brand" href="./">Ephraim Stiefel</a>
    <nav class="menu" aria-label="{e(t["nav_label"])}">{menu}</nav>
    <nav class="lang" aria-label="{e(t["lang_label"])}">{"".join(langs)}</nav>
    <a class="btn book" href="{book}"{book_attr}>{e(t["book_short"])}</a>
  </div>
</header>

<main id="main">

<section class="hero">
  <div class="wrap grid">
    <div>
      <p class="badge"><strong>{e(t["badge_free"])}</strong><span aria-hidden="true">·</span><strong>{e(t["badge_lang"])}</strong></p>
      <h1>{e(t["h1"])} <span class="accent">{e(t["h1_accent"])}</span></h1>
      <p class="lead">{e(t["lead"])}</p>
      <div class="cta">
        {buttons()}
      </div>
      <p class="small gap-s">{e(t["hero_small"])}</p>
    </div>
    <figure class="photo">
      <img src="{up}assets/ephraim-stiefel-weiss.jpg" width="400" height="400" alt="{e(t["photo_alt"])}">
      <figcaption><b>Ephraim Stiefel</b><span>{e(t["photo_role"])}</span></figcaption>
    </figure>
  </div>
</section>

<section id="challenge" class="alt">
  <div class="wrap">
    <p class="label">{e(t["ch_label"])}</p>
    <h2>{e(t["ch_h2"])}</h2>
{challenge}
  </div>
</section>

<section id="solution">
  <div class="wrap">
    <p class="label">{e(t["so_label"])}</p>
    <h2>{e(t["so_h2"])}</h2>
    <p>{e(t["so_p"])}</p>
    <ol class="cards cards-2">
{offers}
    </ol>
    <p class="note">{e(t["so_note"])}</p>
  </div>
</section>

<section id="value" class="alt">
  <div class="wrap">
    <p class="label">{e(t["va_label"])}</p>
    <h2>{e(t["va_h2"])}</h2>
    <ul class="cards">
{values}
    </ul>
    <p class="note">{e(t["va_note"])}</p>
  </div>
</section>

<section id="about">
  <div class="wrap about">
    <div>
      <p class="label">{e(t["ab_label"])}</p>
      <h2>{e(t["ab_h2"])}</h2>
      <p>{e(t["ab_p"])}</p>
      <p><a href="{LINKEDIN}" rel="noopener">{e(t["linkedin"])}</a></p>
    </div>
    <ul class="cv">
{cv}
    </ul>
  </div>
</section>

<section id="contact">
  <div class="wrap">
    <div class="contact-card">
      <p class="label">{e(t["ct_label"])}</p>
      <h2>{e(t["ct_h2"])}</h2>
      <p>{e(t["ct_p"])}</p>
      <p>{e(t["ct_p2"])}</p>
      <div class="cta">
        {buttons()}
      </div>
      <p class="small gap-m"><a href="mailto:{MAIL}">{MAIL}</a></p>
    </div>
  </div>
</section>

</main>

<footer>
  <div class="wrap">
    <span>© 2026 Ephraim Stiefel</span>
    <nav aria-label="{e(t["legal"])}">
      <a href="{up}impressum.html#{lang}">{e(t["legal"])}</a>
      <a href="{up}privacy.html#{lang}">{e(t["privacy"])}</a>
    </nav>
    <span>{e(t["updated"])}: {UPDATED}</span>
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
    body = doc.split("<body>", 1)[1]
    body = re.sub(r"<[^>]+>", " ", body)
    return len(html.unescape(body).split())


if __name__ == "__main__":
    for lang in ORDER:
        out = ROOT / PATHS[lang] / "index.html"
        out.parent.mkdir(exist_ok=True)
        doc = page(lang)
        out.write_text(doc, encoding="utf-8", newline="\n")
        print(f"{lang}: {out.relative_to(ROOT)}  {visible_words(doc)} Woerter")
    (ROOT / "en").mkdir(exist_ok=True)
    (ROOT / "en" / "index.html").write_text(REDIRECT_EN, encoding="utf-8", newline="\n")
    print("en/index.html -> Weiterleitung auf /")
