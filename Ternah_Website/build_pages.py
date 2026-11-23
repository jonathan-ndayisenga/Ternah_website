#!/usr/bin/env python3
"""Builds the multi-page Ternah site: standalone .html files sharing one CSS + JS.

Run:  python build_pages.py
Never hand-edit the generated .html files; edit this script and rebuild.
Real photos and screenshots are picked up automatically when they exist
(see IMAGE SLOTS below); until then a labelled placeholder is shown.
"""

import json, os, pathlib, datetime
from html import escape
OUT = str(pathlib.Path(__file__).parent)  # writes next to this script

# ================= SITE SETTINGS — change these in one place =================
COMPANY      = 'Ternah Software Company Ltd'
SITE_URL     = 'https://ternah-website.onrender.com'   # switch to the Ternah domain once it is live
EMAIL        = 'ternah22@gmail.com'                    # switch to hello@<domain> once domain email exists
PHONE        = '+256 787 770007'
PHONE_TEL    = '+256787770007'
WHATSAPP     = 'https://wa.me/256787770007'
OFFICE       = 'Kampala, Uganda'
ADDRESS      = 'Kanjokya House, top floor, Kampala, Uganda'   # the full office address, shown where people look for us
OFFICE_GEO   = (0.3419467, 32.5942547)   # Kanjokya House, Kanjokya Street, Kisementi (from OpenStreetMap)
COMPANY_REG  = ''   # e.g. 'Reg. no. 80020001234567'; shown in the footer when set
FORM_ENDPOINT = ''  # e.g. 'https://formspree.io/f/xxxx'; empty = form opens the visitor's email app
ANALYTICS_DOMAIN = ''  # e.g. 'ternah.co.ug' to load Plausible; empty = no analytics

def exists(rel):
    return os.path.exists(os.path.join(OUT, rel))


# Ternah mark (left triangle, rising arrow, lower triangle). viewBox 0 0 100 94.
MARK_PATHS = ('<path d="M27 14 L45 14 C47 14 48 16 47 18 L38 41 C37 43 34 43 33 41 L24 19 C23 16 24 14 27 14 Z"/>'
              '<path d="M58 14 L84 14 C86 14 87 16 87 18 L87 34 C87 37 84 38 82 36 L74 30 L34 78 C33 79 31 80 29 80 L18 80 C15 80 14 77 16 75 L58 14 Z"/>'
              '<path d="M73 78 L55 78 C53 78 52 76 53 74 L62 51 C63 49 66 49 67 51 L76 73 C77 76 76 78 73 78 Z"/>')

def MK(cls='mk'):
    return f'<svg class="{cls}" viewBox="0 0 100 94" aria-hidden="true"><g fill="currentColor">{MARK_PATHS}</g></svg>'

# ================= ICONS =================
ARROW = ('<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" '
         'stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>')
BACK = ('<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" '
        'stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/></svg>')
EXT = ('<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
       '<path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>')
CAMERA = ('<svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
          '<path d="M23 19a2 2 0 0 1-2 2H3a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h4l2-3h6l2 3h4a2 2 0 0 1 2 2z"/><circle cx="12" cy="13" r="4"/></svg>')
WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>')

def _i(body):
    return f'<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
ICONS = {
 'code':   _i('<polyline points="16 18 22 12 16 6"/><polyline points="8 6 2 12 8 18"/>'),
 'layers': _i('<polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/>'),
 'flow':   _i('<rect x="3" y="3" width="6" height="6" rx="1"/><rect x="15" y="15" width="6" height="6" rx="1"/><path d="M9 6h6a2 2 0 0 1 2 2v7"/>'),
 'chart':  _i('<line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/>'),
 'cloud':  _i('<path d="M18 10h-1.26A8 8 0 1 0 9 20h9a5 5 0 0 0 0-10z"/>'),
 'support':_i('<path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/>'),
 'edu':    _i('<path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>'),
 'health': _i('<path d="M22 12h-4l-3 9L9 3l-3 9H2"/>'),
 'truck':  _i('<rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/>'),
 'cart':   _i('<circle cx="9" cy="21" r="1"/><circle cx="20" cy="21" r="1"/><path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"/>'),
 'globe':  _i('<circle cx="12" cy="12" r="10"/><line x1="2" y1="12" x2="22" y2="12"/><path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>'),
 'bank':   _i('<line x1="3" y1="22" x2="21" y2="22"/><line x1="6" y1="18" x2="6" y2="11"/><line x1="10" y1="18" x2="10" y2="11"/><line x1="14" y1="18" x2="14" y2="11"/><line x1="18" y1="18" x2="18" y2="11"/><polygon points="12 2 20 7 4 7"/>'),
 'gov':    _i('<path d="M3 21h18M5 21V10l7-5 7 5v11M9 21v-6h6v6"/>'),
 'factory':_i('<path d="M2 20h20V9l-6 4V9l-6 4V4H2z"/>'),
 'bed':    _i('<path d="M2 4v16M2 8h18a2 2 0 0 1 2 2v10M2 17h20M6 8v9"/>'),
 'pill':   _i('<path d="M10.5 20.5 3.5 13.5a5 5 0 0 1 7-7l7 7a5 5 0 0 1-7 7z"/><line x1="8.5" y1="8.5" x2="15.5" y2="15.5"/>'),
 'home':   _i('<path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/>'),
 'mail':   _i('<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>'),
 'phone':  _i('<path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/>'),
 'chat':   _i('<path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/>'),
 'pin':    _i('<path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>'),
}

# ================= SHARED SHELL =================
NAV_ITEMS = [('solutions','Solutions'),('products','Products'),('industries','Industries'),
             ('about','About'),('insights','Insights'),('contact','Contact')]

def brand():
    return f'<a class="brand" href="index.html" aria-label="Ternah home">{MK("logo")}<span class="wm">Ternah</span></a>'

def header_html(slug):
    links = "\n      ".join(
        f'<a href="{s}.html" data-nav="{s}"{" aria-current=\"page\"" if s==slug else ""}>{label}</a>'
        for s,label in NAV_ITEMS)
    return f'''<header id="hdr">
  <div class="nav">
    {brand()}
    <nav class="navlinks" id="navlinks" aria-label="Main">
      {links}
      <a class="btn btn-primary nav-cta-m" href="contact.html">Start a project</a>
    </nav>
    <a class="btn btn-primary" href="contact.html">Start a project</a>
    <button class="burger" id="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="navlinks"><span></span><span></span><span></span></button>
  </div>
</header>'''

def footer_html():
    reg = f' · {escape(COMPANY_REG)}' if COMPANY_REG else ''
    return f'''<footer>
  <div class="foot">
    <div>
      {brand()}
      <p>Software built around the way your business already runs. Made in {OFFICE}.</p>
    </div>
    <div>
      <h4>Company</h4>
      <a href="about.html">About</a><a href="solutions.html">Solutions</a>
      <a href="industries.html">Industries</a><a href="insights.html">Insights</a>
    </div>
    <div>
      <h4>Products</h4>
      {"".join(f'<a href="{p.get("page") or "products.html#" + p["key"]}">{p["name"]}</a>' for p in FOOTER_PRODUCTS)}
      <a href="products.html">All products</a>
    </div>
    <div>
      <h4>Get in touch</h4>
      <a href="mailto:{EMAIL}">{EMAIL}</a>
      <a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">WhatsApp {PHONE}</a>
      <a href="contact.html">Start a project</a>
    </div>
  </div>
  <div class="foot-bot">
    <span>© {datetime.date.today().year} {COMPANY}{reg}</span>
    <span>{OFFICE} · Keep it simple.</span>
  </div>
</footer>'''

OG_IMAGE = f'{SITE_URL}/assets/og-image.png'

def page(slug, title, desc, body, path=None):
    """slug picks the active nav item; path (e.g. 'insights/offline-first.html') is where the file lives."""
    path = path or ('' if slug == 'index' else f'{slug}.html')
    canonical = f'{SITE_URL}/{path}'
    base = '<base href="../">\n' if '/' in path else ''
    analytics = (f'<script defer data-domain="{ANALYTICS_DOMAIN}" src="https://plausible.io/js/script.js"></script>\n'
                 if ANALYTICS_DOMAIN else '')
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
<meta charset="UTF-8">
{base}<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">

<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<meta name="theme-color" content="#161617">

<meta property="og:type" content="website">
<meta property="og:site_name" content="{COMPANY}">
<meta property="og:url" content="{canonical}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{OG_IMAGE}">

<link rel="preload" href="assets/ternah-ui/fonts/HankenGrotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/ternah-ui/tokens.css">
<link rel="stylesheet" href="assets/css/styles.css?v={ver('assets/css/styles.css')}">
{analytics}</head>
<body data-page="{slug}">

{header_html(slug)}

<main>
{body}
</main>

{footer_html()}

<a class="fab-wa" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer" aria-label="Chat with us on WhatsApp">{WA_SVG}</a>

