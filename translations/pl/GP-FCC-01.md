> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (Sterowanie elastycznym przyłączeniem)

**Specyfikacja funkcjonalna i specyfikacja zgodności | Publiczny projekt roboczy 0.2 | 9 grudnia 2026**

Status: proponowana specyfikacja techniczna GridPass. Nie jest to norma EN, krajowy kodeks sieci, uznany system certyfikacji, zatwierdzenie instalacji ani deklaracja zgodności. Niniejszy dokument nie certyfikuje żadnego sprzętu. Opublikowana do publicznej oceny technicznej. Zewnętrzna ocena pozostaje otwarta. Tekst normatywny zawierają klauzule 1–11 oraz schematy wymienione w klauzuli 2; materiał uzupełniający i przykłady mają charakter informacyjny, o ile wyraźnie nie wskazano inaczej.

## 1 Zakres

1.1 Niniejsza specyfikacja określa obserwowalne zachowanie systemu regulacji mocy po stronie odbiorcy (PCS), który wymusza elastyczne limity poboru mocy czynnej w jednym zadeklarowanym punkcie przyłączenia (PoC). Określa wspólny kontrakt sterowania, model danych profilu obiektu oraz metodę dowodzenia zgodności. PCS może wykorzystywać różne sterowniki lokalne, układy sterowania obciążeniem lub magazyny energii, pod warunkiem że oceniany system zapewnia wymagane zachowanie.

1.2 Pierwszy profil, **S1**, obsługuje stały rezerwowy limit poboru oraz jeden ograniczony w czasie przydział poboru przyznany przez operatora. Profil ten steruje wyłącznie dodatnim netto poborem mocy czynnej. Nowy zaakceptowany przydział zastępuje poprzedni w sposób niepodzielny. Bardziej złożone harmonogramy może realizować przyszły profil; niniejsza wersja nie deklaruje interoperacyjności z żadnym konkretnym protokołem transmisji.

1.3 S1 NIE MOŻE być używany jako jedyna funkcja sterowania tam, gdzie przyłączenie wymaga ograniczania wprowadzania mocy, ograniczania prądu fazowego lub mocy pozornej, regulacji napięcia lub mocy biernej, wielu niezależnie ograniczanych zasilań albo limitów awaryjnych poniżej zadeklarowanego limitu rezerwowego. Takie ograniczenia MUSZĄ być objęte osobno zaakceptowanymi funkcjami, a ich wzajemne oddziaływanie MUSI być ocenione podczas instalacji. Niezależne zabezpieczenia elektryczne i zabezpieczenia osób wykraczają poza protokół i pozostają w mocy. Niniejszy dokument nie przydziela mocy, nie określa rozliczeń rynkowych ani nie zezwala na pracę w warunkach rzeczywistych.

## 2 Dokumenty normatywne i język

2.1 Do niniejszego wydania należą następujące pliki: GP-FCC-01.md (zachowanie funkcjonalne); GP-FCC-02.md (metoda badań i oceny); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Profil referencyjny, wektory testowe i wzorzec działający offline są pomocami wyjaśniającymi do wdrożenia, a nie normatywną implementacją sterownika. Jeżeli pomoce są sprzeczne z klauzulami normatywnymi lub schematami, należy zgłosić rozbieżność; żadne stwierdzenie zgodności nie może opierać się na sprzecznej części do czasu jej rozstrzygnięcia. Jeżeli tekst jest sprzeczny ze schematem normatywnym, dotknięte nim stwierdzenie jest blokowane do czasu poprawki redakcyjnej.

2.2 MUSI (SHALL) oznacza wymóg obowiązkowy; NIE MOŻE (SHALL NOT) oznacza zakaz; POWINIEN (SHOULD) oznacza zalecenie, od którego odstępstwo wymaga zapisanego uzasadnienia; MOŻE (MAY) oznacza dopuszczenie. Słowa te mają moc normatywną tylko wtedy, gdy są pisane wielkimi literami. Numerowane identyfikatory wymagań wskazują stwierdzenia możliwe do zbadania. Zgodność deklaruje się względem dokładnie tego wydania i nazwanego profilu, a nie względem dokumentu bez wskazania wersji ani względem marki.

