> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# Przejście państwa na elastyczne umowy przyłączeniowe

**Przewodnik dla ministerstw, regulatorów i operatorów systemu | Informacyjny | Wydanie 0.2.1 | 10 grudnia 2026**

Niniejszy przewodnik nie stanowi porady prawnej. Fakty prawne i krajowe odczytano z przywołanych źródeł w dniu 10 grudnia 2026 r. i mogą one ulec zmianie; przed oparciem się na danym wierszu należy sprawdzić źródło.

## 1 Luka, którą wypełnia ta specyfikacja

W znacznej części Europy brakuje mocy w sieci dla nowych zakładów przemysłowych, centrów danych, stacji ładowania i magazynów energii. Elastyczna umowa przyłączeniowa pozwala przyłączyć obiekt już teraz, pod warunkiem że ogranicza on swoją moc, gdy sieć jest przeciążona.

Prawo UE już tego wymaga. Dyrektywa (UE) 2024/1711 dodała art. 6a do dyrektywy (UE) 2019/944. Organ regulacyjny lub inny właściwy organ „opracowuje ramy umożliwiające operatorom systemów przesyłowych i operatorom systemów dystrybucyjnych oferowanie elastycznych umów przyłączeniowych na obszarach, na których przepustowość sieci jest ograniczona lub nie ma przepustowości sieci dostępnej dla nowych przyłączeń”. Ten sam artykuł kończy się jednym zdaniem o charakterze technicznym:

> „Od użytkownika systemu przyłączającego się przez elastyczne przyłączenie do sieci wymaga się zainstalowania systemu regulacji mocy certyfikowanego przez upoważniony podmiot certyfikujący.”

Dyrektywa nie definiuje ani „systemu regulacji mocy”, ani „upoważnionego podmiotu certyfikującego”. W przeczytanych przez nas tekstach krajowych tylko holenderski projekt ustawy wdrażającej i duńskie rozporządzenie w sprawie elastycznych umów przyłączeniowych powtarzają wymóg certyfikowanego sterownika i żaden z nich nie mówi, co sterownik ma robić, jak szybko, co się dzieje, gdy zawiedzie łącze z operatorem, ani jak mierzy się zgodność. Każdy operator pisze więc własną odpowiedź, każdy producent buduje urządzenie według kilku z nich, a certyfikat z jednego państwa nic nie znaczy w następnym.

GP-FCC jest gotową odpowiedzią na to zdanie: kontraktem zachowania dla systemu regulacji mocy (GP-FCC 01) oraz metodą jego oceny (GP-FCC 02). Jest otwarty, bezpłatny w użyciu i niezwiązany z żadnym dostawcą ani protokołem.

## 2 Kto o czym decyduje

| Pytanie | Rozstrzyga | Gdzie zapisano |
|---|---|---|
| Czy operatorzy mogą oferować elastyczne przyłączenia, komu i kiedy stają się one gwarantowane? | Ustawodawca i regulator | Krajowe ramy na podstawie art. 6a |
| Jaka część mocy jest gwarantowana, a jaka elastyczna, w jakich blokach czasowych i przy jakiej opłacie sieciowej? | Operator i odbiorca, w ramach ram krajowych | Umowa przyłączeniowa |
| Co ma robić sterownik odbiorcy, gdy otrzymuje limit, traci łącze, uruchamia się ponownie lub ulega uszkodzeniu? | **GP-FCC 01** | Wymagania FCC-001 do FCC-025 |
| Jak szybko, z jaką dokładnością, jakim interfejsem, z jakim licznikiem? | Regulator lub operator | Załącznik krajowy (zob. `NATIONAL_ANNEX_TEMPLATE.md`) |
| Jak ocenia się sterownik i jakie dowody wskazują, że limit został dotrzymany? | **GP-FCC 02** | Poziomy L0 do L3, procedury P01 do P07 |
| Kto może oceniać i certyfikować? | Państwo członkowskie | Załącznik krajowy, pozycje NA-41 i NA-42 |
| Ile kosztuje naruszenie? | Operator i odbiorca | Umowa przyłączeniowa, poza GP-FCC |