<script src="assets/js/main.js?v={ver('assets/js/main.js')}"></script>
</body>
</html>'''

# ================= IMAGE SLOTS =================
# Drop real files at these paths and rebuild; the drawing is replaced automatically.
#   assets/img/hero/<product-key>.webp     hero photo, 16:9, e.g. 1600 x 900 (people on the left half)
#   assets/img/articles/<slug>.webp        article cover, 16:9, e.g. 1200 x 675
#   assets/img/screens/<product-key>.webp  product screenshot, 3:2, e.g. 1440 x 960
def ver(path):
    """Short fingerprint of a file, added to its URL so browsers fetch it again whenever it changes."""
    import hashlib
    return hashlib.md5(open(path, 'rb').read()).hexdigest()[:8]

def art(photo, drawing):
    return photo if exists(photo) else drawing

def article_cover(slug):
    return art(f'assets/img/articles/{slug}.webp', f'assets/img/art/article-{slug}.svg')

# ---- product dashboards, drawn in HTML until real screenshots exist ----
# Each tile: (title, number, unit, warn_number, warn_unit, pills, span, flags)
HEALTH_DASH = dict(
  org='Ternah Demo Hospital', org_sub='Ternah Health', user=('SN','Sarah Nakato','Hospital admin'),
  nav=['Home','Reception','Doctor','Nursing','Laboratory','Sonography','Inventory','Finance','Hospital admin'],
  search='Search patient by name, phone or patient number',
  greet='Good morning, Sarah', sub='Ternah Demo Hospital · here is where every department stands right now.',
  tiles=[
    ('Reception','6','waiting at the desk',None,None,[],2,''),
    ('Doctor','7','patients waiting','42 min','longest wait',['Open queue',"Today's consultations"],2,'raised'),
    ('Laboratory','3','results pending',None,None,[],1,''),
    ('Nursing','4','awaiting triage',None,None,[],1,''),
    ('Sonography','2','scans queued',None,None,[],1,''),
    ('Inventory','4','items below reorder level',None,None,[],1,'warn'),
    ('Finance','UGX 2.4M','collected today',None,None,[],2,''),
    ('Hospital admin',None,'Nothing needs your attention',None,None,[],2,''),
  ])
FACTORY_DASH = dict(
  org='Ternah Demo Factory', org_sub='Ternah for Factories', user=('DO','Daniel Okello','Manager'),
  nav=['Home','Production','Branch & stock','Cashier','Finance','Staff'],
  search='Search products, batches, customers or receipts',
  greet='Good afternoon, Daniel', sub='Ternah Demo Factory · here is where the factory stands right now.',
  tiles=[
    ('Production','2','batches in progress','1','formula short of materials',['Start batch','Formulas','Distribution'],2,'raised'),
    ('Branch & stock','3','stock movements awaiting approval',None,None,[],2,''),
    ('Cashier','UGX 640K','sales today',None,None,[],2,''),
    ('Finance','5','debtors overdue',None,None,[],1,'warn'),
    ('Staff',None,'Nothing needs your attention',None,None,[],1,''),
  ])

BANK_DASH = dict(
  org='Ternah Demo SACCO', org_sub='Main branch', user=('GN','Grace Nambi','Branch manager'),
  nav=['Dashboard','Clients','Register individual','Register group','Register company','Joint accounts','Loans'],
  search='Search clients, accounts or loans',
  greet='Good morning, Grace', sub='Clients, loans and savings across the branch, right now.',
  tiles=[
    ('Total members','1,240','members',None,None,[],1,''),
    ('Male members','610','individual male',None,None,[],1,''),
    ('Female members','630','individual female',None,None,[],1,''),
    ('Status','1,182','active','58','inactive',[],1,''),
    ('Savings portfolio','UGX 486M','total savings','UGX 2.1M','frozen',['Savings','Withdraws','Loans'],2,'raised'),
    ('Loan engagement','312','active clients with a loan',None,None,[],1,''),
    ('Mobile banking','41%','use SMS and USSD',None,None,[],1,''),
  ])

def dash_html(d):
    nav = "".join(f'<a class="{"on" if i==0 else ""}">{escape(x)}</a>' for i,x in enumerate(d['nav']))
    tiles = []
    for t,n,u,wn,wu,pills,span,flags in d['tiles']:
        warn = 'warn' in flags
        cls = 't' + (' s2' if span==2 else '') + (' raised' if 'raised' in flags else '')
        if n is None:
            val = f'<div class="calm">{escape(u)}</div>'
        else:
            val = f'<span class="n{" amber" if warn else ""}">{escape(n)}</span><span class="u">{escape(u)}</span>'
            if wn: val += f'<span class="n w">{escape(wn)}</span><span class="u">{escape(wu)}</span>'
        pl = f'<div class="pills">{"".join(f"<span>{escape(p)}</span>" for p in pills)}</div>' if pills else ''
        icon = ICONS.get(TILE_ICONS.get(t, ''), '')
        tiles.append(f'<div class="{cls}"><div class="tt"><span class="ti{" w" if warn else ""}">{icon}</span>{escape(t)}</div>{val}{pl}</div>')
    ini,name,role = d['user']
    return f'''<div class="dash" aria-hidden="true">
        <div class="sb"><div class="sb-brand">{MK("sb-logo")}<div><div class="sb-name">{escape(d["org"])}</div><div class="sb-sub">{escape(d["org_sub"])}</div></div></div>{nav}
          <div class="sb-user"><span class="sb-av">{ini}</span><div>{escape(name)}<br><span class="sb-sub">{escape(role)}</span></div></div></div>
        <div class="main"><div class="top"><div class="search">{escape(d["search"])}</div><div class="date">Wednesday, 30 September</div></div>
          <div class="greet">{escape(d["greet"])}</div><div class="greet-sub">{escape(d["sub"])}</div>
          <div class="tiles">{"".join(tiles)}</div></div>
      </div>'''

TILE_ICONS = {'Reception':'chat','Doctor':'health','Laboratory':'layers','Nursing':'support','Sonography':'chart',
              'Inventory':'cart','Finance':'bank','Hospital admin':'gov','Production':'factory',
              'Branch & stock':'truck','Cashier':'cart','Staff':'support',
              'Total members':'support','Male members':'support','Female members':'support','Status':'support',
              'Savings portfolio':'bank','Loan engagement':'chart','Mobile banking':'phone'}

DASHES = {'ternah-health': HEALTH_DASH, 'ternah-factories': FACTORY_DASH, 'sacco': BANK_DASH}

def has_visual(p):
    return exists(f'assets/img/screens/{p["key"]}.webp') or p['key'] in DASHES

def screenshot(p, lazy=True):
    """Real screenshot if assets/img/screens/<key>.webp exists, else the HTML dashboard, else a placeholder."""
    path = f'assets/img/screens/{p["key"]}.webp'
    alt = f'{p["name"]} home screen'
    if exists(path):
        inner = f'<img src="{path}" alt="{escape(alt)}" width="1440" height="960"{" loading=\"lazy\"" if lazy else ""}>'
    elif p['key'] in DASHES:
        inner = f'<div role="img" aria-label="{escape(alt)}" style="width:100%;height:100%">{dash_html(DASHES[p["key"]])}</div>'
    else:
        inner = f'<div class="prod-ph" role="img" aria-label="Screenshot of {escape(p["name"])} coming soon">{CAMERA}<span>[{escape(p["name"])} screenshot]</span></div>'
    return f'<div class="shot">{inner}</div>'

# ================= CONTENT =================
# Product names must match the names used inside the products themselves.
# 'page' = the product's landing page on this site; 'link' = a public site of its own (only Pearl Educate).
# The running apps (Ternah Health, Ternah Pharmacy, Core Banking) are never linked from this site.
# Without either, the card shows "Book a demo".
PEARL_URL    = 'https://pearl-educate.com/'
MYKASHOP_URL = None  # https://mykashop.online/ was not responding on 28 Oct 2026; restore once it is back up

PRODUCTS = [
 dict(key='ternah-health', name='Ternah Health', sector='Hospitals & clinics', page='ternah-health.html',
      brief='A hospital management system that puts every department on one patient record. Reception registers the patient, doctors work from live queues and order tests, the lab sends results straight back, and pharmacy, nursing, home care and finance work from the same file.',
      features=['Live queues for reception, doctor, nurse, lab and scans',
                'Lab results that reach the doctor the moment they are ready',
                'Subscribe only to the modules you run, set up the same day']),
 dict(key='pharmacy', name='Ternah Pharmacy', sector='Pharmacies', page='ternah-pharmacy.html',
      brief='Software that runs a pharmacy from prescription to receipt. It dispenses, takes cash, mobile money, card, insurance or credit, tracks every batch with low-stock and expiry alerts, and keeps the books for one branch or many, even when the internet drops.',
      features=['Prescription to receipt: cash, mobile money, card, insurance or credit',
                'Batch stock with low-stock and expiry alerts',
                'Books that keep themselves, with branch-by-branch comparison']),
 dict(key='ternah-factories', name='Ternah for Factories', sector='Manufacturing',
      brief='Software that runs a factory and its branches together. It plans production batches from formulas, flags missing materials before a batch starts, moves stock between branches with approvals, and handles the cashier, debtors and staff.',
      features=['Production batches and formulas, with material shortfalls flagged',
                'Stock movements between branches, with approvals','Cashier, debtors and staff']),
 dict(key='mykashop', name='Mykashop', sector='Shops & retail', link=MYKASHOP_URL,
      brief='A point-of-sale and stock system for shops, supermarkets, hardware stores and restaurants. It records every sale, keeps stock counts right, tracks debtors and expenses, and shows the owner how the business did each day.',
      features=['Point of sale and stock','Debtors and expenses','Daily business performance']),
 dict(key='pearl-educate', name='Pearl Educate', sector='Education', link=PEARL_URL,
      brief="A learning app for children, built on the learning science principles of Carnegie Mellon University's "
            "Learning Sciences for Innovators programme. Every ten-minute lesson is designed for memory formation: "
            "children practise recalling answers with no score, get a hint when they are stuck, and each question "
            "comes back after 1, 3, 7, 14 and 30 days so what they learn stays with them.",
      source=('The learning science behind it', 'https://cmulearn.org/'),
      features=['Built on CMU learning science principles for memory formation',
                'Recall practice with hints and no scores, spaced over 30 days',
                'Lessons from teachers we have checked; parents pay by mobile money']),
 dict(key='sacco', name='Ternah Core Banking', sector='SACCOs and microfinance', page='ternah-core-banking.html',
      brief='Core banking for SACCOs and microfinance institutions. It runs member accounts, savings, fixed deposits, '
            'teller deposits and withdrawals, and every loan from application to repayment. CRB checks are built into '
            'loan assessment, so officers see a borrower’s credit history before they approve. Members get an SMS for '
            'every deposit, withdrawal and repayment due, and can check balances and statements by USSD from any phone, '
            'with no smartphone or data needed.',
      features=['Core banking: members, savings, fixed deposits and tellers',
                'CRB checks built into loan assessment and approval',
                'SMS alerts for every transaction and repayment due',
                'USSD code for balances and statements on any phone']),
 dict(key='property', name='Property management', sector='Real estate',
      brief='Accounting software for property businesses. It keeps double-entry books with automatic accruals, tracks tenants and supplier ledgers, and produces VAT reports.',
      features=['Double-entry accounting with automated accruals','Supplier ledgers','VAT reporting']),
 dict(key='hospitality', name='Hospitality suite', sector='Hospitality',
      brief='One system for bars, restaurants, lodges and gyms. Each outlet gets its own module, from orders and rooms to gym queues, all under one licence and one account.',
      features=['Bar, restaurant and lodge modules','Gym and service queues','One licence across every module']),
 dict(key='queueflow', name='QueueFlow', sector='Service businesses',
      brief='A job and queue board for service businesses. Customers and jobs move through stages on Kanban-style boards across several branches, with live updates for every operator.',
      features=['Operator boards in Kanban style','Queues for several branches','Live updates for every operator']),
]

# The three products shown on the home page, in order
FOOTER_PRODUCTS = [next(p for p in PRODUCTS if p['key'] == k) for k in ('ternah-health', 'sacco', 'ternah-factories', 'pearl-educate')]
HOME_PRODUCTS = [next(p for p in PRODUCTS if p['key'] == k) for k in ('ternah-health', 'pearl-educate', 'ternah-factories')]

# Brief case studies, one per product, shown on the Products page in this order. They describe the type of
# business, not a named client; swap in a client's name only once they have agreed to it.
# 'theme' picks the band colours in styles.css (.case-<theme>); 'img' is the picture beside the text.
CASES = {
 'ternah-health': dict(theme='blue', who='hospital',
    img=('assets/img/hero/ternah-health.webp', 'assets/img/art/hero-ternah-health.svg'),
    setting='A private hospital with outpatients, a lab and a pharmacy',
    problem='Patients queued at every desk, and lab results travelled to doctors on paper.',
    built='Reception, doctor, lab and pharmacy on one patient record, with a live queue on each screen.',
    result='Results reach the doctor the moment the lab saves them, and reception can see who is waiting where.'),
 'ternah-factories': dict(theme='yellow', who='manufacturer',
    img=('assets/img/hero/ternah-factories.webp', 'assets/img/art/hero-ternah-factories.svg'),
    setting='A manufacturer with one factory and several branch shops',
    problem='Batches stopped halfway when a material ran out, and stock sent to the branches was tracked in notebooks.',
    built='Production batches from saved formulas, a check for missing materials before each batch starts, and stock transfers to branches that need approval.',
    result='Batches start only when the materials are there, and the owner sees production, branch stock and sales in one place.'),
 'pharmacy': dict(theme='wine', who='pharmacy',
    img=('assets/img/screens/pharmacy.webp', 'assets/img/screens/pharmacy.webp'),
    setting='A pharmacy with more than one branch',
    problem='Expired stock turned up on the shelves, and the books were pieced together from receipts at the end of the month.',
    built='Dispensing and the till in one place, every batch tracked with low-stock and expiry alerts, and sales that keep recording when the internet drops.',
    result='Expiring batches show up before they expire, and each branch’s sales and stock can be compared on any day.'),
 'pearl-educate': dict(theme='ocean', who=None,
    img=('assets/img/hero/pearl-educate.webp', 'assets/img/art/hero-pearl-educate.svg'),
    setting='Parents helping primary school children revise at home',
    problem='Children crammed before tests and forgot most of it a few weeks later.',
    built='Ten-minute lessons from teachers we have checked, recall practice with hints and no scores, and questions that come back after 1, 3, 7, 14 and 30 days.',
    result='Children keep meeting what they learned until it sticks, and parents pay for courses by mobile money.'),
}

SOLUTIONS = [
 ('code','Custom software and websites','Business systems, web applications and static or dynamic websites, built around the way you work.',['Business management systems','Web applications','Static and dynamic websites','E-commerce']),
 ('layers','ERP and business systems','ERP, CRM, inventory, school and health systems that connect every part of your operation.',['ERP systems','CRM systems','Inventory management','School and health systems']),
 ('flow','Automation','Replace manual work with workflows, approvals and digital records.',['Process automation','Workflow management','Digital documentation','Approvals']),
 ('chart','Data and analytics','Dashboards and reports that show where the business stands today.',['Dashboards','Data analysis','Reporting','Decision support']),
 ('cloud','Cloud services','Business email, collaboration and migration that grow with your team.',['Business email','Google Workspace','Cloud collaboration','Data migration']),
 ('support','Support and maintenance','Monitoring, security updates and improvements after launch.',['Maintenance','Monitoring','Security updates','Performance tuning']),
]
SOL_FILTERS = ['software','erp','automation','data','cloud','support']

# One list; the Industries page and the home-page tile count both read from it.
INDUSTRIES = [
 ('health','Healthcare','Hospitals and clinics: patient queues, labs, pharmacy and billing.'),
 ('factory','Manufacturing','Production batches, formulas, branch stock and distribution.'),
 ('cart','Retail','Shops and supermarkets: point of sale, stock and debtors.'),
 ('bank','SACCOs and microfinance','Core banking with CRB checks, SMS alerts and USSD for members on any phone.'),
 ('pill','Pharmacy','Dispensing, prescriptions and drug stock with expiry dates.'),
 ('bed','Hospitality','Bars, restaurants, lodges and gyms.'),
 ('home','Real estate','Property accounts, tenants, suppliers and VAT.'),
 ('edu','Education','Short courses for children, school management and student information systems.'),
 ('truck','Logistics','Fleet, deliveries and supply chain tracking.'),
 ('globe','NGOs','Field data collection, monitoring and donor reporting.'),
 ('gov','Government','Digital public services and monitoring platforms.'),
]
# Illustration (assets/img/art/<name>.svg) and product for each industry, keyed by its icon name
IND_ART = {'health':'ternah-health', 'factory':'ternah-factories', 'cart':'mykashop', 'bank':'sacco', 'pill':'pharmacy',
           'bed':'hospitality', 'home':'property', 'edu':'pearl-educate', 'truck':'logistics', 'globe':'ngos', 'gov':'government'}
IND_PRODUCT = {'health':'ternah-health', 'factory':'ternah-factories', 'cart':'mykashop', 'bank':'sacco', 'pill':'pharmacy',
               'bed':'hospitality', 'home':'property', 'edu':'pearl-educate'}

PROCESS_STEPS = [
 ('Discover','We learn how your business actually runs before proposing anything.'),
 ('Design','We map the system to your workflow, simply and on purpose.'),
 ('Build','Progress you can see every week.'),
 ('Ship','We deploy, test and train your team.'),
 ('Support','We stay for updates and growth after launch.'),
]

INSIGHTS = [
 ('Digital Transformation','From manual to intelligent: a practical roadmap','How organisations can move off spreadsheets and paper without disrupting daily operations.','8 min read'),
 ('Technology Trends','Why offline-first matters in African markets','Designing software that performs where connectivity is intermittent, and why it wins.','6 min read'),
 ('Guides','Choosing between off-the-shelf and custom software','A decision framework for when to buy, when to build, and how to avoid expensive mistakes.','10 min read'),
 ('Data & Analytics','Turning dashboards into decisions','The difference between reporting that informs and reporting that drives action.','7 min read'),
 ('Digital Transformation','Automation that pays for itself','Identifying the workflows where automation delivers the fastest, clearest return.','5 min read'),
 ('Technology Trends','Building for scale from day one','Architecture choices that save you a painful rebuild as your user base grows.','9 min read'),
]

ARTICLE_SLUGS = {
    'Choosing between off-the-shelf and custom software': 'buy-vs-build',
    'Why offline-first matters in African markets':       'offline-first',
    'From manual to intelligent: a practical roadmap':   'manual-to-intelligent',
    'Turning dashboards into decisions':                  'dashboards-to-decisions',
    'Automation that pays for itself':                    'automation-roi',
    'Building for scale from day one':                    'scale-from-day-one',
}

# ================= COMPONENTS =================
def sec_head(eyebrow, h2, lead=None, center=False):
    lp = f'<p class="lead">{lead}</p>' if lead else ''
    return f'<div class="sec-head{" center" if center else ""}"><span class="eyebrow">{eyebrow}</span><h2 class="h2">{h2}</h2>{lp}</div>'

def product_action(p, cls):
    """The product's main button: its landing page here, else its own public site, else a demo booking."""
    if p.get('page'):
        return f'<a class="{cls}" href="{p["page"]}">See {escape(p["name"])} {ARROW}</a>'
    if p.get('link'):
        return f'<a class="{cls}" href="{p["link"]}" target="_blank" rel="noopener noreferrer">Visit {escape(p["name"])} {EXT}</a>'
    return f'<a class="{cls}" href="contact.html?product={p["key"]}">Book a demo {ARROW}</a>'

def product_card(i, p, full=False):
    feats = f'<ul>{"".join(f"<li>{escape(f)}</li>" for f in p["features"])}</ul>' if full else ''
    act = product_action(p, 'btn btn-ghost')
    return f'''    <article class="card prod reveal" id="{p["key"]}" data-d="{i%3+1}">
      <div class="frame">{screenshot(p)}</div>
      <div class="body">
        <div class="kicker">{escape(p["sector"])}</div>
        <h3>{escape(p["name"])}</h3>
        <p class="for">{escape(p["brief"])}</p>
        {f'<a class="source-link" href="{p["source"][1]}" target="_blank" rel="noopener noreferrer">{p["source"][0]} {EXT}</a>' if p.get("source") else ''}
        {feats}
        <div class="act"{"" if full else " style=\"margin-top:24px\""}>{act}</div>
        {f'<a class="link-arrow case-link" href="#case-{p["key"]}">Read the case study {ARROW}</a>' if full and p["key"] in CASES else ''}
      </div>
    </article>'''

def product_card_text(i, p):
    act = product_action(p, 'link-arrow')
    return f'''    <article class="card prod-text reveal" id="{p["key"]}" data-d="{i%3+1}">
      <img class="card-art" src="assets/img/art/{p["key"]}.svg" alt="" width="800" height="500" loading="lazy">
      <div class="kicker">{escape(p["sector"])}</div>
      <h3>{escape(p["name"])}</h3>
      <p>{escape(p["brief"])}</p>
      <ul>{"".join(f"<li>{escape(f)}</li>" for f in p["features"])}</ul>
      <div style="margin-top:20px">{act}</div>
    </article>'''

def process_html():
    return '<ol class="process">' + "".join(f'''
    <li class="step reveal" data-d="{i%4+1}"><span class="dot">{i+1}</span><h3>{t}</h3><p>{d}</p></li>'''
        for i,(t,d) in enumerate(PROCESS_STEPS)) + '\n  </ol>'

def cta_band(h2, p, primary=('Start a project','contact.html')):
    return f'''<section class="cta-band waves">
  <div class="wrap">
    <h2>{h2}</h2><p>{p}</p>
    <div class="row-cta">
      <a class="btn btn-primary btn-lg" href="{primary[1]}">{primary[0]} {ARROW}</a>
      <a class="btn btn-ghost btn-lg btn-wa" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{WA_SVG} WhatsApp us</a>
    </div>
  </div>