2.3 Odniesienia zewnętrzne w informacyjnej bibliografii ułatwiają wdrożenie. Pierwszeństwo mają obowiązujące prawo, dokumenty przyłączeniowe operatora i zawarte w nich wiążące wymagania bezpieczeństwa. Niezgodność MUSI blokować deklarację instalacji S1 do czasu jej rozwiązania; profil operatora nie może po cichu uchylić niezmiennika.

## 3 Terminy i wielkości

| Termin | Definicja |
|---|---|
| PoC | Pojedyncza granica elektryczna wskazana w profilu obiektu, obejmująca licznik i wszystkie przewody objęte ocenianym zakresem pomiaru. |
| Moc poboru P | Moc czynna ze znakiem w PoC, dodatnia w kierunku obiektu odbiorcy; wartość ujemna oznacza wprowadzanie mocy. Jednostka: W (liczba całkowita) w poleceniach. |
| F | Uzgodniony rezerwowy górny limit poboru w W. Limit ten nie jest obietnicą dostawy ani zezwoleniem na pracę innych urządzeń elektrycznych. |
| M | Maksymalny umowny górny limit poboru w W w ramach S1; F ≤ M. |
| Przydział | Zweryfikowany limit pochodzący od operatora oraz lewostronnie domknięty, prawostronnie otwarty przedział ważności w UTC [from, until). |
| Limit obowiązujący L | Logiczny górny limit poboru obliczony na podstawie zaakceptowanego przydziału, gotowości i trybu pracy. |
| Cel sterowania | Wewnętrzny cel sterowania elementem wykonawczym. Może być bardziej restrykcyjny niż L, aby uwzględnić niepewność i dynamikę. |
| Okno przejściowe | Wyraźnie zaakceptowany, ograniczony okres dojścia do obniżonego limitu, który nigdy nie upoważnia do przekroczenia osobno obowiązującego limitu bezwzględnego. |
| Żądanie ochronne | Żądanie skierowane do osobno ocenianej funkcji ochronnej. Nie jest dowodem, że nastąpiło odłączenie elektryczne ani że osiągnięto ograniczony stan poboru. |
| Gotowość | Zweryfikowana konfiguracja, pomiary, zdolność urządzeń, zdolność stanu rezerwowego, przypisanie sterowania, dostępność straży oraz wymagane dane o uprawnieniach. |
| Werdykt testu | PASS, FAIL, BLOCKED lub UNVERIFIED dla nazwanego stwierdzenia w określonych warunkach badania. |
| Status elektryczny | COMPLIANT, NON_COMPLIANT lub UNVERIFIED względem niezależnie zdefiniowanej obwiedni elektrycznej. Nie jest równoważny werdyktowi testu. |

## 4 Granica systemu i profil obiektu

**FCC-001 — Granica.** Dostawca MUSI wskazać PCS, bramę komunikacyjną, mierzony PoC, końcowe elementy sterowania, interfejsy zabezpieczeń, oprogramowanie sprzętowe, konfigurację i zależności zewnętrzne. Profil obiektu MUSI wskazywać podmiot posiadający przyłączenie, operatora i wiążący dokument przyłączeniowy. Dostawca MUSI zadeklarować osobno oceniane funkcje wymagane przez 1.3.

**FCC-002 — Walidacja profilu.** Profil MUSI być zgodny ze schematem profilu i regułami semantycznymi z 4.1. Wymaganych pól NIE MOŻNA wnioskować z braku danych. Profil laboratoryjny MUSI być oznaczony jako LAB; NIE MOŻE być używany do upoważnienia zainstalowanego przyłączenia. Profil eksploatacyjny MUSI być oznaczony jako SITE i zawierać zidentyfikowane zapisy zatwierdzeń. Sam ciąg znaków z odniesieniem do zatwierdzenia nie dowodzi zatwierdzenia.

**FCC-003 — Jednostki i granica.** PCS MUSI interpretować limity jako nieujemne liczby całkowite w W w nazwanym PoC, ze znakiem dodatnim dla poboru. Brama komunikacyjna MUSI przeliczać inne jednostki dokładnie albo odrzucać wartość niedającą się przedstawić lub niejednoznaczną. MVA, prąd i moc czynna NIE MOGĄ być traktowane jako wzajemnie zamienne. Wszystkie pola czasu w poleceniach MUSZĄ być liczbami całkowitymi milisekund czasu uniksowego UTC; przedział obejmuje swój początek i nie obejmuje końca. Liczniki czasu trwania MUSZĄ używać monotonicznej podstawy czasu.

