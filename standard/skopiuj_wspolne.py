# SPDX-License-Identifier: MIT
"""Kopiuje wspólne moduły języka i wyglądu do dodatków leżących obok tego repozytorium.

    python3 standard/skopiuj_wspolne.py            # zapisz kopie
    python3 standard/skopiuj_wspolne.py --sprawdz  # tylko pokaż, które kopie są nieaktualne

Kopie, a nie wspólna biblioteka: każdy dodatek ma działać po zainstalowaniu bez pozostałych.
"""
import json
import sys
from pathlib import Path

STANDARD = Path(__file__).resolve().parent
PROJEKTY = STANDARD.parents[1]
# Dodatek: (folder modułów, plik języka, plik wyglądu). Pliki obok siebie w Mod mają przedrostek dodatku, bo FreeCAD widzi je razem.
DODATKI = {
    "Statywy": ("Statywy", "stw_jezyk", "stw_wyglad"),
    "Uszczelki": ("Uszczelki/uszczelki", "jezyk", "wyglad"),
    "Gwintownik": ("Gwintownik", "threadstudio_jezyk", "threadstudio_wyglad"),
    "Modelarstwo": ("Modelarstwo/modelarstwo", "jezyk", "wyglad"),
    "GeneratorPudelek": ("GeneratorPudelek/GeneratorPudelek/enclosure_studio", "jezyk", "wyglad"),
    "GeneratorAnten": ("GeneratorAnten/QFHStudio/qfh_studio", "jezyk", "wyglad"),
    # Te dwa dodatki mają własne katalogi tłumaczeń, a ze wspólnego modułu biorą wybór języka i przycisk.
    "RysunekTechniczny": ("RysunekTechniczny/RysunekTechniczny", "rt_jezyk_wspolny", "rt_wyglad_okna"),
    "WzoryPowierzchni": ("WzoryPowierzchni/freecad/SurfaceStudio", "jezyk_wspolny", "wyglad_okna"),
}


def dopiski(dodatek):
    """Obce dopiski do nazwy leżą w danych projektu, bo te same są na stronie i w programie."""
    projekt = json.loads((STANDARD / "projekty" / f"{dodatek}.json").read_text(encoding="utf-8"))
    return projekt["en"]["dopisek"], projekt["ru"]["dopisek"]


def kopie():
    """[(plik docelowy, treść)] dla wszystkich dodatków."""
    jezyk, wyglad = ((STANDARD / f"{n}_wzor.py").read_text(encoding="utf-8") for n in ("jezyk", "wyglad"))
    for dodatek, (folder, plik_jezyka, plik_wygladu) in DODATKI.items():
        folder = PROJEKTY / folder
        kropka = "." if (folder / "__init__.py").exists() else ""
        wczytanie = f"from {kropka}{plik_jezyka} import jezyk, przycisk_jezyka"
        en, ru = dopiski(dodatek)
        yield folder / f"{plik_jezyka}.py", jezyk.replace("@DODATEK@", dodatek).replace("@DOPISEK_EN@", en).replace("@DOPISEK_RU@", ru)
        yield folder / f"{plik_wygladu}.py", wyglad.replace("@DODATEK@", dodatek).replace("@IMPORT_JEZYKA@", wczytanie)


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