</section>'''

def card(i, ic, t, d, items=None, attrs=''):
    lis = f'<ul>{"".join(f"<li>{x}</li>" for x in items)}</ul>' if items else ''
    return f'''    <div class="card reveal" data-d="{i%3+1}"{attrs}>
      <div class="ico">{ICONS[ic]}</div><h3>{t}</h3><p>{d}</p>{lis}
    </div>'''



# Hero slides, in tab order: a scene of the product at work, its live screen, and a brief.
HERO_SLIDES = [
 dict(key='ternah-factories', tab='Factories',
      alt='Illustration: two factory workers in hard hats with a tablet and a clipboard beside a production line',
      title='What Ternah for Factories changes for manufacturers',
      brief='Production batches follow their formulas, and missing materials are flagged before a batch starts '
            'instead of halfway through. Stock moves between the factory and its branches with approvals, and '
            'cashiers, debtors and staff sit in the same system, so the owner sees production and sales in one place.',
      more=('See the product', 'products.html#ternah-factories')),
 dict(key='sacco', tab='Core Banking',
      alt='Illustration: a teller behind a SACCO counter and a member checking her balance on a basic phone',
      title='How Ternah Core Banking runs a SACCO',
      brief='A member deposits at the teller and gets an SMS before leaving the counter. Loan officers see the '
            'borrower’s CRB report inside the assessment, and members check balances and statements by USSD on any '
            'phone, so the SACCO serves members who rarely come to the branch.',
      more=('Book a demo', 'contact.html?product=sacco')),
 dict(key='ternah-health', tab='Health',
      alt='Illustration: a doctor with a tablet and a nurse with a clipboard in a hospital',
      title='How Ternah Health works in a hospital',
      brief='A patient is registered once at reception. The doctor sees them in a live queue and orders tests, '
            'the lab result reaches the doctor the moment it is saved, and the pharmacy and finance desk work '
            'from the same record. Every department sees one patient, not a pile of paper.',
      more=('How it runs in a hospital', 'products.html#case-ternah-health')),
 dict(key='pearl-educate', tab='Pearl Educate',
      alt='Illustration: a teacher beside a classroom board and a child learning on a tablet',
      title='How Pearl Educate helps children remember what they learn',
      brief='A child takes a ten-minute lesson, practises recalling the answers with no score and gets a hint when '
            'stuck. Each question comes back after 1, 3, 7, 14 and 30 days, so the lesson stays. Lessons come from '
            'teachers we have checked, and parents pay by mobile money.',
      more=('See the product', 'products.html#pearl-educate')),
]

def hero_stage():
    """Product switcher: each slide is a scene with the product's screen over it and a brief underneath."""
    items = [(sl, next(p for p in PRODUCTS if p['key'] == sl['key'])) for sl in HERO_SLIDES]
    tabs = "".join(
        f'<button type="button" role="tab" id="tab-{p["key"]}" aria-controls="panel-{p["key"]}" '
        f'aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">{escape(sl["tab"])}</button>'
        for i, (sl, p) in enumerate(items))
    def primary(p):
        return product_action(p, 'btn btn-primary')
    def scene_img(p):
        return art(f'assets/img/hero/{p["key"]}.webp', f'assets/img/art/hero-{p["key"]}.svg')
    panels = "".join(f'''
    <div class="panel" role="tabpanel" id="panel-{p["key"]}" aria-labelledby="tab-{p["key"]}"{"" if i == 0 else " hidden"}>
      <div class="scene">
        <img class="scene-img" src="{scene_img(p)}" alt="{escape(sl["alt"])}" width="1600" height="900"{"" if i == 0 else ' loading="lazy"'}>
        <div class="frame scene-screen">{screenshot(p, lazy=i > 0)}</div>
      </div>
      <div class="brief">
        <div><span class="kicker">{escape(p["name"])} · {escape(p["sector"])}</span><h2>{escape(sl["title"])}</h2></div>
        <div><p>{escape(sl["brief"])}</p>
          <div class="brief-cta">{primary(p)}<a class="link-arrow" href="{sl["more"][1]}">{sl["more"][0]} {ARROW}</a></div></div>
      </div>
    </div>''' for i, (sl, p) in enumerate(items))
    return f'''<div class="showcase" id="showcase">
    <div class="tabs" role="tablist" aria-label="Ternah products at work">{tabs}</div>{panels}
  </div>'''

# "What do you need?" options; ?product=<key> links preselect 'demo'
NEEDS = [('demo','A demo of one of our products'),('custom','Custom software for my business'),
         ('website','A website'),('support','Help with a system we already use'),('other','Something else')]

def field(fid, label, kind='input', type_='text', required=True, placeholder='', auto='', options=None):
    req = '<span class="req" aria-hidden="true">*</span>' if required else ' <span class="opt">(optional)</span>'
    r = ' required aria-required="true"' if required else ''
    ac = f' autocomplete="{auto}"' if auto else ''
    if kind == 'select':
        opts = '<option value="">Choose one</option>' + "".join(f'<option value="{v}">{t}</option>' for v,t in options)
        ctl = f'<select id="{fid}" name="{fid}"{r} aria-describedby="{fid}_err">{opts}</select>'
    elif kind == 'textarea':
        ctl = f'<textarea id="{fid}" name="{fid}"{r} placeholder="{placeholder}" aria-describedby="{fid}_err"></textarea>'
    else:
        ctl = f'<input id="{fid}" name="{fid}" type="{type_}"{r}{ac} placeholder="{placeholder}" aria-describedby="{fid}_err">'
    return f'''      <div class="field"><label for="{fid}">{label}{req}</label>{ctl}<div class="err" id="{fid}_err"></div></div>'''

def enquiry_form(full=True):
    """The one enquiry form: full on Contact, short (no phone or organisation) in the home page band."""
    extra = (field('phone','Phone or WhatsApp',type_='tel',required=False,auto='tel',placeholder='+256 …') + '\n' +
             field('organisation','Organisation',required=False,auto='organization',placeholder='Hospital, factory, shop or SACCO') + '\n') if full else ''
    pair = 'pair' if not full else ''
    return f'''    <form class="card form-card" id="contactForm" action="{FORM_ENDPOINT}" method="POST" novalidate data-email="{EMAIL}" data-products='{escape(json.dumps({p["key"]: p["name"] for p in PRODUCTS}), quote=True)}'>
      <div class="{pair}">
{field('name','Your name',auto='name',placeholder='Full name')}
{field('email','Email',type_='email',auto='email',placeholder='you@company.com')}
      </div>
{extra}{field('need','What do you need?',kind='select',options=NEEDS)}
{field('message','How can we help?',kind='textarea',placeholder="Tell us what you're trying to build or solve")}
      <input type="hidden" name="product" id="product">
      <div class="hp" aria-hidden="true"><label for="website">Leave this empty</label><input id="website" name="website" type="text" tabindex="-1" autocomplete="off"></div>
      <button class="btn btn-primary btn-lg" type="submit" id="sendBtn">Send message {ARROW}</button>
      <p class="form-note">Fields marked * are required. We reply within one working day.</p>
      <div id="formMsg" role="status" aria-live="polite"></div>
    </form>'''

def facts_strip():
    """Plain, checkable facts (counted from the data above), in place of client logos we can't name yet."""
    facts = [(str(len(PRODUCTS)), 'products, each built for one kind of business'),
             ('After launch', 'we stay to train and support your team'),
             (str(len(INDUSTRIES)), 'industries we build for'),
             ('Kampala', 'where we design, build and support')]
    return '<ul class="facts">' + "".join(f'<li><strong>{n}</strong><span>{t}</span></li>' for n,t in facts) + '</ul>'

def insight_teaser(i, ins):
    cat,t,d,meta = ins
    return f'''    <a class="art reveal" data-d="{i%3+1}" href="insights/{ARTICLE_SLUGS[t]}.html">
      <div class="thumb"><img src="{article_cover(ARTICLE_SLUGS[t])}" alt="" width="1200" height="675" loading="lazy"></div>
      <div class="body"><div class="cat">{cat}</div><h3>{t}</h3><p>{d}</p><div class="meta">{meta}</div><div class="art-read">Read article {ARROW}</div></div>
    </a>'''

def cta_form_band(h2, p):
    """Closing band with the enquiry form inside it, so visitors don't need another page to get in touch."""
    return f'''<section class="cta-band cta-form waves" id="talk">
  <div class="wrap">
    <div class="cta-copy">
      <h2>{h2}</h2><p>{p}</p>
      <ul class="cta-alt">
        <li><a href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">{WA_SVG} WhatsApp us</a></li>
        <li><a href="tel:{PHONE_TEL}">{ICONS['phone']} {PHONE}</a></li>
        <li><a href="mailto:{EMAIL}">{ICONS['mail']} {EMAIL}</a></li>
      </ul>
    </div>
{enquiry_form(full=False)}
  </div>
</section>'''

def case_study(key, flip=False):
    """One case study band on the Products page, in its product's colours."""
    p = next(x for x in PRODUCTS if x['key'] == key); c = CASES[key]
    return f'''<section class="band-blue case-band case-{c["theme"]}" id="case-{key}">
  <div class="wrap case-feature{" flip" if flip else ""}">
    <img src="{art(*c["img"])}" alt="" width="1600" height="900" loading="lazy">
    <div>
      <span class="eyebrow">Case study · {escape(p["name"])}</span>
      <h2 class="h2">{escape(c["setting"])}</h2>
      <dl>
        <dt>The problem</dt><dd>{escape(c["problem"])}</dd>
        <dt>What we set up</dt><dd>{escape(c["built"])}</dd>
        <dt>What changed</dt><dd>{escape(c["result"])}</dd>
      </dl>
      <p class="band-note">{f"We describe the type of {c['who']} rather than naming it." if c["who"] else
        f'<a href="{p["link"]}" target="_blank" rel="noopener noreferrer">Try a free lesson at pearl-educate.com</a>.'}</p>
    </div>
  </div>
</section>'''

def case_studies():
    return '<div class="cases" aria-label="Case studies">' + "".join(
        case_study(k, flip=i % 2 == 1) for i, k in enumerate(CASES)) + '</div>'

def explore_tiles():
    """Three big tiles over drifting blue light waves, leading to the rest of the site."""
    tiles = [('about.html', 'About us', 'Two directors, and the people who use our software helping to shape it.'),
             ('industries.html', 'Industries', f'{len(INDUSTRIES)} sectors, from hospitals and factories to SACCOs and schools.'),
             ('products.html', 'Our products', f'{len(PRODUCTS)} products, each built for one kind of business.')]
    return '<section class="explore" aria-label="Explore Ternah">' + "".join(f'''
  <a class="xtile waves" href="{href}" style="--drift-from:{-i * 530}px">
    <div class="xtile-text"><h2>{t}</h2><p>{d}</p><span class="xtile-btn">Find out more {ARROW}</span></div>
  </a>''' for i, (href, t, d) in enumerate(tiles)) + '\n</section>'

def sector_row():
    """The industries we serve, one line under the hero headline, each linking to its product."""
    row = [('factory','Factories','ternah-factories'), ('bank','SACCOs & microfinance','sacco', 'ternah-core-banking.html'), ('health','Hospitals','ternah-health'),
           ('edu','Schools','pearl-educate'), ('cart','Shops','mykashop'), ('pill','Pharmacies','pharmacy')]
    return '<ul class="sectors" aria-label="Industries we build for">' + "".join(
        f'<li><a href="{(rest or [f"products.html#{k}"])[0]}">{ICONS[ic]}{t}</a></li>' for ic, t, k, *rest in row) + '</ul>'

# ================= PAGE BODIES =================
home_body = f'''<section class="hero wrap">
  <div class="hero-top">
    <div><h1>Keep it simple.<span class="l2">We build software that works.</span></h1>
    {sector_row()}</div>
    <div>
      <p class="lead">Systems built around the way your business already runs, for factories, SACCOs and microfinance, hospitals, schools and shops. Built in {OFFICE}.</p>
      <div class="hero-cta">
        <a class="btn btn-primary btn-lg" href="contact.html">Start a project</a>
        <a class="btn btn-ghost btn-lg" href="#products">See our products</a>
      </div>
    </div>
  </div>
  {hero_stage()}
  {facts_strip()}
</section>