Specyfikacja celowo nie obejmuje przydziału mocy, taryf ani rynków. Państwo może ją przyjąć bez zmieniania któregokolwiek z tych elementów.

## 3 Przejście w sześciu krokach

1. **Ustal ramy.** Transponuj art. 6a: komu można zaoferować elastyczne przyłączenie, kryteria przejścia na przyłączenie gwarantowane oraz kiedy elastyczna umowa może być stała.
2. **Odwołaj się do specyfikacji zachowania.** W ramach lub w warunkach przyłączenia operatorów wskaż specyfikację techniczną, którą musi spełniać system regulacji mocy. Wzorcowe brzmienie podaje rozdział 4.
3. **Wypełnij załącznik krajowy.** Ustal wartości określane na poziomie krajowym: czas reakcji, dokładność pomiaru, interfejs przenoszący limit, regułę dotyczącą stanu rezerwowego. Wzór wymienia wszystkie decyzje, łącznie 29. Pierwsza wersja może obejmować jedną klasę odbiorców na jednym poziomie napięcia.
4. **Wskaż jednostki oceniające.** Zdecyduj, które podmioty mogą oceniać sterownik i czy akceptowana jest ocena z innego państwa członkowskiego. Wzajemne uznawanie oceny typu (poziom L2) sprawia, że wspólna specyfikacja ma sens.
5. **Pilotaż.** Przeprowadź niewielką liczbę rzeczywistych przyłączeń z jednym lub dwoma operatorami. Opublikuj załącznik krajowy, wyniki ocen i napotkane problemy. Przekaż problemy dalej jako uwagi do specyfikacji.
6. **Uczyń z niej domyślne rozwiązanie.** Wpisz odniesienie do standardowych warunków przyłączenia, ustal datę, od której nowe elastyczne przyłączenia jej podlegają, i co roku przeglądaj załącznik.

Kroki od 2 do 4 w większości systemów nie wymagają nowego prawa; mieszczą się w warunkach operatora zatwierdzanych przez regulatora.

## 4 Wzorcowy tekst odniesienia

Przykładowe brzmienie dla ram regulatora lub warunków przyłączenia operatora. Należy je dostosować do krajowej praktyki legislacyjnej.

> **System regulacji mocy.** (1) Użytkownik systemu przyłączony na podstawie elastycznej umowy przyłączeniowej jest obowiązany zainstalować i utrzymywać system regulacji mocy zgodny z GP-FCC, wydanie [edition], profil [profile], uzupełnionym przez załącznik krajowy [reference].
>
> (2) Zgodność musi zostać wykazana oceną na poziomach wymaganych przez załącznik krajowy, przeprowadzoną przez podmiot uznany na podstawie [national rule]. Ocena typu wydana w innym państwie członkowskim dla tego samego wydania i profilu jest akceptowana w częściach, których załącznik krajowy nie zmienia.
>
> (3) Operator systemu jest obowiązany określić limit, okres jego ważności i moc rezerwową w postaci zdefiniowanej przez GP-FCC. Zgodność z limitem ustala się na podstawie pomiaru w punkcie przyłączenia, metodą z GP-FCC 02.
>
> (4) Niniejsza klauzula nie zastępuje wymagań dotyczących zabezpieczeń, bezpieczeństwa i jakości energii, które mają zastosowanie do przyłączenia.

Odniesienie musi wskazywać dokładne wydanie. GP-FCC jest obecnie projektem roboczym; pilotaż może się do niego odwoływać, a wiążące warunki ogólne powinny poczekać na stabilne wydanie (rozdział 7).

## 5 Stan w Europie

