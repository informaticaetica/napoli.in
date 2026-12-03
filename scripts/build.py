from datetime import datetime
from html import escape
import json
from pathlib import Path
from zoneinfo import ZoneInfo
import posixpath

from content import HOSTS, OFFERS, ZONES, ZONE_PHOTOS

SITE = Path(__file__).resolve().parents[1] / 'docs'
TODAY = datetime.now(ZoneInfo('Europe/Rome')).date().isoformat()
BNB = json.loads(Path(__file__).with_name('bnb.json').read_text(encoding='utf-8'))
PHOTO = 'https://commons.wikimedia.org/wiki/File:Panorama_di_Napoli,_1960s.jpg'


def build(lang):
    index = int(lang == 'en')

    def tr(it, en):
        return (it, en)[index]

    def route(path, language=lang):
        return ('en/' if language == 'en' else '') + path

    def href(current, target):
        relative = posixpath.relpath(target or '.', route(current))
        return ('./' if relative == '.' else relative + '/')

    def link(current, target, label, cls=''):
        return f'<a class="{cls}" href="{href(current, route(target))}">{label}</a>'

    def write(path, title, description, body):
        base = route(path)
        root = href(path, '')
        home = href(path, route(''))
        other = href(path, route(path, tr('en', 'it')))
        italian, english = tr('./', other), tr(other, './')
        full_title = f'{title} | Napoli Incoming'
        nav = (
            f'<a href="{home}#zone">{tr("Dove dormire", "Where to stay")}</a>'
            + link(path, 'bnb/', 'B&amp;B')
            + link(path, 'offerte/', tr('Offerte', 'Offers'))
            + link(path, 'per-gli-host/', tr('Per gli host', 'For hosts'))
        )
        html = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description, quote=True)}">
<link rel="alternate" hreflang="it" href="{italian}">
<link rel="alternate" hreflang="en" href="{english}">
<link rel="stylesheet" href="{root}assets/site.css">
<script defer src="{root}assets/analytics.js"></script>
</head>
<body>
<a class="skip" href="#main">{tr('Vai al contenuto', 'Skip to content')}</a>
<header class="top"><div class="wrap nav">
<a href="{home}" class="brand">Napoli<span>.in</span></a>
<nav aria-label="{tr('Menu principale', 'Main menu')}">{nav}
<div class="languages" aria-label="{tr('Lingua', 'Language')}">
<a href="{italian}" lang="it" hreflang="it" {tr('aria-current="page"', '')}>IT</a>
<span aria-hidden="true">/</span>
<a href="{english}" lang="en" hreflang="en" {tr('', 'aria-current="page"')}>EN</a>
</div></nav></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="wrap">
<div><a href="{home}" class="brand">Napoli<span>.in</span></a>
<p>{tr('Dove dormire a Napoli e dintorni.', 'Where to stay in Naples and nearby.')}</p></div>
<a href="{PHOTO}">{tr('Foto di copertina · Napoli, anni ’60 · Pubblico dominio', 'Cover photo · Naples in the 1960s · Public domain')}</a>
</div></footer>
</body></html>"""
        directory = SITE / base
        directory.mkdir(parents=True, exist_ok=True)
        (directory / 'index.html').write_text(html, encoding='utf-8')

    def header(path, label, heading, summary):
        return f"""<div class="page-head"><div class="wrap">
<div class="breadcrumb">{link(path, '', tr('Home', 'Home'))} / {label}</div>
<h1>{heading}</h1><p class="measure">{summary}</p></div></div>"""

    def card(label, title, description, action):
        return f"""<article class="card"><div class="card-body"><p class="eyebrow">{label}</p>
