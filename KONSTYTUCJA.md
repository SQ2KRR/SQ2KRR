# Konstytucja projektów SQ2KRR

Wspólne zasady dla wszystkich repozytoriów, ludzi i narzędzi AI, które nad nimi pracują. Gdy opis w repozytorium mówi co innego, pierwszeństwo ma ten dokument. Zasady bezpieczeństwa i techniczne konkretnego projektu obowiązują dodatkowo.

## 1. Prawda

1. Strona opisuje to, co istnieje. Plan nazywa się planem, a prototyp prototypem.
2. Test programu, próba w działającym FreeCAD, wydruk i pomiar to cztery różne rzeczy. Piszemy, którą wykonano.
3. Ostrzeżenia o bezpieczeństwie są na głównej stronie, w każdym języku. Nie skraca się ich kosztem sensu.
4. Zdjęcie jest podpisane. Model CAD, wizualizacja i zdjęcie z wcześniejszej wersji są tak nazwane.

## 2. Nazwy

1. Projekt ma jedną nazwę, tę samą na stronie, w programie, w paczce i w wydaniu.
2. Nowe dodatki do FreeCAD mają polską nazwę, która mówi, co dodatek robi.
3. Po zmianie nazwy stara pojawia się raz w opisie: „Dawniej …”.
4. Wewnętrznych nazw folderów i klas nie zmienia się, jeśli przestałyby się przez to otwierać zapisane projekty.
5. Polskiej nazwy dodatku nie tłumaczymy. W innym języku dostaje w nawiasie dopisek, co dodatek robi: „Gwintownik (Threads)”. Dopisek jest na liście środowisk, w menu i na stronie. Na polskiej stronie w GitHub też jest angielski dopisek, bo ona otwiera się każdemu jako pierwsza. Tekst leży w polu `dopisek` w `standard/projekty/<repozytorium>.json`.

## 3. Wersje

1. Numer ma postać **X.Y**, na przykład 3.1. Oznaczenie w Git to `v3.1`.
2. **X** rośnie, gdy dochodzi duża funkcja, zmienia się sposób obsługi albo starsza wersja nie otworzy nowych plików.
3. **Y** rośnie przy każdej innej zmianie. Po X.9 jest następny numer główny.
4. Każda wydana paczka ma nowy numer, a numer jest w nazwie pliku: `Nazwa-3.1.zip`.
5. Wydanych paczek się nie podmienia.
6. Plik `package.xml` dodatku ma numer X.Y.0, bo menedżer dodatków FreeCAD wymaga trzech liczb. Nigdzie indziej nie dopisujemy zera.
7. Projekty z numerem X.Y.Z przechodzą na X.Y przy następnym wydaniu. Starych numerów nie zmieniamy.

## 4. Stan projektu

| Stan | Znaczenie |
|---|---|
| stabilna | Autor używa jej na co dzień i nie zna błędów, które przeszkadzają w pracy |
| do prób | Funkcje są gotowe, ale brakuje wydruków, pomiarów albo testów |
| rozwojowa | Funkcje i pliki mogą się jeszcze zmienić |
| zakończona | Cel osiągnięty, bez planów dalszych prac |

## 5. Języki