4.1 Poniższe kontrole semantyczne uzupełniają schemat JSON. `fallback_w` MUSI być ≤ `max_import_w`. `margin_w` MUSI być ≤ `fallback_w`. Zadeklarowana maksymalna niepewność MUSI być ≤ `margin_w`. Interwał pomiarowy MUSI być ≤ budżetom wykrycia i reakcji. Okres oceny oraz maksymalny wiek pomiaru i danych o stanie ścieżki operatora MUSZĄ być ≤ budżetowi wykrycia. Maksymalny błąd zegara i błąd wyrównania czasu MUSZĄ być mniejsze niż interwał pomiarowy; oceniający MUSI je uwzględnić przy rozstrzyganiu próbek na granicach. Budżet wykrycia MUSI być ≤ całkowitemu budżetowi reakcji. Bezwzględny pułap przejściowy MUSI być ≤ `max_import_w` i ≥ `fallback_w`. Identyfikator i epoka uprawnienia MUSZĄ być zgodne z uruchomionym profilem. Profil SITE MUSI określać odwołania do dokumentów dotyczących dopuszczonego przejścia, metody pomiaru, wykonalności stanu rezerwowego, koordynacji zabezpieczeń i zakresu niezależnej oceny. Jeżeli którykolwiek z tych warunków pozostaje nierozstrzygnięty, praca elastyczna MUSI pozostać zablokowana.

4.2 Profile ustalają wartości dla konkretnego badania lub obiektu. Nie istnieją uniwersalne limity czasu reakcji ani przekroczeń dla S1. Dostarczone wartości LAB-S1-01 są syntetyczne i NIE MOGĄ być traktowane jako wymagania kodeksu sieci.

## 5 Kontrakt przydziału od operatora

**FCC-004 — Uprawnienie.** PCS MUSI akceptować przydział wyłącznie przez uprawnienie i przypisanie przyłączenia uruchomione w jego profilu. Adapter transportowy MUSI dostarczyć niezależnie uzasadniony wynik walidacji pochodzenia. Pola JSON są identyfikatorami, a nie uwierzytelnieniem. Dostawca MUSI udokumentować ustanowienie zaufania, cykl życia zabezpieczeń, jakość zegara i wykrywanie utraty łączności dla rzeczywistego interfejsu.

**FCC-005 — Prawidłowe polecenie.** Polecenie kanoniczne MUSI spełniać wymagania command.schema.json; być zgodne z przyłączeniem, uprawnieniem i epoką w profilu; mieć numer kolejny większy od zachowanego najwyższego zaakceptowanego; mieć from < until; mieć until > bieżący czas UTC; mieć czas trwania ≤ `max_allowance_ms`; oraz mieć F ≤ limit ≤ M. PCS MUSI odrzucić polecenie niespełniające któregokolwiek warunku i zapisać przyczynę. Żadne nieprawidłowe polecenie NIE MOŻE złagodzić obowiązującego limitu. Zmiana profilu lub epoki uprawnienia MUSI przebiegać w osobno autoryzowanym procesie uruchomienia, gdy praca elastyczna jest zablokowana; polecenie nie może żądać zerowania epoki.

**FCC-006 — Niepodzielna zamiana.** Akceptacja MUSI trwale zapisać najwyższy numer kolejny przed elastycznym użyciem polecenia. Akceptacja MUSI zastąpić cały poprzedni przydział; nie ma łączenia, kolejkowania ani domniemanego kontynuowania. Polecenie rozpoczynające się w przyszłości natychmiast usuwa wcześniejsze elastyczne zezwolenie; obiekt stosuje F do początku nowego przedziału. Wystawcy poleceń MUSZĄ uwzględniać tę regułę zastępowania. Odrzucenie MUSI pozostawić poprzedni zaakceptowany przydział bez zmian, z zastrzeżeniem jego własnych reguł wygaśnięcia i uszkodzeń.

**FCC-007 — Ważność czasowa.** Dokładnie w chwili początku ważnego przedziału przydział staje się kwalifikowany; dokładnie w chwili jego końca przestaje być kwalifikowany. Brak, nieprawidłowość, wygaśnięcie lub jeszcze nieaktywność zezwolenia NIE MOGĄ oznaczać dostępu do M. PCS MUSI blokować użycie elastyczne, gdy jakość zegara jest nieprawidłowa, i NIE MOŻE przywracać zastąpionego zezwolenia po korekcie czasu. Ponowny rozruch MUSI zachować zaakceptowany próg numeru kolejnego, ale MUSI odrzucić stary przydział i wymagać nowego polecenia oraz ponownego uzbrojenia. Jeżeli progu numeru kolejnego nie można ustalić, PCS MUSI blokować użycie elastyczne do zakończenia nowego autoryzowanego procesu uruchomienia.

