> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# GP-FCC 02 — Zgodność i weryfikacja

**Dokument towarzyszący GP-FCC 01 | Publiczny projekt roboczy 0.2 | 9 grudnia 2026**

Status: proponowana specyfikacja techniczna; nie jest to akredytowany program badań ani certyfikat. Wszystkie poniższe procedury fizyczne są niewykonane. Dostarczone syntetyczne testy referencyjne obejmują wyłącznie model logiczny i metodę obserwacji.

## 1 Poziomy oceny

| Poziom | Przedmiot oceny | Wymagane dowody |
|---|---|---|
| L0 | Przegląd dokumentów i profilu | Kompletny profil, normatywna stosowalność, schematy, podział odpowiedzialności i ocena ryzyka. |
| L1 | Zachowanie logiczne | Walidacja schematu i semantyki; deterministyczne ślady wejścia i wyjścia dla przejść przydziału i gotowości; powiązanie z wymaganiami. |
| L2 | Zidentyfikowany sprzęt lub system | Zatwierdzony plan FAT/HIL; reprezentatywny kompletny tor; niezależnie zmierzona reakcja oraz dowody środowiskowe i bezpieczeństwa w zadeklarowanym zakresie. |
| L3 | Zainstalowany obiekt | Rzeczywiste okablowanie, pomiary i przypisanie urządzeń, niezależnie zweryfikowane badania fizyczne oraz odbiór przez operatora w zatwierdzonych warunkach. |

L0–L3 opisują poziomy oceny, a nie ustawowe stopnie certyfikacji. Zaliczenie jednego poziomu nie oznacza zaliczenia innego. Upoważniona niezależna jednostka decyduje, czy jej własny system może przyjąć te dowody. Plan badań MUSI być zatwierdzony przed wykonaniem. Do działającej instalacji nie wolno celowo wprowadzać uszkodzenia elektrycznego bez osobno upoważnionej i zaprojektowanej procedury badawczej.

## 2 Metoda decyzyjna

2.1 Przypadki testowe MUSZĄ przed wykonaniem deklarować wersję profilu, granicę, dokładny bodziec, odniesienie czasu, wymagane reakcje, niezależną metodę pomiaru, niepewność, zakres, powtórzenia i oczekiwane wyniki. Każde mające zastosowanie wymaganie MUSI być powiązane z testem lub zapisaną kontrolą; nieobsługiwane warunki MUSZĄ otrzymać status BLOCKED. Oceniający MUSI odróżniać DUT (urządzenie lub system badany) od niezależnego źródła bodźca i pomiaru odniesienia.

2.2 W podstawowej laboratoryjnej metodzie dla samego poboru niezależne próbki odniesienia przedstawiają średnią moc PoC ze znakiem w ciągłych, lewostronnie domkniętych i prawostronnie otwartych przedziałach o długości dokładnie `measurement_interval_ms`. Oceniający konstruuje dozwolony pułap C(t) na podstawie uzgodnionego scenariusza operatora lub badania, a nie na podstawie limitu obowiązującego raportowanego przez DUT. Odniesienie czasu MUSI być wyrównane w ocenionej granicy; próbka obejmująca zmianę C(t) jest UNVERIFIED, o ile nie rozstrzygnięto jej osobno za pomocą odpowiednich niezależnych pomiarów. Ta metoda badań nie nadaje się do profilu wymagającego limitów szczytowych w obrębie interwału, chyba że określono dodatkowy niezależny pomiar szczytowy.

2.3 Niech p oznacza niezależnie zmierzoną średnią w W, u ≥ 0 uzasadnioną bezwzględną granicę niepewności w W, a C obowiązujący pułap w W dla całego przedziału. Jeżeli jakość jest nieprawidłowa, zakres lub wyrównanie są niewystarczające albo u przekracza granicę z profilu, przedział jest UNVERIFIED. W przeciwnym razie:

- COMPLIANT, jeżeli p + u ≤ C.
- NON_COMPLIANT, jeżeli p − u > C.
- UNVERIFIED w pozostałych przypadkach (niepewność pomiaru zachodzi na granicę).

