# SPDX-License-Identifier: MIT
"""Kopiuje wspólne moduły języka, wyglądu, panelu i dokumentacji do dodatków leżących obok tego repozytorium.

    python3 standard/skopiuj_wspolne.py            # zapisz kopie
    python3 standard/skopiuj_wspolne.py --sprawdz  # tylko pokaż, które kopie są nieaktualne

Kopie, a nie wspólna biblioteka: każdy dodatek ma działać po zainstalowaniu bez pozostałych.
"""
import json
import sys
from pathlib import Path

STANDARD = Path(__file__).resolve().parent
PROJEKTY = STANDARD.parents[1]
# Dodatek: (folder modułów, plik języka, plik wyglądu, plik elementów panelu, plik dokumentacji modelu).
# Pliki obok siebie w Mod mają przedrostek dodatku, bo FreeCAD widzi je razem.
DODATKI = {
    "Statywy": ("Statywy", "stw_jezyk", "stw_wyglad", "stw_panel_wspolny", "stw_dokumentacja_wspolna"),
    "Uszczelki": ("Uszczelki/uszczelki", "jezyk", "wyglad", "panel_wspolny", "dokumentacja_wspolna"),
    "Gwintownik": ("Gwintownik", "threadstudio_jezyk", "threadstudio_wyglad", "threadstudio_panel_wspolny", "threadstudio_dokumentacja_wspolna"),
    "Modelarstwo": ("Modelarstwo/modelarstwo", "jezyk", "wyglad", "panel_wspolny", "dokumentacja_wspolna"),
    "GeneratorPudelek": ("GeneratorPudelek/GeneratorPudelek/enclosure_studio", "jezyk", "wyglad", "panel_wspolny", "dokumentacja_wspolna"),
    "GeneratorAnten": ("GeneratorAnten/QFHStudio/qfh_studio", "jezyk", "wyglad", "panel_wspolny", "dokumentacja_wspolna"),
    "AkuZlacza": ("AkuZlacza/akuzlacza", "jezyk", "wyglad", "panel", "dokumentacja"),
    # Te dwa dodatki mają własne katalogi tłumaczeń, a ze wspólnego modułu biorą wybór języka i przycisk.
    # Rysunek Techniczny sam jest narzędziem do dokumentacji, więc modułu dokumentacji modelu nie dostaje.
    "RysunekTechniczny": ("RysunekTechniczny/RysunekTechniczny", "rt_jezyk_wspolny", "rt_wyglad_okna", "rt_panel_wspolny", None),
    "WzoryPowierzchni": ("WzoryPowierzchni/freecad/SurfaceStudio", "jezyk_wspolny", "wyglad_okna", "panel_wspolny", "dokumentacja_wspolna"),
    "SzablonyMalarskie": ("SzablonyMalarskie", "sm_jezyk", "sm_wyglad", "sm_panel_wspolny", "sm_dokumentacja_wspolna"),
}
# Co każdy wspólny moduł bierze z modułu wyglądu dodatku.
Z_WYGLADU = {"panel": "WLASNE, _ustawienia, barwy, zmiana", "dokumentacja": "glowny, ubierz"}

WZOR_DOPISKOW = '{"en": "@DOPISEK_EN@", "ru": "@DOPISEK_RU@"}'


def dane_projektu(dodatek):
    """Nazwa pokazywana ludziom i obce dopiski do niej leżą w danych projektu, bo te same są na stronie i w programie."""
    projekt = json.loads((STANDARD / "projekty" / f"{dodatek}.json").read_text(encoding="utf-8"))
    # Strony są po polsku, angielsku i rosyjsku, ale program może mieć też niemiecki i francuski.
    return projekt["nazwa"], {kod: projekt[kod]["dopisek"] for kod in ("en", "de", "fr", "ru") if kod in projekt}


def kopie():
    """[(plik docelowy, treść)] dla wszystkich dodatków."""
    wzory = {n: (STANDARD / f"{n}_wzor.py").read_text(encoding="utf-8") for n in ("jezyk", "wyglad", "panel", "dokumentacja")}
    for dodatek, (folder, plik_jezyka, plik_wygladu, plik_panelu, plik_dokumentacji) in DODATKI.items():
        folder = PROJEKTY / folder
        kropka = "." if (folder / "__init__.py").exists() else ""
        nazwa_dodatku, dopiski = dane_projektu(dodatek)
        yield folder / f"{plik_jezyka}.py", wzory["jezyk"].replace("@DODATEK@", dodatek).replace(WZOR_DOPISKOW, json.dumps(dopiski, ensure_ascii=False))
        yield folder / f"{plik_wygladu}.py", (wzory["wyglad"].replace("@DODATEK@", dodatek)
                                               .replace("@IMPORT_JEZYKA@", f"from {kropka}{plik_jezyka} import jezyk, przycisk_jezyka"))
        for nazwa, plik in (("panel", plik_panelu), ("dokumentacja", plik_dokumentacji)):
            if plik:
                yield folder / f"{plik}.py", (wzory[nazwa].replace("@DODATEK@", dodatek).replace("@NAZWA_DODATKU@", nazwa_dodatku)
                                              .replace("@IMPORT_JEZYKA@", f"from {kropka}{plik_jezyka} import jezyk")
                                              .replace("@IMPORT_WYGLADU@", f"from {kropka}{plik_wygladu} import {Z_WYGLADU[nazwa]}"))


def nieaktualne():
    for plik, tresc in kopie():
        if plik.parent.is_dir() and (not plik.exists() or plik.read_text(encoding="utf-8") != tresc):
            yield plik, tresc


if __name__ == "__main__":
    do_zapisu = list(nieaktualne())
    for plik, tresc in do_zapisu:
        print(plik.relative_to(PROJEKTY))
        if "--sprawdz" not in sys.argv:
            plik.write_text(tresc, encoding="utf-8")
    print("Kopie są aktualne." if not do_zapisu else f"Plików: {len(do_zapisu)}")
    sys.exit(bool(do_zapisu) and "--sprawdz" in sys.argv)
