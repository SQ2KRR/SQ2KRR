# SPDX-License-Identifier: MIT
"""Buduje strony README i banery wszystkich projektów według KONSTYTUCJA.md.

Użycie, z katalogu, w którym repozytoria leżą obok siebie:
    python SQ2KRR/standard/zbuduj.py            strony README
    python SQ2KRR/standard/zbuduj.py --banery   strony i banery (wymaga playwright)
    python SQ2KRR/standard/zbuduj.py --sprawdz  kontrola bez zapisywania
"""
import argparse
import json
import re
import sys
from pathlib import Path

STANDARD = Path(__file__).resolve().parent
PROFIL = STANDARD.parent
KATALOG = PROFIL.parent
KONTO = 'https://github.com/SQ2KRR'
KONSTYTUCJA = f'{KONTO}/SQ2KRR/blob/main/KONSTYTUCJA.md'
PLIKI = {'pl': 'README.md', 'en': 'README.en.md', 'ru': 'README.ru.md'}
NAZWY_JEZYKOW = {'pl': 'Polski', 'en': 'English', 'ru': 'Русский'}
KOLORY = {'freecad': '#f2953f', 'elektronika': '#4bb8e6', 'radio': '#7fcb6d'}
NAPISY_BANERA = {'freecad': 'FreeCAD', 'elektronika': 'ESP32', 'radio': 'STM32'}

STANY = {
    'stabilna': {'pl': 'stabilna', 'en': 'stable', 'ru': 'стабильная'},
    'do_prob': {'pl': 'do prób', 'en': 'for testing', 'ru': 'для испытаний'},
    'rozwojowa': {'pl': 'rozwojowa', 'en': 'in development', 'ru': 'в разработке'},
    'zakonczona': {'pl': 'zakończona', 'en': 'completed', 'ru': 'завершён'},
}
TEKSTY = {
    'pl': {'wersja': 'Wersja', 'stan': 'Stan', 'wymaga': 'Wymagania', 'licencja': 'Licencja', 'pobierz': 'Pobierz wersję',
           'mozliwosci': 'Możliwości', 'instalacja': 'Instalacja', 'kroki': 'Pierwsze kroki', 'ograniczenia': 'Zanim użyjesz', 'dokumentacja': 'Dokumentacja',
           'szczegoly': 'Szczegółowy opis', 'jezyk_szczegolow': '', 'blad': 'Zgłoś błąd', 'inne': 'Wszystkie projekty', 'zasady': 'Zasady projektów',
           'warunki': 'Kod i dokumentacja projektu: [{0}](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.'},
    'en': {'wersja': 'Version', 'stan': 'Status', 'wymaga': 'Requires', 'licencja': 'Licence', 'pobierz': 'Download version',
           'mozliwosci': 'Features', 'instalacja': 'Installation', 'kroki': 'First steps', 'ograniczenia': 'Before you use it', 'dokumentacja': 'Documentation',
           'szczegoly': 'Detailed description', 'jezyk_szczegolow': ' (Polish)', 'blad': 'Report a problem', 'inne': 'All projects', 'zasady': 'Project standard (Polish)',
           'warunki': 'Project code and documentation: [{0}](LICENSE). Third-party libraries and materials keep their own licences.'},
    'ru': {'wersja': 'Версия', 'stan': 'Состояние', 'wymaga': 'Требования', 'licencja': 'Лицензия', 'pobierz': 'Скачать версию',
           'mozliwosci': 'Возможности', 'instalacja': 'Установка', 'kroki': 'Первые шаги', 'ograniczenia': 'Перед использованием', 'dokumentacja': 'Документация',
           'szczegoly': 'Подробное описание', 'jezyk_szczegolow': ' (на польском)', 'blad': 'Сообщить об ошибке', 'inne': 'Все проекты', 'zasady': 'Правила проектов (на польском)',
           'warunki': 'Код и документация проекта: [{0}](LICENSE). Библиотеки и материалы других авторов сохраняют свои лицензии.'},
}
DZIEDZINY = {
    'freecad': {'pl': 'Dodatki do FreeCAD', 'en': 'FreeCAD add-ons', 'ru': 'Дополнения для FreeCAD'},
    'elektronika': {'pl': 'Elektronika i diagnostyka LPG', 'en': 'Electronics and LPG diagnostics', 'ru': 'Электроника и диагностика ГБО'},
    'radio': {'pl': 'Radiotechnika', 'en': 'Radio', 'ru': 'Радиотехника'},
}