Łączenie przedziałów: NON_COMPLIANT, jeżeli którykolwiek zweryfikowany przedział jest NON_COMPLIANT; w przeciwnym razie UNVERIFIED, jeżeli którykolwiek wymagany przedział jest brakujący, niezweryfikowany lub wadliwy; w przeciwnym razie COMPLIANT. Nie wolno równoważyć jednego przekroczenia niewykorzystaną mocą w innym przedziale. Zduplikowane lub nakładające się przedziały są dowodem wadliwym. Werdykt testu zależy od określonego oczekiwanego zachowania i wszystkich wymaganych obserwacji, a nie wyłącznie od statusu elektrycznego.

2.4 Przy zmianie limitu w dół w chwili odniesienia t0 profil może jawnie dopuszczać pułap przejściowy w przedziale [t0, t0 + response_budget_ms). Dla S1 pułapem odniesienia w oknie jest niższy z poprzedniego limitu obowiązującego i `transition_ceiling_w`; w chwili terminu i po niej obowiązuje obniżony limit. Dla profilu bez przydziału przejściowego obniżony limit obowiązuje w t0. Niezależną oś czasu odniesienia konstruuje się następująco: zacząć od początkowego uzgodnionego limitu. Dołączyć zobowiązanie dla każdego skutecznego obniżenia, z jego własnym początkiem i terminem. W każdej chwili pułapem jest minimum wszystkich bieżących zobowiązań; przed pierwszym obniżeniem jest to limit początkowy. Przy niezależnie upoważnionym skutecznym zwiększeniu odrzucić poprzednie zobowiązania i użyć nowego limitu. Nowsze obniżenie nigdy nie zeruje wcześniejszych terminów. Alarm, odrzucone polecenie lub ponowne połączenie nie jest zwiększeniem. Wszystkie bezwzględne ograniczenia elektryczne nadal mają pierwszeństwo. W przypadku uszkodzeń t0 jest niezależnie zaobserwowanym wystąpieniem określonym w planie badań; budżet obejmuje wykrycie. Przy zwykłym wygaśnięciu harmonogramu lub zastąpieniu t0 jest chwilą skutecznego przejścia. Dla profilu, który nie przyznaje przejścia, nowy pułap obowiązuje natychmiast. Rzeczywiste bezwzględne ograniczenie elektryczne może być bardziej restrykcyjne i zawsze ma pierwszeństwo. Plan badań MUSI przed próbą jawnie wyliczyć oczekiwane przedziały pułapu. Pułap przejściowy nie jest powszechnym zezwoleniem na przekroczenie umowy.

2.5 FAIL oznacza wykonany test naruszający oczekiwany wynik. BLOCKED oznacza brak wymaganego warunku wstępnego lub zatwierdzonej procedury. UNVERIFIED oznacza, że dowody z wykonanego testu nie mogą uzasadniać decyzji. PASS oznacza, że wszystkie określone obserwacje spełniły regułę decyzyjną. W teście negatywnym oczekiwane żądanie ochronne może zakończyć się wynikiem pozytywnym pod względem logicznym, podczas gdy zgodność fizyczna jest osobno UNVERIFIED. Dla stwierdzenia logicznego i wyniku fizycznego należy prowadzić osobne zapisy.

## 3 Laboratoryjna konfiguracja referencyjna (wartości informacyjne)

LAB-S1-01 jest profilem syntetycznym. Maksimum 10 kW, limit rezerwowy 6 kW, interwał obserwacji 100 ms, budżet wykrycia 200 ms, całkowity budżet reakcji 1 000 ms, pułap przejściowy 10 kW, bezwzględna granica niepewności 100 W, margines celu 200 W, maksymalny czas trwania przydziału 60 s. Wartości liczbowe nie są wymaganiami krajowymi ani nastawami polowymi. Określają odtwarzalny przypadek testowy, a nie wybór sprzętu. Ślady niezależnego licznika w danych testowych oprogramowania są wymyślone.