<h3>{title}</h3><p>{description}</p>{action}</div></article>"""

    areas = {
        'centro': ('Centro', 'City centre'),
        'Centro Antico': ('Centro antico', 'Old Town'),
        'Stazione Centrale': ('Stazione Centrale', 'Central Station'),
        'Centro Direzionale': ('Centro Direzionale', 'Business District'),
        'Piazza Plebiscito': ('Piazza del Plebiscito', 'Piazza del Plebiscito'),
        'Porto': ('Porto', 'Harbour'),
        'semicentro': ('Semicentro', 'Near the city centre'),
        'periferia': ('Periferia', 'Outlying districts'),
    }

    def area_name(place):
        area = place['area']
        return tr(*areas.get(area, (area, area))) if area else tr('Napoli', 'Naples')

    def review_summary(place):
        score = tr(f"{place['rating']:.1f}".replace('.', ','), f"{place['rating']:.1f}")
        return f"{score}/10 · {place['reviews']} {tr('recensioni', 'reviews')}"

    directory = 'bnb/'
    directory_title = tr('Bed & breakfast a Napoli', 'Bed & breakfasts in Naples')
    directory_desc = tr(
        '100 B&B nel comune di Napoli selezionati per valutazione e numero di recensioni.',
        '100 B&Bs in the city of Naples selected by rating and number of reviews.',
    )
    verified_date = datetime.fromisoformat(BNB['checked'])
    date_label = tr(verified_date.strftime('%d/%m/%Y'), verified_date.strftime('%d %B %Y').lstrip('0'))
    dated = f'<time datetime="{BNB["checked"]}">{date_label}</time>'
    grouped = {}
    for place in BNB['listings']:
        grouped.setdefault(area_name(place), []).append(place)
    group_links = []
    sections = []
    for group_index, (area, places) in enumerate(sorted(grouped.items()), 1):
        anchor = f'area-{group_index}'
        group_links.append(f'<a href="#{anchor}">{escape(area)} ({len(places)})</a>')
        cards = ''.join(
            card(escape(area), escape(place['name']), review_summary(place),
                 link(directory, f'bnb/{place["slug"]}/', tr('Apri la scheda →', 'View listing →')))
            for place in places
        )
        sections.append(f'<section class="wrap section" id="{anchor}"><h2>{escape(area)}</h2><div class="grid bnb-grid">{cards}</div></section>')

    method = tr(
        'Partiamo da 8,5 su 10 e almeno 5 recensioni. Tra le strutture idonee scegliamo le 100 con più recensioni. In ogni zona le valutazioni con pochi giudizi pesano meno nell’ordine delle schede.',
        'We start at 8.5 out of 10 and at least 5 reviews. We select the 100 eligible listings with the most reviews. Within each area, ratings based on fewer reviews carry less weight in the display order.',
    )
    source_intro = tr('Dati da Bed-and-Breakfast.it rilevati il', 'Data from Bed-and-Breakfast.it as of')
    write(directory, directory_title, directory_desc,
          header(directory, 'B&amp;B', escape(directory_title), escape(directory_desc)) + f"""
<section class="wrap section"><h2>{tr('Scegli una zona', 'Choose an area')}</h2>
<p class="intro">{method} {source_intro} {dated}.</p>
<nav class="area-links" aria-label="{tr('Zone', 'Areas')}">{''.join(group_links)}</nav></section>
{''.join(sections)}""")

    for place in BNB['listings']:
        path = f'bnb/{place["slug"]}/'
        area = escape(area_name(place))
        street = escape(place['street'])
        address = f'{street}, ' if street else ''
        address += f'{escape(place["postal_code"])} Napoli'.strip()
        light_sample = ''
        if place['reviews'] < 20:
            light_sample = tr(
                'Il campione è ridotto. Leggi i giudizi più recenti prima di scegliere.',
                'The sample is small. Read the most recent reviews before choosing.',
            )
            light_sample = f'<p class="notice">{light_sample}</p>'
        booking_check = tr(
            'Controlla sulla fonte le recensioni recenti e confronta il totale per le tue date, inclusi eventuali costi extra. Chiedi alla struttura conferma di colazione, accessibilità e orari di arrivo.',
            'Read recent reviews at the source and compare the total for your dates, including any extra fees. Ask the property to confirm breakfast, accessibility and arrival times.',
        )
        website = place.get('website')
        website_html = tr(
            'Sito della struttura da verificare.',
            'Property website still to be verified.',
        )
        if website:
            label = tr('Sito ufficiale', 'Official website')
            if place['website_kind'] == 'property_page':
                label = tr('Pagina della struttura su Beb.it', 'Property page on Beb.it')
            website_html = f'<a href="{escape(website, quote=True)}">{label}</a>'
        source = escape(place['url'], quote=True)
        summary = tr(f'Bed & breakfast a Napoli · {area_name(place)}', f'Bed & breakfast in Naples · {area_name(place)}')
        write(path, place['name'], summary, header(
            path, link(path, directory, tr('B&amp;B a Napoli', 'B&amp;Bs in Naples')), escape(place['name']), escape(summary)
        ) + f"""