## 6 Zachowanie w pracy

**FCC-008 — Gotowość.** PCS MUSI monitorować i udostępniać następujące decyzje logiczne: uruchomiony profil i trwały stan numerów kolejnych są ważne; ścieżka operatora jest sprawna; zegar jest sprawny; pomiar w PoC jest sprawny; dostępność urządzeń wykonawczych jest wystarczająca; niezależna straż jest gotowa, gdy jest wymagana; wyłączne przypisanie sterowania jest ważne; trwały stan rezerwowy jest wykonalny. Każda decyzja MUSI mieć udokumentowane źródło i okres ważności. Brakującą, nieaktualną lub niepewną wymaganą decyzję MUSI traktować jako fałszywą. Wymagane aktualizacje stanu pomiaru i ścieżki operatora MUSZĄ mieścić się w limitach wieku określonych w profilu. PCS MUSI oceniać wymaganą gotowość i limit obowiązujący co najmniej raz w każdym zadeklarowanym okresie oceny, w tym na zadeklarowanej granicy harmonogramu, w granicach jego tolerancji czasowej. Dokładność zegara i czasu pomiaru należy oceniać względem zadeklarowanych granic. Wymagana straż nie staje się niezależna tylko dlatego, że działa w drugim procesie.

**FCC-009 — Rozruch i uzbrojenie.** Rozruch i ponowny rozruch MUSZĄ rozpoczynać się w stanie rozbrojonym, bez aktywnego przydziału. Jawne lokalne upoważnione ponowne uzbrojenie MOŻE być zaakceptowane tylko wtedy, gdy wszystkie wymagane decyzje o gotowości są prawdziwe, a od rozruchu lub od ostatniego uszkodzenia zaakceptowano ważny, niewygasły przydział. Ponowne uzbrojenie NIE MOŻE samo w sobie zwiększać limitu. Odrzucone ponowne uzbrojenie NIE MOŻE zmieniać istniejącego stanu uzbrojenia. PCS MUSI realizować wyłącznie kombinacje trybu i limitu z Tabeli 1.

**FCC-010 — Wybór limitu.** Gdy wszystkie decyzje o gotowości są prawdziwe, a PCS jest uzbrojony, L MUSI być równe bieżącemu limitowi przydziału w jego przedziale ważności; w przeciwnym razie L MUSI być równe F. Jeżeli wymagane jest żądanie ochronne, pułap logiczny pozostaje F, lecz stan elektryczny nie jest ustalony przez to wyjście. PCS MUSI uniemożliwiać zwiększenie L przez żądanie optymalizacji, nadzoru lub urządzenia. Cel wewnętrzny MUSI uwzględniać skonfigurowany margines i zadeklarowane ograniczenia pracy; cel nie jest dowodem zgodności.

**FCC-011 — Obsługa uszkodzeń.** Utrata dowolnej wymaganej decyzji o gotowości MUSI rozbroić PCS i odrzucić bieżący przydział, zanim będzie mógł udzielić dalszych uprawnień elastycznych. PCS MUSI zażądać osobno ocenianej reakcji ochronnej, jeżeli niedostępna jest ważność konfiguracji lub numerów kolejnych, pomiar, zdolność urządzeń wykonawczych, straż, przypisanie sterowania albo trwały stan rezerwowy. Gdy fałszywa jest wyłącznie gotowość łącza lub zegara, a wszystkie warunki wstępne stanu rezerwowego są spełnione, PCS MUSI zażądać ograniczenia do stanu rezerwowego. Wykrycie utraty MUSI mieścić się w budżecie wykrycia z profilu. Niezależna reakcja fizyczna MUSI mieścić się w pełnym budżecie reakcji liczonym od wystąpienia uszkodzenia określonego w badaniu, a nie tylko od alarmu sterownika.

