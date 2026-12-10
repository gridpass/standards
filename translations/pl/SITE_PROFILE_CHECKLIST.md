> Niniejszy dokument jest tłumaczeniem wspomaganym maszynowo wersji 0.2.1 specyfikacji GP-FCC (w języku angielskim) i nie został jeszcze zweryfikowany przez inżyniera, dla którego polski jest językiem ojczystym. Jedyną wiążącą wersją jest tekst angielski. Uwagi i poprawki prosimy zgłaszać pod adresem https://github.com/gridpass/standards.

# Lista kontrolna wypełnienia i odbioru profilu obiektu

Informacyjny formularz wypełnienia profilu SITE. Nie wolno kopiować syntetycznych wartości LAB do rzeczywistej instalacji. Każdy wpis musi mieć odniesienie do źródła, rewizję, właściciela i wynik weryfikacji. Wartość zastępcza lub szacunek nie jest zatwierdzonym uprawnieniem.

| Pozycja | Wymagany zapis | Właściciel odbioru |
|---|---|---|
| Granica przyłączenia i prawa | Schemat jednokreskowy PoC, identyfikator przyłączenia, posiadacz umowy, operator, napięcie, limity maksymalny i rezerwowy, zakres i czas trwania praw | Operator i podmiot posiadający przyłączenie |
| Inne ograniczenia elektryczne | Obowiązujące ograniczenia zabezpieczeń, prądu, mocy pozornej, mocy biernej, wprowadzania mocy, fazy i zasilania oraz ocena oddziaływania | Projektant elektryczny obiektu i operator |
| Uprawnienie i czas | Zatwierdzone odwzorowanie telesterowania, zakres walidacji pochodzenia, procedura uruchomienia dla epoki i numeru kolejnego, granica jakości UTC, wiek danych o stanie i polityka na wypadek utraty zegara | Operator / właściciel interfejsu |
| Pomiar | Niezależny przyrząd odniesienia, dokładność i niepewność, przekładnie CT/VT, wyrównanie czasu, interwał, opóźnienie, zakres i polityka jakości | Specjalista ds. pomiarów / oceniający |
| Kontrakt przejścia | Uzgodniona dopuszczalna obwiednia, pułap bezwzględny, budżety wykrycia i pełnej reakcji, zdarzenie odniesienia i rampa odzyskiwania | Operator i inżynier obiektu |
| Trwały stan rezerwowy | Rzeczywiste obciążenie niepodlegające ograniczeniu, użyteczny magazyn i rezerwy, uprawnienie do urządzeń, czas podtrzymania, scenariusze utraty i trwały stan docelowy | Eksploatacja obiektu i projektant elektryczny |
| Zabezpieczenia i przypisanie | Wymagana niezależna funkcja, zależności, zatwierdzone działanie końcowe, przypisanie sterowania, przekazanie i zabezpieczenia odbiorów krytycznych | Projektant elektryczny i zabezpieczeń obiektu |
| Kontrola zmian | Ocenione wersje, dopuszczalne zakresy parametrów, zmiany wymagające regresji lub ponownej oceny, odstęp badań kontrolnych, polityka rejestrowania | Dostawca, operator i jednostka oceniająca |
| Ocena | Plan badań, zapisy przyrządów, tożsamość oceniającego i zakres akredytacji lub upoważnienia w stosownych przypadkach, odbiory FAT i SAT | Niezależna jednostka oceniająca i operator |
| Wartość dla odbiorcy (osobno) | Uzgodniona użyteczna dodatkowa moc w podziale na przedziały, przerwy, ograniczenia, rezerwy i koszt odzyskiwania; stan wyjściowy i handlowe warunki akceptacji | Odbiorca i dostawca |

Każdą pozycję zapisać jako VERIFIED, OPEN, REJECTED lub NOT APPLICABLE wraz z uzasadnieniem. Wymagane pola profilu SITE, zatwierdzone warunki bezpieczeństwa i eksploatacji oraz mające zastosowanie dowody oceny muszą zostać zweryfikowane przed włączeniem w terenie. Schemat profilu i walidator semantyczny nie weryfikują prawnej ani inżynierskiej prawdziwości przywołanych dokumentów.
