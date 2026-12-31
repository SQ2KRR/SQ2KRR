# SPDX-License-Identifier: MIT
"""Kopiuje wspólny moduł języka do dodatków leżących obok tego repozytorium.

    python3 standard/skopiuj_jezyk.py            # zapisz kopie
    python3 standard/skopiuj_jezyk.py --sprawdz  # tylko pokaż, które kopie są nieaktualne
"""
import sys
from pathlib import Path

WZOR = Path(__file__).with_name("jezyk_wzor.py")
PROJEKTY = Path(__file__).resolve().parents[2]
KOPIE = {
    "Statywy": "Statywy/stw_jezyk.py",
    "Uszczelki": "Uszczelki/uszczelki/jezyk.py",
    "Gwintownik": "Gwintownik/threadstudio_jezyk.py",
    "Modelarstwo": "Modelarstwo/modelarstwo/jezyk.py",
    "GeneratorPudelek": "GeneratorPudelek/GeneratorPudelek/enclosure_studio/jezyk.py",
    "GeneratorAnten": "GeneratorAnten/QFHStudio/qfh_studio/jezyk.py",
    # Te dwa dodatki mają własne katalogi tłumaczeń, a ze wspólnego modułu biorą wybór języka i przycisk.
    "RysunekTechniczny": "RysunekTechniczny/RysunekTechniczny/rt_jezyk_wspolny.py",
    "WzoryPowierzchni": "WzoryPowierzchni/freecad/SurfaceStudio/jezyk_wspolny.py",
}


def nieaktualne():
    wzor = WZOR.read_text(encoding="utf-8")
    for dodatek, sciezka in KOPIE.items():
        plik, tresc = PROJEKTY / sciezka, wzor.replace("@DODATEK@", dodatek)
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