def wczytaj_projekty():
    projekty = []
    for plik in STANDARD.glob('projekty/*.json'):
        projekt = json.loads(plik.read_text(encoding='utf-8'))
        projekt['repo'] = plik.stem
        projekty.append(projekt)
    porzadek = list(DZIEDZINY)
    return sorted(projekty, key=lambda p: (porzadek.index(p['dziedzina']), p['kolejnosc']))


def przelacznik(jezyk):
    return ' · '.join(f'**{nazwa}**' if kod == jezyk else f'[{nazwa}]({PLIKI[kod]})' for kod, nazwa in NAZWY_JEZYKOW.items())


def lista(pozycje):
    return '\n'.join(f'- {p}' for p in pozycje)


def kroki(pozycje):
    return '\n'.join(f'{nr}. {p}' for nr, p in enumerate(pozycje, 1))


def galeria(projekt, tresc):
    # Tabela zamiast samych zdjęć, bo GitHub inaczej ustawia je w różnych szerokościach okna.
    zdjecia = ''.join(f'<td width="33%" align="center"><img src="{obraz}" alt="{podpis}"><br><sub>{podpis}</sub></td>\n'
                      for obraz, podpis in zip(projekt['obrazy'], tresc['podpisy']))
    return f'<table>\n<tr>\n{zdjecia}</tr>\n</table>'


def dokumenty(projekt, jezyk, t):
    kolumna = 1 + list(PLIKI).index(jezyk)
    pozycje = [f"[{d[kolumna]}]({d[0]})" for d in projekt['dokumenty']]
    pozycje.append(f"[{t['szczegoly']}{t['jezyk_szczegolow']}]({projekt['dokumentacja']}/OPIS_SZCZEGOLOWY.md)")
    pozycje.append(f"[{t['blad']}]({KONTO}/{projekt['repo']}/issues)")
    return lista(pozycje)


def strona_projektu(projekt, jezyk):
    t, tresc = TEKSTY[jezyk], projekt[jezyk]
    warunki = t['warunki'].format(projekt['licencja'])
    if 'niezaleznosc' in tresc:
        warunki += f"\n\n{tresc['niezaleznosc']}"
    return f"""<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/{projekt['repo']}.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="{projekt['nazwa']}"></p>

# {projekt['nazwa']} {projekt['wersja']}

{przelacznik(jezyk)}

**{tresc['haslo']}**

{tresc['opis']}

| {t['wersja']} | {t['stan']} | {t['wymaga']} | {t['licencja']} |
|:---:|:---:|:---:|:---:|
| {projekt['wersja']} | {STANY[projekt['stan']][jezyk]} | {projekt['wymaga']} | [{projekt['licencja']}](LICENSE) |

### [⬇ {t['pobierz']} {projekt['wersja']}]({projekt['pobierz']})

{galeria(projekt, tresc)}

## {t['mozliwosci']}

{lista(tresc['mozliwosci'])}

## {t['instalacja']}

{kroki(tresc['instalacja'])}

## {t['kroki']}

{kroki(tresc['kroki'])}

## {t['ograniczenia']}

{lista(tresc['ograniczenia'])}

## {t['dokumentacja']}

{dokumenty(projekt, jezyk, t)}

## {t['licencja']}

{warunki}

---

<p align="center"><a href="{KONTO}">{t['inne']}</a> · <a href="{KONSTYTUCJA}">{t['zasady']}</a></p>
"""


def karta(projekt, jezyk):
    adres = f"{KONTO}/{projekt['repo']}"
    if jezyk != 'pl':
        adres += f'/blob/main/{PLIKI[jezyk]}'
    return (f'<td width="50%" valign="top"><a href="{adres}"><img src="grafiki/karty/{projekt["repo"]}.webp" alt="{projekt["nazwa"]}"></a><br>'
            f'<strong><a href="{adres}">{projekt["nazwa"]}</a></strong> {projekt["wersja"]} · {STANY[projekt["stan"]][jezyk]}<br>'
            f'{projekt[jezyk]["haslo"]}</td>')


