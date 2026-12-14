#!/usr/bin/env python3
"""Genera /en/index.html e /es/index.html partendo da index.html (italiano).
Uso: python3 strumenti/genera_lingue.py   (dalla cartella del sito)
Le modifiche si fanno SOLO su index.html (testi IT nel DOM, EN/ES nel dizionario T dello script)."""
import re, json, subprocess, html, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text()

# --- dizionario T dal JS
m = re.search(r'const T=\{(.*?)\n\};', src, re.S)
js = 'const T={' + m.group(1) + '\n};console.log(JSON.stringify(T))'
T = json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)

URL = {'it': 'https://ginesya.es/', 'en': 'https://ginesya.es/en/', 'es': 'https://ginesya.es/es/'}
HEAD = {
 'it': dict(title='GINESYA® – Gin artigianale delle Isole Canarie | London Dry e Gin Premium',
            desc='GINESYA®: gin premium 42% vol con botaniche raccolte a Gran Canaria, distillato in piccoli lotti e finito a mano bottiglia per bottiglia. London Dry Gin Premium e Gin Premium. Dove trovarci, area professionisti e negozio online.',
            ogt='GINESYA® – Gin artigianale delle Isole Canarie',
            ogd='Botaniche di Gran Canaria, piccoli lotti, etichette applicate a mano. Due gin: London Dry Gin Premium e Gin Premium.',
            loc='it_IT', p1='London Dry Gin con botaniche delle Isole Canarie, 42% vol, 70 cl, finito a mano.',
            p2='Gin Premium con botaniche delle Isole Canarie, 42% vol, 70 cl, finito a mano.'),
 'en': dict(title='GINESYA® – Craft gin from the Canary Islands | London Dry and Premium Gin',
            desc='GINESYA®: premium 42% gin with botanicals gathered on Gran Canaria, distilled in small batches and finished by hand, bottle by bottle. London Dry Gin Premium and Gin Premium. Where to buy, trade area and online shop.',
            ogt='GINESYA® – Craft gin from the Canary Islands',
            ogd='Gran Canaria botanicals, small batches, labels applied by hand. Two gins: London Dry Gin Premium and Gin Premium.',
            loc='en_GB', p1='London Dry Gin with Canary Islands botanicals, 42% ABV, 70 cl, finished by hand.',
            p2='Premium Gin with Canary Islands botanicals, 42% ABV, 70 cl, finished by hand.'),
 'es': dict(title='GINESYA® – Gin artesanal de las Islas Canarias | London Dry y Gin Premium',
            desc='GINESYA®: gin premium 42% vol con botánicos recogidos en Gran Canaria, destilado en pequeños lotes y terminado a mano botella a botella. London Dry Gin Premium y Gin Premium. Dónde encontrarnos, área profesional y tienda online.',
            ogt='GINESYA® – Gin artesanal de las Islas Canarias',
            ogd='Botánicos de Gran Canaria, pequeños lotes, etiquetas puestas a mano. Dos gins: London Dry Gin Premium y Gin Premium.',
            loc='es_ES', p1='London Dry Gin con botánicos de las Islas Canarias, 42% vol, 70 cl, terminado a mano.',
            p2='Gin Premium con botánicos de las Islas Canarias, 42% vol, 70 cl, terminado a mano.'),
}
ALT = {
 'en': {'GINESYA London Dry Premium, etichetta gialla con la tuffatrice, sulla sabbia accanto a conchiglie e una stella marina':'GINESYA London Dry Premium, yellow label with the diver, on the sand next to shells and a starfish',
        'GINESYA Gin Premium, etichetta corallo con la sirena, sulla sabbia con una stella marina':'GINESYA Gin Premium, coral label with the mermaid, on the sand with a starfish',
        'Bottiglia GINESYA London Dry tra sabbia, roccia e un fiore giallo':'GINESYA London Dry bottle among sand, rock and a yellow flower',
        'Katja Russo e Riccardo Siviero accanto al bagagliaio pieno di casse di botaniche':'Katja Russo and Riccardo Siviero next to a car boot full of crates of botanicals',
        'Le due bottiglie GINESYA tra foglie di palma, sabbia, menta e un fiore giallo':'The two GINESYA bottles among palm leaves, sand, mint and a yellow flower'},
 'es': {'GINESYA London Dry Premium, etichetta gialla con la tuffatrice, sulla sabbia accanto a conchiglie e una stella marina':'GINESYA London Dry Premium, etiqueta amarilla con la buceadora, sobre la arena junto a conchas y una estrella de mar',
        'GINESYA Gin Premium, etichetta corallo con la sirena, sulla sabbia con una stella marina':'GINESYA Gin Premium, etiqueta coral con la sirena, sobre la arena con una estrella de mar',
        'Bottiglia GINESYA London Dry tra sabbia, roccia e un fiore giallo':'Botella GINESYA London Dry entre arena, roca y una flor amarilla',
        'Katja Russo e Riccardo Siviero accanto al bagagliaio pieno di casse di botaniche':'Katja Russo y Riccardo Siviero junto al maletero lleno de cajas de botánicos',
        'Le due bottiglie GINESYA tra foglie di palma, sabbia, menta e un fiore giallo':'Las dos botellas GINESYA entre hojas de palmera, arena, menta y una flor amarilla'},
}