<section class="wrap section profile">
<div class="panel"><h2>{tr('Recensioni degli ospiti', 'Guest reviews')}</h2>
<p class="bnb-score">{review_summary(place)}</p><p>{source_intro} {dated}.</p>
{light_sample}
<p><a href="{source}" class="button">{tr('Leggi la scheda e le recensioni alla fonte', 'Read the original listing and reviews')}</a></p></div>
<div class="panel"><h2>{tr('Posizione', 'Location')}</h2><p>{area} · {address}</p><p>{website_html}</p>
<h3 class="booking-check">{tr('Prima di prenotare', 'Before booking')}</h3><p>{booking_check}</p></div>
</section>""")

    def category(zone):
        return tr('Napoli', 'Naples') if zone[0] == 'Napoli' else tr('Dintorni', 'Nearby')

    def offer_cards(path, host=None, demo=False):
        cards = []
        for slug, offer in OFFERS.items():
            if offer['demo'] != demo or (host and offer['host'] != host):
                continue
            if not demo and (offer['expires'] < TODAY or HOSTS[offer['host']]['demo']):
                continue
            cards.append(card(
                tr('Esempio', 'Example') if demo else escape(HOSTS[offer['host']]['name']),
                escape(offer['title'][index]), escape(offer['price'][index]),
                link(path, f'offerte/{slug}/', tr('Condizioni →', 'Terms →')),
            ))
        return ''.join(cards)

    home_title = tr('Dove dormire a Napoli', 'Where to stay in Naples')
    home_desc = tr('Una guida per scegliere dove pernottare a Napoli e dintorni, con schede host gratuite e offerte di soggiorno.',
                   'A guide to staying in Naples and nearby, with free host listings and accommodation offers.')
    zones = ''.join(
        f"""<article class="card">
<img class="zone-photo" src="{href('', '')}assets/{slug}.webp" alt="" width="420" height="185" loading="lazy">
<div class="card-body"><p class="eyebrow">{category(zone)}</p><h3>{zone[1]}</h3>
<p>{zone[2 + index]}</p>{link('', f'zone/{slug}/', tr('Scopri la zona →', 'Explore the area →'))}
<a class="credit" href="{ZONE_PHOTOS[slug]}">{tr('Foto storica · Pubblico dominio', 'Archive photo · Public domain')}</a>
</div></article>"""
        for slug, zone in ZONES.items()
    )
    write('', home_title, home_desc, f"""
