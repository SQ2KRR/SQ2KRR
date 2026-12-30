# Zgłoszenie dodatków do oficjalnego spisu FreeCAD

Stan na 30.12.2026. Zgłoszenia wysyła właściciel konta, każde jako osobny wpis w [FreeCAD/Addons](https://github.com/FreeCAD/Addons/issues).

## Terminy

Repozytorium musi mieć co najmniej 30 dni. Wcześniejsze zgłoszenia są zamykane.

| Dodatek | Najwcześniej | Interfejs po angielsku |
|---|---|---|
| Wzory Powierzchni | 5 stycznia 2027 | tak |
| Rysunek Techniczny | 11 stycznia 2027 | tak |
| Gwintownik | 12 stycznia 2027 | tak |
| Generator Pudełek | 25 stycznia 2027 | tak |
| Generator Anten | 25 stycznia 2027 | tak |
| Modelarstwo | 27 stycznia 2027 | tak |
| Uszczelki | 27 stycznia 2027 | tak |
| Statywy | 27 stycznia 2027 | tak |

Zacznij od Wzorów Powierzchni i Rysunku Technicznego, bo ich termin mija najwcześniej. Wszystkie dodatki mają interfejs po angielsku.

## Przed pierwszym zgłoszeniem

1. **Adres do kontaktu.** W `package.xml` jest adres techniczny GitHub, który nie przyjmuje poczty. Recenzenci proszą o działający. Wpisz go w `KONTAKT` w `standard/zbuduj.py` i uruchom skrypt. Adres będzie publiczny.
2. **Prywatne zgłoszenia błędów bezpieczeństwa.** W każdym repozytorium: Settings → Security → Private vulnerability reporting → Enable. Bez tego nie zadziała przycisk opisany w `SECURITY.md`.
3. **Instalacja z menedżera.** Dodaj repozytorium w tabeli Custom repositories, zainstaluj i sprawdź na swoim komputerze.
4. **Otwarte zgłoszenia użytkowników.** Spis wymaga, żeby ktoś na nie odpowiadał.

## Kontrola

Oficjalny tester [Addon-Reports](https://github.com/FreeCAD/Addon-Reports) nie zgłasza błędów w `package.xml` żadnego z ośmiu dodatków. Każdy zainstalowano z zawartości repozytorium do czystego profilu FreeCAD 26.3 pod Linuksem i otwarto. Pozostają uwagi średnie, głównie o czytaniu XML w testach.

## Teksty zgłoszeń

Jeśli ktoś zapyta o udział AI, odpowiedz zgodnie z prawdą: kod powstawał z pomocą asystenta AI pod kierunkiem autora.

### Wzory Powierzchni

Tytuł: `Addon request: Wzory Powierzchni`

```
Addon name: Wzory Powierzchni
Repository: https://github.com/SQ2KRR/WzoryPowierzchni (branch: main)
Licence: MIT
Minimum FreeCAD: 1.0.0. Tested on 26.3 (Linux).
Dependencies: none required

Knurling, textures and 3D reliefs on model faces. Select faces and a pattern, and the add-on creates a printable relief. The source solid stays unchanged. It works offline. Formerly Surface Studio.
Interface in English, Polish and Russian; partly in 13 other languages.

Type: workbench, freecad/SurfaceStudio layout. sys.path is changed only to load the add-on's own engine and its worker process.
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Rysunek Techniczny

Tytuł: `Addon request: Rysunek Techniczny`

```
Addon name: Rysunek Techniczny
Repository: https://github.com/SQ2KRR/RysunekTechniczny (branch: main)
Licence: MIT, OFL-1.1
Minimum FreeCAD: 1.0.0. Tested on 26.3 (Linux).
Dependencies: numpy (on the allow-list)

From a 3D model to an editable engineering drawing. Select a solid and a style, and the add-on proposes views, sections and dimensions. You can then refine the drawing in TechDraw. It works offline. Formerly TechDraw Studio.
Interface in English, Polish and Russian.

Type: workbench in a subdirectory (legacy layout). Third-party fonts are under OFL-1.1 and declared in package.xml.
No network access in FreeCAD, no telemetry, no account. Three asset-preparation functions can download fonts; they are used only when a release is prepared.
The code was developed with the help of an AI assistant under the author's direction.
```

### Gwintownik

Tytuł: `Addon request: Gwintownik`

```
Addon name: Gwintownik
Repository: https://github.com/SQ2KRR/Gwintownik (branch: main)
Licence: MIT
Minimum FreeCAD: 26.3.0. Tested on 26.3 (Linux).
Dependencies: none required

Parametric threads in FreeCAD, including threads for 3D printing. Choose a thread from the catalogue and the add-on creates it as a new body or on a selected cylinder. It works offline. Formerly Thread Studio.
Interface in English, Polish and Russian.

Type: workbench (legacy layout). Module names are stored in saved documents, so they cannot be renamed.
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Generator Pudełek

Tytuł: `Addon request: Generator Pudełek`

```
Addon name: Generator Pudełek
Repository: https://github.com/SQ2KRR/GeneratorPudelek (branch: main)
Licence: MIT, OFL-1.1
Minimum FreeCAD: 1.1.0. Tested on 26.3 (Linux).
Dependencies: numpy (on the allow-list)

3D-printable electronics enclosures, designed around your boards. Choose your components and the add-on builds an enclosure with mounts, openings and seals. It works offline. Formerly Enclosure Studio.
Interface in English, Polish and Russian.

Type: workbench in a subdirectory (legacy layout). Bundled fonts are under OFL-1.1 and declared in package.xml.
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Generator Anten

Tytuł: `Addon request: Generator Anten`

```
Addon name: Generator Anten
Repository: https://github.com/SQ2KRR/GeneratorAnten (branch: main)
Licence: MIT
Minimum FreeCAD: 1.0.0. Tested on 26.3 (Linux).
Dependencies: numpy (on the allow-list)

Antenna design: dimensions, simulation and 3D-printable parts. Enter a frequency and antenna type. The add-on works out the dimensions and performance, then builds a model with its mounts. It works offline. Formerly Antenna Studio and QFH Studio.
Interface in English, Polish and Russian.

Type: workbench in a subdirectory (legacy layout). Module names are stored in saved documents, so they cannot be renamed.
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Modelarstwo

Tytuł: `Addon request: Modelarstwo`

```
Addon name: Modelarstwo
Repository: https://github.com/SQ2KRR/Modelarstwo (branch: main)
Licence: MIT
Minimum FreeCAD: 1.1.0. Tested on 26.3 (Linux).
Dependencies: none required

3D-printable vehicle and aircraft models, with parts and assembly instructions. Choose a model, size and printer to get printable parts, a shopping list and illustrated instructions. It works offline.
Interface in English, Polish and Russian.

Type: workbench (legacy layout).
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Uszczelki

Tytuł: `Addon request: Uszczelki`

```
Addon name: Uszczelki
Repository: https://github.com/SQ2KRR/Uszczelki (branch: main)
Licence: MIT
Minimum FreeCAD: 1.1.0. Tested on 26.3 (Linux).
Dependencies: none required

3D-printable TPU and TPE seals, matched to your measurements. Enter your caliper readings and the add-on selects the seal, groove and print settings. It works offline.
Interface in English, Polish and Russian.

Type: workbench (legacy layout).
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```

### Statywy

Tytuł: `Addon request: Statywy`

```
Addon name: Statywy
Repository: https://github.com/SQ2KRR/Statywy (branch: main)
Licence: MIT
Minimum FreeCAD: 1.1.0. Tested on 26.3 (Linux).
Dependencies: none required

Folding tripods, phone holders, booms and microphone housings for 3D printing. The tripod legs close into a cylinder and the parts print flat. The antenna mount has a G 1/2 thread. Every part can be edited on its own, and the booms, table clamp and holders share one joint on an M5 screw.
Interface in English, Polish and Russian.

Type: workbench (legacy layout).
No network access, no telemetry, no account.
The code was developed with the help of an AI assistant under the author's direction.
```