def tabela_kart(projekty, jezyk):
    karty = [karta(p, jezyk) for p in projekty]
    if len(karty) % 2:
        karty.append('<td width="50%"></td>')
    wiersze = '\n'.join(f'<tr>\n{karty[i]}\n{karty[i + 1]}\n</tr>' for i in range(0, len(karty), 2))
    return f'<table>\n{wiersze}\n</table>'


def projekt_wspolny(tresc):
    galeria_bs = f'{KONTO}/GeneratorPudelek/blob/main/grafiki/prototyp/bs/README.md'
    return (f"## {tresc['tytul']}\n\n{tresc['opis']}\n\n"
            f'<p align="center"><a href="{galeria_bs}"><img src="grafiki/stacja_bazowa.webp" width="100%" alt="{tresc["podpis"]}"></a></p>\n\n'
            f"[{tresc['odnosnik']}]({galeria_bs})")


def strona_profilu(projekty, jezyk):
    tresc = json.loads((STANDARD / 'profil.json').read_text(encoding='utf-8'))[jezyk]
    dzialy = '\n\n'.join(f"## {nazwy[jezyk]}\n\n{tabela_kart([p for p in projekty if p['dziedzina'] == kod], jezyk)}"
                         for kod, nazwy in DZIEDZINY.items())
    return f"""<!-- Ten plik tworzy standard/zbuduj.py. Zmieniaj dane w standard/profil.json i standard/projekty/. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="SQ2KRR"></p>

# {tresc['tytul']}

{przelacznik(jezyk)}

{tresc['opis']}

{dzialy}

{projekt_wspolny(tresc['wspolny'])}

## {tresc['zasady_tytul']}

{lista(tresc['zasady'])}

<sub>{tresc['ai']}</sub>
"""


def strony(projekty):
    wynik = {PROFIL / PLIKI[j]: strona_profilu(projekty, j) for j in PLIKI}
    for projekt in projekty:
        wynik |= {KATALOG / projekt['repo'] / PLIKI[j]: strona_projektu(projekt, j) for j in PLIKI}
    return wynik


def brakujace_odnosniki(plik, tresc):
    odnosniki = re.findall(r'\]\(([^)#]+)', tresc) + re.findall(r'(?:src|href)="([^"#]+)"', tresc)
    return [f'{plik}: brak {o}' for o in odnosniki if '://' not in o and not (plik.parent / o).exists()]


def niezgodna_wersja(projekt):
    # Część dodatków trzyma package.xml w podfolderze, dlatego szukamy też poziom niżej.
    katalog = KATALOG / projekt['repo']
    for plik in [*katalog.glob('package.xml'), *katalog.glob('*/package.xml')]:
        wersja = re.search(r'<version>([^<]+)</version>', plik.read_text(encoding='utf-8')).group(1)
        if wersja != projekt['wersja']:
            return [f"{projekt['repo']}: kod ma {wersja}, a strona {projekt['wersja']}"]
    return []


def sprawdz(projekty):
    bledy = [b for p in projekty for b in niezgodna_wersja(p)]
    for plik, tresc in strony(projekty).items():
        if not plik.exists() or plik.read_text(encoding='utf-8') != tresc:
            bledy.append(f'{plik}: strona nieaktualna, uruchom zbuduj.py')
        bledy += brakujace_odnosniki(plik, tresc)
    return bledy


def main():
    opcje = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    opcje.add_argument('--banery', action='store_true', help='zbuduj też banery')
    opcje.add_argument('--sprawdz', action='store_true', help='tylko sprawdź, bez zapisywania')
    wybor = opcje.parse_args()
    projekty = wczytaj_projekty()
    if wybor.banery and not wybor.sprawdz:
        # Import tutaj, bo playwright jest potrzebny tylko do banerów.
        from banery import zbuduj_banery
        zbuduj_banery(projekty, PROFIL, KATALOG, KOLORY, NAPISY_BANERA)
    if not wybor.sprawdz:
        for plik, tresc in strony(projekty).items():
            plik.write_text(tresc, encoding='utf-8')
    bledy = sprawdz(projekty)
    print('\n'.join(bledy) or f'W porządku: {len(projekty)} projektów, {len(PLIKI)} języki.')
    return 1 if bledy else 0


if __name__ == '__main__':
    sys.exit(main())
