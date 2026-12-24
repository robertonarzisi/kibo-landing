#!/usr/bin/env python3
"""Grafiche social Kibo (Cora / Kibo) — genera assets/social/<slug>-{post,story}.jpg.
Uso: python3 scripts/social.py  (rigenera tutti i viaggi in VIAGGI)
Font: scarica Montserrat e Fraunces variabili in scripts/fonts/ al primo run (licenza OFL).

Derivato dal motore social di Cora KiRun, con tema Kibo (kibo.css della landing):
teal #265A63 · blu #027ABB · Montserrat per i testi, Fraunces per il titolo.
Post 1080x1350 e story 1080x1920, parametriche per viaggio.
Regole: CTA solo "Prenota"; nel nastro solo fatti reali (mai claim inventati);
niente prezzi fuori listino."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # radice repo
FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts")
BRAND = os.path.join(BASE, "assets", "brand")
HERO_DIR = os.path.join(BASE, "assets", "hero")

BLU = (2, 122, 187)
BLU2 = (38, 155, 209)
TEAL = (38, 90, 99)
TEAL_NOTTE = (20, 46, 51)
AZZURRO = (157, 186, 196)
CARTA = (237, 244, 243)
BIANCO = (255, 255, 255)

VIAGGI = {
    "thailandia-isole-2027": {
        "kicker": "VIAGGIO INDIVIDUALE · DATE LIBERE",
        "title": ["Thailandia,", "quattro isole"],
        "info1": "Krabi, Koh Lanta, Phi Phi e Phuket in 12 giorni",
        "info2": "Si parte anche in due · da 875 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "emirati-dubai-abu-dhabi-2027": {
        "kicker": "VIAGGIO INDIVIDUALE · DATE LIBERE",
        "title": ["Emirati:", "deserto e città"],
        "info1": "Dubai, Al Ain, Abu Dhabi e Musandam in 8 giorni",
        "info2": "Si parte anche in due · da 1.545 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "vietnam-nord-sud-2027": {
        "kicker": "GUIDA IN ITALIANO · DATE LIBERE",
        "title": ["Vietnam", "da nord a sud"],
        "info1": "Hanoi, Halong, Hue, Hoi An e Saigon in 9 giorni",
        "info2": "Si parte anche in due · da 1.075 € a persona",
        "focus_x": 0.44,
        "focus_y": 0.5,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "cambogia-classica-2027": {
        "kicker": "GUIDA IN ITALIANO · DATE LIBERE",
        "title": ["Cambogia", "classica"],
        "info1": "Phnom Penh, Angkor e il lago Tonle Sap in 8 giorni",
        "info2": "Si parte anche in due · da 1.115 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.45,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "uzbekistan-classico-2027": {
        "kicker": "TOUR DI GRUPPO · GUIDA IN ITALIANO",
        "title": ["Uzbekistan", "classico"],
        "info1": "Khiva, Bukhara, Samarcanda e Tashkent in 8 giorni",
        "info2": "Pensione completa · da 1.155 € a persona",
        "focus_x": 0.72,
        "ribbon": "SI PARTE ANCHE IN DUE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "new-york-inverno-2026-27": {
        "kicker": "SOGGIORNO INDIVIDUALE · DATE LIBERE",
        "title": ["New York,", "una settimana"],
        "info1": "Hotel 4 stelle a Midtown, giro città e The Edge inclusi",
        "info2": "Anche a Natale · da 1.265 € a persona",
        "ribbon": "SI PARTE ANCHE IN DUE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "giappone-okinawa-2027": {
        "kicker": "VIAGGIO INDIVIDUALE · DATE LIBERE 2026-27",
        "title": ["Tokyo, Kyoto", "e Okinawa"],
        "info1": "13 giorni con quattro notti di mare a Okinawa",
        "info2": "Voli interni e pass inclusi · da 1.645 € a persona",
        "ribbon": "SI PARTE ANCHE IN DUE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "giappone-kokoro-2027": {
        "kicker": "TOUR 2027 · ASSISTENZA IN ITALIANO",
        "title": ["Giappone", "Kokoro"],
        "info1": "Tokyo, Kyoto, Kanazawa e Shirakawa-go in 10 giorni",
        "info2": "12 partenze garantite · da 2.195 € a persona",
        "focus_x": 0.32,
        "focus_y": 0.4,
        "ribbon": "SI PARTE ANCHE IN DUE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "costa-rica-classico-2027": {
        "kicker": "VIAGGIO INDIVIDUALE · DATE LIBERE",
        "title": ["Costa Rica,", "dodici giorni"],
        "info1": "Tortuguero, Arenal, Monteverde e Manuel Antonio",
        "info2": "Si parte anche in due · da 1.455 € a persona",
        "focus_x": 0.42,
        "focus_y": 0.35,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "oman-classico-2027": {
        "kicker": "TOUR 2027 · GUIDA IN ITALIANO",
        "title": ["Oman", "classico"],
        "info1": "Muscat, Jabal Shams, Wahiba Sands e Sur in 8 giorni",
        "info2": "16 partenze garantite · da 1.095 € a persona",
        "focus_x": 0.55,
        "focus_y": 0.55,
        "ribbon": "PARTENZE GARANTITE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "new-york-per-mano-2026-27": {
        "kicker": "ACCOMPAGNATO IN ITALIANO · 9 PARTENZE",
        "title": ["La Mela", "di Kibo"],
        "info1": "Manhattan, Harlem, Brooklyn e la Statua in 6 giorni",
        "info2": "4 cene incluse · da 1.775 € a persona",
        "focus_x": 0.6,
        "focus_y": 0.5,
        "ribbon": "PER MANO A NEW YORK",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "thailandia-gemme-del-siam": {
        "kicker": "THAILANDIA · PARTENZE GARANTITE",
        "title": ["Le gemme", "del Siam"],
        "info1": "Fiume Kwai, Ayutthaya e Chiang Mai in 7 giorni",
        "info2": "Guida in italiano · da 995 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.6,
        "ribbon": "OGNI MERCOLEDÌ",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "mauritius-meraviglie-2027": {
        "kicker": "MAURITIUS · SOGGIORNO MARE 2026-27",
        "title": ["Le meraviglie", "di Mauritius"],
        "info1": "Hotel 4 stelle a Balaclava, tour del sud incluso",
        "info2": "Mezza pensione, 8 giorni · da 1.015 € a persona",
        "focus_x": 0.45,
        "focus_y": 0.5,
        "ribbon": "PARTENZE DI DOMENICA",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "india-magico-rajasthan-2027": {
        "kicker": "TOUR 2027 · GUIDE LOCALI IN INGLESE",
        "title": ["Magico", "Rajasthan"],
        "info1": "Delhi, Udaipur, Jodhpur, Jaipur e Agra in 9 giorni",
        "info2": "Partenze ogni domenica · da 895 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "PARTENZE OGNI DOMENICA",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "india-triangolo-oro-2027": {
        "kicker": "TOUR 2027 · GUIDA IN ITALIANO",
        "title": ["Triangolo", "d'oro"],
        "info1": "Delhi, Jaipur, Fatehpur Sikri e Agra in 6 giorni",
        "info2": "Partenze ogni lunedì · da 1.045 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.45,
        "ribbon": "PARTENZE OGNI LUNEDÌ",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "usa-western-trails-2027": {
        "kicker": "TOUR ESTATE 2027 · GUIDA IN ITALIANO",
        "title": ["L'Ovest", "americano"],
        "info1": "Grand Canyon, Monument Valley, Zion e Las Vegas",
        "info2": "3 partenze garantite · da 1.765 € a persona",
        "focus_x": 0.6,
        "focus_y": 0.45,
        "ribbon": "PARTENZE GARANTITE",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "vietnam-sud-centro-2027": {
        "kicker": "GUIDA IN ITALIANO · DATE LIBERE",
        "title": ["Vietnam", "da sud al centro"],
        "info1": "Saigon, Mekong, Hanoi, Halong, Hue e Hoi An",
        "info2": "Si parte anche in due · da 1.165 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.45,
        "ribbon": "PARTENZE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "sri-lanka-privato-2027": {
        "kicker": "TOUR PRIVATO · GUIDA IN ITALIANO",
        "title": ["Sri Lanka", "tour privato"],
        "info1": "Sigiriya, Polonnaruwa, Kandy, Nuwara Eliya",
        "info2": "Si parte anche in due · da 915 € a persona",
        "focus_x": 0.47,
        "focus_y": 0.45,
        "ribbon": "SI PARTE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "giappone-est-ovest-2027": {
        "kicker": "VIAGGIO INDIVIDUALE IN TRENO",
        "title": ["Il Giappone", "da Est a Ovest"],
        "info1": "Tokyo, Hakone, Kyoto, Hiroshima e Osaka",
        "info2": "Si parte anche in due · da 1.415 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "SI PARTE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "cina-guilin-2027": {
        "kicker": "TOUR 2027 A DATE FISSE",
        "title": ["Cina", "con Guilin"],
        "info1": "Pechino, Xi'an, Guilin e Shanghai in 12 giorni",
        "info2": "Partenze di domenica · da 1.835 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.45,
        "ribbon": "GUIDE IN ITALIANO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "bali-round-trip-2027": {
        "kicker": "TOUR 2027 · GUIDA IN ITALIANO",
        "title": ["Bali", "Round Trip"],
        "info1": "Tanah Lot, Lovina, Besakih, Candidasa e Ubud",
        "info2": "Martedì e sabato · da 655 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "30 PARTENZE 2027",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "india-nord-classica-2027": {
        "kicker": "TOUR 2027 · GUIDA IN ITALIANO",
        "title": ["India del Nord", "classica"],
        "info1": "Delhi, Varanasi, Khajuraho, Agra e Jaipur",
        "info2": "Partenze ogni lunedì · da 1.955 € a persona",
        "focus_x": 0.55,
        "focus_y": 0.5,
        "ribbon": "PARTENZE OGNI LUNEDÌ",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "messico-meraviglie-2027": {
        "kicker": "TOUR 2027 A DATE FISSE",
        "title": ["Meraviglie", "del Messico"],
        "info1": "Città del Messico, Chiapas e Yucatán",
        "info2": "Partenze di lunedì · da 1.955 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "GUIDA IN ITALIANO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "malesia-singapore-penang-2027": {
        "kicker": "TOUR A DATE FISSE · GUIDA IN ITALIANO",
        "title": ["Da Singapore", "a Penang"],
        "info1": "Via Malacca, Kuala Lumpur e Cameron Highlands",
        "info2": "Partenze di domenica · 1.675 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "MALESIA",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "thailandia-bangkok-chiang-mai-2027": {
        "kicker": "THAILANDIA · GUIDA IN ITALIANO",
        "title": ["Da Bangkok", "a Chiang Mai"],
        "info1": "Ayutthaya, Sukhothai, Phayao e Chiang Rai",
        "info2": "47 partenze di martedì · da 1.265 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.55,
        "ribbon": "PARTENZE DI MARTEDÌ",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "usa-grandi-citta-est-2027": {
        "kicker": "STATI UNITI · GUIDA IN ITALIANO",
        "title": ["Le grandi città", "dell'Est"],
        "info1": "New York, Niagara, Washington e Philadelphia",
        "info2": "6 partenze 2027 · 1.532 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.45,
        "ribbon": "DA NEW YORK A NEW YORK",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "corea-circuito-2027": {
        "kicker": "VIAGGIO INDIVIDUALE IN TRENO",
        "title": ["La Corea del Sud", "in treno"],
        "info1": "Seoul, Gyeongju, Busan e Jeonju",
        "info2": "Si parte anche in due · da 1.085 € a persona",
        "focus_x": 0.5,
        "focus_y": 0.5,
        "ribbon": "SI PARTE OGNI GIORNO",
        "ribbon_style": "evidenza",
        "cta": "",
    },
    "namibia-fly-drive-2027": {"kicker": "NAMIBIA · FLY & DRIVE 2027", "title": ["La Namibia", "al volante"], "info1": "Kalahari, Sossusvlei, Swakopmund ed Etosha", "info2": "12 giorni, auto compresa · da 3.385 € a persona", "focus_x": 0.5, "focus_y": 0.5, "ribbon": "SI PARTE OGNI GIORNO", "ribbon_style": "evidenza", "cta": ""},
    "giappone-semplicemente-2027": {"kicker": "GIAPPONE · GUIDA A TOKYO E KYOTO", "title": ["Semplicemente", "Giappone"], "info1": "Tokyo, Kyoto, Kanazawa e Takayama in ryokan", "info2": "10 giorni · da 2.165 € a persona", "focus_x": 0.62, "focus_y": 0.5, "velo": "forte", "ribbon": "JAPAN RAIL PASS DI 7 GIORNI", "ribbon_style": "evidenza", "cta": ""},
    "messico-coloniale-2027": {"kicker": "MESSICO · GUIDA IN ITALIANO", "title": ["Il Messico", "coloniale"], "info1": "San Miguel, Guanajuato, Guadalajara e Morelia", "info2": "8 giorni · da 1.875 € a persona", "focus_x": 0.5, "focus_y": 0.5, "velo": "forte", "ribbon": "26 PARTENZE DI VENERDÌ", "ribbon_style": "evidenza", "cta": ""},
    "cambogia-tonle-sap-2027": {"kicker": "CAMBOGIA · GUIDA IN ITALIANO", "title": ["Il giro del", "Tonle Sap"], "info1": "Siem Reap, Battambang, Phnom Penh e Angkor", "info2": "9 giorni · da 1.745 € a persona", "focus_x": 0.2, "focus_y": 0.5, "velo": "forte", "velo_alto": True, "ribbon": "OGNI LUNEDÌ", "ribbon_style": "evidenza", "cta": ""},
    "usa-west-by-southwest-2027": {"kicker": "STATI UNITI · GUIDA IN ITALIANO", "title": ["West by", "Southwest"], "info1": "Grand Canyon, Arches, Yosemite e San Francisco", "info2": "11 giorni · da 2.695 € a persona", "focus_x": 0.55, "focus_y": 0.5, "velo": "forte", "velo_alto": True, "ribbon": "INGRESSI AI PARCHI COMPRESI", "ribbon_style": "evidenza", "cta": ""},
    "new-york-horizon-2027": {"kicker": "NEW YORK · VISITE GUIDATE IN ITALIANO", "title": ["New York", "Horizon"], "info1": "Manhattan, Bushwick, Harlem, Summit e The Edge", "info2": "6 giorni · da 1.485 € a persona", "focus_x": 0.5, "focus_y": 0.5, "velo": "forte", "velo_alto": True, "ribbon": "39 PARTENZE DI MERCOLEDÌ", "ribbon_style": "evidenza", "cta": ""},
    # Auguri 2026-27 (newsletter e social del 24/12 e del 31/12): niente landing; foto a tema (non di località), in assets/hero/auguri-*.jpg
    "auguri-natale-2026": {"kicker": "DA TUTTI NOI DI KIBO", "title": ["Buon", "Natale"], "info1": "Grazie per i viaggi fatti insieme nel 2026", "info2": "Buone feste a te e a chi viaggia con te", "focus_x": 0.78, "focus_y": 0.5, "velo_alto": True, "ribbon": "", "ribbon_style": "evidenza", "cta": ""},
    "auguri-buon-anno-2027": {"kicker": "DA TUTTI NOI DI KIBO", "title": ["Buon", "2027"], "info1": "Che sia un anno di partenze", "info2": "Buon anno a te e a chi viaggia con te", "focus_x": 0.6, "focus_y": 0.5, "velo": "forte", "ribbon": "", "ribbon_style": "evidenza", "cta": ""},
    "thailandia-terra-dei-sorrisi-2027": {"kicker": "THAILANDIA · GUIDA IN ITALIANO", "title": ["La Terra", "dei Sorrisi"], "info1": "Bangkok, Sukhothai, Chiang Rai e Chiang Mai", "info2": "7 giorni · da 1.085 € a persona", "focus_x": 0.38, "focus_y": 0.4, "velo": "forte", "ribbon": "OGNI MERCOLEDÌ E DOMENICA", "ribbon_style": "evidenza", "cta": ""},
    "thailandia-isaan-mekong-2027": {"kicker": "THAILANDIA DEL NORDEST · ISAAN", "title": ["Isaan", "e il Mekong"], "info1": "Da Bangkok a Udon Thani, guida in italiano", "info2": "4 giorni · da 835 € a persona", "focus_x": 0.5, "focus_y": 0.5, "ribbon": "MASSIMO 8 PERSONE", "ribbon_style": "evidenza", "cta": ""},
    "grand-indochina-2027": {"kicker": "LAOS · VIETNAM · CAMBOGIA", "title": ["Grand", "Indochina"], "info1": "Da Luang Prabang ai templi di Angkor", "info2": "13 giorni, guida in italiano · da 1.475 € a persona", "focus_x": 0.4, "focus_y": 0.4, "ribbon": "26 PARTENZE DI DOMENICA", "ribbon_style": "evidenza", "cta": ""},
    "giappone-cuore-tokyo-kyoto-2027": {"kicker": "GIAPPONE · GUIDA IN ITALIANO", "title": ["Il cuore", "del Giappone"], "info1": "Tokyo e Kyoto, Shinkansen e bagaglio spedito", "info2": "7 giorni · da 1.635 € a persona", "focus_x": 0.55, "focus_y": 0.5, "ribbon": "SI PARTE ANCHE IN DUE", "ribbon_style": "evidenza", "cta": ""},
    "laos-vietnam-classic-2027": {"kicker": "LAOS · VIETNAM · GUIDA IN ITALIANO", "title": ["Laos", "e Vietnam"], "info1": "Da Luang Prabang a Saigon, crociera ad Halong", "info2": "11 giorni · da 1.115 € a persona", "focus_x": 0.3, "focus_y": 0.6, "ribbon": "26 PARTENZE DI DOMENICA", "ribbon_style": "evidenza", "cta": ""},
    "sudafrica-great-trek-2027": {"kicker": "SUDAFRICA · NAMIBIA · BOTSWANA · 2027", "title": ["Great Trek", "in campo mobile"], "info1": "Da Città del Capo alle Cascate Vittoria", "info2": "20 giorni, 15 notti in tenda · da 2.935 € a persona", "focus_x": 0.6, "focus_y": 0.95, "ribbon": "6 PARTENZE GARANTITE", "ribbon_style": "evidenza", "cta": ""},
    "canada-selvaggio-west-2027": {"kicker": "CANADA · ACCOMPAGNATORE IN ITALIANO", "title": ["Canada,", "Selvaggio West"], "info1": "Da Calgary a Vancouver tra Rocciose e Pacifico", "info2": "10 giorni · da 3.435 € a persona", "focus_x": 0.0, "focus_y": 0.6, "hero_post": "canada-selvaggio-west-2027-post", "focus_y_post": 1.0, "velo": "forte", "ribbon": "6 PARTENZE GARANTITE", "ribbon_style": "evidenza", "cta": ""},
    "canada-tesori-orientale-2027": {"kicker": "CANADA · ACCOMPAGNATORE IN ITALIANO", "title": ["Tesori del", "Canada orientale"], "info1": "Toronto, Niagara, Ottawa, Québec e Montréal", "info2": "7 giorni · da 1.885 € a persona", "focus_x": 0.36, "focus_y": 0.4, "velo": "forte", "ribbon": "6 PARTENZE GARANTITE", "ribbon_style": "evidenza", "cta": ""},
    "vietnam-2027-03": {
        "kicker": "PARTENZA DI GRUPPO · 5–22 MARZO 2027",
        "title": ["Vietnam", "autentico"],
        "info1": "16 giorni da Hanoi al Delta del Mekong",
        "info2": "Voli di linea da Milano Malpensa inclusi",
        "ribbon": "SOLO 18 POSTI",
        "ribbon_style": "evidenza",
        "cta": "Prenota",
    },
}

FONT_URLS = {
    "Montserrat": "https://github.com/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf",
    "Fraunces": "https://github.com/google/fonts/raw/main/ofl/fraunces/Fraunces%5BSOFT%2CWONK%2Copsz%2Cwght%5D.ttf",
}

def ensure_fonts():
    os.makedirs(FONTS, exist_ok=True)
    import urllib.request
    for name, url in FONT_URLS.items():
        dest = os.path.join(FONTS, f"{name}.ttf")
        if not os.path.exists(dest):
            urllib.request.urlretrieve(url, dest)

def F(family, size, weight):
    """Font variabile con peso richiesto (e optical size al massimo utile per Fraunces)."""
    f = ImageFont.truetype(os.path.join(FONTS, f"{family}.ttf"), size)
    axes = f.get_variation_axes()
    vals = []
    for a in axes:
        nome = (a["name"] if isinstance(a["name"], str) else a["name"].decode()).lower()
        if "weight" in nome:
            vals.append(weight)
        elif "optical" in nome:
            vals.append(min(a["maximum"], max(a["minimum"], size)))
        else:
            vals.append(a["default"])
    if vals:
        f.set_variation_by_axes(vals)
    return f

def tracked(draw, xy, text, font, fill, tracking=0, shadow=None):
    x, y = xy
    if shadow:
        for ch in text:
            draw.text((x + 2, y + 3), ch, font=font, fill=shadow)
            x += font.getlength(ch) + tracking
        x = xy[0]
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += font.getlength(ch) + tracking
    return x

def tracked_len(text, font, tracking=0):
    return sum(font.getlength(c) + tracking for c in text) - (tracking if text else 0)

def crop_cover(img, w, h, focus_y=0.55, focus_x=0.5):
    """Ritaglio a copertura; focus_x/focus_y (0-1) dicono dove sta il soggetto quando si taglia."""
    sw, sh = img.size
    scale = max(w / sw, h / sh)
    nw, nh = int(sw * scale + 0.5), int(sh * scale + 0.5)
    img = img.resize((nw, nh), Image.LANCZOS)
    left = int((nw - w) * focus_x)
    left = max(0, min(left, nw - w))
    top = int((nh - h) * focus_y)
    top = max(0, min(top, nh - h))
    return img.crop((left, top, left + w, top + h))

def gradient_overlay(size, color, y_start_frac, max_alpha, esp=1.25):
    w, h = size
    mask = Image.new("L", (1, h), 0)
    y0 = int(h * y_start_frac)
    for y in range(y0, h):
        t = (y - y0) / max(1, h - y0)
        mask.putpixel((0, y), int(max_alpha * (t ** esp)))
    mask = mask.resize((w, h))
    layer = Image.new("RGBA", (w, h), color + (255,))
    layer.putalpha(mask)
    return layer

def paste_logo(canvas, path, x, y, width):
    logo = Image.open(path).convert("RGBA")
    ratio = width / logo.width
    logo = logo.resize((width, int(logo.height * ratio)), Image.LANCZOS)
    alpha = logo.split()[3].point(lambda a: int(a * 0.45))
    black = Image.new("RGBA", logo.size, (8, 22, 26, 255))
    black.putalpha(alpha)
    sh = black.filter(ImageFilter.GaussianBlur(6))
    canvas.alpha_composite(sh, (x + 2, y + 4))
    canvas.alpha_composite(logo, (x, y))
    return logo.size

def cta_pill(canvas, draw, x, y, text, font, pad_x=64, pad_y=24):
    tw = tracked_len(text, font)
    w, h = int(tw + pad_x * 2), int(font.size + pad_y * 2)
    pill = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(pill).rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=BLU + (255,))
    canvas.alpha_composite(pill, (x, y))
    ImageDraw.Draw(canvas).text((x + pad_x, y + pad_y - 4), text, font=font, fill=BIANCO)
    return h

def ribbon_tag(canvas, x, y, text, style):
    """Nastro a parallelogramma: evidenza = bianco con bordo blu, sold_out = blu pieno."""
    font = F("Montserrat", 31, 600)
    tr = 3
    tw = tracked_len(text, font, tr)
    pad_x, h, skew = 36, 62, 14
    w = int(tw + pad_x * 2 + skew)
    tag = Image.new("RGBA", (w + 8, h + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(tag)
    pts = [(skew, 0), (w, 0), (w - skew, h), (0, h)]
    if style == "sold_out":
        d.polygon(pts, fill=BLU + (255,))
        fg = BIANCO
    else:
        d.polygon(pts, fill=BIANCO + (247,))
        d.polygon([(skew, 0), (skew + 10, 0), (10, h), (0, h)], fill=BLU + (255,))
        fg = TEAL
    mask = Image.new("L", tag.size, 0)
    ImageDraw.Draw(mask).polygon(pts, fill=120)
    dark = Image.new("RGBA", tag.size, (8, 22, 26, 255))
    dark.putalpha(mask)
    canvas.alpha_composite(dark.filter(ImageFilter.GaussianBlur(7)), (x + 2, y + 5))
    canvas.alpha_composite(tag, (x, y))
    tracked(ImageDraw.Draw(canvas), (x + skew + pad_x - 4, y + (h - font.size) // 2 - 4), text, font, fg, tracking=tr)
    return h

LIMITI = {"kicker": 40, "info1": 54, "info2": 54}  # caratteri: oltre, il testo esce dal bordo destro (1080 px)


def compose(slug, fmt):
    vg = VIAGGI[slug]
    for campo, lim in LIMITI.items():
        if len(vg.get(campo) or "") > lim:
            raise SystemExit(f"{slug}: '{campo}' troppo lungo ({len(vg[campo])} > {lim} caratteri): verrebbe tagliato")
    W, H = (1080, 1350) if fmt == "post" else (1080, 1920)
    M = 72
    # "hero": "<altro-slug>" = usa la foto di un altro viaggio (contenuti senza landing, per esempio gli auguri)
    hero = Image.open(os.path.join(HERO_DIR, f"{vg.get('hero', slug)}.jpg")).convert("RGB")

    if fmt == "post":
        canvas = Image.new("RGBA", (W, H))
        # "hero_post": "<nome file senza .jpg>" = foto usata SOLO per il post, quando nel 4:5 il soggetto finirebbe sotto i testi
        # (24/12/2026, canoe del lago Louise: versione con più acqua in basso); "focus_y_post" ne sceglie il taglio verticale.
        if vg.get("hero_post"):
            hero_p = Image.open(os.path.join(HERO_DIR, f"{vg['hero_post']}.jpg")).convert("RGB")
            canvas.paste(crop_cover(hero_p, W, H, focus_y=vg.get("focus_y_post", 0.55), focus_x=vg.get("focus_x", 0.5)).convert("RGBA"), (0, 0))
        else:
            canvas.paste(crop_cover(hero, W, H, focus_x=vg.get("focus_x", 0.5)).convert("RGBA"), (0, 0))
        # "velo": "forte" = sfumatura che parte prima e sale più in fretta: per le foto con molto dettaglio
        # dietro ai testi (mosaici, folle, fogliame). Senza la chiave resta il velo di sempre.
        y0, esp = (0.24, 0.85) if vg.get("velo") == "forte" else (0.30, 1.25)
        canvas.alpha_composite(gradient_overlay((W, H), TEAL_NOTTE, y0, 250, esp))
        photo_bottom = H
    else:
        ph = 1150
        canvas = Image.new("RGBA", (W, H), TEAL_NOTTE + (255,))
        canvas.paste(crop_cover(hero, W, ph, focus_x=vg.get("focus_x", 0.5)).convert("RGBA"), (0, 0))
        canvas.alpha_composite(gradient_overlay((W, ph), TEAL_NOTTE, 0.55, 255))
        photo_bottom = ph

    if vg.get("velo_alto"):
        # "velo_alto": True = sfumatura scura in testa, per i cieli molto chiari su cui il logo bianco sparisce
        canvas.alpha_composite(gradient_overlay((W, 420), TEAL_NOTTE, 0.0, 150, 1.0).transpose(Image.FLIP_TOP_BOTTOM))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, 0, W, 10], fill=BLU)

    paste_logo(canvas, f"{BRAND}/logo-kibo-bianco.png", M, M - 8, 250)

    shadow = (8, 22, 26, 160)
    kicker_f = F("Montserrat", 33, 500)
    head_f = F("Fraunces", 108, 520)
    info_f = F("Montserrat", 37, 400)
    cta_f = F("Montserrat", 34, 600)

    block = 62 + 122 * len(vg["title"]) + 18 + 56
    block += 76 + 82 if vg["cta"] else 56
    if vg["ribbon"]:
        block += 62 + 26

    if fmt == "post":
        y = H - block - 62
    else:
        y = photo_bottom + max(56, (H - photo_bottom - block) // 3)

    if vg["ribbon"]:
        ribbon_tag(canvas, M, y, vg["ribbon"], vg["ribbon_style"])
        y += 62 + 26

    tracked(draw, (M, y), vg["kicker"], kicker_f, BLU2, tracking=4, shadow=shadow)
    y += 62
    for line in vg["title"]:
        tracked(draw, (M - 4, y), line, head_f, BIANCO, shadow=shadow)
        y += 122

    y += 18
    tracked(draw, (M, y), vg["info1"], info_f, CARTA, shadow=shadow)
    y += 56
    tracked(draw, (M, y), vg["info2"], info_f, AZZURRO, shadow=shadow)

    if vg["cta"]:
        y += 76
        cta_pill(canvas, draw, M, y, vg["cta"], cta_f)

    out = os.path.join(BASE, "assets", "social", f"{slug}-{fmt}.jpg")
    canvas.convert("RGB").save(out, quality=92, optimize=True)
    print(out)

if __name__ == "__main__":
    import sys
    ensure_fonts()
    # python3 scripts/social.py [slug ...]  → solo quei viaggi; senza argomenti tutti
    for slug in (sys.argv[1:] or list(VIAGGI)):
        for fmt in ("post", "story"):
            compose(slug, fmt)