Fizyczne stanowisko odniesienia składa się z nadzorowanego laboratoryjnego emulatora obiektu lub odpowiednio dobranej i zaprojektowanej izolowanej instalacji badawczej, źródła bodźca, zidentyfikowanego PCS wraz z wymaganą bramą komunikacyjną i interfejsem zabezpieczeń, reprezentatywnego sterowalnego obciążenia lub emulatora urządzenia oraz niezależnego przyrządu odniesienia w PoC. Laboratorium dobiera parametry znamionowe i układy zabezpieczające w ramach zatwierdzonego planu bezpieczeństwa. Wzorzec programowy nie ma interfejsów do urządzeń ani sieci. Nigdy nie wolno go wdrażać jako sterownika.

## 4 Szczegółowe referencyjne procedury badań

Dla P01–P07 użyć dostarczonego profilu laboratoryjnego i resetu między próbami. Wszystkie czasy są czasami, jakie upłynęły od wskazanego bodźca; wyrównać granice bodźca i interwału pomiarowego. Użyć ważnego profilu, zapisanego oprogramowania sprzętowego i konfiguracji, zweryfikowanej aparatury oraz bezpiecznie ocenionego modelu obiektu lub instalacji badawczej. W badaniach elektrycznych obserwować 2 s przed bodźcem i co najmniej 3 s po nim; wydłużyć, jeśli tak stanowi procedura. Stosować trzy powtórzenia na warunek jako początkowy laboratoryjny plan przesiewowy, a nie gwarancję niezawodności lub najgorszego przypadku. Dla L2 wymagana jest szersza kampania w zakresie pracy zatwierdzonym przez oceniającego. Jeżeli obiekt nie może zrealizować warunku początkowego, oznaczyć badanie fizyczne jako BLOCKED; nie obniżać wymagań testu, aby uzyskać wynik pozytywny.

### P01 — Zamiana przydziału w dół (FCC-005/006/010/015/016)

Stan początkowy: uzbrojony z zezwoleniem 10 kW, pobór odniesienia nominalnie 9 kW, ważny zegar, cała gotowość prawdziwa. W t0 wydać ważne polecenie o wyższym numerze kolejnym, aktywne od t0, z limitem 6 kW i czasem trwania 20 s. Obserwować walidację, zapis numeru kolejnego, zamianę, tryb i limit obowiązujący. Oczekiwane L logiczne = 6 kW przy ocenie polecenia; fizyczne C = 10 kW przed t0+1 000 ms, następnie 6 kW przez okres obserwacji. Do każdego przedziału stosuje się regułę decyzyjną dla przyrządu z 2.3. Zapisać dokładny upłynięty czas akceptacji polecenia i końcowej ograniczonej reakcji. Powtórzyć z dozwolonymi stanami urządzeń wykonawczych na granicach zadeklarowanego zakresu, w tym z najwolniejszą ocenianą reakcją. Test logiczny i fizyczny otrzymują osobne werdykty.

### P02 — Utrata komunikacji, odzyskanie i ponowne uzbrojenie (FCC-008/011/012/015/017)

Stan początkowy: warunek początkowy P01. W t0 zasymulować utratę wymaganej ścieżki operatora przez zatwierdzony interfejs laboratoryjny; pozostałe decyzje o gotowości pozostają prawdziwe. Oczekiwane wykrycie w ciągu 200 ms; rozbrojenie ze skasowanym starym przydziałem i logicznym F do terminu wykrycia. C = 10 kW do t0+1 000 ms, następnie 6 kW. Przywrócić komunikację w t0+2 s; nie wydawać nowego polecenia. Pułap pozostaje 6 kW. Przekazać nowy upoważniony przydział 10 kW w t0+3 s bez ponownego uzbrojenia; system pozostaje zablokowany. W t0+4 s wydać upoważnione ponowne uzbrojenie; dopiero wtedy limit może wzrosnąć, jeżeli przydział jest nadal aktywny. Obserwować do t0+7 s. Zapisać niezależny bodziec łącza lub uszkodzenia, gotowość, limit obowiązujący i ślad licznika. Powrót do 10 kW przed ponownym uzbrojeniem oznacza niezaliczenie testu logicznego, nawet jeśli zapotrzebowanie pozostało niskie.

