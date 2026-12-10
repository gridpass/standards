> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# Wzór załącznika krajowego GP-FCC

**Informacyjny | Wydanie 0.2.1 | 10 grudnia 2026**

GP-FCC 01 określa zachowanie sterownika elastycznego przyłączenia, a wartości liczbowe pozostawia profilowi (GP-FCC 01, 4.2: „Nie istnieją uniwersalne limity czasu reakcji ani przekroczeń dla S1”). Załącznik krajowy to miejsce, w którym regulator, operator systemu lub krajowy komitet normalizacyjny ustala te wartości i wskazuje obowiązujące przepisy krajowe. Jeden załącznik na państwo albo na operatora, jeśli przepisy krajowe pozostawiają wybór operatorom.

Skopiuj ten plik do `national/<country code>/ANNEX.md`, wypełnij każdy wiersz i prześlij go jako pull request albo opublikuj samodzielnie. Pusty wiersz oznacza „nie rozstrzygnięto”; profil obiektu nie może opierać się na nierozstrzygniętym parametrze.

## A. Tożsamość

| Pozycja | Wpis |
|---|---|
| Państwo oraz, w stosownych przypadkach, operator lub region | |
| Organ wydający i jego uprawnienie do wydania niniejszego załącznika | |
| Wydanie GP-FCC i przywołany profil (na przykład 0.2, S1) | |
| Wersja załącznika, data i status (projekt, konsultacje, w mocy) | |
| Kontakt w sprawie uwag | |
| Język tekstu wiążącego | |

## B. Podstawa prawna i zakres

| ID | Decyzja | Wpis |
|---|---|---|
| NA-01 | Krajowy instrument dopuszczający elastyczne umowy przyłączeniowe (ustawa, kodeks sieci, decyzja taryfowa, przepis operatora), z odniesieniem | |
| NA-02 | Klasy odbiorców, poziomy napięcia i moce przyłączeniowe, do których stosuje się załącznik | |
| NA-03 | Kto jest „operatorem” i podmiotem uprawniającym (authority) w rozumieniu GP-FCC 01 FCC-004 (operator dystrybucyjny, operator przesyłowy, platforma delegowana) | |
| NA-04 | Przepisy krajowe mające pierwszeństwo przed GP-FCC (GP-FCC 01, 2.3), wymienione z odniesieniem | |
| NA-05 | Funkcje spoza S1, których dodatkowo wymagają przepisy krajowe (ograniczanie wprowadzania mocy, moc bierna, prąd fazowy; GP-FCC 01, 1.3) oraz dokumenty, które je regulują | |

## C. Parametry ustalane na poziomie krajowym

Każdy parametr jest polem profilu obiektu (`schemas/profile.schema.json`). Podaj wartość stałą, dopuszczalny zakres albo regułę, według której operator ustala go dla obiektu. Wskaż źródło reguły.

| ID | Pole profilu | Znaczenie | Wartość krajowa, zakres lub reguła |
|---|---|---|---|
| NA-10 | `fallback_w` | Jak wyprowadza się rezerwowy limit F (na przykład z mocy gwarantowanej w umowie przyłączeniowej) | |
| NA-11 | `max_import_w` | Jak wyprowadza się maksymalny limit M | |
| NA-12 | `max_allowance_ms` | Najdłuższy okres ważności jednego przydziału | |
| NA-13 | `detection_budget_ms` | Najdłuższy czas wykrycia utraty warunku gotowości | |
| NA-14 | `response_budget_ms` | Najdłuższy czas od zdarzenia do poboru nie większego niż obniżony limit, łącznie z wykryciem | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Czy pobór może pozostać powyżej obniżonego limitu w czasie budżetu reakcji oraz jaki pułap wtedy obowiązuje | |
| NA-16 | `measurement_interval_ms` | Interwał uśredniania pomiaru odniesienia | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Dopuszczalna niepewność pomiaru i minimalny margines sterowania | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Okres oceny oraz maksymalny wiek pomiaru i stanu ścieżki operatora | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Jakość czasu | |
| NA-20 | `max_recovery_ramp_w_per_s` | Najszybszy dopuszczalny wzrost poboru po zakończeniu ograniczenia | |

