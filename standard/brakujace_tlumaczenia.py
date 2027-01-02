"""Stan tłumaczeń na angielski, niemiecki, francuski i rosyjski. Użycie: brakujace_tlumaczenia.py <folder dodatku> [kolejne foldery]

Jeden folder: lista tekstów bez tłumaczenia, do uruchomienia przed każdym wydaniem. Kilka folderów: po jednym wierszu na dodatek.
"""
import ast
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

KODY = ("en", "de", "fr", "ru")
# Rysunek Techniczny ma własną funkcję `tr`, a reszta bierze `T` ze wspólnego modułu.
FUNKCJE = ("T", "Tn", "tr")


def teksty(plik):
    for wezel in ast.walk(ast.parse(plik.read_text(encoding="utf-8"))):
        if not isinstance(wezel, ast.Call) or getattr(wezel.func, "id", "") not in FUNKCJE or not wezel.args:
            continue
        argument = wezel.args[0]
        if isinstance(argument, ast.Constant) and isinstance(argument.value, str):
            yield wezel.lineno, argument.value


def katalogi(miejsce):
    """Brak całego pliku liczy się jak brak każdego zdania."""
    pliki = {kod: miejsce / f"{kod}.json" for kod in KODY}
    return {kod: json.loads(p.read_text(encoding="utf-8")) if p.exists() else {} for kod, p in pliki.items()}


def braki_json(folder, miejsce):
    znane = katalogi(miejsce)
    # Teksty składane w programie nie są wprost w wywołaniu T("…"), więc liczy się też to, co ma choć jeden język.
    wszystkie = {tekst: miejsce.name for wpisy in znane.values() for tekst in wpisy}
    for plik in sorted(folder.rglob("*.py")):
        wszystkie.update((tekst, f"{plik.relative_to(folder)}:{numer}") for numer, tekst in teksty(plik))
    for tekst, skad in wszystkie.items():
        yield from ((kod, f"{skad}: {tekst!r}") for kod in KODY if tekst not in znane[kod])


def braki_qt(folder, pliki):
    """Wzory Powierzchni trzymają zdania w plikach TS z Qt."""
    for kod in KODY:
        plik = next((p for p in pliki if p.stem.endswith(f"_{kod}")), None)
        if plik is None:
            yield kod, "brak pliku TS"
            continue
        for wpis in ET.parse(plik).iter("message"):
            if not (wpis.findtext("translation") or "").strip():
                yield kod, f"{plik.relative_to(folder)}: {wpis.findtext('source')!r}"


def braki(folder):
    """[(kod języka, opis braku)]"""
    angielski = next(folder.rglob("jezyki/en.json"), None)
    if angielski:
        return list(braki_json(folder, angielski.parent))
    pliki = sorted(folder.rglob("translations/*.ts"))
    return list(braki_qt(folder, pliki)) if pliki else [(kod, "brak katalogu tłumaczeń") for kod in KODY]


def podsumowanie(folder):
    ile = {kod: 0 for kod in KODY}
    for kod, _ in braki(folder):
        ile[kod] += 1
    return f"{folder.name:22}" + "  ".join(f"{kod}: {ile[kod] or 'komplet'}" for kod in KODY)


if __name__ == "__main__":
    foldery = [Path(f).resolve() for f in sys.argv[1:]]
    if len(foldery) != 1:
        print("\n".join(podsumowanie(f) for f in foldery) or __doc__)
        sys.exit(0)
    znalezione = braki(foldery[0])
    print("\n".join(f"{kod}  {opis}" for kod, opis in znalezione) or "Komplet tłumaczeń.")
    sys.exit(bool(znalezione))