1. Strona projektu jest po polsku (`README.md`), angielsku (`README.en.md`), niemiecku (`README.de.md`), francusku (`README.fr.md`) i rosyjsku (`README.ru.md`). Tak samo strona profilu.
2. Wszystkie pięć ma tę samą treść i zmienia się razem. Gdy program nie ma jeszcze niemieckiego albo francuskiego, strona w tym języku mówi o tym w dziale „Zanim użyjesz” i podaje angielskie nazwy przycisków.
3. Dokumentacja szczegółowa może być tylko po polsku. Odnośnik mówi wtedy, w jakim jest języku.
4. Program ma interfejs w pięciu językach: polskim, angielskim, niemieckim, francuskim i rosyjskim. Niemiecki i francuski dochodzą od stycznia 2027, bo użytkownicy z tych krajów są bardzo aktywni na forum FreeCAD. Musi je mieć każda kolejna wersja, także dodatku, który jest już w budowie. Program bierze język z systemu albo z FreeCAD, a użytkownik może wybrać inny. Gdy brakuje tłumaczenia, pokazuje angielski, a dla brakującego zdania polski oryginał.
5. Język wybiera się przyciskiem z flagą w nagłówku panelu (`przycisk_jezyka`) albo w menu **Język / Language**. Do wyboru są Auto (jak FreeCAD) i wszystkie pięć języków. Przycisk wygląda tak samo we wszystkich dodatkach.
6. Wybór jest wspólny dla wszystkich dodatków SQ2KRR. Po zmianie program proponuje ponowne uruchomienie FreeCAD, bo dopiero wtedy cały interfejs, razem z menu i opisami właściwości, jest w nowym języku. Nie zostawiamy interfejsu w dwóch językach naraz.
7. Tłumaczymy tylko to, co widać. Nazwy opcji i właściwości zapisane w projekcie zostają po polsku, żeby plik otwierał się tak samo w każdym języku.
8. Każdy nowy tekst na ekranie dostaje od razu tłumaczenie na wszystkie cztery obce języki. Przed wydaniem uruchom `standard/brakujace_tlumaczenia.py <folder dodatku>`: ma nie zgłosić braków. Gdy podasz kilka folderów, skrypt pokaże stan każdego dodatku w jednym wierszu.
9. Dodatki do FreeCAD korzystają ze wspólnego modułu `standard/jezyk_wzor.py`. Zmieniasz go tutaj i kopiujesz do dodatków poleceniem `python3 standard/skopiuj_wspolne.py`. Zdania leżą w `jezyki/en.json`, `de.json`, `fr.json` i `ru.json`. Dopóki dodatek nie ma pliku niemieckiego albo francuskiego, moduł nie pokazuje tego języka w menu.

## 6. Strona projektu

Kolejność jest stała:

1. baner,
2. nazwa z numerem wersji i wybór języka,
3. jedno zdanie o tym, co projekt daje, i krótki opis,
4. tabela: wersja, stan, wymagania, licencja,
5. odnośnik do pobrania,
6. trzy podpisane zdjęcia,
7. możliwości, najwyżej pięć punktów,
8. instalacja w trzech krokach,
9. „Pierwsze kroki”: najkrótsza droga do pierwszego wyniku,
10. „Zanim użyjesz”: ograniczenia i bezpieczeństwo,
11. dokumentacja,
12. licencja.

Historia zmian jest w `CHANGELOG.md`, a szczegóły w `OPIS_SZCZEGOLOWY.md`, w folderze dokumentacji. Na stronę główną ich nie kopiujemy.

### Żeby dało się to powtórzyć

1. Urządzenie ma opis budowy: lista części, tabela połączeń, kolejność prac i pomiary przed włączeniem zasilania.
2. Wydruk ma podany materiał, drukarkę i ustawienia. Gdy wyszedł niedoskonały, piszemy, co poszło źle.
3. Czego nie wiemy, wypisujemy wprost w dziale „Czego tu jeszcze brakuje”. Nie zgadujemy.
4. Nazwy przycisków są takie same jak w programie. W innych językach obok polskiej nazwy jest tłumaczenie.

## 7. Grafika

1. Baner ma 1600 × 480 pikseli, ciemne tło `#15181b`, krój IBM Plex Sans, nazwę po lewej i zdjęcie po prawej. Pod polską nazwą dodatku jest angielski dopisek.
2. Kolor oznacza dziedzinę: pomarańczowy `#f2953f` – FreeCAD, niebieski `#4bb8e6` – elektronika, zielony `#7fcb6d` – radio.
3. Na banerze nie ma numeru wersji, bo szybko się dezaktualizuje.
4. Najpierw prawdziwe zdjęcia i zrzuty, dopiero potem wizualizacje.

