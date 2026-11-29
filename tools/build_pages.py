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
UPDATED = "29.11.2026"

# Google-Kalender-Terminplan. Solange leer, oeffnet der Knopf eine Mail mit Betreff "Termin".
BOOKING_URL = "https://calendar.app.google/MesAZ9YCL9pASjjz5"

PATHS = {"en": "", "fr": "fr/", "de": "de/"}
ORDER = ["en", "fr", "de"]
NAMES = {"en": "English", "fr": "Français", "de": "Deutsch"}

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' "
           "height='32' rx='6' fill='%23143d32'/%3E%3Ctext x='16' y='22' font-family='Arial,sans-serif' font-size='15' "
           "font-weight='700' text-anchor='middle' fill='%23ffffff'%3EES%3C/text%3E%3C/svg%3E")
CSP = ("default-src 'none'; img-src 'self' data:; style-src 'self'; base-uri 'none'; form-action 'none'")

TEXT = {
    "en": {
        "title": "Ephraim Stiefel: business transformation for SMEs",
        "desc": "Transformation partner for SMEs in Geneva and Vaud. I help owner-run companies grow their margins by changing how the work runs, with AI as the tool.",
        "skip": "Skip to content", "nav_label": "Sections", "lang_label": "Language",
        "nav": ["Approach", "Outcomes", "About"],
        "book_short": "Book a call",
        "pill": "Transformation partner for SMEs in Geneva and Vaud",
        "h1": "Business transformation for SMEs.", "h1_accent": "With AI as the tool.",
        "lead": "I help owner-run companies grow their margins by changing how the work runs: how requests and orders move through the company, and how your team finds what the company already knows.",
        "lead2": "First we look together at where change pays off. Then I implement it and keep it running.",
        "btn_mail": "Start a conversation", "btn_book": "Book a 30-minute call",
        "hero_small": "The first call is free. In English, French or German.",
        "photo_alt": "Portrait of Ephraim Stiefel",
        "photo_role": "Transformation partner, Geneva",
        "ap_intro": "Every project starts with one clearly defined topic, not a large programme. Your existing systems stay in place, and nothing reaches your customers without a person on your team checking it first.",
        "ct_p2": "Prefer to talk first? Book a 30-minute call directly in my calendar.",
        "ap_label": "Approach", "ap_h2": "Three steps. You decide after each one.",
        "steps": [
            ("Diagnostic", "We talk with you and one or two people on your team and look at how the work actually flows.",
             "You get three concrete opportunities and a clear recommendation, or the honest answer that a change does not pay off yet."),
            ("Implementation", "We pick one module. A: requests, quotes and orders run through one channel, and customers see the status themselves.",
             "B: an AI assistant that knows your documents and procedures, set up in your own account with clear rules."),
            ("Ongoing care", "I keep the solution up to date, add new tasks and answer your team's questions.",
             "The price for each step is agreed in advance, in the first conversation."),
        ],
        "oc_label": "Outcomes", "oc_h2": "What we work towards.",
        "outcomes": [
            ("Better margins", "Lower cost in the recurring work around your core business, and more from the customers you already have."),
            ("Knowledge that stays", "What your team knows is written down and easy to find, also when someone is away."),
            ("Time for expert work", "Less time on status questions, double entry and follow-ups. More time for the work that needs your team's expertise."),
        ],
        "oc_note": "No promised figures. What is realistic for your company comes out of the diagnostic.",
        "ab_label": "About", "ab_h2": "Ephraim Stiefel, Geneva",
        "ab_p": "I started in audit at PwC. Today I work on process and data projects at dsm-firmenich, an international group, and I am completing a Master's in Business Analytics at the University of Geneva. I run my own work every day on an AI system I built myself, and I bring the same approach to SMEs.",
        "cv": [("Today", "Process and data projects at dsm-firmenich"), ("Before", "Audit at PwC"),
               ("Languages", "English, French, German")],
        "linkedin": "LinkedIn profile",
        "ct_label": "Contact", "ct_h2": "Tell me briefly what it is about.",
        "ct_p": "I reply personally. The email opens with three short questions. Answer as much as you like.",
        "legal": "Legal notice", "privacy": "Privacy", "updated": "Updated",
        "mail_subject": "Conversation request (website)",
        "mail_body": "Hello Ephraim,\r\n\r\n1. What does your company do, and how many people work there?\r\n2. Where does the most time go today, or where do things get stuck?\r\n3. What would a good result look like for you?\r\n\r\n",
        "book_subject": "Book a 30-minute call",
    },
    "fr": {
        "title": "Ephraim Stiefel : transformation d'entreprise pour les PME",
        "desc": "Partenaire de transformation pour les PME à Genève et dans le canton de Vaud. J'aide les entreprises à améliorer leurs marges en changeant la façon dont le travail se fait, avec l'IA comme outil.",
        "skip": "Aller au contenu", "nav_label": "Sections", "lang_label": "Langue",
        "nav": ["Démarche", "Résultats", "À propos"],
        "book_short": "Prendre rendez-vous",
        "pill": "Partenaire de transformation pour les PME à Genève et Vaud",
        "h1": "Transformation d'entreprise pour les PME.", "h1_accent": "Avec l'IA comme outil.",
        "lead": "J'aide les PME dirigées par leur propriétaire à améliorer leurs marges en changeant la façon dont le travail se fait : comment les demandes et les commandes circulent dans l'entreprise, et comment votre équipe retrouve ce que l'entreprise sait déjà.",
        "lead2": "D'abord, nous regardons ensemble où un changement vaut la peine. Ensuite, je le mets en place et je le fais vivre.",
        "btn_mail": "Démarrer un échange", "btn_book": "Rendez-vous de 30 minutes",
        "hero_small": "Le premier échange est gratuit. En français, allemand ou anglais.",
        "photo_alt": "Portrait d'Ephraim Stiefel",
        "photo_role": "Partenaire de transformation, Genève",
        "ap_intro": "Chaque projet commence par un sujet bien délimité, pas par un grand programme. Vos systèmes existants restent en place, et rien ne part chez vos clients sans qu'une personne de votre équipe l'ait vérifié.",
        "ct_p2": "Vous préférez en parler directement ? Réservez un créneau de 30 minutes dans mon agenda.",
        "ap_label": "Démarche", "ap_h2": "Trois étapes. Vous décidez après chacune.",
        "steps": [
            ("Diagnostic", "Nous échangeons avec vous et une ou deux personnes de votre équipe, et regardons comment le travail se fait réellement.",
             "Vous recevez trois pistes concrètes et une recommandation claire, ou la réponse honnête qu'un changement ne vaut pas encore la peine."),
            ("Mise en place", "Nous choisissons un module. A : les demandes, offres et commandes passent par un seul canal, et les clients voient eux-mêmes où en est leur dossier.",
             "B : un assistant IA qui connaît vos documents et vos procédures, installé dans votre propre compte avec des règles claires."),
            ("Suivi", "Je tiens la solution à jour, j'ajoute de nouvelles tâches et je réponds aux questions de votre équipe.",
             "Le prix de chaque étape est convenu à l'avance, lors du premier échange."),
        ],
        "oc_label": "Résultats", "oc_h2": "Ce que nous visons.",
        "outcomes": [
            ("De meilleures marges", "Moins de coûts dans le travail répétitif autour de votre cœur de métier, et davantage avec les clients que vous avez déjà."),
            ("Un savoir qui reste", "Ce que votre équipe sait est écrit et facile à retrouver, aussi quand quelqu'un est absent."),
            ("Du temps pour le métier", "Moins de temps pour les questions de suivi, la double saisie et les relances. Plus de temps pour le travail qui demande l'expertise de votre équipe."),
        ],
        "oc_note": "Aucun chiffre promis. Ce qui est réaliste pour votre entreprise ressort du diagnostic.",
        "ab_label": "À propos", "ab_h2": "Ephraim Stiefel, Genève",
        "ab_p": "J'ai commencé dans l'audit chez PwC. Aujourd'hui, je mène des projets de processus et de données chez dsm-firmenich, un groupe international, et je termine un master en Business Analytics à l'Université de Genève. J'organise mon propre travail chaque jour avec un système d'IA que j'ai construit moi-même, et j'applique la même approche aux PME.",
        "cv": [("Aujourd'hui", "Projets de processus et de données chez dsm-firmenich"), ("Avant", "Audit chez PwC"),
               ("Langues", "Français, allemand, anglais")],
        "linkedin": "Profil LinkedIn",
        "ct_label": "Contact", "ct_h2": "Dites-moi en quelques mots de quoi il s'agit.",
        "ct_p": "Je réponds personnellement. L'e-mail s'ouvre avec trois courtes questions. Répondez-y autant que vous le souhaitez.",
        "legal": "Mentions légales", "privacy": "Protection des données", "updated": "Mise à jour",
        "mail_subject": "Demande d'échange (site web)",
        "mail_body": "Bonjour Ephraim,\r\n\r\n1. Que fait votre entreprise, et combien de personnes y travaillent ?\r\n2. Où part le plus de temps aujourd'hui, ou qu'est-ce qui bloque ?\r\n3. À quoi ressemblerait un bon résultat pour vous ?\r\n\r\n",
        "book_subject": "Rendez-vous de 30 minutes",
    },
    "de": {
        "title": "Ephraim Stiefel: Transformation für KMU",
        "desc": "Transformationspartner für KMU in Genf und der Waadt. Ich helfe Firmen, ihre Marge zu steigern, indem wir ändern, wie die Arbeit läuft, mit KI als Werkzeug.",
        "skip": "Zum Inhalt", "nav_label": "Abschnitte", "lang_label": "Sprache",
        "nav": ["Vorgehen", "Ergebnisse", "Über mich"],
        "book_short": "Termin buchen",
        "pill": "Transformationspartner für KMU in Genf und der Waadt",
        "h1": "Transformation für KMU.", "h1_accent": "Mit KI als Werkzeug.",
        "lead": "Ich helfe inhabergeführten Firmen, ihre Marge zu steigern, indem wir ändern, wie die Arbeit läuft: wie Anfragen und Aufträge durch die Firma gehen und wie Ihr Team findet, was die Firma schon weiss.",
        "lead2": "Zuerst schauen wir gemeinsam, wo sich eine Änderung lohnt. Dann setze ich sie selbst um und halte sie am Laufen.",
        "btn_mail": "Gespräch starten", "btn_book": "Termin buchen, 30 Minuten",
        "hero_small": "Das erste Gespräch ist kostenlos und unverbindlich. Auf Deutsch, Französisch oder Englisch.",
        "photo_alt": "Porträt von Ephraim Stiefel",
        "photo_role": "Transformationspartner, Genf",
        "ap_intro": "Jedes Projekt beginnt mit einem klar abgegrenzten Thema, nicht mit einem Grossprojekt. Ihre bestehenden Systeme bleiben, und nichts geht an Ihre Kunden, ohne dass jemand aus Ihrem Team es vorher geprüft hat.",
        "ct_p2": "Lieber zuerst reden? Buchen Sie direkt einen Termin von 30 Minuten in meinem Kalender.",
        "ap_label": "Vorgehen", "ap_h2": "Drei Schritte. Sie entscheiden nach jedem.",
        "steps": [
            ("KI-Check", "Wir sprechen mit Ihnen und ein bis zwei Personen aus Ihrem Team und schauen an, wie die Arbeit wirklich läuft.",
             "Sie erhalten drei konkrete Chancen und eine klare Empfehlung, oder die ehrliche Antwort, dass sich eine Änderung noch nicht lohnt."),
            ("Umsetzung", "Wir wählen ein Modul. A: Anfragen, Offerten und Aufträge laufen über einen Eingang, und Kunden sehen den Stand selbst.",
             "B: ein KI-Assistent, der Ihre Dokumente und Abläufe kennt, eingerichtet in Ihrem eigenen Konto und mit klaren Regeln."),
            ("Betreuung", "Ich halte die Lösung aktuell, ergänze neue Aufgaben und beantworte die Fragen Ihres Teams.",
             "Der Preis jedes Schritts wird vorher vereinbart, im ersten Gespräch."),
        ],
        "oc_label": "Ergebnisse", "oc_h2": "Woran wir arbeiten.",
        "outcomes": [
            ("Bessere Marge", "Weniger Kosten in der wiederkehrenden Arbeit rund um Ihr Kerngeschäft, und mehr aus den Kunden, die Sie schon haben."),
            ("Wissen, das bleibt", "Was Ihr Team weiss, ist aufgeschrieben und leicht zu finden, auch wenn jemand fehlt."),
            ("Zeit für Facharbeit", "Weniger Zeit für Statusfragen, doppelte Erfassung und Nachfassen. Mehr Zeit für die Arbeit, die das Fachwissen Ihres Teams braucht."),
        ],
        "oc_note": "Keine versprochenen Zahlen. Was für Ihre Firma realistisch ist, zeigt der KI-Check.",
        "ab_label": "Über mich", "ab_h2": "Ephraim Stiefel, Genf",
        "ab_p": "Ich komme aus der Wirtschaftsprüfung bei PwC. Heute setze ich bei dsm-firmenich, einem internationalen Konzern, Prozess- und Datenprojekte um und schliesse einen Master in Business Analytics an der Universität Genf ab. Meine eigene Arbeit läuft jeden Tag über ein KI-System, das ich selbst gebaut habe. Diesen Ansatz bringe ich in KMU.",
        "cv": [("Heute", "Prozess- und Datenprojekte bei dsm-firmenich"), ("Davor", "Wirtschaftsprüfung bei PwC"),
               ("Sprachen", "Deutsch, Französisch, Englisch")],
        "linkedin": "LinkedIn-Profil",
        "ct_label": "Kontakt", "ct_h2": "Schreiben Sie mir kurz, worum es geht.",
        "ct_p": "Ich antworte persönlich. Die Mail öffnet sich mit drei kurzen Fragen. Beantworten Sie so viel, wie Sie möchten.",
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
    ids = ["approach", "outcomes", "about"]

    alts = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{PATHS[l]}">' for l in ORDER)
    alts += f'\n<link rel="alternate" hreflang="x-default" href="{SITE}">'
    langs = []
    for l in ORDER:
        if l == lang:
            langs.append(f'<span aria-current="page" title="{NAMES[l]}">{l.upper()}</span>')
        else:
            langs.append(f'<a href="{rel(lang, l)}" hreflang="{l}" lang="{l}" title="{NAMES[l]}">{l.upper()}</a>')
    menu = "".join(f'<a href="#{i}">{e(n)}</a>' for i, n in zip(ids, t["nav"]))

    steps = "\n".join(
        f'      <li class="card"><span class="num">0{n}</span><h3>{e(h)}</h3><p>{e(a)}</p><p>{e(b)}</p></li>'
        for n, (h, a, b) in enumerate(t["steps"], 1))
    outcomes = "\n".join(
        f'      <li class="card"><span class="mark"></span><h3>{e(h)}</h3><p>{e(p)}</p></li>' for h, p in t["outcomes"])
    cv = "\n".join(f"        <li><b>{e(k)}</b><span>{e(v)}</span></li>" for k, v in t["cv"])

    def buttons():
        return (f'<a class="btn" href="{mail}">{e(t["btn_mail"])}</a>\n'
                f'        <a class="btn btn-outline book" href="{book}"{book_attr}>{e(t["btn_book"])}</a>')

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
      <p class="pill">{e(t["pill"])}</p>
      <h1>{e(t["h1"])} <span class="accent">{e(t["h1_accent"])}</span></h1>
      <p class="lead">{e(t["lead"])}</p>
      <p>{e(t["lead2"])}</p>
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

<section id="approach" class="alt">
  <div class="wrap">
    <p class="label">{e(t["ap_label"])}</p>
    <h2>{e(t["ap_h2"])}</h2>
    <p>{e(t["ap_intro"])}</p>
    <ol class="cards">
{steps}
    </ol>
  </div>
</section>

<section id="outcomes">
  <div class="wrap">
    <p class="label">{e(t["oc_label"])}</p>
    <h2>{e(t["oc_h2"])}</h2>
    <ul class="cards">
{outcomes}
    </ul>
    <p class="note">{e(t["oc_note"])}</p>
  </div>
</section>

<section id="about" class="alt">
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