**FCC-012 — Odzyskanie.** Odzyskanie łączności, synchronizacji czasu lub innego warunku wstępnego NIE MOŻE przywracać odrzuconego przydziału ani automatycznie ponownie uzbrajać systemu. Po powrocie gotowości PCS MUSI wymagać nowego ważnego polecenia i jawnego upoważnionego ponownego uzbrojenia. Najwyższy numer kolejny MUSI przetrwać uszkodzenie. PCS MUSI odrzucać polecenia, dopóki jakakolwiek decyzja o gotowości jest fałszywa. Zwykłe wygaśnięcie przydziału bez uszkodzenia nie rozbraja PCS; późniejsze zaakceptowane ważne przydziały mogą stać się kwalifikowane, gdy PCS pozostaje uzbrojony.

**FCC-013 — Przypisanie i przekazanie.** Oceniana instalacja MUSI zapewniać, że wyłącznie upoważniona ścieżka sterowania może udzielać lub utrzymywać pracę elastyczną. Przekazanie sterowania, planowa konserwacja i wyłączenie MUSZĄ rozbroić system albo przekazać sterowanie do zweryfikowanej ścieżki wymuszania ograniczeń, zanim zostanie zwolnione uprawnienie; odbiorca i jego limit obowiązujący MUSZĄ zostać zweryfikowane. Opóźnione działania poprzedniego właściciela NIE MOGĄ zwiększać zaakceptowanego limitu. Instalacja MUSI ocenić wspólne zależności i rzeczywistą reakcję elementów końcowych.

**Tabela 1 — Uporządkowany wybór trybu przy każdej ocenie.** Oceniać od góry do dołu. Bardziej restrykcyjna funkcja ochronna pozostaje rozstrzygająca niezależnie od tych trybów. Stałe F jest pułapem logicznym, nawet jeśli wymuszenie fizyczne jest niedostępne.

| Warunek | Tryb | L | Uzbrojony / przydział |
|---|---|---|---|
| Fałszywa gotowość konfiguracji/numerów kolejnych, pomiaru, urządzeń wykonawczych, straży, przypisania lub stanu rezerwowego | PROTECTIVE_REQUESTED | F | Fałsz / wyczyszczony |
| W przeciwnym razie fałszywe łącze lub zegar | FALLBACK | F | Fałsz / wyczyszczony |
| Wszystko gotowe; nieuzbrojony | INHIBITED | F | Fałsz / zachowany tylko jeśli świeżo zaakceptowany |
| Wszystko gotowe; uzbrojony; przydział aktywny | ENFORCING | Limit przydziału | Prawda / zachowany |
| Wszystko gotowe; uzbrojony; brak aktywnego przydziału | FALLBACK | F | Prawda / zachowany do wygaśnięcia |

6.1 W pojedynczej chwili oceny należy stosować w kolejności: ponowny rozruch; następnie gotowość i wygaśnięcie; następnie walidację polecenia i niepodzielną zamianę; następnie upoważnione ponowne uzbrojenie; następnie wybór trybu i L. Uszkodzenie w tej chwili ma pierwszeństwo przed poleceniem lub ponownym uzbrojeniem. Gotowość jest oceniana przed włączeniem jakiegokolwiek fizycznego obciążenia elastycznego. Logiczny model referencyjny przetwarza zweryfikowane decyzje o gotowości i syntetyczne znaczniki czasu; nie realizuje rzeczywistej bramy komunikacyjnej, układu nadzorczego (watchdog) ani ochronnego elementu wykonawczego.

## 7 Wydajność fizyczna i trwałe dopuszczenie

**FCC-014 — Przypadek dopuszczenia.** Przed włączeniem pracy elastycznej instalacja MUSI wykazać wykonalną ograniczoną reakcję w uzgodnionym czasie i w najgorszych ocenianych warunkach, z użyciem rzeczywistych sterowalnych urządzeń, użytecznej energii, mocy, czasu reakcji i rezerw. Przypadek stanu rezerwowego MUSI wskazywać trwały stan końcowy po wyczerpaniu skończonego magazynu. Nieznana lub niewystarczająca zdolność MUSI blokować pracę elastyczną. Sama moc znamionowa ani prognoza optymalizacji NIE MOGĄ być uznane za dowód zdolności.