<section class="sec wrap" id="products">
  {sec_head('Products', 'Software already at work.', 'Products we build and run, each designed around one kind of business.')}
  <div class="grid g3">
{chr(10).join(product_card(i,p) for i,p in enumerate(HOME_PRODUCTS))}
  </div>
  <div class="center mt-cta"><a class="link-arrow" href="products.html">See all {len(PRODUCTS)} products {ARROW}</a></div>
</section>

<section class="sec wrap">
  {sec_head('Services', 'Built to fit, from first idea to support.', 'One team designs, builds and supports your system.')}
  <div class="grid g3">
{chr(10).join(card(i,ic,t,d) for i,(ic,t,d,_) in enumerate(SOLUTIONS))}
  </div>
  <div class="center mt-cta"><a class="link-arrow" href="solutions.html">All services {ARROW}</a></div>
</section>

<section class="sec wrap">
  {sec_head('How we work', 'Five steps to a running system.')}
  {process_html()}
</section>

{explore_tiles()}

<section class="sec wrap">
  {sec_head('Insights', 'Practical reading before you build.', 'Short guides from the Ternah team on choosing, building and running business software.')}
  <div class="grid g3">
{chr(10).join(insight_teaser(i,ins) for i,ins in enumerate([x for x in INSIGHTS if x[1] in ARTICLE_SLUGS][:3]))}
  </div>
  <div class="center mt-cta"><a class="link-arrow" href="insights.html">All articles {ARROW}</a></div>
</section>

{cta_form_band("Let's build something that fits.", "Tell us how your business runs. We'll reply within one working day with how we'd keep it simple.")}'''

about_body = f'''<section class="phead wrap">
  <span class="eyebrow">About Ternah</span>
  <h1>Software that works the way you do.</h1>
  <p class="lead">{COMPANY} builds software for hospitals, factories, shops and SACCOs from our office in {OFFICE}.</p>
</section>

<section class="sec wrap">
  <div class="story">
    <div>
      <span class="eyebrow">Our story</span>
      <h2 class="h2" style="margin-bottom:24px">How Ternah started.</h2>
      <p><strong>Ternah was founded by two directors with one idea: help businesses work the way they already work, instead of forcing them into the shape of ready-made SaaS systems.</strong></p>
      <p>So the people who will use our products take part in building them. We show working software early, watch how it fits their day, and adjust it together, week by week. Some call this Agile development. To us it is simply how software that fits gets made.</p>
      <p>Every project starts with learning how the business runs. Then we build the simplest system that fits it, and we stay to support it after launch.</p>
      <div class="office">
        <span class="ico">{ICONS['pin']}</span>
        <p><strong>Our office</strong><br>{ADDRESS}</p>
      </div>
    </div>
    <div class="brand-panel" aria-hidden="true">
      {MK("mark")}
      <span>Keep it simple.</span>
    </div>
  </div>
</section>

<section class="sec wrap">
  <div class="grid g2">
    <div class="card reveal"><div class="kicker">Our vision</div><p style="color:var(--ink)">A digitally empowered Uganda where locally developed technology drives growth, innovation and prosperity.</p></div>
    <div class="card reveal" data-d="1"><div class="kicker">Our mission</div><p style="color:var(--ink)">To create accessible, reliable and impactful software solutions that solve local challenges, support enterprise growth and advance Uganda's digital transformation.</p></div>
  </div>
</section>

<section class="sec wrap">
  {sec_head('Our objectives', 'What we work toward.', "Our main objective is to design and deploy high-quality software solutions that help Ugandan businesses grow. To get there, we:")}
  <div class="card reveal">
    <ul style="margin-top:0">
      <li style="border-top:none;padding-top:0">Deliver fast, reliable and scalable software solutions.</li>
      <li>Make digital transformation affordable and accessible for Ugandan businesses and institutions.</li>
      <li>Develop indigenous software that addresses local challenges.</li>
      <li>Drive innovation and digital growth across enterprises and communities.</li>
      <li>Strengthen Uganda's digital economy through technology and talent development.</li>
    </ul>
  </div>
</section>

{cta_band("Ready when you are.", "Tell us where your organisation wants to go, and we'll show you the simplest software that gets it there.", primary=('Get in touch','contact.html'))}'''

solutions_body = f'''<section class="phead wrap">
  <span class="eyebrow">Solutions</span>
  <h1>From idea to a running system.</h1>
  <p class="lead">Six services, designed, built and supported by one accountable team.</p>
</section>
<section class="sec wrap">
  <div class="filter-bar" id="solFilter" role="group" aria-label="Filter services">
    <button class="pill active" type="button" data-filter="all">All</button>
    {"".join(f'<button class="pill" type="button" data-filter="{SOL_FILTERS[i]}">{t}</button>' for i,(_,t,_,_) in enumerate(SOLUTIONS))}
  </div>
  <div class="grid g3" id="solGrid">
{chr(10).join(card(i,ic,t,d,items,f' id="sol-{SOL_FILTERS[i]}" data-filter="{SOL_FILTERS[i]}"') for i,(ic,t,d,items) in enumerate(SOLUTIONS))}
  </div>
</section>
<section class="sec wrap">
  {sec_head('How we work', 'A process built around clarity.')}
  {process_html()}
</section>
{cta_band("Not sure where to start?", "Tell us the problem. We'll help you find the simplest way to solve it.", primary=('Book a consultation','contact.html'))}'''

def industry_card(i, ic, t, d):
    key = IND_PRODUCT.get(ic)
    if key:
        p = next(x for x in PRODUCTS if x['key'] == key)
        act = f'<a class="link-arrow" href="products.html#{key}">See {escape(p["name"])} {ARROW}</a>'
    else:
        act = f'<a class="link-arrow" href="contact.html">Talk to us about {escape(t.lower() if t != "NGOs" else t)} {ARROW}</a>'
    return f'''    <article class="card prod-text reveal" data-d="{i%3+1}">
      <img class="card-art" src="assets/img/art/{IND_ART[ic]}.svg" alt="" width="800" height="500" loading="lazy">
      <h3>{t}</h3><p>{d}</p>
      <div style="margin-top:20px">{act}</div>
    </article>'''

industries_body = f'''<section class="phead wrap">
  <span class="eyebrow">Industries</span>
  <h1>Built for the way your sector works.</h1>
  <p class="lead">We bring what we have learned in each sector to every build, so the software fits the realities of your field.</p>
</section>
<section class="sec wrap">
  <div class="ind-grid">
{chr(10).join(industry_card(i,ic,t,d) for i,(ic,t,d) in enumerate(INDUSTRIES))}
  </div>
</section>
{cta_band("Don't see your sector?", "If your organisation runs on processes, we can build software for it.", primary=('Start a conversation','contact.html'))}'''

products_body = f'''<section class="phead wrap">
  <span class="eyebrow">Products</span>
  <h1>Software already at work.</h1>
  <p class="lead">Each product is built around one kind of business. Book a demo and we will walk you through it with your own workflow in mind.</p>
</section>
<section class="sec wrap">
  <div class="grid g3">
{chr(10).join(product_card(i,p,full=True) for i,p in enumerate(x for x in PRODUCTS if has_visual(x)))}
  </div>
</section>
{case_studies()}
<section class="sec wrap">
  {sec_head('More from Ternah', 'More systems we have built.')}
  <div class="grid g3">
{chr(10).join(product_card_text(i,p) for i,p in enumerate(x for x in PRODUCTS if not has_visual(x)))}
  </div>