<section class="hero"><div class="wrap">
<p class="eyebrow">{tr('Guida ai soggiorni', 'Accommodation guide')}</p>
<h1>{tr('Dove dormire<br>a <em>Napoli.</em>', 'Where to stay<br>in <em>Naples.</em>')}</h1>
<p>{tr('Dai vicoli del centro al mare del golfo, trova la zona giusta per il tuo soggiorno.', 'From the old lanes to the shores of the bay, find the right base for your trip.')}</p>
<a class="button" href="#zone">{tr('Esplora le zone ↓', 'Explore the areas ↓')}</a>
</div></section>
<section class="wrap section" id="zone"><h2>{tr('Napoli e dintorni', 'Naples and nearby')}</h2>
<p class="intro">{tr('Confronta quartieri e località in base a come vuoi vivere il viaggio.', 'Compare neighbourhoods and nearby towns to find the right fit for your trip.')}</p>
<div class="grid">{zones}</div></section>
<section class="wrap section feature">
<div class="panel"><h2>{tr('Offerte di soggiorno', 'Accommodation offers')}</h2>
<p class="intro">{tr('Prezzi, date e condizioni in un’unica pagina.', 'Prices, dates and terms in one place.')}</p>
{link('', 'offerte/', tr('Consulta le offerte', 'Browse offers'), 'button')}</div>
<div class="panel"><h2>{tr('Ospiti a Napoli?', 'Do you host in Naples?')}</h2>
<p class="intro">{tr('Ogni host può presentare la propria struttura con una scheda gratuita.', 'Every host can introduce their accommodation with a free listing.')}</p>
{link('', 'per-gli-host/', tr('Vedi il modello di scheda', 'See the listing template'), 'button')}</div>
</section>""")

    for slug, zone in ZONES.items():
        path = f'zone/{slug}/'
        listings = ''.join(
            card(escape(host['type'][index]), escape(host['name']), escape(host['summary'][index]),
                 link(path, f'host/{key}/', tr('Vedi la scheda →', 'View listing →')))
            for key, host in HOSTS.items() if host['zone'] == slug and not host['demo']
        )
        empty = tr('Le schede pubblicate per questa zona appariranno qui.', 'Published listings for this area will appear here.')
        write(path, zone[1], zone[4 + index], header(path, category(zone), zone[1], zone[4 + index]) + f"""
<section class="wrap section"><h2>{tr('Come muoversi', 'Getting around')}</h2>
<p>{zone[6 + index]}</p></section>
<section class="wrap section"><h2>{tr('Dove pernottare', 'Where to stay')}</h2>
{f'<div class="grid">{listings}</div>' if listings else f'<p>{empty}</p>'}</section>""")

    host_path = 'per-gli-host/'
    host_title = tr('Una scheda gratuita per ogni host', 'A free listing for every host')
    host_desc = tr('Il modello standard rende più semplice confrontare le strutture prima di prenotare.',
                   'A standard listing makes it easier to compare places before booking.')
    fields = (
        tr('Nome della struttura, tipologia, zona e numero massimo di ospiti.', 'Property name, type, area and maximum guests.'),
        tr('Descrizione in italiano e inglese, servizi e regole essenziali.', 'Description in Italian and English, amenities and house rules.'),
        tr('Dati sull’accessibilità, orari di check-in, CIN e sito ufficiale.', 'Accessibility details, check-in hours, CIN and official website.'),
        tr('Foto reali di pubblico dominio, con fonte e prova dello status.', 'Real public-domain photographs with a source and evidence of status.'),
        tr('Per le offerte, prezzo totale, ospiti inclusi, periodo, scadenza, costi e condizioni.', 'For offers, total price, included guests, stay dates, expiry, charges and terms.'),
    )
    items = ''.join(f'<li>{field}</li>' for field in fields)
    write(host_path, host_title, host_desc, header(host_path, tr('Per gli host', 'For hosts'), host_title, host_desc) + f"""