## D. Interfejs, pomiar i zabezpieczenia

| ID | Decyzja | Wpis |
|---|---|---|
| NA-30 | Interfejs telesterowania przenoszący przydział (protokół, wydanie, profil operatora) i jego odwzorowanie na polecenie kanoniczne (`schemas/command.schema.json`) | |
| NA-31 | Jak waliduje się pochodzenie polecenia i jakie wymagania bezpieczeństwa obowiązują (FCC-004) | |
| NA-32 | Akceptowane źródła czasu i polityka na wypadek utraty zegara (FCC-007) | |
| NA-33 | Przyrząd odniesienia: wymagana klasa dokładności, własność oraz czy może nim być licznik rozliczeniowy (FCC-016) | |
| NA-34 | Kiedy wymagana jest niezależna funkcja ochronna i jakie działania końcowe są dopuszczalne (FCC-011, FCC-017) | |
| NA-35 | Ponowne uzbrojenie: kto może je upoważnić i w jaki sposób (FCC-009, FCC-012) | |

## E. Ocena i cykl życia

| ID | Decyzja | Wpis |
|---|---|---|
| NA-40 | Poziomy oceny GP-FCC 02 (L0 do L3) wymagane przed eksploatacją, według klas odbiorców | |
| NA-41 | Podmioty uznane do oceniania i podstawa tego uznania | |
| NA-42 | Czy ocena typu (L2) przeprowadzona przez uznany podmiot w innym państwie jest akceptowana | |
| NA-43 | Odstęp między okresowymi weryfikacjami i co uruchamia ponowną ocenę (FCC-024) | |
| NA-44 | Okres przechowywania dowodów, kto może mieć dostęp do zapisów oraz podstawa ochrony danych (FCC-019, FCC-021) | |
| NA-45 | Zgłaszanie incydentów i przedziałów niezgodnych: komu i w jakim czasie (FCC-025) | |
| NA-46 | Skutek przedziału niezgodnego na gruncie umowy przyłączeniowej (tylko odniesienie; warunki handlowe pozostają poza GP-FCC) | |

## F. Czego załącznik nie może zmienić

Załącznik ustala wartości i wskazuje organy. Nie zmienia zachowania, które sprawia, że dwie implementacje są wymienne. Poniższe zasady obowiązują w każdym państwie (GP-FCC 01, 2.3):

1. Nieprawidłowe, spóźnione, odtworzone lub nieuwierzytelnione polecenie nigdy nie łagodzi limitu (FCC-005).
2. Nowy zaakceptowany przydział całkowicie zastępuje poprzedni (FCC-006).
3. Bez ważnego, aktywnego przydziału i pełnej gotowości limitem jest rezerwowy limit F (FCC-007, FCC-010).
4. Utrata warunku gotowości rozbraja sterownik i odrzuca przydział (FCC-011).
5. Nic nie jest przywracane automatycznie: potrzebne są nowe polecenie i upoważnione ponowne uzbrojenie (FCC-012).
6. Zgodność ocenia się na podstawie niezależnego pomiaru w punkcie przyłączenia, z niepewnością rozstrzyganą na niekorzyść obiektu (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Werdykt testu, status elektryczny i jakość dowodów są zapisywane osobno (FCC-022).

Potrzeba krajowa sprzeczna z jedną z tych zasad jest uwagą do specyfikacji, a nie wpisem w załączniku. Zgłoś ją jako zgłoszenie (issue), aby następne wydanie mogło rozstrzygnąć ją dla wszystkich.

## G. Odstępstwa i kwestie otwarte

| Klauzula lub pole | Odstępstwo krajowe lub pytanie otwarte | Uzasadnienie | Zgłoszone upstream (odnośnik do zgłoszenia) |
|---|---|---|---|
| | | | |
