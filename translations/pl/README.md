> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Sterowanie elastycznym przyłączeniem)

**Otwarta specyfikacja, dzięki której państwo może przejść od przyłączeń wyłącznie gwarantowanych do elastycznych umów przyłączeniowych.**

Wydanie 0.2.1 · Publiczny projekt roboczy, konsultacje · 10 grudnia 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Dlaczego powstała

Zakłady przemysłowe, centra danych, stacje ładowania i magazyny energii latami czekają na moc przyłączeniową. Elastyczna umowa przyłączeniowa pozwala przyłączyć obiekt już teraz, pod warunkiem że ogranicza on swoją moc, gdy sieć jest przeciążona. Prawo UE wymaga od każdego państwa członkowskiego ustanowienia ram dla takich umów, a od przyłączonego obiektu — zainstalowania „systemu regulacji mocy certyfikowanego przez upoważniony podmiot certyfikujący” (dyrektywa (UE) 2019/944, art. 6a).

Żaden przepis nie określa, co taki system regulacji ma robić. GP-FCC to określa. Daje regulatorom i operatorom systemu jeden tekst, do którego mogą się odwoływać, producentom jedno zachowanie do zrealizowania, a jednostkom oceniającym jedną metodę badania.

## Co zawiera pakiet

| Dokument | Dla kogo | Zawartość |
|---|---|---|
| [Przewodnik przejścia](ADOPTION.md) | Ministerstwa, regulatorzy, operatorzy systemu | Kroki od przyłączeń wyłącznie gwarantowanych do umów elastycznych, wzorcowy tekst odniesienia oraz stan prawny w 12 systemach europejskich |
| [Wzór załącznika krajowego](NATIONAL_ANNEX_TEMPLATE.md) | Regulatorzy, operatorzy systemu | 29 decyzji podejmowanych przez państwo lub operatora: wartości, interfejs, jednostki oceniające |
| [GP-FCC 01](GP-FCC-01.md) | Producenci, inżynierowie obiektów | Specyfikacja funkcjonalna: 25 wymagań dotyczących limitów, stanu rezerwowego, uszkodzeń, ponownego uruchomienia i dowodów |
| [GP-FCC 02](GP-FCC-02.md) | Jednostki oceniające, laboratoria | Poziomy oceny od L0 do L3, reguła decyzyjna dla pomiarów oraz 7 procedur wzorcowych |
| [Lista kontrolna profilu obiektu](SITE_PROFILE_CHECKLIST.md) | Operatorzy, właściciele obiektów | Co należy ustalić i zatwierdzić, zanim obiekt zostanie dopuszczony do pracy |
| [Schematy](https://github.com/gridpass/standards/tree/main/schemas), [testy](https://github.com/gridpass/standards/tree/main/tests), [profile](https://github.com/gridpass/standards/tree/main/profiles) | Wykonawcy wdrożeń | 3 schematy JSON, model referencyjny działający w trybie offline i 36 scenariuszy testowych |

## Jak to działa, w pięciu zasadach

1. Obiekt ma rezerwowy limit poboru, który może wykorzystywać zawsze, oraz maksymalny limit, który może wykorzystywać tylko za zezwoleniem.
2. Zezwolenie to przydział od operatora: limit, początek i koniec. Nowy przydział zastępuje poprzedni.
3. Bez ważnego przydziału, a także gdy łącze, zegar, licznik lub elementy wykonawcze nie są sprawne, obowiązuje rezerwowy limit poboru.
4. Po uszkodzeniu nic nie wraca samoczynnie. Potrzebny jest nowy przydział i upoważnione ponowne uzbrojenie.
5. Zgodność ocenia się na podstawie niezależnego licznika w punkcie przyłączenia, a niepewność pomiaru jest rozstrzygana na niekorzyść obiektu.

Państwo określa wartości liczbowe (jak szybko, z jaką dokładnością, jakim interfejsem) w swoim załączniku krajowym. Zasady są wszędzie takie same, więc sterownik oceniony w jednym państwie może zostać zaakceptowany w innym.

## Status

Jest to projekt roboczy opublikowany do konsultacji. Nie jest to norma europejska, certyfikat, kodeks sieci ani zezwolenie na eksploatację.

- Okres konsultacji: od 9 grudnia 2026 do 8 stycznia 2027. Uwagi należy zgłaszać przez [zgłoszenia GitHub](https://github.com/gridpass/standards/issues).
- 36 scenariuszy referencyjnych kończy się wynikiem pozytywnym. Są one wykonywane offline i mają charakter syntetyczny.
- Nie oceniono żadnego sprzętu ani zainstalowanego obiektu. Nie istnieje jeszcze żadne niezależne wdrożenie.
- Wydanie 0.2.1 dodaje przewodnik przejścia, wzór załącznika krajowego, dokumenty dotyczące zarządzania oraz tłumaczenia. Tekst normatywny, schematy i testy są takie same jak w wydaniu 0.2.
- Pierwszy profil, S1, obejmuje jeden punkt przyłączenia, pobór mocy czynnej, jeden przydział naraz i stały limit rezerwowy.

## Jak z tego korzystać

Jeśli tworzysz przepisy, zacznij od [przewodnika przejścia](ADOPTION.md); jeśli budujesz urządzenia, zacznij od [GP-FCC 01](GP-FCC-01.md).

Sprawdzenia referencyjne uruchamia się w Pythonie 3.10 lub nowszym:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Model referencyjny jest wzorcem do testów. Nie wolno go używać do sterowania urządzeniami.

## Weź udział

Każdy może zgłaszać uwagi, proponować zmiany i uczestniczyć w decyzjach na równych zasadach. Zob. [zarządzanie](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) i [wkład w projekt](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Na każdą uwagę udzielana jest opublikowana odpowiedź w [rejestrze rozstrzygnięć](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Tłumaczenia są wspomagane maszynowo i nie zostały jeszcze zweryfikowane przez inżynierów, dla których dany język jest ojczysty. Wiążący jest tekst angielski. Zob. [politykę tłumaczeń](https://github.com/gridpass/standards/blob/main/translations/README.md), aby poprawić tłumaczenie lub je zweryfikować.

## Licencja

Tekst specyfikacji, schematy i przykłady: CC BY 4.0. Kod testów referencyjnych: Apache-2.0. Zob. [licencjonowanie](https://github.com/gridpass/standards/blob/main/LICENSE.md).