Wytyczne Komisji w sprawie sprawnych i terminowych przyłączeń do sieci (C/2025/6703, grudzień 2025 r.) wskazują 15 państw członkowskich z jakąś formą elastycznej umowy przyłączeniowej, działającą lub przygotowywaną. Tabela pokazuje, co musi robić urządzenie odbiorcy w przypadku przyłączeń odbiorczych, w tekstach, które udało się nam otworzyć. Wymagania różnią się rodzajem, a nie tylko wartością.

| Państwo | Instrument | Co musi robić urządzenie odbiorcy | Źródło |
|---|---|---|---|
| Niderlandy | Decyzje regulatora w sprawie kodeksu dotyczące niegwarantowanych praw przesyłu; projekt ustawy wdrażającej 36 990 | Projekt ustawy: certyfikowany system regulacji mocy za punktem przekazania. Obecna praktyka: prawo przesyłu przez co najmniej 85% godzin, ograniczenie ogłaszane z dobowym wyprzedzeniem, bez specyfikacji urządzenia | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Niemcy | Ustawa o gospodarce energetycznej, § 17 ust. 2b, elastyczna umowa przyłączeniowa; § 14a dla małych obciążeń sterowalnych | Umowa zawiera wymagania techniczne dotyczące ograniczania poboru lub oddawania, ustalane przez każdego operatora | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Ustawa o gospodarce energią elektryczną 2025, §§ 103 i 104 | Statyczna lub dynamiczna wartość zadana mocy netto w punkcie przyłączenia, sygnalizowana przez operatora | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgia, Flandria | Produkt operatora dla przyłączeń średniego napięcia od 100 kVA | Szafa telesterowania, sygnał redukcji w czasie rzeczywistym, reakcja w ciągu 3 minut, przekaźnik podnapięciowy, coroczne badanie | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgia, Walonia | Standardowe umowy średniego napięcia zatwierdzone w czerwcu 2026 r. | Moc gwarantowana plus elastyczna; część elastyczna nieaktywna, dopóki operatorzy nie mają sterowania w czasie rzeczywistym | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dania | Rozporządzenie 890/2026 w sprawie elastycznych umów przyłączeniowych; warunki operatora dla przyłączenia z ograniczonym dostępem do sieci | Rozporządzenie: certyfikowany system regulacji mocy, którego właściwości i parametry działania określają metody operatorów. Warunki operatora: operator może odłączyć lub ograniczyć instalację; utrata sygnału zdalnego odłącza ją; oddzielne opomiarowanie. Zgłoszona metoda operatora systemu przesyłowego dla odbioru w sieciach dystrybucyjnych: ograniczenie w ciągu 12,5 minuty, badanie najwyżej raz w roku kalendarzowym | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polska | Prawo energetyczne w brzmieniu zmienionym w 2026 r., elastyczna umowa przyłączeniowa | Nie określono w ustawie; pozostawiono warunkom przyłączenia | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francja | Zoptymalizowana oferta przyłączenia operatora przesyłowego | Sezonowy rozkład godzin, w których oddawanie lub pobór jest zabronione; brak sygnału na żywo | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlandia | Warunkowa umowa przyłączeniowa operatora przesyłowego, w przygotowaniu | Sygnały sterujące operatora, bezpośrednie łącze sterowania, pomiary w czasie rzeczywistym | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlandia | Polityka przyłączania dużych odbiorców energii, grudzień 2025 r. | Operatorzy mogą zmniejszyć moc poboru lub przenieść ją do statusu niegwarantowanego; brak specyfikacji sterownika | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Szwecja | Studium operatora przesyłowego dotyczące umów warunkowych, czerwiec 2025 r. | Redukcja obciążenia, gdy grozi przeciążenie; brak specyfikacji sygnału lub urządzenia | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Wielka Brytania (poza UE) | Zalecenie inżynieryjne G100, systemy ograniczania poboru i oddawania | Wyjście poza limit korygowane domyślnie w ciągu 1 minuty; stan bezpieczny w ciągu 15 s od awarii; badania typu | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Hiszpania, Włochy, Portugalia i Węgry również mają lub przygotowują odpowiednie instrumenty; nie przeczytaliśmy jeszcze ich tekstów pierwotnych dotyczących przyłączeń odbiorczych i pomijamy je. Poprawki i uzupełnienia są mile widziane w formie zgłoszeń.