**FCC-015 — Zmierzona reakcja.** PCS i jego oceniane funkcje zewnętrzne MUSZĄ osiągać niezależnie ustaloną obwiednię elektryczną z GP-FCC-02. Pełny czas reakcji obejmuje wykrycie uszkodzenia, komunikację, sterowanie, ruch elementu wykonawczego i ustalenie się. Profil MUSI określać zdarzenie odniesienia, budżet wykrycia, pełny budżet reakcji i dopuszczalną obwiednię przejściową. Każdą zmianę limitu w dół MUSI traktować niezależnie; późniejsza zmiana w dół NIE MOŻE przedłużać terminu wcześniejszej reakcji. Upoważnione zwiększenie MOŻE zastąpić tylko odpowiednie wcześniejsze zobowiązanie, gdy nowe zezwolenie faktycznie stanie się ważne. Jeżeli nie zaakceptowano jawnie przydziału przejściowego (`transition_allowed=false`), żadnego się nie domniemywa.

**FCC-016 — Pewność pomiaru.** Obiekt MUSI zapewnić niezależny pomiar odniesienia do weryfikacji w PoC. Zakres pomiaru, znak, przekładnie CT/VT, niepewność, wyrównanie czasu, interwał, jakość i postępowanie z brakującymi danymi MUSZĄ być zweryfikowane. Potwierdzenie, żądana moc urządzenia i obliczona moc baterii NIE MOGĄ zastępować zmierzonego poboru w PoC. Nie należy zakładać dokładności przyrządu tylko dlatego, że dwa procesy programowe dają zgodne wyniki.

**FCC-017 — Działanie końcowe.** Instalacja MUSI zweryfikować pełną ograniczoną reakcję, w tym częściowe lub nieudane zadziałanie, utratę wykonywania programu sterownika lub zasilania sterowania, utratę wymaganego pomiaru oraz istotne wspólne zależności. Żądanie ochronne ani alarm NIE MOGĄ być traktowane jako osiągnięta zgodność elektryczna. Projekt ochrony MUSI uwzględniać obowiązujące wymagania dotyczące bezpieczeństwa osób, zabezpieczeń elektrycznych i odbiorów krytycznych. Jeżeli nie da się ich pogodzić, instalacja nie kwalifikuje się do tego profilu.

**FCC-018 — Przywracanie i jakość usługi.** PCS MUSI przestrzegać bieżącego limitu obowiązującego podczas przywracania i ponownego ładowania. Profil MUSI określać dopuszczalne tempo przywracania i osobno ocenianą politykę przywracania. Zleconemu zwiększeniu wewnętrznego celu mocy NIE WOLNO przekraczać maksymalnej rampy odzyskiwania z profilu; obiekt wymagający innej metody odzyskiwania powinien udokumentować zatwierdzone oddziaływanie i pozostać w tej granicy. Instalacja MUSI rejestrować użyteczną dodatkową moc, czas trwania ograniczeń, dostępność, rezerwę energii i przerwy odbiorców osobno od zgodności z limitem elektrycznym; deklaracja zgodności S1 nie oznacza żadnej minimalnej użytecznej mocy.

## 8 Dowody i decyzje

**FCC-019 — Zapisy zdarzeń.** PCS MUSI zachowywać lub eksportować zapis wyrównany w czasie, obejmujący tożsamość profilu i konfiguracji, otrzymany przydział i wynik walidacji, przejścia gotowości, limit obowiązujący, tryb pracy, działania poleceń, sprzężenie zwrotne końcowe, próbki licznika i jakość danych. Dane źródłowe i pochodne MUSZĄ być rozróżnialne. Niezależne pomiary badania MUSZĄ być przechowywane osobno od pomiarów raportowanych przez sterownik.

**FCC-020 — Zakres i niepewność.** Oceniający MUSI stosować reguły obserwacji z GP-FCC-02. Brakujące, nieaktualne, niewyrównane lub niepewne dane NIE MOGĄ ustanawiać zgodności. Zaobserwowane naruszenie MUSI pozostać widoczne, nawet jeśli inne przedziały są niezweryfikowane. Uśrednianie pomiarów NIE MOŻE ukrywać naruszeń w oknie obserwacji określonym w profilu.

**FCC-021 — Integralność i dostępność dowodów.** Dowody MUSZĄ być powiązane z dokładnie badaną implementacją, konfiguracją, bodźcem, przyrządem i podstawą czasu. Oceniający MUSI zapisać sumy kontrolne i łańcuch przechowywania wyeksportowanych zapisów. Awaria rejestrowania MUSI być zadeklarowana i NIE MOŻE wyłączać wymaganego wymuszania ograniczeń. Utratę wymaganych dowodów MUSI obsłużyć uzgodniona polityka pracy; suma kontrolna nie ustala prawdy fizycznej.

