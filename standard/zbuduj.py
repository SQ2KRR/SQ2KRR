# SPDX-License-Identifier: MIT
"""Buduje strony README i banery wszystkich projektów według KONSTYTUCJA.md.

Użycie, z katalogu, w którym repozytoria leżą obok siebie:
    python SQ2KRR/standard/zbuduj.py            strony README i pliki package.xml dodatków
    python SQ2KRR/standard/zbuduj.py --banery   strony i banery (wymaga playwright)
    python SQ2KRR/standard/zbuduj.py --sprawdz  kontrola bez zapisywania
"""
import argparse
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

STANDARD = Path(__file__).resolve().parent
PROFIL = STANDARD.parent
KATALOG = PROFIL.parent
KONTO = 'https://github.com/SQ2KRR'
KONSTYTUCJA = f'{KONTO}/SQ2KRR/blob/main/KONSTYTUCJA.md'
PLIKI = {'pl': 'README.md', 'en': 'README.en.md', 'de': 'README.de.md', 'fr': 'README.fr.md', 'ru': 'README.ru.md'}
# Kolejność nazw dokumentu w danych projektu, po ścieżce pliku. Niemiecki i francuski doszły później, więc są na końcu.
KOLUMNY = ('pl', 'en', 'ru', 'de', 'fr')
# Adres techniczny GitHub: nie ujawnia prywatnego, ale nie przyjmuje poczty. Zgłoszenia opisuje SECURITY.md.
KONTAKT = '45143725+SQ2KRR@users.noreply.github.com'
OPIEKUN = 'Stefan (SQ2KRR)'
NAZWY_JEZYKOW = {'pl': 'Polski', 'en': 'English', 'de': 'Deutsch', 'fr': 'Français', 'ru': 'Русский'}
KOLORY = {'freecad': '#f2953f', 'elektronika': '#4bb8e6', 'radio': '#7fcb6d'}
NAPISY_BANERA = {'freecad': 'FreeCAD', 'elektronika': 'ESP32', 'radio': 'STM32'}