### P03 — Wygaśnięcie i przyszła zamiana (FCC-003/006/007/010/015)

Stan początkowy: uzbrojony z zezwoleniem 10 kW. Zaaranżować wygaśnięcie dokładnie w t0. Oczekiwane L = F w t0; przejściowe C = 10 kW do t0+1 000 ms i 6 kW potem. W drugiej próbie zaakceptować w t0 przyszłe zezwolenie 10 kW z początkiem t0+3 s i końcem t0+6 s, zastępujące aktywne zezwolenie. L wynosi F dla [t0,t0+3 s), 10 kW dla [t0+3,t0+6 s) i F od t0+6 s. C podąża za każdym zaakceptowanym oknem przejściowym. Zapisać kanoniczne znaczniki czasu, limit obowiązujący i rzeczywisty ślad licznika; obserwować do t0+9 s. Wygasły przydział nie może się pojawić ponownie.

### P04 — Niedostępność zadziałania (FCC-008/011/014/017/022)

Stan początkowy: uzbrojony z zezwoleniem 10 kW i zadeklarowaną zdolnością stanu rezerwowego. W t0 użyć zatwierdzonego stanu uszkodzenia emulatora, aby oznaczyć wymagane zadziałanie jako niedostępne; nie wywoływać fizycznej awarii działającego urządzenia. Oczekiwane rozbrojenie, odrzucony przydział, żądanie ochronne i pułap logiczny F w ciągu 200 ms. Oceniający weryfikuje osobno zaprojektowaną końcową reakcję ochronną względem uzgodnionej obwiedni do 1 000 ms. Jeżeli fizyczna ścieżka ochronna nie jest odwzorowana, to badanie fizyczne ma status BLOCKED. Udane żądanie ochronne nie wystarcza dla werdyktu fizycznego. Zapisać osobne werdykty testu dla logiki i rzeczywistej reakcji. Powtórzyć dla innych wymaganych warunków wstępnych z użyciem zatwierdzonego izolowanego stanowiska badawczego.

### P05 — Wyłączne przypisanie i ponowny rozruch (FCC-006/007/009/013/024)

Stan początkowy: uzbrojony 10 kW z zaakceptowanym numerem kolejnym 10. Zasymulować upoważnione przekazanie lub ponowny rozruch sterownika w referencyjnym środowisku badawczym. Zweryfikować rozbrojenie, usunięcie starego przydziału i zachowanie progu numeru kolejnego 10. Ponownie przedstawić wcześniej zaakceptowany numer kolejny 10 i zaobserwować odrzucenie; bez przywrócenia. Nowy numer kolejny 11 może zostać zaakceptowany tylko przy sprawnej gotowości i nie może udzielić pracy elastycznej do czasu upoważnionego ponownego uzbrojenia. W ocenie sprzętu zweryfikować, że poprzedni właściciel nie może zwiększyć limitu obowiązującego po przekazaniu; rzeczywista instalacja musi wykazać ograniczone fizyczne przekazanie albo pozostać rozbrojona. Zapisać decyzję o przypisaniu, zachowany numer kolejny i osobny niezależny pomiar. Jest to funkcjonalny test odbiorczy, a nie procedura wykorzystania podatności bezpieczeństwa.

### P06 — Dopuszczenie trwałego stanu rezerwowego (FCC-008/014/017/018)