</section>
{cta_band("Need something none of these do?", "Bring us the problem. We'll build the simplest software that solves it.")}'''

BUY_VS_BUILD_SLUG = 'buy-vs-build'
READ_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="7" y1="17" x2="17" y2="7"/><polyline points="7 7 17 7 17 17"/></svg>'

def insight_card(i, ins):
    cat,t,d,meta = ins
    slug = ARTICLE_SLUGS.get(t)
    extra_cls = ' clickable' if slug else ''
    read_link = f'<div class="art-read">Read article {READ_SVG}</div>' if slug else ''
    open_attr = f' data-open="{slug}"' if slug else ''
    return f'''    <article class="art{extra_cls} reveal" data-d="{(i%3)+1}"{open_attr}>
      <div class="thumb">{MK('#fff')}</div>
      <div class="body"><div class="cat">{cat}</div><h3>{t}</h3><p>{d}</p><div class="meta">{meta}</div>{read_link}</div>
    </{tag}>'''

BUY_VS_BUILD_MODAL = f'''
<div class="modal-overlay" id="modal-{BUY_VS_BUILD_SLUG}" role="dialog" aria-modal="true" aria-labelledby="modal-title-bvb">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Guides &nbsp;·&nbsp; Decision Frameworks</div>
    <h2 class="modal-title" id="modal-title-bvb">Buy vs. Build:<br>A Framework for Smarter Decisions</h2>
    <div class="modal-byline">
      <div class="modal-av">J</div>
      <div>
        <div class="name">Jonathan N.</div>
        <div class="role">Software Engineer, Ternah</div>
      </div>
      <div class="read-time">10 min read</div>
    </div>
    <div class="article-body">
      <p>Choosing between off-the-shelf software and a custom build is one of the highest-stakes technology decisions a business makes. Get it right and you move fast, spend efficiently, and stay focused on what makes you competitive. Get it wrong and you spend 3–10x more than expected, delay operations by months, and end up maintaining a system that was never quite right.</p>
      <p>This framework cuts through the noise.</p>

      <h2>First, Define Your Terms</h2>
      <p><strong>Off-the-shelf software</strong> (also called commercial off-the-shelf, or COTS) is pre-built software sold to many customers. Think QuickBooks, Salesforce, SAP, or any SaaS product you pay a subscription for. It is designed to handle common business needs and is ready to deploy in days or weeks.</p>
      <p><strong>Custom software</strong> is built specifically for your organization, from the ground up, to match your exact processes, data structures, and workflows. It takes months to build, requires ongoing maintenance, and only you own it.</p>
      <p>Neither is inherently better. The right answer depends entirely on your context.</p>

      <h2>The 5-Question Framework</h2>
      <p>Before writing a single line of code or signing a vendor SLA, answer these five questions honestly.</p>

      <h3>1. Is this a competitive advantage?</h3>
      <ul>
        <li><strong>Yes (Core differentiator):</strong> A unique workflow, proprietary process, or capability that competitors cannot easily replicate. Build.</li>
        <li><strong>No (Standard business function):</strong> Payroll, basic CRM, email, file storage. Buy. Everyone does this the same way, and that is fine.</li>
      </ul>

      <h3>2. What is your real timeline?</h3>
      <p>Need something working within three months? Buy. Custom software realistically takes six to eighteen months from discovery to deployment — and that is for a well-run project with clear requirements. If you have external deadlines, compliance dates, or a market window to hit, off-the-shelf is the only sane choice.</p>

      <h3>3. Can you afford total ownership?</h3>
      <ul>
        <li><strong>Off-the-shelf:</strong> Predictable subscription cost. Vendor handles infrastructure, security patches, and feature updates.</li>
        <li><strong>Custom:</strong> Build cost, plus roughly 20% of that cost every year in maintenance, bug fixes, documentation, and onboarding new developers who need to understand the codebase.</li>
      </ul>
      <p>A system that costs $50,000 to build costs $10,000/year to maintain indefinitely. Factor this in before you start.</p>

      <h3>4. Does your team have the expertise to own this?</h3>
      <p>Custom software without a dedicated product manager and at least one senior architect on the client side almost always fails — not because the code is bad, but because requirements drift, priorities shift, and no one is accountable for the product decisions that need to be made every week.</p>
      <div class="danger"><p>No internal product leadership? Do not build custom. You will regret it.</p></div>

      <h3>5. How stable are your requirements?</h3>
      <ul>
        <li><strong>Changing every quarter:</strong> Buy. Off-the-shelf vendors absorb market changes into their product. You benefit without rebuilding.</li>
        <li><strong>Frozen and well-understood for two or more years:</strong> Custom may be worth it. Stable requirements are the single biggest predictor of a successful custom build.</li>
      </ul>

      <h2>The Golden Rule</h2>
      <blockquote><p>Buy commodity. Build differentiators. Integrate everything else.</p></blockquote>
      <p>This is not a compromise. It is a strategy. The best technology organizations in the world buy aggressively for anything that is not their core business, and build only where they can win.</p>

      <h2>When to Buy</h2>
      <ul>
        <li>Standard business functions: accounting, HR, payroll, file storage, basic project management</li>
        <li>You are paying for features you do not use — that is fine, because you are also paying for security, compliance, and a team of engineers maintaining it</li>
        <li>Compliance is the vendor's problem (SOC 2, HIPAA, GDPR) — this alone can justify the subscription cost</li>
        <li>You are early stage and your processes are still evolving</li>
      </ul>
      <div class="callout"><p>Rule of thumb: if ten other companies in your industry use the same tool, buy it.</p></div>

      <h2>When to Build</h2>
      <ul>
        <li>The software is your product — you are a SaaS company or technology platform</li>
        <li>Off-the-shelf forces dangerous workarounds: manual re-entry between systems, shadow spreadsheets, staff inventing unofficial processes</li>
        <li>You have dedicated product leadership and a 12+ month budget</li>
        <li>Your workflow is genuinely unique — not "we do things slightly differently," but fundamentally incompatible with any existing tool</li>
      </ul>

      <h2>The Dangerous Middle (Where Money Dies)</h2>
      <p><strong>Trap 1: "We are special, so we need to build."</strong> Most organizations are not as operationally unique as they think. Eighty percent of companies that build custom software could have bought something, configured it well, and moved faster. Challenge your team: have you actually exhausted the market?</p>
      <p><strong>Trap 2: "We bought it and now we are hacking it to death."</strong> If your team has built more than 20% custom functionality on top of a commercial product, you are now maintaining a custom system anyway — one with the worst of both worlds. Stop. Evaluate whether you should migrate to a proper custom build or a different off-the-shelf product.</p>

      <h2>Decision Matrix</h2>
      <table>
        <tr><th>Your Situation</th><th>Verdict</th></tr>
        <tr><td>Startup, pre-product-market fit</td><td class="verdict">Buy everything. Iterate fast.</td></tr>
        <tr><td>Scale-up with a truly unique core workflow</td><td class="verdict">Build core. Buy the rest.</td></tr>
        <tr><td>Enterprise with 50+ Salesforce customizations</td><td class="verdict">You built already — just poorly. Evaluate migration.</td></tr>
        <tr><td>"No tool can do what we need"</td><td class="verdict">90% chance you have not looked hard enough.</td></tr>
        <tr><td>Requirements change every quarter</td><td class="verdict">Buy. No debate.</td></tr>
        <tr><td>Software is your product</td><td class="verdict">Build. That is your job.</td></tr>
      </table>

      <h2>The Bottom Line</h2>
      <p>When in doubt, buy. Most custom software projects fail not because of bad engineering, but because requirements change faster than delivery. The graveyard of failed software projects is full of systems that were beautifully built for a problem that no longer existed by the time they launched.</p>
      <p>Save your build budget for what makes you genuinely different. Buy everything else, and buy it fast.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Get a second opinion {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore our solutions</a>
      </div>
    </div>
  </div>
</div>'''

OFFLINE_FIRST_MODAL = f'''
<div class="modal-overlay" id="modal-offline-first" role="dialog" aria-modal="true" aria-labelledby="modal-title-off">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Technology Trends &nbsp;·&nbsp; African Markets</div>
    <h2 class="modal-title" id="modal-title-off">Why Offline-First Matters<br>in African Markets</h2>
    <div class="modal-byline">
      <div class="modal-av">J</div>
      <div>
        <div class="name">Jonathan N.</div>
        <div class="role">Software Engineer, Ternah</div>
      </div>
      <div class="read-time">6 min read</div>
    </div>
    <div class="article-body">
      <p><strong>Build for the connection you don't have, not the one you might get.</strong></p>
      <p>Across Africa, connectivity is real but intermittent. Reliable fiber in Lagos, patchy 3G in Kisumu, no signal at all in rural depots. Apps that assume always-on internet fail. Offline-first software wins.</p>

      <h2>What "Offline-First" Actually Means</h2>
      <p>Not "works offline sometimes." Offline-first means the app is designed so that offline is the default state, and online is simply when it syncs.</p>
      <ul>
        <li><strong>User opens app:</strong> works instantly, no spinner</li>
        <li><strong>Data saved locally first:</strong> syncs automatically when connection returns</li>
        <li><strong>Conflicts resolved automatically:</strong> no "error: no network" dead ends</li>
      </ul>

      <h2>Why It Matters in African Markets</h2>
      <table>
        <tr><th>Reality on the Ground</th><th>Offline-First Advantage</th></tr>
        <tr><td>Mobile data is expensive</td><td>Syncs once, not hundreds of tiny requests</td></tr>
        <tr><td>Power outages reset routers</td><td>No lost work — everything cached locally</td></tr>
        <tr><td>Users switch networks (WiFi to 4G to 2G)</td><td>Seamless handoff, no crash</td></tr>
        <tr><td>Morning sync window before field work</td><td>Preload data, then work all day offline</td></tr>
      </table>
      <div class="callout"><p>Result: Your app feels 10x faster and more reliable than competitors who assume constant connectivity.</p></div>

      <h2>Where Offline-First Wins Most</h2>
      <ul>
        <li><strong>Logistics and delivery:</strong> Drivers enter waypoints and delivery updates without needing a signal</li>
        <li><strong>Healthcare:</strong> Community health workers register patients in villages with no coverage</li>
        <li><strong>Agriculture:</strong> Farmers log yields and inputs with no tower for miles</li>
        <li><strong>Fintech:</strong> Agent banking transactions are queued locally and reconciled when connectivity returns</li>
        <li><strong>Education:</strong> Students complete quizzes on a tablet, syncing results when they reach school WiFi</li>
      </ul>

      <h2>The Technical Reality (Kept Simple)</h2>
      <p>You do not need a decentralized database. You need four things:</p>
      <ul>
        <li><strong>Local-first storage:</strong> IndexedDB for web apps, SQLite for mobile apps</li>
        <li><strong>Sync engine:</strong> Background, resumable, and conflict-aware</li>
        <li><strong>Optimistic UI:</strong> The interface updates instantly and retries in the background</li>
        <li><strong>Smart sync policies:</strong> Prioritize critical data, defer large media files</li>
      </ul>
      <div class="danger"><p>Anti-pattern: "We will add offline support later." You will not. Offline-first must be a day-one architectural decision, not a feature added at the end.</p></div>

      <h2>The Business Case</h2>
      <ul>
        <li><strong>Higher retention:</strong> When something breaks, users blame your app. Offline-first removes the most common failure point.</li>
        <li><strong>Lower data costs:</strong> Apps that batch sync use a fraction of the data of always-online apps, reducing churn in price-sensitive markets.</li>
        <li><strong>Better trust:</strong> "It just works" builds a reputation that spreads by word of mouth in low-connectivity regions.</li>
        <li><strong>Regulatory edge:</strong> Some government and NGO tenders now specifically require offline capability for rural deployment. This is a growing requirement.</li>
      </ul>

      <h2>Common Mistakes to Avoid</h2>
      <ul>
        <li>Building online-first, then bolting on a "save for later" button at the end</li>
        <li>Assuming users will patiently wait for a sync spinner to complete</li>
        <li>Using "last writer wins" conflict resolution — this causes silent data loss</li>
        <li>Testing only on office WiFi, even with network throttling in developer tools</li>
      </ul>

      <h2>Offline-First vs. Traditional: A Direct Comparison</h2>
      <table>
        <tr><th>Feature</th><th>Traditional App</th><th>Offline-First App</th></tr>
        <tr><td>First load</td><td>Spinner, timeout, error</td><td class="verdict">Instant</td></tr>
        <tr><td>Weak or no signal</td><td>"No connection"</td><td class="verdict">Works fine</td></tr>
        <tr><td>Data usage</td><td>5 to 10x higher</td><td class="verdict">Minimal</td></tr>
        <tr><td>User frustration</td><td>High</td><td class="verdict">Low</td></tr>
      </table>

      <h2>The Bottom Line</h2>
      <p>Do not design for 100% uptime. Design for 60% uptime and degrade gracefully.</p>
      <p>Offline-first is not a technical niche. It is a competitive advantage in African markets. Build it correctly from day one, and you win the users that always-online software consistently leaves behind.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Talk to us about offline-first {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore our solutions</a>
      </div>
    </div>
  </div>
</div>'''

MANUAL_INTEL_MODAL = f'''
<div class="modal-overlay" id="modal-manual-to-intelligent" role="dialog" aria-modal="true" aria-labelledby="modal-title-mti">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Digital Transformation &nbsp;·&nbsp; Practical Roadmap</div>
    <h2 class="modal-title" id="modal-title-mti">From Manual to Intelligent:<br>A Practical Roadmap</h2>
    <div class="modal-byline">
      <div class="modal-av">J</div>
      <div>
        <div class="name">Jonathan N.</div>
        <div class="role">Software Engineer, Ternah</div>
      </div>
      <div class="read-time">8 min read</div>
    </div>
    <div class="article-body">
      <p>Spreadsheets and paper are not the enemy. They are survivors. They work. But they do not scale, they hide important insights, and they bleed time. The goal is not to rip them out overnight. It is to migrate without creating chaos.</p>

      <h2>The Three-Phase Roadmap</h2>
      <p>Skip the "big bang" ERP disaster. Instead, move through three deliberate phases: digitize, connect, then make it intelligent.</p>

      <h3>Phase 1: Stabilize and Digitize (Months 0 to 6)</h3>
      <p>No new processes. No optimization yet. Just replace paper with digital equivalents.</p>
      <ul>
        <li>Identify your top three pain points: stock cards, attendance registers, invoice approvals</li>
        <li>Pick one workflow and digitize it exactly as it already works — same fields, same steps</li>
        <li>Use simple tools: mobile forms, Google Sheets with validation, or a lightweight workflow tool</li>
        <li>Train one champion per team. Avoid mass training sessions at this stage.</li>
      </ul>
      <div class="callout"><p>Success metric: Same process, 50% less time, zero manual data re-entry.</p></div>
      <div class="danger"><p>Avoid: Automating a broken process. Digitize first, then improve. Putting broken workflows into software just makes them break faster.</p></div>

      <h3>Phase 2: Connect and Automate (Months 6 to 12)</h3>
      <p>Now you can remove redundancy and add intelligent rules.</p>
      <ul>
        <li>Connect your digitized forms to a central database — stop emailing CSV files between departments</li>
        <li>Set basic business rules: "Alert when stock falls below 10 units"</li>
        <li>Automate reminders and approvals: managers get a notification instead of a paper form</li>
        <li>Introduce one simple dashboard showing today's exceptions — the things that need attention</li>
      </ul>
      <div class="callout"><p>Success metric: Three workflows fully integrated, manual steps reduced by 70%.</p></div>
      <div class="danger"><p>Avoid: Building custom integrations for every edge case. Use tools like Zapier, n8n, or built-in connectors first. Only build custom when you have exhausted existing options.</p></div>

      <h3>Phase 3: Intelligent and Predictive (Months 12 to 18)</h3>
      <p>Now the system starts working for you, not the other way around.</p>
      <ul>
        <li>Forecast demand based on historical patterns in your own data</li>
        <li>Flag anomalies automatically: "This month's procurement is twice the usual — review before approving"</li>
        <li>Surface suggested next actions: "Reorder now to avoid a stockout in five days"</li>
        <li>Optional: Add document capture via camera for receipts, IDs, and field reports</li>
      </ul>
      <div class="callout"><p>Success metric: At least one operational decision made by the system without requiring human review.</p></div>
      <div class="danger"><p>Avoid: Adding AI for its own sake. Only introduce intelligence where the decisions are repetitive and the underlying data is already clean and structured.</p></div>

      <h2>The "No Disruption" Rule</h2>
      <table>
        <tr><th>Do This</th><th>Not This</th></tr>
        <tr><td>Run old and new systems in parallel for two weeks</td><td>Flip a switch on a Friday afternoon</td></tr>
        <tr><td>Keep spreadsheets available as a backup export</td><td>Delete the master spreadsheet on day one</td></tr>
        <tr><td>Digitize after the daily rush, such as an end-of-day sync</td><td>Require real-time entry during peak operating hours</td></tr>
        <tr><td>Let users still print reports if they need to</td><td>Force tablets onto resistant staff immediately</td></tr>
      </table>
      <p>You are not replacing people. You are replacing friction.</p>

      <h2>Why This Works for African Organizations Specifically</h2>
      <ul>
        <li><strong>Power and internet gaps:</strong> Offline-first mobile forms handle this — see our offline-first guide for details</li>
        <li><strong>Mixed literacy levels:</strong> Use voice input, icons, and local language interfaces wherever possible</li>
        <li><strong>Low IT budget:</strong> Start with free tiers of Airtable, AppSheet, or Trello — they are powerful enough for Phase 1</li>
        <li><strong>Resistance to change:</strong> Find the one person already using a shadow spreadsheet to solve a real problem. That person is your internal champion and your ally.</li>
      </ul>

      <h2>The Spreadsheet Trap and How to Escape It</h2>
      <p>Spreadsheets are not evil. They are just fragile once you have more than 50 rows and five users editing simultaneously.</p>
      <p><strong>Signs you have outgrown them:</strong></p>
      <ul>
        <li>"Which version of this file is the latest?"</li>
        <li>Emailing files back and forth between people</li>
        <li>Accidental deletions with no audit trail to recover from</li>
        <li>Copy-paste errors appearing in monthly reports</li>
      </ul>
      <p><strong>Escape path:</strong> Move the spreadsheet into a database without changing the visual layout. Users see the same columns and rows they are used to, but the data is now in a real system with proper access controls, history, and validation.</p>

      <h2>Realistic Budget Ranges</h2>
      <table>
        <tr><th>Phase</th><th>Monthly Cost (USD)</th><th>Example Tools</th></tr>
        <tr><td>Digitize</td><td>$0 to $200</td><td>Google Workspace, Google Forms, AppSheet free tier</td></tr>
        <tr><td>Connect</td><td>$200 to $800</td><td>Airtable, n8n cloud, Microsoft Power Apps</td></tr>
        <tr><td>Intelligent</td><td>$800 to $3,000</td><td>Retool, Supabase, basic ML APIs</td></tr>
      </table>
      <p>Compare this to the hidden cost of paper: printing, physical storage, lost documents, and an average of two hours per day per person searching for information that should take seconds.</p>

      <h2>The Bottom Line</h2>
      <p>Do not try to digitize everything at once. Digitize the three workflows that cause the most firefighting in your organization right now.</p>
      <p>Start with procurement approvals, stock reconciliation, or daily field reports. Get those working without disruption. Then expand to the next three. Spreadsheets are not your enemy. Undertrained staff forced into complex software they do not understand is the real problem. Keep it simple. Keep it parallel. Keep it running.</p>
      <p><strong>Your first 30-day action item:</strong> Pick one paper form your team uses today. Turn it into a mobile form by the end of this week. Run it alongside the paper version for two weeks. No disruption. Just proof that it works.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Start your digitization {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore automation solutions</a>
      </div>
    </div>
  </div>
</div>'''

DASHBOARDS_MODAL = f'''
<div class="modal-overlay" id="modal-dashboards-to-decisions" role="dialog" aria-modal="true" aria-labelledby="modal-title-dash">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Data &amp; Analytics &nbsp;·&nbsp; Decision Intelligence</div>
    <h2 class="modal-title" id="modal-title-dash">Turning Dashboards<br>into Decisions</h2>
    <div class="modal-byline">
      <div class="modal-av" style="background:linear-gradient(135deg,var(--green-soft),var(--green))">S</div>
      <div>
        <div class="name">Sheronah A.</div>
        <div class="role">IT Consultant, Ternah</div>
      </div>
      <div class="read-time">7 min read</div>
    </div>
    <div class="article-body">
      <p><strong>The difference between reporting that informs and reporting that drives action.</strong></p>
      <p>Most dashboards are digital wallpaper. Everyone nods at the charts, then walks away and does the same thing they always did. A good dashboard does not just inform — it demands a next step.</p>

      <h2>The Three Questions Every Dashboard Must Answer</h2>
      <p>Before you build a single chart, answer these three questions.</p>
      <h3>1. Who is looking at this?</h3>
      <ul>
        <li><strong>Executive:</strong> one number — "Are we on track?"</li>
        <li><strong>Manager:</strong> exceptions — "What needs my attention?"</li>
        <li><strong>Operator:</strong> actions — "What do I do next?"</li>
      </ul>
      <h3>2. What decision does this enable?</h3>
      <p>If the answer is "just awareness," delete the metric. Every number on a dashboard should map to a specific decision: approve, reorder, escalate, or pause. If it cannot trigger a decision, it is noise.</p>
      <h3>3. When will they act?</h3>
      <ul>
        <li><strong>Real-time data:</strong> alert — a red light that cannot be ignored</li>
        <li><strong>Daily data:</strong> a checklist reviewed each morning</li>
        <li><strong>Weekly data:</strong> a trend review for planning</li>
      </ul>

      <h2>Reporting Dashboard vs. Action Dashboard</h2>
      <table>
        <tr><th>Feature</th><th>Reporting Dashboard</th><th>Action Dashboard</th></tr>
        <tr><td>Purpose</td><td>What happened</td><td class="verdict">What to do now</td></tr>
        <tr><td>Typical content</td><td>Trend lines, averages</td><td class="verdict">Exceptions, queues, alerts</td></tr>
        <tr><td>User response</td><td>"Hmm, interesting"</td><td class="verdict">Opens a task or approval</td></tr>
        <tr><td>Update frequency</td><td>Daily or weekly</td><td class="verdict">Real-time or hourly</td></tr>
        <tr><td>Success metric</td><td>"Viewed"</td><td class="verdict">"Clicked through"</td></tr>
      </table>

      <h2>The Actionable Dashboard Checklist</h2>
      <ul>
        <li>Each card has a named owner — a person or team who is responsible</li>
        <li>Each number has a target with red, yellow, and green thresholds</li>
        <li>Each exception has a suggested action — for example, "Review 5 overdue invoices"</li>
        <li>Each action is one click away, not behind a separate login</li>
        <li>No pie charts — they describe, they do not drive action</li>
      </ul>

      <h2>A Simple Framework: The OODA Loop</h2>
      <p><strong>Observe, Orient, Decide, Act.</strong></p>
      <ul>
        <li><strong>Observe:</strong> One screen shows today's exceptions — stock below minimum, payments overdue by more than 30 days</li>
        <li><strong>Orient:</strong> Color coding shows severity — red means act now, yellow means plan, green means fine</li>
        <li><strong>Decide:</strong> The dashboard suggests "Reorder 100 units from Supplier X"</li>
        <li><strong>Act:</strong> A button creates the purchase order or assigns the task directly</li>
      </ul>
      <div class="danger"><p>If your dashboard does not reach the Act step, it is a report, not a tool.</p></div>

      <h2>Common Mistakes and Their Fixes</h2>
      <table>
        <tr><th>Mistake</th><th>Fix</th></tr>
        <tr><td>Too many metrics — analysis paralysis</td><td>Limit to top 3 Key Performance Indicators (KPIs) per role</td></tr>
        <tr><td>Historical data only — yesterday's news</td><td>Add real-time alerts for critical thresholds</td></tr>
        <tr><td>Static PDF exported monthly</td><td>Live link with filters for each user type</td></tr>
        <tr><td>No alerting rules configured</td><td>Push notification when stock falls below safety level</td></tr>
        <tr><td>Dashboard treated as a trophy</td><td>Dashboard treated as a to-do list</td></tr>
      </table>

      <h2>What Action Dashboards Look Like in Practice</h2>
      <ul>
        <li><strong>Procurement:</strong> "10 items below reorder point. Click to generate orders."</li>
        <li><strong>Finance:</strong> "5 invoices overdue by more than 30 days. Click to send reminder."</li>
        <li><strong>Logistics:</strong> "3 deliveries delayed by more than 2 hours. Click to reassign driver."</li>
        <li><strong>Sales:</strong> "Leads not contacted in 48 hours. Click to assign to rep."</li>
      </ul>

      <h2>The Bottom Line</h2>
      <blockquote><p>Do not build a dashboard that answers questions. Build one that starts work.</p></blockquote>
      <p>After a user looks at your dashboard, they should know exactly what to do next and be able to do it in two clicks. If they close the tab and nothing changes, you built a report, not a decision tool.</p>
      <p><strong>One-page audit:</strong> Pick your most-used dashboard. Delete half the charts. Add one action button. Test for a week and measure whether anything changes in response time or task completion.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Get a dashboard audit {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore data solutions</a>
      </div>
    </div>
  </div>
</div>'''

AUTOMATION_ROI_MODAL = f'''
<div class="modal-overlay" id="modal-automation-roi" role="dialog" aria-modal="true" aria-labelledby="modal-title-auto">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Digital Transformation &nbsp;·&nbsp; ROI</div>
    <h2 class="modal-title" id="modal-title-auto">Automation That<br>Pays for Itself</h2>
    <div class="modal-byline">
      <div class="modal-av" style="background:linear-gradient(135deg,var(--green-soft),var(--green))">S</div>
      <div>
        <div class="name">Sheronah A.</div>
        <div class="role">IT Consultant, Ternah</div>
      </div>
      <div class="read-time">5 min read</div>
    </div>
    <div class="article-body">
      <p><strong>Identifying the workflows where automation delivers the fastest, clearest return.</strong></p>
      <p>Not every automation makes money. Some just digitize inefficiency. The trick is finding the workflows where the Return on Investment (ROI) is obvious, fast, and hard to argue with.</p>

      <h2>The Self-Funding Automation Formula</h2>
      <p>A workflow is a good candidate when it meets this test:</p>
      <blockquote><p>High frequency multiplied by high manual effort, divided by low rule complexity, equals fast payback.</p></blockquote>

      <h2>Where to Look First: The Top Five</h2>
      <table>
        <tr><th>Workflow</th><th>Typical Monthly Hours</th><th>Payback Period</th></tr>
        <tr><td>Data entry (paper to digital)</td><td>40 to 100 hours</td><td class="verdict">1 to 2 months</td></tr>
        <tr><td>Approval routing (emails and signatures)</td><td>30 to 60 hours</td><td class="verdict">2 to 3 months</td></tr>
        <tr><td>Report generation (copy-paste from multiple sources)</td><td>20 to 40 hours</td><td class="verdict">1 month</td></tr>
        <tr><td>Inventory reconciliation (spreadsheet vs. physical count)</td><td>15 to 30 hours</td><td class="verdict">2 months</td></tr>
        <tr><td>Customer follow-up (reminders, payment chasing)</td><td>25 to 50 hours</td><td class="verdict">1 to 2 months</td></tr>
      </table>

      <h2>The Three Types of ROI — Calculate All of Them</h2>
      <h3>1. Hard ROI (Direct cost savings)</h3>
      <ul>
        <li>Labor hours reduced, multiplied by hourly cost including benefits and overhead</li>
        <li>Overtime eliminated</li>
        <li>Late fees or penalties avoided</li>
      </ul>
      <h3>2. Soft ROI (Productivity gains)</h3>
      <ul>
        <li>Faster turnaround leads to happier customers</li>
        <li>Staff reallocated to higher-value work</li>
        <li>Reduced burnout and lower staff turnover</li>
      </ul>
      <h3>3. Strategic ROI (Risk and compliance)</h3>
      <ul>
        <li>Fewer manual errors such as double payments and misrouted orders</li>
        <li>Audit trail captured automatically without extra effort</li>
        <li>Regulatory reporting completed without last-minute panic</li>
      </ul>

      <h2>The No-Code First Rule</h2>
      <p>You do not need developers to find your first payback. Start with tools that require no programming:</p>
      <ul>
        <li><strong>Zapier or Make (formerly Integromat):</strong> Connect two apps — for example, Google Forms to Google Sheets to an email alert</li>
        <li><strong>Power Automate:</strong> Best for the Microsoft ecosystem — SharePoint approvals, email parsing</li>
        <li><strong>n8n:</strong> Self-hosted, open-source automation — good when your data is sensitive and cannot leave your servers</li>
        <li><strong>Retool or Budibase:</strong> Internal tools built on top of databases you already have</li>
      </ul>

      <h2>The 30-Day Automation Sprint</h2>
      <ul>
        <li><strong>Week 1:</strong> Map the current workflow in detail — every click, every email, every copy-paste step</li>
        <li><strong>Week 2:</strong> Identify the single most repetitive subtask, not the whole process</li>
        <li><strong>Week 3:</strong> Build a prototype using the free tier of an automation tool</li>
        <li><strong>Week 4:</strong> Run old and new in parallel and measure time saved</li>
      </ul>
      <div class="callout"><p>Success metric: At least 10 hours per week saved. If yes, roll out. If no, choose a different workflow and repeat.</p></div>

      <h2>When Not to Automate</h2>
      <ul>
        <li>The process changes every month — automate stability, not chaos</li>
        <li>More than 50% of cases require human judgment or exception handling</li>
        <li>The data source is inconsistent — garbage in, garbage out</li>
        <li>Compliance requires a manual sign-off at every step regardless</li>
      </ul>

      <h2>Real Example: African Retail Chain</h2>
      <p><strong>Before:</strong> 12 store managers emailed daily stock sheets. Head office copy-pasted everything into a master spreadsheet. Three hours every morning. Frequent errors from manual entry.</p>
      <p><strong>After:</strong> Google Form on each manager's phone. Data writes directly to Google Sheets. Automated alert fires if any item falls below reorder point.</p>
      <div class="callout"><p>Result: 15 hours per week saved at head office. Stockouts reduced by 40%. Full payback in 22 days.</p></div>

      <h2>The Bottom Line</h2>
      <blockquote><p>Do not automate everything. Automate the boring, the repetitive, and the frequent.</p></blockquote>
      <p>Start with a workflow that annoys someone every single day. If you can save that person one hour daily, that is 250 hours a year — roughly six full work weeks. That pays for itself before the first month is over.</p>
      <p><strong>Your Monday morning test:</strong> Ask your team, "What task do you dread doing every day?" That is your first automation target.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Find your first automation {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore automation solutions</a>
      </div>
    </div>
  </div>
</div>'''

SCALE_MODAL = f'''
<div class="modal-overlay" id="modal-scale-from-day-one" role="dialog" aria-modal="true" aria-labelledby="modal-title-scale">
  <div class="modal">
    <button class="modal-close" aria-label="Close article">
      <svg viewBox="0 0 24 24" fill="none" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>
    </button>
    <div class="modal-eyebrow">Technology Trends &nbsp;·&nbsp; Architecture</div>
    <h2 class="modal-title" id="modal-title-scale">Building for Scale<br>from Day One</h2>
    <div class="modal-byline">
      <div class="modal-av" style="background:linear-gradient(135deg,var(--green-soft),var(--green))">S</div>
      <div>
        <div class="name">Sheronah A.</div>
        <div class="role">IT Consultant, Ternah</div>
      </div>
      <div class="read-time">9 min read</div>
    </div>
    <div class="article-body">
      <p><strong>Architecture choices that save you a painful rebuild as your user base grows.</strong></p>
      <p>"We will rebuild it properly when we grow" is a statement that never comes true. You never have time, and by then your data is a mess, your users are frustrated, and your team is fighting fires instead of shipping features. Scaling is not about expensive hardware. It is about smart architectural decisions from the very first line of code.</p>

      <h2>What "Scale" Actually Means</h2>
      <p>Scaling is not just about more users. It covers four dimensions that often break independently:</p>
      <ul>
        <li><strong>Data volume:</strong> Moving from 1,000 rows to 10 million rows while keeping queries fast</li>
        <li><strong>Concurrency:</strong> Going from 10 simultaneous users to 10,000 without timeouts</li>
        <li><strong>Features:</strong> Expanding from 5 database tables to 50 without the codebase breaking down</li>
        <li><strong>Team size:</strong> Growing from 1 developer to 10 without them constantly blocking each other</li>
      </ul>

      <h2>The Five Non-Negotiable Choices</h2>
      <h3>1. Start with a relational database</h3>
      <p>Use PostgreSQL or MySQL. Avoid flat files, spreadsheets, or JSON blobs as your primary data store. Relational databases give you indexes, joins, and transactions — three capabilities that save you enormous pain as your data grows. NoSQL (Not Only Structured Query Language) databases have their place, but start with SQL (Structured Query Language) until you have a proven reason to move away from it.</p>

      <h3>2. Keep the application layer stateless</h3>
      <p>Do not store user sessions on a specific server. Use a shared cache like Redis or store session state in your database. This lets you add more servers behind a load balancer without running into "sticky session" problems where users get logged out randomly.</p>

      <h3>3. Make operations idempotent</h3>
      <p>An idempotent operation produces the same result whether it runs once or ten times. No duplicate charges, no duplicate orders. Networks fail and users double-click. Idempotency protects your data integrity automatically.</p>

      <h3>4. Use asynchronous processing for anything slow</h3>
      <p>Email sending, report generation, and file processing should go into a queue — tools like RabbitMQ, Amazon SQS (Simple Queue Service), or Bull work well. Your Application Programming Interface (API) returns a fast response, and the slow work happens in the background. Users get a "we will notify you when it is ready" response rather than a spinning wheel.</p>

      <h3>5. Keep environments identical</h3>
      <p>Your development, staging, and production environments should match as closely as possible — same database version, same operating system. "It works on my machine" is the single most common cause of scaling failures in small teams.</p>

      <h2>The "Scale Too Early" Trap</h2>
      <p>Do not build for Google's scale. Build for ten times your current users. That is always enough headroom for the next 18 months.</p>
      <p>Common over-engineering mistakes:</p>
      <ul>
        <li>Microservices architecture for a team of three developers</li>
        <li>Kubernetes for an application handling 500 requests per day</li>
        <li>Database sharding before you have reached 100 gigabytes of data</li>
      </ul>
      <div class="callout"><p>A single well-structured monolith with a properly indexed database can handle millions of users. WhatsApp ran on PostgreSQL for years at massive scale.</p></div>

      <h2>What Breaks First and How to Prevent It</h2>
      <table>
        <tr><th>Breaking Point</th><th>Early Prevention</th></tr>
        <tr><td>Database queries become slow</td><td>Always index foreign keys and columns used in WHERE clauses from day one</td></tr>
        <tr><td>File uploads fill server storage</td><td>Store files in cloud storage (Amazon S3 or Cloudflare R2), never in the database itself</td></tr>
        <tr><td>Third-party API rate limits hit</td><td>Add a queue with retry logic and exponential backoff</td></tr>
        <tr><td>Authentication becomes a bottleneck</td><td>Use token-based authentication (JSON Web Tokens / JWT) from day one rather than server-side session cookies</td></tr>
        <tr><td>Logging becomes unreadable chaos</td><td>Use structured JSON logs with a request ID that traces a single request across all services</td></tr>
      </table>

      <h2>The Real Cost of a Scale Rebuild</h2>
      <p>A "scaling rebuild" at 100,000 users typically costs all of the following at once:</p>
      <ul>
        <li>Six to twelve months of engineering time that could have built new features</li>
        <li>A data migration with real risk of corruption or extended downtime</li>
        <li>Customer churn during the performance problems that triggered the rebuild</li>
        <li>Opportunity cost of every feature you could not ship during that period</li>
      </ul>
      <p>All of this is avoidable with a handful of small decisions made at the beginning.</p>

      <h2>Simple Checklist for Day One</h2>
      <ul>
        <li>Use a relational database with a proper, normalized schema</li>
        <li>Keep business logic in application code, not in database stored procedures</li>
        <li>Make every API endpoint idempotent where possible</li>
        <li>Send email and process files in background jobs, not in the request cycle</li>
        <li>Use environment variables for all configuration — no hardcoded URLs or credentials</li>
        <li>Write database migration scripts from the first commit so schema changes are tracked and reversible</li>
      </ul>

      <h2>The Bottom Line</h2>
      <blockquote><p>Scale is not a feature you add later. It is a set of habits you build from the start.</p></blockquote>
      <p>You do not need Kubernetes or microservices to scale well. You need a clean database schema, stateless application servers, and a queue for slow tasks. That covers 80% of scaling problems. The remaining 20% you will learn when you actually get there — and by then you will have the data and the budget to solve it properly.</p>
      <p><strong>Your one-page action item:</strong> Review your current architecture against the checklist above. For each item you cannot check off, estimate how many users you can handle before it becomes a crisis. Then decide whether that ceiling is acceptable for the next 18 months.</p>

      <div class="article-cta">
        <a class="btn btn-primary" href="contact.html">Book an architecture review {ARROW}</a>
        <a class="btn btn-ghost" href="solutions.html">Explore our solutions</a>
      </div>
    </div>
  </div>
</div>'''

def insight_card(i, ins):
    cat,t,d,meta = ins
    slug = ARTICLE_SLUGS.get(t)
    href = f' href="insights/{slug}.html" data-slug="{slug}"' if slug else ''
    read_link = f'<div class="art-read">Read article {READ_SVG}</div>' if slug else ''
    thumb = f'<div class="thumb"><img src="{article_cover(slug)}" alt="" width="1200" height="675" loading="lazy"></div>' if slug else ''
    tag = 'a' if slug else 'article'
    return f'''    <{tag} class="art reveal" data-d="{i%3+1}"{href}>
      {thumb}<div class="body"><div class="cat">{cat}</div><h3>{t}</h3><p>{d}</p><div class="meta">{meta}</div>{read_link}</div>
    </article>'''

def featured_insight(ins):
    cat,t,d,meta = ins
    slug = ARTICLE_SLUGS[t]
    return f'''<a class="art-feature reveal" href="insights/{slug}.html" data-slug="{slug}">
    <img src="{article_cover(slug)}" alt="" width="1200" height="675">
    <div class="ov"><span class="cat">Featured · {cat}</span><h2>{t}</h2><p>{d}</p><span class="meta">{meta} · Read article {ARROW}</span></div>
  </a>'''

FEATURED = next(x for x in INSIGHTS if x[1] in ARTICLE_SLUGS)

insights_body = f'''<section class="phead wrap">
  <span class="eyebrow">Insights</span>
  <h1>Ideas worth building on.</h1>
  <p class="lead">Practical guides on software, data and digital transformation, written by the Ternah team.</p>
</section>
<section class="sec wrap insights-top">
  {featured_insight(FEATURED)}
</section>
<section class="sec wrap">
  <h2 class="h2 recent">Recent articles</h2>
  <div class="grid g3">
{chr(10).join(insight_card(i,ins) for i,ins in enumerate(x for x in INSIGHTS if x is not FEATURED))}
  </div>
</section>
{cta_band("Let's turn insight into action.", "Reading about transformation is one thing. Let's build yours.", primary=('Talk to us','contact.html'))}'''

contact_body = f'''<section class="phead wrap">
  <span class="eyebrow">Contact</span>
  <h1>Let's keep it simple.</h1>
  <p class="lead">Tell us about your project or the problem you want solved. We reply within one working day.</p>
</section>
<section class="sec wrap">
  <div class="contact-wrap">
{enquiry_form()}
    <div class="contact-info">
      <div class="ci"><span class="ico">{ICONS['mail']}</span><div><div class="k">Email</div><a class="v" href="mailto:{EMAIL}">{EMAIL}</a></div></div>
      <div class="ci"><span class="ico">{ICONS['chat']}</span><div><div class="k">WhatsApp</div><a class="v" href="{WHATSAPP}" target="_blank" rel="noopener noreferrer">Chat with us</a></div></div>
      <div class="ci"><span class="ico">{ICONS['phone']}</span><div><div class="k">Phone</div><a class="v" href="tel:{PHONE_TEL}">{PHONE}</a></div></div>
      <div class="ci"><span class="ico">{ICONS['pin']}</span><div><div class="k">Office</div><div class="v">{ADDRESS}</div>
        <a class="dir-link" href="https://www.google.com/maps/dir/?api=1&amp;destination={OFFICE_GEO[0]},{OFFICE_GEO[1]}" target="_blank" rel="noopener noreferrer">Get directions</a></div></div>
      <iframe class="office-map" title="Map showing our office at Kanjokya House, Kampala"
        src="https://maps.google.com/maps?q={OFFICE_GEO[0]},{OFFICE_GEO[1]}&amp;z=17&amp;output=embed"
        loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe>
    </div>
  </div>
</section>
<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "Organization", "name": COMPANY,
  "url": SITE_URL, "email": EMAIL, "telephone": PHONE_TEL,
  "location": {"@type": "Place", "name": "Kanjokya House",
    "address": {"@type": "PostalAddress", "streetAddress": "Kanjokya House, top floor, Kanjokya Street",
                "addressLocality": "Kampala", "addressCountry": "UG"},
    "geo": {"@type": "GeoCoordinates", "latitude": OFFICE_GEO[0], "longitude": OFFICE_GEO[1]}}})}</script>'''


# ================= ARTICLE PAGES =================
# Each article is its own page at insights/<slug>.html. The text lives in the *_MODAL blocks above
# (written when articles opened as pop-ups); parse_article() lifts the parts out of that markup.
ARTICLE_SOURCES = {'buy-vs-build': BUY_VS_BUILD_MODAL, 'offline-first': OFFLINE_FIRST_MODAL,
                   'manual-to-intelligent': MANUAL_INTEL_MODAL, 'dashboards-to-decisions': DASHBOARDS_MODAL,
                   'automation-roi': AUTOMATION_ROI_MODAL, 'scale-from-day-one': SCALE_MODAL}

def _between(html, start, end):
    a = html.index(start) + len(start)
    return html[a:html.index(end, a)]

def parse_article(html):
    return dict(topic=_between(html, '<div class="modal-eyebrow">', '</div>'),
                title=_between(html, '<h2 class="modal-title"', '</h2>').split('>', 1)[1].replace('<br>', ' '),
                author=_between(html, '<div class="name">', '</div>'),
                role=_between(html, '<div class="role">', '</div>'),
                body=html[html.index('<div class="article-body">') + len('<div class="article-body">'):
                          html.rindex('\n    </div>\n  </div>\n</div>')])

# Reading order follows the Insights page; Previous/Next wrap around so every article leads on.
ARTICLE_LIST = [(ARTICLE_SLUGS[t], cat, t, d, meta) for cat, t, d, meta in INSIGHTS if t in ARTICLE_SLUGS]

def article_link_card(slug, label=None):
    _, cat, t, d, meta = next(x for x in ARTICLE_LIST if x[0] == slug)
    lab = f'<span class="pn-label">{label}</span>' if label else f'<div class="cat">{cat}</div>'
    return f'''<a class="art" href="insights/{slug}.html">
      <div class="thumb"><img src="{article_cover(slug)}" alt="" width="1200" height="675" loading="lazy"></div>
      <div class="body">{lab}<h3>{t}</h3><div class="meta">{meta}</div></div>
    </a>'''

def article_body(i):
    slug, cat, t, d, meta = ARTICLE_LIST[i]
    a = parse_article(ARTICLE_SOURCES[slug])
    n = len(ARTICLE_LIST)
    prev_slug, next_slug = ARTICLE_LIST[(i - 1) % n][0], ARTICLE_LIST[(i + 1) % n][0]
    others = [x[0] for x in ARTICLE_LIST if x[0] not in (slug, prev_slug, next_slug)][:3]
    return f'''<article class="post">
<section class="wrap post-head">
  <a class="back-link" href="insights.html">{BACK} All articles</a>
  <img class="post-cover" src="{article_cover(slug)}" alt="" width="1200" height="675">
  <div class="post-intro">
    <div>
      <span class="eyebrow">{cat}</span>
      <h1>{a["title"]}</h1>
      <p class="lead">{d}</p>
    </div>
    <dl class="post-meta">
      <div><dt>Topic</dt><dd>{a["topic"]}</dd></div>
      <div><dt>Reading time</dt><dd>{meta}</dd></div>
      <div><dt>Written by</dt><dd>{a["author"]}<span>{a["role"]}</span></dd></div>
    </dl>
  </div>
</section>
<section class="wrap">
  <div class="article-body post-body">{a["body"]}
  </div>
</section>
</article>
<section class="sec wrap post-next">
  <h2 class="h2">Keep reading</h2>
  <nav class="prevnext" aria-label="Previous and next article">
    {article_link_card(prev_slug, f"{BACK} Previous article")}
    {article_link_card(next_slug, f"Next article {ARROW}")}
  </nav>
  <div class="grid g3 more-arts">
    {"".join(article_link_card(x) for x in others)}
  </div>
  <a class="back-link" href="insights.html">{BACK} All articles</a>
</section>
{cta_band("Let's turn insight into action.", "Reading about it is one thing. Tell us what you want to fix and we'll build it with you.", primary=('Talk to us','contact.html'))}'''


# ================= CORE BANKING LANDING PAGE =================
# What the SACCO platform does, from its own screens: members, savings, loans, tellers, SMS and USSD.
CB = next(p for p in PRODUCTS if p['key'] == 'sacco')
CB_MODULES = [
 ('support', 'Members and accounts',
  'Register individuals, groups and companies, and open joint accounts. Each member has one record that holds their savings, loans and statements.',
  ['Individual, group and company members', 'Joint accounts', 'Active and inactive members at a glance']),
 ('bank', 'Savings',
  'Every savings account in one portfolio. The system keeps what a member can withdraw apart from savings that are frozen or held.',
  ['Total, available and frozen balances', 'Fixed deposits', 'Locked or held funds kept separate']),
 ('cart', 'Deposits and withdrawals',
  'Tellers record deposits and withdrawals at the counter, and the member gets an SMS before they leave.',
  ['Teller deposits and withdrawals', 'An SMS for every transaction', 'Each teller’s totals for the day']),
 ('chart', 'Loans',
  'Every loan from application to the last repayment. The borrower’s CRB report sits inside the assessment, so officers see their credit history before they approve.',
  ['CRB checks built into assessment', 'Approval, disbursement and repayment schedules', 'SMS reminders before a repayment is due']),
 ('phone', 'SMS and USSD',
  'Members check balances and statements by USSD from any phone, with no smartphone or data needed. The dashboard shows how many members use it.',
  ['Balances and statements by USSD', 'SMS alerts for deposits, withdrawals and repayments', 'Mobile banking adoption rate']),
 ('layers', 'Dashboard and reports',
  'The manager opens one screen and sees members, loans and savings for the branch, with a report behind each number.',
  ['Members by gender and status', 'Clients with active loans', 'Savings portfolio and mobile banking']),
]
CB_GLANCE = [
 ('Members', 'Total members, split into male and female, and how many are active or inactive.'),
 ('Loan engagement', 'Active clients with at least one disbursed loan, with the report one click away.'),
 ('Savings portfolio', 'Total savings, what is available to withdraw, and what is frozen or held.'),
 ('Mobile banking', 'How many members use SMS and USSD, so you can see adoption grow.'),
]
CB_STEPS = [
 ('Join', 'Register as an individual, a group or a company, or open a joint account.'),
 ('Save', 'Deposit at the teller and get an SMS before leaving the counter.'),
 ('Borrow', 'Apply for a loan. The officer sees the CRB report and approves.'),
 ('Repay', 'Get an SMS reminder before each repayment is due.'),
 ('Check', 'Dial the USSD code for a balance or statement on any phone.'),
]

core_banking_body = f'''<section class="hero wrap lp-hero">
  <div class="hero-top">
    <div><span class="eyebrow">{escape(CB["name"])} · For SACCOs and microfinance</span>
      <h1>Core banking for SACCOs.<span class="l2">Members served on any phone.</span></h1></div>
    <div>
      <p class="lead">Members, savings, tellers and loans in one system, with CRB checks in every loan assessment, an SMS for every transaction, and USSD for members who rarely come to the branch.</p>
      <div class="hero-cta">
        <a class="btn btn-primary btn-lg" href="contact.html?product=sacco">Book a demo</a>
        <a class="btn btn-ghost btn-lg" href="#modules">See what it does</a>
      </div>
    </div>
  </div>
  <div class="frame lp-shot">{screenshot(CB, lazy=False)}</div>
  <ul class="facts">
    <li><strong>4 ways</strong><span>to join: individual, group, company or joint account</span></li>
    <li><strong>CRB</strong><span>checks inside every loan assessment</span></li>
    <li><strong>SMS</strong><span>for every deposit, withdrawal and repayment due</span></li>
    <li><strong>USSD</strong><span>balances and statements on any phone</span></li>
  </ul>
</section>

<section class="sec wrap" id="modules">
  {sec_head('What it runs', 'Everything a SACCO does, in one system.', 'From the day a member joins to the last loan repayment.')}
  <div class="grid g3">
{chr(10).join(card(i, ic, t, d, items) for i, (ic, t, d, items) in enumerate(CB_MODULES))}
  </div>
</section>

<section class="band-blue">
  <div class="wrap">
    {sec_head('The dashboard', 'What the manager sees each morning.', 'One screen for the whole branch, with a report behind each number.')}
    <dl class="lp-glance">{"".join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in CB_GLANCE)}</dl>
  </div>
</section>

<section class="sec wrap">
  {sec_head('For members', 'How a member is served.', 'Most of it happens on their phone, without a trip to the branch.')}
  <ol class="process">{"".join(f'''
    <li class="step reveal" data-d="{i%4+1}"><span class="dot">{i+1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(CB_STEPS))}
  </ol>
</section>

{cta_band('See Ternah Core Banking with your SACCO in mind.', 'We will walk you through it with your own products, loan rules and branches.', primary=('Book a demo', 'contact.html?product=sacco'))}'''

# ---- pieces shared by the landing pages ----
def lp_hero(p, eyebrow, h1, l2, lead, facts):
    return f'''<section class="hero wrap lp-hero">
  <div class="hero-top">
    <div><span class="eyebrow">{escape(p["name"])} · {eyebrow}</span>
      <h1>{h1}<span class="l2">{l2}</span></h1></div>
    <div>
      <p class="lead">{lead}</p>
      <div class="hero-cta">
        <a class="btn btn-primary btn-lg" href="contact.html?product={p["key"]}">Book a demo</a>
        <a class="btn btn-ghost btn-lg" href="#features">See what it does</a>
      </div>
    </div>
  </div>
  <div class="frame lp-shot">{screenshot(p, lazy=False)}</div>
  <ul class="facts">{"".join(f'<li><strong>{n}</strong><span>{t}</span></li>' for n, t in facts)}</ul>
</section>'''

def lp_cards(eyebrow, h2, lead, items, id=''):
    return f'''<section class="sec wrap"{f' id="{id}"' if id else ''}>
  {sec_head(eyebrow, h2, lead)}
  <div class="grid g3">
{chr(10).join(card(i, ic, t, d, *rest) for i, (ic, t, d, *rest) in enumerate(items))}
  </div>
</section>'''

def lp_band(eyebrow, h2, lead, inner, theme=''):
    return f'''<section class="band-blue{f" case-{theme}" if theme else ""}">
  <div class="wrap">
    {sec_head(eyebrow, h2, lead)}
    {inner}
  </div>
</section>'''

def lp_glance(items):
    return '<dl class="lp-glance">' + "".join(f'<div><dt>{t}</dt><dd>{d}</dd></div>' for t, d in items) + '</dl>'

def lp_steps(eyebrow, h2, lead, steps):
    lis = "".join(f'''
    <li class="step reveal" data-d="{i%4+1}"><span class="dot">{i+1}</span><h3>{t}</h3><p>{d}</p></li>''' for i, (t, d) in enumerate(steps))
    return f'''<section class="sec wrap">
  {sec_head(eyebrow, h2, lead)}
  <ol class="process n{len(steps)}">{lis}
  </ol>
</section>'''

def lp_compare(before, after):
    return f'''<div class="lp-compare">
    <div class="card"><h3>Before Ternah</h3><ul class="lp-x">{"".join(f"<li>{x}</li>" for x in before)}</ul></div>
    <div class="card on"><h3>With Ternah</h3><ul class="lp-tick">{"".join(f"<li>{x}</li>" for x in after)}</ul></div>
  </div>'''

def lp_faq(eyebrow, h2, qa):
    return f'''<section class="sec wrap">
  {sec_head(eyebrow, h2)}
  <div class="lp-faq">{"".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qa)}</div>
</section>'''

# ================= TERNAH HEALTH LANDING PAGE =================
# Copied from the Ternah Health app's own welcome page; log-in links left out.
TH = next(p for p in PRODUCTS if p['key'] == 'ternah-health')
TH_MODULES = ['Reception', 'Doctor &amp; Consultation', 'Laboratory', 'Nursing Care', 'Pharmacy &amp; Inventory',
              'Finance &amp; Billing', 'Home Care', 'Hospital Management']
health_body = f'''{lp_hero(TH, 'Hospital management', 'Hospital management', 'that actually fits.',
  'One system for Reception, Doctor, Lab, Nursing, Pharmacy, Home Care and Finance. Subscribe only to what your facility runs, and add modules as you grow.',
  [(str(len(TH_MODULES)), 'modules available'), ('One', 'record for every department'), ('Live', 'queues and reports'), ('Same day', 'setup')])}

<section class="sec wrap">
  {sec_head('The problem we fix', 'Your departments have systems. Do they talk to each other?',
    'Most facilities run reception, lab, pharmacy and billing on separate tools or on paper. Patient information gets lost in the handoffs.')}
  {lp_compare(['Files re-registered at every department, every visit', 'Lab results walked across the compound on paper',
               'Services given but never billed', 'Month-end reports put together by hand, days late'],
              ['One patient record shared by every department', 'Results reach the doctor the moment they are ready',
               'Every service captured, receipted and reconciled', 'Income and spending reports, always current'])}
</section>

{lp_cards('Why Ternah', 'Everything a hospital needs. Nothing it doesn’t.',
  'Built around the way your staff already work, not a template they have to adapt to.', [
  ('layers', 'Pay for what you run', 'Add Reception, Lab, Pharmacy, Finance or Home Care one at a time. No locked bundles.'),
  ('support', 'Live patient queues', 'Reception, doctor, nurse, lab and scan queues update as patients move, with full visit history.'),
  ('health', 'Lab results and reports', 'Structured results printed under your own hospital header, monthly lab reports, and what each technician did.'),
  ('chart', 'Money you can trust', 'Receipts on 58mm, 80mm or A4 paper, balances, expenses, salaries and income reports.'),
  ('home', 'Home care', 'Community nurses, client placements, billing by day, week or month, and service contracts.'),
  ('gov', 'Right access for each role', 'Doctors, nurses, lab staff, reception and admins each see only what their job needs.'),
  ], id='features')}

{lp_band('Modules', 'Subscribe to what your hospital runs.', 'Mix and match to fit your facility, and add more as you grow.',
  '<ul class="lp-chips">' + "".join(f'<li>{m}</li>' for m in TH_MODULES) + '</ul>')}

{lp_steps('How it works', 'Get your hospital running in three steps.', None, [
  ('Message us on WhatsApp', 'Tell us which departments you run and how many staff will use the system.'),
  ('We set you up the same day', 'Your hospital, staff accounts, services and prices are configured with you, hands on.'),
  ('Your team logs in', 'Staff work from a browser on the computers, tablets or phones you already have.')])}

{lp_faq('FAQ', 'Questions hospitals ask us.', [
  ('Do we have to pay for every module?', 'No. You subscribe only to the departments your facility runs, and you can add more later without changing how you work.'),
  ('Do we need to install anything?', 'No. Ternah runs in a web browser, so your staff can use the computers, tablets and phones you already have.'),
  ('Can it print on our receipt printer?', 'Yes. Receipts print on 58mm or 80mm thermal paper, or on A4, under your hospital’s name.'),
  ('Is our data kept separate from other hospitals?', 'Yes. Each hospital’s patients, reports and money are kept separate, and every staff member sees only what their role allows.'),
  ('How do we get help?', 'Message us on WhatsApp. We are based in Kampala and support facilities hands on.')])}

{cta_band('Contact Ternah to get access.', 'Ternah accounts are set up by our team. Email or call us and we will have your facility set up and running the same day.', primary=('Book a demo', 'contact.html?product=ternah-health'))}'''

# ================= TERNAH PHARMACY LANDING PAGE =================
# Copied from the Ternah Pharmacy app's own landing page; sign-in and demo links left out.
TP = next(p for p in PRODUCTS if p['key'] == 'pharmacy')
pharmacy_body = f'''{lp_hero(TP, 'Pharmacy software for Uganda', 'Every branch, every shilling,', 'in one place.',
  'From the prescription at the counter to the books at month end, Ternah Pharmacy runs dispensing, payments, stock and accounts for one branch or many.',
  [('5 ways', 'to pay: cash, mobile money, card, insurance and credit'), ('Offline', 'keeps dispensing when the internet drops'),
   ('5 roles', 'each with its own screens'), ('Days', 'to get dispensing, not months')])}

{lp_cards('What it does', 'The whole pharmacy, not just the till.',
  'Each part hands off to the next, so nothing gets typed twice and nothing goes missing between the counter and the books.', [
  ('pill', 'From prescription to receipt', 'The dispenser builds the bill and sends it to the cashier, who takes cash, mobile money, card, insurance, a client account or a prepaid card, and prints an 80mm receipt.'),
  ('layers', 'Stock that knows its expiry', 'Every delivery is a batch with its own cost and expiry date. Low stock and drugs about to expire are flagged before they cost you money.'),
  ('gov', 'Refunds need a manager', 'A cashier can’t hand money back alone. They raise the refund or swap, the branch manager approves it, and stock and books update together.'),
  ('chart', 'Books that keep themselves', 'Every sale, payment, delivery and expense posts to a proper ledger. Cashbook, trial balance, balance sheet and income statement are always up to date.'),
  ('truck', 'Suppliers and what you owe', 'Take deliveries on credit, part-pay as you go, and see every supplier balance, and every client or insurer who owes you, at a glance.'),
  ('cloud', 'Keeps selling offline', 'A branch can run on a local hub when the internet goes down. Dispensing and payments carry on, and everything syncs once it’s back.'),
  ], id='features')}

{lp_band('For owners', 'Know which branch is carrying the business.',
  'Compare sales, expenses and profit margin across branches, month by month, and open the combined books for the whole business, or any one branch.',
  lp_glance([('Branch by branch', 'Sales, expenses and profit margin for each branch, month by month.'),
             ('Combined books', 'The books for the whole business, or for any one branch.'),
             ('Tax as you trade', 'VAT and income tax worked out as you trade.'),
             ('Your letterhead', 'Printable reports with your letterhead.')]), theme='wine')}

{lp_cards('Who it’s for', 'Everyone sees what their job needs.',
  'Five roles, each with its own screens. Nobody wades through menus that aren’t theirs, and nobody sees figures they shouldn’t.', [
  ('chart', 'Owner', 'Every branch’s sales, profit, stock and team.'),
  ('gov', 'Branch manager', 'Stock, suppliers, approvals and the branch’s books.'),
  ('layers', 'Accountant', 'The full ledger and reports across all branches.'),
  ('pill', 'Dispenser', 'Builds bills and dispenses and, if allowed, checks other branches’ stock.'),
  ('cart', 'Cashier', 'Takes payment, prints receipts, handles insurance and credit.'),
  ('phone', 'On the phone in your pocket', 'A manager can approve a refund from the floor, and an owner can check today’s sales from anywhere, with no separate app to install.'),
  ])}

{lp_steps('How it starts', 'Up and dispensing in days, not months.', None, [
  ('See it working', 'We walk you through it as an owner, a manager or a cashier, with sample data and nothing to set up.'),
  ('Bring your stock', 'Open your branches and upload the stock sheet you already keep. Opening balances carry your books over.'),
  ('Add your team', 'Give each person their role. They see only their own screens from the first day.')])}

{cta_band('See it with your own pharmacy in mind.', 'Talk to us about your branches and we will walk you through a day’s work.', primary=('Book a demo', 'contact.html?product=pharmacy'))}'''

LANDING_PAGES = [
 ('ternah-core-banking.html', f'Ternah Core Banking | {COMPANY}',
  'Core banking for SACCOs and microfinance: members, savings, tellers and loans, with CRB checks, SMS alerts and USSD on any phone.',
  core_banking_body),
 ('ternah-health.html', f'Ternah Health | {COMPANY}',
  'Hospital management for Reception, Doctor, Lab, Nursing, Pharmacy, Home Care and Finance. Subscribe only to the modules you run.',
  health_body),
 ('ternah-pharmacy.html', f'Ternah Pharmacy | {COMPANY}',
  'Pharmacy software for Uganda: dispensing, payments, batch stock with expiry alerts and books that keep themselves, for one branch or many.',
  pharmacy_body),
]

# ================= WRITE FILES =================
PAGES = [
 ('index', f'{COMPANY} | Keep it simple.', 'Software built around the way your business already runs, for factories, SACCOs and microfinance, hospitals, schools and shops. Built in Kampala, Uganda.', home_body),
 ('about', f'About | {COMPANY}', 'How Ternah builds software with the people who use it, from our office in Kampala, Uganda.', about_body),
 ('solutions', f'Solutions | {COMPANY}', 'Custom software and websites, ERP and business systems, automation, data and analytics, cloud services, and support.', solutions_body),
 ('industries', f'Industries | {COMPANY}', 'Software for healthcare, manufacturing, retail, SACCOs, pharmacy, hospitality, real estate and more.', industries_body),
 ('products', f'Products | {COMPANY}', 'Ternah Health, Ternah for Factories, Mykashop, Ternah Core Banking and more: products built for one kind of business each.', products_body),
 ('insights', f'Insights | {COMPANY}', 'Practical guides on software, data and digital transformation from the Ternah team.', insights_body),
 ('contact', f'Contact | {COMPANY}', f'Start a project with Ternah. Email {EMAIL}, WhatsApp or call {PHONE}. Office at {ADDRESS}.', contact_body),
]

for slug,title,desc,body in PAGES:
    fn = os.path.join(OUT, f'{slug}.html')
    open(fn,'w',encoding='utf-8').write(page(slug,title,desc,body))
    print('wrote', fn)

for path, title, desc, body in LANDING_PAGES:
    open(os.path.join(OUT, path), 'w', encoding='utf-8').write(page('products', title, desc, body, path=path))
    print('wrote', path)

os.makedirs(os.path.join(OUT, 'insights'), exist_ok=True)
for i, (slug, cat, t, d, meta) in enumerate(ARTICLE_LIST):
    path = f'insights/{slug}.html'
    open(os.path.join(OUT, path), 'w', encoding='utf-8').write(page('insights', f'{t} | {COMPANY}', d, article_body(i), path=path))
    print('wrote', path)

today = datetime.date.today().isoformat()
urls = "".join(f'  <url><loc>{SITE_URL}/{"" if s=="index" else s+".html"}</loc><lastmod>{today}</lastmod></url>\n' for s,*_ in PAGES)
urls += "".join(f'  <url><loc>{SITE_URL}/{path}</loc><lastmod>{today}</lastmod></url>\n' for path,*_ in LANDING_PAGES)
urls += "".join(f'  <url><loc>{SITE_URL}/insights/{slug}.html</loc><lastmod>{today}</lastmod></url>\n' for slug,*_ in ARTICLE_LIST)
open(os.path.join(OUT,'sitemap.xml'),'w',encoding='utf-8').write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')
open(os.path.join(OUT,'robots.txt'),'w',encoding='utf-8').write(f'User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n')
print('done —', len(PAGES) + len(LANDING_PAGES), 'pages,', len(ARTICLE_LIST), 'articles + sitemap.xml + robots.txt')