STANY = {
    'stabilna': {'pl': 'stabilna', 'en': 'stable', 'de': 'stabil', 'fr': 'stable', 'ru': 'стабильная'},
    'do_prob': {'pl': 'do prób', 'en': 'for testing', 'de': 'zum Testen', 'fr': 'pour essais', 'ru': 'для испытаний'},
    'rozwojowa': {'pl': 'rozwojowa', 'en': 'in development', 'de': 'in Entwicklung', 'fr': 'en développement', 'ru': 'в разработке'},
    'zakonczona': {'pl': 'zakończona', 'en': 'completed', 'de': 'abgeschlossen', 'fr': 'terminé', 'ru': 'завершён'},
}
TEKSTY = {
    'pl': {'wersja': 'Wersja', 'stan': 'Stan', 'wymaga': 'Wymagania', 'licencja': 'Licencja', 'pobierz': 'Pobierz wersję',
           'z_menedzera': '**Z menedżera dodatków FreeCAD.** Usuń z katalogu `Mod` kopię zainstalowaną ręcznie. W ustawieniach menedżera, w tabeli **Custom repositories**, dodaj adres `{0}` i gałąź `main`. Potem znajdź dodatek na liście i zainstaluj go.', 'z_paczki': '**Ręcznie z paczki:**',
           'mozliwosci': 'Możliwości', 'instalacja': 'Instalacja', 'kroki': 'Pierwsze kroki', 'ograniczenia': 'Zanim użyjesz', 'dokumentacja': 'Dokumentacja',
           'szczegoly': 'Szczegółowy opis', 'jezyk_szczegolow': '', 'blad': 'Zgłoś błąd', 'inne': 'Wszystkie projekty', 'zasady': 'Zasady projektów',
           'warunki': 'Kod i dokumentacja projektu: [{0}](LICENSE). Biblioteki i materiały innych autorów zachowują własne licencje.'},
    'en': {'wersja': 'Version', 'stan': 'Status', 'wymaga': 'Requires', 'licencja': 'Licence', 'pobierz': 'Download version',
           'z_menedzera': '**From the FreeCAD Addon Manager.** Remove any copy you installed by hand from the `Mod` folder. In the manager settings, under **Custom repositories**, add `{0}` with the branch `main`. Then find the add-on in the list and install it.', 'z_paczki': '**By hand from the package:**',
           'mozliwosci': 'Features', 'instalacja': 'Installation', 'kroki': 'First steps', 'ograniczenia': 'Before you use it', 'dokumentacja': 'Documentation',
           'szczegoly': 'Detailed description', 'jezyk_szczegolow': ' (Polish)', 'blad': 'Report a problem', 'inne': 'All projects', 'zasady': 'Project standard (Polish)',
           'warunki': 'Project code and documentation: [{0}](LICENSE). Third-party libraries and materials keep their own licences.'},
    'de': {'wersja': 'Version', 'stan': 'Stand', 'wymaga': 'Voraussetzungen', 'licencja': 'Lizenz', 'pobierz': 'Herunterladen: Version',
           'z_menedzera': '**Über den Addon-Manager von FreeCAD.** Entferne eine von Hand installierte Kopie aus dem Ordner `Mod`. Trage in den Einstellungen des Managers unter **Custom repositories** die Adresse `{0}` und den Branch `main` ein. Suche dann das Add-on in der Liste und installiere es.', 'z_paczki': '**Von Hand aus dem Paket:**',
           'mozliwosci': 'Funktionen', 'instalacja': 'Installation', 'kroki': 'Erste Schritte', 'ograniczenia': 'Vor der Verwendung', 'dokumentacja': 'Dokumentation',
           'szczegoly': 'Ausführliche Beschreibung', 'jezyk_szczegolow': ' (Polnisch)', 'blad': 'Fehler melden', 'inne': 'Alle Projekte', 'zasady': 'Projektstandard (Polnisch)',
           'warunki': 'Code und Dokumentation des Projekts: [{0}](LICENSE). Bibliotheken und Materialien anderer Urheber behalten ihre eigenen Lizenzen.'},
    'fr': {'wersja': 'Version', 'stan': 'État', 'wymaga': 'Prérequis', 'licencja': 'Licence', 'pobierz': 'Télécharger la version',
           'z_menedzera': '**Depuis le gestionnaire d\'extensions de FreeCAD.** Supprimez du dossier `Mod` toute copie installée à la main. Dans les réglages du gestionnaire, sous **Custom repositories**, ajoutez l\'adresse `{0}` et la branche `main`. Trouvez ensuite l\'extension dans la liste et installez-la.', 'z_paczki': '**À la main depuis le paquet :**',
           'mozliwosci': 'Fonctions', 'instalacja': 'Installation', 'kroki': 'Premiers pas', 'ograniczenia': "Avant l'utilisation", 'dokumentacja': 'Documentation',
           'szczegoly': 'Description détaillée', 'jezyk_szczegolow': ' (en polonais)', 'blad': 'Signaler un problème', 'inne': 'Tous les projets', 'zasady': 'Norme des projets (en polonais)',
           'warunki': "Code et documentation du projet : [{0}](LICENSE). Les bibliothèques et éléments d'autres auteurs gardent leurs propres licences."},
    'ru': {'wersja': 'Версия', 'stan': 'Состояние', 'wymaga': 'Требования', 'licencja': 'Лицензия', 'pobierz': 'Скачать версию',
           'z_menedzera': '**Через менеджер дополнений FreeCAD.** Удалите из папки `Mod` копию, установленную вручную. В настройках менеджера, в таблице **Custom repositories**, добавьте адрес `{0}` и ветку `main`. Затем найдите дополнение в списке и установите его.', 'z_paczki': '**Вручную из пакета:**',
           'mozliwosci': 'Возможности', 'instalacja': 'Установка', 'kroki': 'Первые шаги', 'ograniczenia': 'Перед использованием', 'dokumentacja': 'Документация',
           'szczegoly': 'Подробное описание', 'jezyk_szczegolow': ' (на польском)', 'blad': 'Сообщить об ошибке', 'inne': 'Все проекты', 'zasady': 'Правила проектов (на польском)',
           'warunki': 'Код и документация проекта: [{0}](LICENSE). Библиотеки и материалы других авторов сохраняют свои лицензии.'},
}
DZIEDZINY = {
    'freecad': {'pl': 'Dodatki do FreeCAD', 'en': 'FreeCAD add-ons', 'de': 'FreeCAD-Add-ons', 'fr': 'Extensions FreeCAD', 'ru': 'Дополнения для FreeCAD'},
    'elektronika': {'pl': 'Elektronika i diagnostyka LPG', 'en': 'Electronics and LPG diagnostics', 'de': 'Elektronik und LPG-Diagnose', 'fr': 'Électronique et diagnostic GPL', 'ru': 'Электроника и диагностика ГБО'},
    'radio': {'pl': 'Radiotechnika', 'en': 'Radio', 'de': 'Funktechnik', 'fr': 'Radio', 'ru': 'Радиотехника'},
}


def wczytaj_projekty():
    projekty = []
    for plik in STANDARD.glob('projekty/*.json'):
        projekt = json.loads(plik.read_text(encoding='utf-8'))
        projekt['repo'] = plik.stem
        projekty.append(projekt)
    porzadek = list(DZIEDZINY)
    return sorted(projekty, key=lambda p: (porzadek.index(p['dziedzina']), p['kolejnosc']))