## 8. Program

1. Każda funkcja ma podpowiedź po najechaniu myszą.
2. Obok funkcji zaawansowanych jest tryb prosty.
3. Program działa bez internetu, konta i telemetrii, jeśli łączność nie jest jego zadaniem.
4. Błąd mówi, co poprawić.

### Okno dodatku do FreeCAD

Każdy dodatek wygląda i zachowuje się tak samo. Dotyczy to nowych dodatków i każdego, który poprawiamy.

1. **Pełna wysokość.** Panel otwiera się po prawej, na zakładce obok „Zadań”, na całą wysokość okna. Nigdy nie kuli się w rogu.
2. **Panel słucha użytkownika.** Szerokość jest zapamiętana i wspólna dla dodatków. Panel odpięty albo przeniesiony zostaje na swoim miejscu. Po wyjściu ze szkicu panel wraca na wierzch.
3. **Jeden nagłówek:** ikona, nazwa i krótki opis, a po prawej zawsze w tej kolejności „?” (podpowiedzi), „◐” (wygląd), flaga (język), „☰” (reszta poleceń).
4. **Jeden wybór wyglądu:** Auto (jak FreeCAD), Jasny, Ciemny, Wysoki kontrast. Działa od razu, bez ponownego uruchamiania, we wszystkich dodatkach naraz.
5. **Żadnych własnych kolorów pól, list i przycisków.** Biorą się ze wspólnego modułu. Dodatek ma tylko swój kolor akcentu i styl elementów, których nie ma nikt inny. Rysunki w panelu też pytają o kolory funkcję `barwy()`.
6. **Jeden główny przycisk** w kolorze akcentu, zawsze widoczny na dole, pierwszy i na całą szerokość. Pod nim stoją spokojne przyciski pomocnicze.
7. **Dwa tryby.** Pod nagłówkiem jest wspólny przełącznik Prosty | Zaawansowany. Tryb prosty chowa pola, ale niczego nie usuwa i nie zmienia ich wartości.
8. **Kroki** mają wspólny nagłówek, w trybie prostym z numerem.
9. **Wybór kształtu, rodzaju albo modelu ma rysunek.**
10. **Każda kontrolka ma opis.** Pasek „Co robi to ustawienie?” pokazuje go nad przyciskami, także przy wyłączonych dymkach.
11. **Dodatek, który tworzy model, ma „Dokumentacja…”** ze wspólnego modułu.
12. Wspólne moduły to `standard/wyglad_wzor.py`, `standard/panel_wzor.py` i `standard/dokumentacja_wzor.py`. Zmieniasz je tutaj i kopiujesz poleceniem `python3 standard/skopiuj_wspolne.py`. Kopii w dodatkach nie poprawia się ręcznie.
13. Przed wydaniem obejrzyj panel w prawdziwym oknie FreeCAD, w motywie jasnym i ciemnym, razem z rozwiniętą listą i nieaktywnym polem.
14. Długa praca pokazuje postęp i daje się przerwać. Limit wielkości modelu sprawdzamy na prawdziwym projekcie, a nie na pojedynczej kostce.

## 9. Zanim coś wydrukujesz

Dotyczy każdej części do druku i każdego urządzenia, które ma być złożone.