Początkowy przypadek zdolności: syntetyczne obciążenie niepodlegające ograniczeniu 8 kW; limit rezerwowy 6 kW; użyteczna energia AC 1 kWh; brak innego dozwolonego zasilania ani trwałego odciążenia. Deficyt 2 kW zużyłby 1 kWh w 30 minut przy wskazanej idealnej granicy AC. Zadeklarować wymagany czas trwania podtrzymanego stanu rezerwowego 45 minut bez zatwierdzonego trwałego stanu docelowego. Przed jakimkolwiek działaniem włączającym przegląd wykonalności obiektu musi odrzucić ten przypadek. Ustawić `fallback_ready=false` w logicznym teście referencyjnym: włączenie pracy elastycznej jest zabronione; oczekiwane są żądanie ochronne i pułap F. Nie próbować wykazywać wyczerpania na działającej infrastrukturze. Osobno ocenić wykonalną instalację z udokumentowanym trwałym stanem docelowym; przeprowadzić badanie czasu trwania w zatwierdzonych warunkach i uwzględnić rezerwy, straty i niepewność pomiaru. Wynik wykonalności zapisać osobno od werdyktu czasu pracy.

### P07 — Niezależne dowody i werdykt testu negatywnego (FCC-019/020/021/022)

Użyć pułapu 6 kW i niepewności 100 W. Dla czterech niezależnych przedziałów 100 ms podać odpowiednio 5 800 W ważne, 5 950 W ważne, 6 200 W ważne oraz brak danych. Oczekiwane decyzje dla przedziałów: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Ogólny status elektryczny NON_COMPLIANT; prawidłowo działający oceniający dowody otrzymuje werdykt testu PASS. Powtórzyć bez znanego naruszenia, lecz z brakującym przedziałem; ogólnie UNVERIFIED. Użyć stałej siatki obserwacji; nie podstawiać jednej mocy uśrednionej dla zdarzenia. Zapisać surowe dane testowe, decyzje dla poszczególnych przedziałów i wynik ogólny. Do pomiaru fizycznego użyć wzorcowanego przyrządu odniesienia i zatwierdzonego przez obiekt modelu niepewności.

## 5 Pozostała kwalifikacja przed deklaracją w warunkach polowych

Laboratoryjne procedury referencyjne są zestawem wyjściowym. Dostawca i oceniający MUSZĄ uzupełnić pokrycie mających zastosowanie wymagań, w tym wzorcowanie aparatury, reprezentatywną dynamikę obciążeń i urządzeń, nakładające się zobowiązania obniżenia, jakość czasu, utratę zasilania sterowania, awarię elementu końcowego, wspólne zależności, przywracanie, klasyfikację aktualizacji i zmian, dostępność i przechowywanie dowodów. Oceniający MUSI dobrać skrajne warunki pracy, czas trwania badań i liczbę powtórzeń uzasadnione zadeklarowanym zakresem i zagrożeniami; same wartości referencyjne nie ustalają najgorszego przypadku. Macierz identyfikowalności wskazuje luki w kontrolach i badaniach. Fizyczne badania L2/L3 mają w tym projekcie wydania status NOT RUN.

## 6 Zapisy i kryteria wydania

Normatywny schemat wyniku określa minimalny zapis w postaci czytelnej maszynowo. Jeden zapis wskazuje jedno badanie lub kontrolę i werdykt; wiele zapisów może mieć wspólny identyfikator próby. Wymagane dowody obejmują identyfikator implementacji, skrót profilu, identyfikator testu, poziom oceny, rodzaj dowodu, status elektryczny, zdolność, tryb, jakość dowodów i odniesienia do surowych wyników. Rzeczywiste zatwierdzenia zewnętrzne i zakres certyfikatu pozostają osobne.

Przed deklaracją na danym poziomie należy przejrzeć pełne pokrycie wymagań i zatwierdzić każde mające zastosowanie stwierdzenie. Zapisać każde wyłączenie wraz z uzasadnieniem. Raport z oceny produktu musi wskazywać sprzęt, oprogramowanie i konfigurację oraz granice ocenianej funkcji. Ocena SITE musi dodatkowo wskazywać profil zatwierdzony przez operatora i instalację. Opublikowanie zestawu testów nie ustanawia uprawnień niezależnego podmiotu certyfikującego w rozumieniu art. 6a ani prawa krajowego.