## 6 Związek z istniejącymi normami

GP-FCC nie zastępuje kodeksu sieci, normy zabezpieczeń ani protokołu komunikacyjnego. Określa zachowanie pomiędzy nimi.

- **Protokoły komunikacyjne** (IEC 60870-5-104, IEC 61850, OpenADR 3, krajowe interfejsy czasu rzeczywistego) przenoszą limit. Załącznik krajowy wskazuje protokół i odwzorowuje go na przydział GP-FCC (pozycja NA-30).
- **prEN 50763** (CENELEC, w fazie ankiety w 2026 r.) dotyczy oceny usług elastyczności z perspektywy sieci. Dotyczy usług, a nie sterownika elastycznego przyłączenia. Porównanie klauzula po klauzuli jest pracą otwartą.
- **CLC/prTS 50783-1** (wymagania dla obciążeń dyspozycyjnych, nowy projekt) jest najbliższym europejskim zadaniem normalizacyjnym dotyczącym sterowania po stronie obciążenia. Jego tekst nie jest jeszcze publiczny.
- **ENA EREC G100** jest najpełniejszą istniejącą regułą krajową dotyczącą ograniczania poboru. GP-FCC przejmuje z niej rozdzielenie stanów pracy, weryfikacji typu i weryfikacji instalacji.

Nie znaleźliśmy żadnego europejskiego ani międzynarodowego zadania normalizacyjnego dotyczącego systemu regulacji mocy z art. 6a ani jego certyfikacji. Jeśli takie istnieje, prosimy o informację.

## 7 Od projektu do normy

Rząd nie powinien zależeć od dokumentu jednej firmy. Planowana droga:

1. **Publiczna konsultacja** niniejszego projektu, otwarta do 8 stycznia 2027 r., z opublikowaniem każdej uwagi i sposobu jej rozstrzygnięcia.
2. **Pilotaże i niezależne wdrożenia.** Późniejsze wydanie uznaje się za stabilne dopiero po co najmniej dwóch niezależnie zbudowanych wdrożeniach i jednej ocenionej instalacji.
3. **Porozumienie warsztatowe CENELEC (CWA).** Warsztat jest otwarty dla każdej zainteresowanej strony, prowadzi go komitet krajowy, a jego wynikiem jest dokument ważny przez 3 lata, który może później stać się specyfikacją techniczną lub normą europejską. Warsztat musi gościć komitet krajowy; operatorzy i regulatorzy zainteresowani tą drogą mogą to zgłosić w formie zgłoszenia.
4. **Przekazanie.** Gdy uznany podmiot przejmie prace, jego tekst będzie rozstrzygający, a to repozytorium stanie się jego zestawem testów.

## 8 Czego ten projekt jeszcze nie daje

- Pierwszy profil, S1, obejmuje jeden punkt przyłączenia, pobór mocy czynnej, jeden ograniczony w czasie przydział naraz i stały limit rezerwowy. Harmonogramy bloków czasowych na cały rok, limity wprowadzania mocy i kilka zasilań wymagają późniejszego profilu.
- Żaden sprzęt ani obiekt nie został według niego oceniony. 36 testów referencyjnych działa offline i ma charakter syntetyczny.
- Żadna jednostka oceniająca nie zgodziła się certyfikować według niego.
- Tłumaczenia są wspomagane maszynowo i nie zostały jeszcze zweryfikowane przez inżynierów, dla których dany język jest ojczysty. Wiążący jest tekst angielski.