def head_block(l):
    h = HEAD[l]
    alts = '\n'.join(f'<link rel="alternate" hreflang="{k}" href="{v}">' for k, v in URL.items()) + f'\n<link rel="alternate" hreflang="x-default" href="{URL["it"]}">'
    others = ''.join(f'<meta property="og:locale:alternate" content="{HEAD[k]["loc"]}">' for k in URL if k != l)
    return f'''<title>{html.escape(h["title"])}</title>
<meta name="description" content="{html.escape(h["desc"])}">
<link rel="canonical" href="{URL[l]}">
{alts}
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#06202a">
<meta property="og:type" content="website">
<meta property="og:site_name" content="GINESYA">
<meta property="og:url" content="{URL[l]}">
<meta property="og:title" content="{html.escape(h["ogt"])}">
<meta property="og:description" content="{html.escape(h["ogd"])}">
<meta property="og:image" content="https://ginesya.es/img/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:locale" content="{h["loc"]}">{others}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(h["ogt"])}">
<meta name="twitter:description" content="{html.escape(h["ogd"])}">
<meta name="twitter:image" content="https://ginesya.es/img/og.jpg">
'''

def build(l):
    s = src
    # head: dal <title> fino a twitter:image incluso
    a = s.index('<title>'); b = s.index('<meta name="twitter:image"'); b = s.index('>', b) + 1
    s = s[:a] + head_block(l).rstrip('\n') + s[b:]
    s = s.replace('<html lang="it">', f'<html lang="{l}">', 1)
    # JSON-LD descrizioni prodotti + lingua pagina
    s = s.replace(HEAD['it']['p1'], HEAD[l]['p1']).replace(HEAD['it']['p2'], HEAD[l]['p2'])
    s = s.replace('"inLanguage":["it","en","es"]', f'"inLanguage":"{l}"')
    if l != 'it':
        # testi statici tradotti
        for k, v in T[l].items():
            if not isinstance(v, str): continue
            pat = re.compile(r'(<(\w+)\b[^>]*\sdata-t="' + re.escape(k) + r'"[^>]*>)(.*?)(</\2>)', re.S)
            s = pat.sub(lambda mm: mm.group(1) + html.escape(v, quote=False) + mm.group(4), s)
        for it_alt, tr in ALT[l].items():
            s = s.replace(f'alt="{it_alt}"', f'alt="{tr}"')
        y = 'and' if l == 'en' else 'y'
        s = s.replace('>Katja Russo e Riccardo Siviero<', f'>Katja Russo {y} Riccardo Siviero<').replace('>Katja e Riccardo<', f'>Katja {y} Riccardo<')
        s = s.replace('src="img/', 'src="/img/').replace('url(img/', 'url(/img/')
        s = s.replace('aria-label="Lingua"', 'aria-label="Language"' if l == 'en' else 'aria-label="Idioma"')
    s = s.replace("const PAGE='it';", f"const PAGE='{l}';")
    return s

# la pagina IT stessa viene riscritta solo per l'head (hreflang/favicon) e PAGE
it = build('it')
(root / 'index.html').write_text(it)
src = it
for l in ('en', 'es'):
    d = root / l; d.mkdir(exist_ok=True)
    (d / 'index.html').write_text(build(l))
(root / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + ''.join(
    f'  <url><loc>{u}</loc>' + ''.join(f'<xhtml:link rel="alternate" hreflang="{k}" href="{v}"/>' for k, v in URL.items()) + f'<xhtml:link rel="alternate" hreflang="x-default" href="{URL["it"]}"/><changefreq>weekly</changefreq></url>\n'
    for u in URL.values()) + '</urlset>\n')
print('ok', list(T['en'].keys())[:5])