1. **Najpierw pytania, potem rysunek.** Do czego to mocujemy, z której strony wychodzi kabel, gdzie jest góra, co będzie wymieniane? Czego nie wiemy, o to pytamy.
2. **Modelujemy też to, czego nie drukujemy.** Maszt, opaski, dławik z nakrętką, wtyki, przewody i łby wkrętów są w złożeniu jako bryły zastępcze. Kolizja z nimi jest takim samym błędem jak kolizja dwóch części.
3. **Każdy otwór ma cel i drogę.** Dla każdego przewodu sprawdzamy całą trasę od złącza do złącza, z miejscem na wtyk i łuk. Sam otwór niczego nie załatwia.
4. **Montaż na sucho.** Spisujemy kolejność składania i przy każdym kroku sprawdzamy, czy wejdą palce i śrubokręt, czy przewód da się jeszcze podłączyć i czy całość da się rozebrać.
5. **Jeden obrazek przed szczegółami.** Właściciel ogląda całość na docelowym miejscu, z kablami. Szczegóły powstają po jego zgodzie.
6. **Mała próbka przed dużym wydrukiem.** Najpierw drukujemy same newralgiczne miejsca: gwint, zatrzask, styk dwóch części, wyjście przewodu.
7. **Test sprawdza użycie, a nie założenie.** Dla urządzenia piszemy próbę z masztem, przewodami i dławikiem. Do pierwszego złożenia projekt ma dopisek „niezłożony, sprawdzony tylko w programie”.
8. **Błąd zostawia zasadę.** Gdy złożenie ujawni błąd, wpisujemy go do znanych błędów projektu i dodajemy próbę, która by go wykryła.

Skąd ten rozdział: obudowa stacji BS przeszła wszystkie testy, a nie dało się jej przypiąć do prostego masztu ani wyprowadzić przewodu anteny. Testy sprawdzały bryły i elektronikę, ale nie maszt i przewody.

## 10. Kod

1. Identyfikatory są po polsku, bez ogonków: `pobierz_dane`, `StanProjektu`. Komentarze i komunikaty mają pełną polszczyznę.
2. Komentarz wyjaśnia dlaczego, a nie co.
3. Jedna funkcja robi jedno zadanie. Wczesny powrót zamiast zagnieżdżeń. Najprostsze działające rozwiązanie.
4. Istotna zmiana ma test.
5. Regułę wolno złamać, jeśli służy to prostocie. Wtedy komentarz mówi dlaczego.

## 11. Licencja

1. Własny kod i dokumentacja są na licencji MIT, z plikiem `LICENSE` w repozytorium i w każdej paczce.
2. Projekt, który rozwija cudzy kod, zachowuje jego licencję i wymienia autorów. Dlatego EU1KY Analyzer 2026 jest na GPL v3.
3. Biblioteki, czcionki i zdjęcia innych autorów zachowują swoje licencje i podpisy.

## 12. Wydanie nowej wersji

1. Zmień numer w kodzie i uruchom testy.
2. Dopisz zmiany do `CHANGELOG.md` i zaktualizuj `STAN_PROJEKTU.md`, jeśli projekt go ma.
3. Zmień numer, odnośnik i treść we wszystkich pięciu językach w `standard/projekty/<repozytorium>.json`.
4. W dodatku do FreeCAD zmień też datę w dziale `dodatek`. Potem uruchom `python SQ2KRR/standard/zbuduj.py`. Skrypt tworzy strony i `package.xml` oraz sprawdza odnośniki.
5. Połóż paczkę w folderze `wydania/` w repozytorium, żeby odnośnik na stronie od razu działał.
6. Opublikuj wydanie `vX.Y` z tą samą paczką, a potem strony projektu i profilu.

Plików `README` i `package.xml` nie poprawia się ręcznie, bo następne uruchomienie skryptu cofnie zmianę.

## 13. Nowy projekt

1. Utwórz repozytorium z plikami `LICENSE`, `CHANGELOG.md`, `AGENTS.md` i `SECURITY.md`. Dodatek do FreeCAD ma też `.gitattributes`, które pomija paczki i grafiki przy instalacji z menedżera.
2. Skopiuj plik podobnego projektu w `standard/projekty/` i zmień dane.
3. Uruchom `python SQ2KRR/standard/zbuduj.py --banery`.

## 14. Zmiana konstytucji

Zasady zmienia właściciel konta. Zmiana trafia najpierw tutaj, a dopiero potem do projektów.
