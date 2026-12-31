# SPDX-License-Identifier: MIT
"""Banery projektów: ciemne tło, nazwa po lewej, prawdziwe zdjęcie po prawej."""
import io

SZEROKOSC, WYSOKOSC = 1600, 480
ZNAK = '<div class="znak">SQ2KRR</div>'
STYL = """
@font-face{font-family:Plex;font-weight:600;src:url(CZCIONKI/IBMPlexSans-SemiBold.ttf)}
@font-face{font-family:Plex;font-weight:500;src:url(CZCIONKI/IBMPlexSans-Medium.ttf)}
*{box-sizing:border-box;margin:0}
body{width:1600px;height:480px;background:#15181b;font-family:Plex;color:#f5f3ee;display:flex;overflow:hidden}
.opis{width:760px;padding:0 48px 0 80px;display:flex;flex-direction:column;justify-content:center;flex:none}
.dziedzina{color:KOLOR;font-size:34px;font-weight:500;margin-bottom:14px}
h1{font-size:88px;line-height:1.04;font-weight:600;letter-spacing:-2px}
.znak{color:#a5aaad;font-size:28px;font-weight:500;margin-top:30px}
.dopisek{color:#d5d8da;font-size:46px;font-weight:500;margin-top:22px}
.obraz{flex:1;height:480px;border-left:6px solid KOLOR;overflow:hidden}
.obraz img{width:100%;height:100%;display:block}
.jasny{background:#f3f1ec;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:20px 28px;padding:24px}
.jasny img{width:auto;height:auto;mix-blend-mode:multiply}
.ciemny{background:#0b0d0f}
"""


def panel(projekt, katalog):
    baner = projekt['baner']
    zdjecia = [(katalog / z).as_uri() for z in baner['zdjecia']]
    if len(zdjecia) == 1:
        styl = f"object-fit:{baner.get('dopasowanie', 'cover')};object-position:{baner.get('polozenie', '50% 50%')}"
        return f'<div class="obraz ciemny"><img src="{zdjecia[0]}" style="{styl}"></div>'
    wysokosc = 205 if len(zdjecia) > 2 else 390
    kafelki = ''.join(f'<img src="{z}" style="max-width:365px;max-height:{wysokosc}px">' for z in zdjecia)
    return f'<div class="obraz jasny">{kafelki}</div>'


def stopka_projektu(projekt):
    """Angielski dopisek pod polską nazwą. Jest większy niż znak, bo na karcie profilu baner ma ćwierć szerokości."""
    dopisek = projekt['en'].get('dopisek')
    return f'<div class="dopisek">{dopisek}</div>' if dopisek else ZNAK


def strona(naglowek, tytul, stopka, obraz, kolor, czcionki):
    styl = STYL.replace('CZCIONKI', czcionki).replace('KOLOR', kolor)
    return (f'<meta charset="utf-8"><style>{styl}</style><div class="opis"><div class="dziedzina">{naglowek}</div>'
            f'<h1>{tytul}</h1>{stopka}</div>{obraz}')


def panel_profilu(projekty, profil):
    wybrane = [p for p in projekty if p['repo'] in ('GeneratorPudelek', 'Gwintownik', 'GeneratorAnten', 'BRC-Sequent32-Diagnostics')]
    kafelki = ''.join(f'<div style="overflow:hidden"><img src="{(profil / "grafiki/karty" / (p["repo"] + ".webp")).as_uri()}" '
                      'style="object-fit:cover;object-position:right"></div>' for p in wybrane)
    return f'<div class="obraz ciemny" style="display:grid;grid-template:240px 240px/1fr 1fr;gap:4px">{kafelki}</div>'


def zapisz(okno, html, robocza, *cele):
    from PIL import Image
    # Plik zamiast set_content, bo strona bez adresu nie wczyta zdjęć z dysku.
    robocza.write_text(html, encoding='utf-8')
    okno.goto(robocza.as_uri(), wait_until='load')
    okno.evaluate('document.fonts.ready')
    obraz = Image.open(io.BytesIO(okno.screenshot()))
    robocza.unlink()
    for cel in cele:
        cel.parent.mkdir(parents=True, exist_ok=True)
        obraz.save(cel, quality=88)


def zbuduj_banery(projekty, profil, katalog, kolory, napisy):
    from playwright.sync_api import sync_playwright
    czcionki = (profil / 'standard/czcionki').as_uri()
    robocza = profil / 'standard/_baner.html'
    with sync_playwright() as p:
        przegladarka = p.chromium.launch()
        okno = przegladarka.new_page(viewport={'width': SZEROKOSC, 'height': WYSOKOSC})
        for projekt in projekty:
            dziedzina = projekt['dziedzina']
            html = strona(napisy[dziedzina], projekt['nazwa'], stopka_projektu(projekt), panel(projekt, katalog), kolory[dziedzina], czcionki)
            zapisz(okno, html, robocza, katalog / projekt['repo'] / 'grafiki/naglowek.webp', profil / 'grafiki/karty' / f"{projekt['repo']}.webp")
        html = strona('FreeCAD · ESP32 · Radio', 'SQ2KRR', '<div class="znak">Pracownia techniczna</div>', panel_profilu(projekty, profil), '#f2953f', czcionki)
        zapisz(okno, html, robocza, profil / 'grafiki/naglowek.webp')
        przegladarka.close()