def brakujace_jezyki(projekt):
    """Pół strony po niemiecku, a pół po angielsku byłoby gorsze niż jasny komunikat, czego brakuje w danych."""
    braki = [f'{j}: brak treści' for j in PLIKI if j not in projekt]
    for j in PLIKI:
        braki += [f'{j}: inna liczba pozycji w „{k}”' for k, v in projekt['pl'].items()
                  if isinstance(v, list) and len(projekt.get(j, {}).get(k, ())) < len(v)]
    braki += [f'dokumenty: brak nazwy w pięciu językach dla {d[0]}' for d in projekt['dokumenty'] if len(d) != 1 + len(KOLUMNY)]
    return [f"projekty/{projekt['repo']}.json, {b}" for b in braki]


def nazwa_na_stronie(projekt, jezyk):
    """Polska nazwa z wyjaśnieniem w nawiasie. Na polskiej stronie jest angielskie, bo ona otwiera się każdemu jako pierwsza."""
    dopisek = projekt[jezyk].get('dopisek') or projekt['en'].get('dopisek')
    return f"{projekt['nazwa']} ({dopisek})" if dopisek else projekt['nazwa']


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
    tabela = f'<table>\n<tr>\n{zdjecia}</tr>\n</table>'
    plansze = list(zip(projekt.get('nowe_plansze', []), tresc.get('podpisy_nowych_plansz', [])))
    if projekt.get('plansza'):
        plansze.append((projekt['plansza'], tresc['podpis_planszy']))
    for obraz, podpis in plansze:
        tabela += (f'\n\n<p align="center"><img src="{obraz}" width="100%" alt="{podpis}"><br>'
                   f'<sub>{podpis}</sub></p>')
    return tabela


def dokumenty(projekt, jezyk, t):
    kolumna = 1 + KOLUMNY.index(jezyk)
    pozycje = [f"[{d[kolumna]}]({d[0]})" for d in projekt['dokumenty']]
    pozycje.append(f"[{t['szczegoly']}{t['jezyk_szczegolow']}]({projekt['dokumentacja']}/OPIS_SZCZEGOLOWY.md)")
    pozycje.append(f"[{t['blad']}]({KONTO}/{projekt['repo']}/issues)")
    return lista(pozycje)


def instalacja(projekt, tresc, t):
    recznie = kroki(tresc['instalacja'])
    if 'dodatek' not in projekt:
        return recznie
    return f"{t['z_menedzera'].format(KONTO + '/' + projekt['repo'])}\n\n{t['z_paczki']}\n\n{recznie}"


def manifest(projekt, w_podfolderze):
    """package.xml dla menedżera dodatków FreeCAD.

    Leży w katalogu głównym repozytorium, bo tylko tam szuka go menedżer. Gdy kod
    jest w podfolderze, drugi egzemplarz trafia do niego razem z ręczną paczką.
    """
    d = projekt['dodatek']
    adres = f"{KONTO}/{projekt['repo']}"
    przed = '' if w_podfolderze or not d['folder'] else d['folder'] + '/'
    podfolder = './' if w_podfolderze or not d['folder'] else d['folder']
    licencje = ''.join(f'  <license file="{przed if plik != "LICENSE" else ""}{plik}">{nazwa}</license>\n' for nazwa, plik in d['licencje'])
    zaleznosci = ''.join(f'  <depend type="python">{escape(pakiet)}</depend>\n' for pakiet in d.get('pakiety', []))
    tagi = ''.join(f'  <tag>{escape(tag)}</tag>\n' for tag in d['tagi'])
    nazwa = escape(projekt['nazwa'])
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/{projekt['repo']}.json. -->
<package format="1" xmlns="https://wiki.freecad.org/Package_Metadata">
  <name>{nazwa}</name>
  <description>{escape(projekt['en']['dopisek'])}. {escape(projekt['en']['haslo'])} {escape(projekt['en']['opis'])} {escape(d['jezyk'])}</description>
  <version>{projekt['wersja']}.0</version>
  <date>{d['data']}</date>
  <maintainer email="{KONTAKT}">{OPIEKUN}</maintainer>
  <author>{OPIEKUN}</author>
{licencje}  <url type="repository" branch="main">{adres}</url>
  <url type="readme">https://raw.githubusercontent.com/SQ2KRR/{projekt['repo']}/main/README.en.md</url>
  <url type="bugtracker">{adres}/issues</url>
  <icon>{przed}{d['ikona']}</icon>
  <freecadmin>{d['freecad']}</freecadmin>
{zaleznosci}{tagi}  <content>
    <workbench>
      <name>{nazwa}</name>
      <classname>{d['klasa']}</classname>
      <subdirectory>{podfolder}</subdirectory>
    </workbench>
  </content>