<section class="wrap section profile"><div class="panel"><h2>{tr('Cosa contiene la scheda', 'What goes in a listing')}</h2>
<ul>{items}</ul></div><div class="panel"><h2>{tr('Scheda dimostrativa', 'Example listing')}</h2>
<p class="intro">{tr('Casa Decumani mostra come appariranno le informazioni di una struttura.', 'Casa Decumani shows how property information will appear.')}</p>
{link(host_path, 'host/casa-decumani/', tr('Apri la scheda', 'Open the listing'), 'button')}</div></section>""")

    for slug, host in HOSTS.items():
        path = f'host/{slug}/'
        zone = ZONES[host['zone']]
        facts = (
            (tr('Zona', 'Area'), host['area']),
            (tr('Tipologia', 'Type'), host['type'][index]),
            (tr('Capienza', 'Capacity'), f"{host['capacity']} {tr('ospiti', 'guests')}"),
            (tr('Servizi', 'Amenities'), host['amenities'][index]),
            (tr('Accessibilità', 'Accessibility'), host['access'][index]),
            (tr('Regole', 'House rules'), host['rules'][index]),
            ('Check-in', host['checkin'][index]),
            ('CIN', host['cin'] or tr('Da fornire', 'To be supplied')),
        )
        details = ''.join(f'<div><dt>{label}</dt><dd>{escape(value)}</dd></div>' for label, value in facts)
        notice = tr('Struttura fittizia. Scheda dimostrativa senza possibilità di prenotazione.', 'Fictional property. This example listing cannot be booked.')
        demo_notice = f'<p class="notice">{notice}</p>' if host['demo'] else ''
        contact = ''
        if not host['demo'] and host['contact'].startswith('https://'):
            contact = f'<a class="button" href="{escape(host["contact"], quote=True)}">{tr("Sito ufficiale", "Official website")}</a>'
        photo = ''
        if host['photo'] and host['photo_source'] and not host['demo']:
            src = href(path, '') + 'assets/' + escape(host['photo'], quote=True)
            source = escape(host['photo_source'], quote=True)
            alt = escape(host['photo_alt'][index], quote=True)
            credit = tr('Fonte e pubblico dominio', 'Source and public-domain status')
            photo = f'<figure><img src="{src}" alt="{alt}"><figcaption><a href="{source}">{credit}</a></figcaption></figure>'
        cards = offer_cards(path, slug, demo=host['demo'])
        empty = tr('Nessuna offerta attiva.', 'No active offers.')
        write(path, host['name'], host['summary'][index], header(
            path, link(path, f'zone/{host["zone"]}/', zone[1]), escape(host['name']), escape(host['summary'][index])
        ) + f"""
<section class="wrap section profile"><div class="panel"><h2>{tr('La struttura', 'The property')}</h2>
{demo_notice}{photo}<dl class="facts">{details}</dl>{contact}</div>
<div class="panel"><h2>{tr('Offerte', 'Offers')}</h2>{cards or f'<p>{empty}</p>'}</div></section>""")

    offers_path = 'offerte/'
    offer_title = tr('Offerte di soggiorno', 'Accommodation offers')
    offer_desc = tr('Consulta il prezzo, le date, la scadenza e le condizioni di ogni proposta.',
                    'Check the price, dates, expiry and terms of each offer.')
    active = offer_cards(offers_path)
    empty = tr('Al momento non ci sono offerte attive.', 'There are currently no active offers.')
    write(offers_path, offer_title, offer_desc, header(offers_path, tr('Offerte', 'Offers'), offer_title, offer_desc) + f"""
<section class="wrap section"><h2>{tr('Offerte attive', 'Active offers')}</h2>
{f'<div class="grid">{active}</div>' if active else f'<p>{empty}</p>'}</section>
<section class="wrap section"><h2>{tr('Esempio di offerta', 'Example offer')}</h2>
<div class="grid">{offer_cards(offers_path, demo=True)}</div></section>""")

    for slug, offer in OFFERS.items():
        path = f'offerte/{slug}/'
        title = escape(offer['title'][index])
        price = escape(offer['price'][index])
        notice = tr('Offerta dimostrativa. Prezzo e date sono di esempio.', 'Example offer. The price and dates are for illustration.')
        if not offer['demo']:
            notice = tr('Offerta scaduta.', 'This offer has expired.') if offer['expires'] < TODAY else ''
        write(path, title, price, header(path, link(path, 'offerte/', tr('Offerte', 'Offers')), title, price) + f"""
<section class="wrap section"><div class="panel measure">
{f'<p class="notice">{notice}</p>' if notice else ''}
<h2>{tr('Date e condizioni', 'Dates and terms')}</h2>
<p>{escape(offer['period'][index])}</p>
<p>{tr('Scadenza', 'Expires')} <time datetime="{offer['expires']}">{offer['expires']}</time></p>
<p>{escape(offer['terms'][index])}</p>
<p>{link(path, f'host/{offer["host"]}/', tr('Vedi la scheda host →', 'View host listing →'))}</p></div></section>""")


if __name__ == '__main__':
    for language in ('it', 'en'):
        build(language)
