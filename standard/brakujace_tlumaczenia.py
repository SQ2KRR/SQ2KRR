"""Teksty T("…") bez wpisu w katalogach en.json, de.json, fr.json i ru.json. Użycie: brakujace_tlumaczenia.py <folder dodatku>

Uruchom przed każdym wydaniem. Pusty wynik oznacza komplet tłumaczeń.
"""
import ast
import json
import sys
from pathlib import Path


def teksty(plik):
    for wezel in ast.walk(ast.parse(plik.read_text(encoding="utf-8"))):
        if not isinstance(wezel, ast.Call) or getattr(wezel.func, "id", "") not in ("T", "Tn") or not wezel.args:
            continue
        argument = wezel.args[0]
        if isinstance(argument, ast.Constant) and isinstance(argument.value, str):
            yield wezel.lineno, argument.value


KODY = ("en", "de", "fr", "ru")


def katalogi(folder):
    """Brak całego pliku liczy się jak brak każdego zdania."""
    miejsce = next(folder.rglob("jezyki/en.json")).parent
    pliki = {kod: miejsce / f"{kod}.json" for kod in KODY}
    return {kod: json.loads(p.read_text(encoding="utf-8")) if p.exists() else {} for kod, p in pliki.items()}


def braki(folder):
    znane = katalogi(folder)
    for plik in sorted(folder.rglob("*.py")):
        for numer, tekst in teksty(plik):
            kody = [kod for kod, wpisy in znane.items() if tekst not in wpisy]
            if kody:
                yield f"{plik.relative_to(folder)}:{numer} {','.join(kody)}: {tekst!r}"


if __name__ == "__main__":
    znalezione = list(braki(Path(sys.argv[1])))
    print("\n".join(znalezione) or "Komplet tłumaczeń.")
    sys.exit(bool(znalezione))