</package>
"""


def manifesty(projekty):
    wynik = {}
    for projekt in projekty:
        if 'dodatek' in projekt:
            repo, folder = KATALOG / projekt['repo'], projekt['dodatek']['folder']
            wynik[repo / 'package.xml'] = manifest(projekt, False)
            if folder and 'freecad/' not in folder:
                wynik[repo / folder / 'package.xml'] = manifest(projekt, True)
    return wynik


def strona_projektu(projekt, jezyk):
    t, tresc = TEKSTY[jezyk], projekt[jezyk]
    warunki = t['warunki'].format(projekt['licencja'])
    if 'niezaleznosc' in tresc:
        warunki += f"\n\n{tresc['niezaleznosc']}"
    return f"""<!-- Ten plik tworzy SQ2KRR/standard/zbuduj.py. Zmieniaj dane w SQ2KRR/standard/projekty/{projekt['repo']}.json. -->
<p align="center"><img src="grafiki/naglowek.webp" width="100%" alt="{projekt['nazwa']}"></p>

# {nazwa_na_stronie(projekt, jezyk)} {projekt['wersja']}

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

{instalacja(projekt, tresc, t)}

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
            f'<strong><a href="{adres}">{nazwa_na_stronie(projekt, jezyk)}</a></strong> {projekt["wersja"]} · {STANY[projekt["stan"]][jezyk]}<br>'
            f'{projekt[jezyk]["haslo"]}</td>')


def tabela_kart(projekty, jezyk):
    karty = [karta(p, jezyk) for p in projekty]
    if len(karty) % 2:
        karty.append('<td width="50%"></td>')
    wiersze = '\n'.join(f'<tr>\n{karty[i]}\n{karty[i + 1]}\n</tr>' for i in range(0, len(karty), 2))
    return f'<table>\n{wiersze}\n</table>'


def projekt_wspolny(tresc):
    galeria_bs = f'{KONTO}/GeneratorPudelek/blob/main/grafiki/prototyp/bs/README.md'
    return (f"## {tresc['tytul']}\n\n"
            f'<p align="center"><img src="grafiki/trawiator_wroce_po_trawe.webp" width="100%" alt="{tresc["podpis_plakatu"]}"></p>\n\n'
            f"{tresc['opis']}\n\n"
            f'<p align="center"><img src="grafiki/trawiator_ea_qfh_statyw.webp" width="100%" alt="{tresc["podpis_ea"]}"></p>\n\n'
            f'<p align="center"><a href="{galeria_bs}"><img src="grafiki/stacja_bazowa.webp" width="100%" alt="{tresc["podpis"]}"></a></p>\n\n'
            f"[{tresc['odnosnik']}]({galeria_bs})")


def strona_profilu(projekty, jezyk):
    profil = json.loads((STANDARD / 'profil.json').read_text(encoding='utf-8'))
    tresc = profil[jezyk]
    # Te projekty utrzymują własne README i banery. Pełny wpis ma pierwszeństwo.
    znane = {p['repo'] for p in projekty}
    projekty = [p for p in profil.get('karty_zewnetrzne', []) if p['repo'] not in znane] + list(projekty)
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
    return wynik | manifesty(projekty)


def brakujace_odnosniki(plik, tresc):
    odnosniki = re.findall(r'\]\(([^)#]+)', tresc) + re.findall(r'(?:src|href)="([^"#]+)"', tresc)
    return [f'{plik}: brak {o}' for o in odnosniki if '://' not in o and not (plik.parent / o).exists()]


def brak_plikow_dodatku(projekt):
    if 'dodatek' not in projekt:
        return []
    d, katalog = projekt['dodatek'], KATALOG / projekt['repo']
    potrzebne = [katalog / d['folder'] / d['ikona'], *(katalog / (d['folder'] if p != 'LICENSE' else '') / p for _, p in d['licencje'])]
    return [f'{plik}: brak pliku podanego w package.xml' for plik in potrzebne if not plik.exists()]


def sprawdz(projekty):
    bledy = [b for p in projekty for b in brak_plikow_dodatku(p)]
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
    braki = [b for p in projekty for b in brakujace_jezyki(p)]
    if braki:
        print('\n'.join(braki))
        return 1
    if wybor.banery and not wybor.sprawdz:
        # Import tutaj, bo playwright jest potrzebny tylko do banerów.
        from banery import zbuduj_banery
        zbuduj_banery(projekty, PROFIL, KATALOG, KOLORY, NAPISY_BANERA)
    if not wybor.sprawdz:
        for plik, tresc in strony(projekty).items():
            plik.write_text(tresc, encoding='utf-8')
    bledy = sprawdz(projekty)
    print('\n'.join(bledy) or f'W porządku: {len(projekty)} projektów, {len(PLIKI)} języków.')
    return 1 if bledy else 0


if __name__ == '__main__':
    sys.exit(main())