**FCC-022 — Oddzielne werdykty.** Zapis wyniku MUSI być zgodny z result.schema.json i rozróżniać werdykt testu, zaobserwowany status elektryczny, zdolność, tryb pracy i jakość dowodów. Test negatywny może zakończyć się wynikiem pozytywnym, ponieważ uszkodzenie zostało prawidłowo odrzucone lub obsłużone, nawet gdy zaobserwowany status elektryczny to NON_COMPLIANT. Żadna deklaracja badania NIE MOŻE opierać się na teście niewykonanym lub zablokowanym.

## 9 Ocena i cykl życia

**FCC-023 — Zakres deklaracji.** Dostawca MUSI zadeklarować obsługiwane wydanie i profil, badany sprzęt, oprogramowanie i konfigurację, interfejs, granicę instalacji, wyłączenia i dowody. Wynik logicznego testu zgodności nie jest fizyczną oceną typu, odbiorem obiektu ani ustawowym certyfikatem. Deklaracja MUSI wskazywać, który poziom oceny z GP-FCC-02 został ukończony.

**FCC-024 — Zmiany.** Dostawca i właściciel obiektu MUSZĄ prowadzić klasyfikację zmian: A, parametr w już ocenionym zakresie wraz z udokumentowaną walidacją; B, zmiana zachowania lub oprogramowania wymagająca testów regresji i dotkniętych badań fizycznych; C, zmiana obiektu, urządzenia lub topologii wymagająca przeglądu instalacji i dotkniętych badań uruchomieniowych; D, zmiana zakresu oceny wymagająca decyzji niezależnej jednostki. Zmiany nieklasyfikowane MUSZĄ zawieszać włączenie pracy elastycznej lub dotkniętą deklarację do czasu przeglądu. Operator i każdy podmiot certyfikujący zachowują własne uprawnienia do zatwierdzania zmian.

**FCC-025 — Odpowiedzialność eksploatacyjna.** Podmiot posiadający przyłączenie MUSI zachować odpowiedzialność za przyłączenie i zaakceptowany plan pracy obiektu. Dostawca MUSI zapewnić udokumentowane procedury uruchomienia, okresowej weryfikacji, zgłaszania incydentów, wsparcia i odtwarzania konfiguracji. Właściwy operator i niezależna jednostka oceniająca MUSZĄ samodzielnie określić swoją akceptację i uznanie. Zatwierdzanie obiektów wykracza poza kompetencje autora.

## 10 Przyjęcie i rozszerzenie

10.1 Wdrożenia mogą stosować inne wewnętrzne reprezentacje i interfejsy, jeżeli odtwarzają semantykę S1 i dostarczają wymaganych dowodów. S1 nie określa protokołu transmisji, poziomu nienaruszalności bezpieczeństwa, parametrów znamionowych urządzeń ani znaku certyfikacji. Rzeczywisty profil telesterowania i jego ocena bezpieczeństwa należą do procesu zatwierdzania obiektu. Do wdrożenia zapisów kanonicznych nie jest wymagana żadna zastrzeżona usługa GridPass.

10.2 Przyszły profil obejmujący harmonogramowe przydziały wieloprzedziałowe, moc dwukierunkową, ograniczenia wielu PoC lub dynamiczny stan rezerwowy musi określić własny schemat, semantykę i testy. Nie wolno go przedstawiać jako S1 pod niezmienionym numerem wersji.

## 11 Oświadczenie o zgodności

Implementacja MUSI wskazać, które mające zastosowanie wymagania FCC zostały ocenione. Oświadczenie o zgodności MUSI wymieniać każde wymaganie i wynik jego badania lub kontroli, w tym wyłączenia i blokady, oraz wskazywać dokładny profil i granicę oceny. Tylko kompletna ocena mająca zastosowanie może uzasadniać deklarację zgodności w danym zakresie. Publicznego projektu, walidacji schematu ani pozytywnego wyniku zestawu wzorca referencyjnego NIE MOŻNA przedstawiać jako certyfikatu produktu ani zezwolenia na przyłączenie.

## Bibliografia informacyjna

Źródła te posłużyły do rozdzielenia wymagań, modeli danych i weryfikacji. Nie zostały przyjęte w całości, a prawa autorskie do nich pozostają przy ich właścicielach. Nie deklaruje się zgodności z żadną normą EN klauzula po klauzuli.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
