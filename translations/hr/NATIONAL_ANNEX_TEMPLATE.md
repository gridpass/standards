> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# Predložak nacionalnog priloga GP-FCC

**Informativno | Izdanje 0.2.1 | 10. prosinca 2026.**

GP-FCC 01 utvrđuje ponašanje regulacijskog uređaja fleksibilnog priključka, a brojčane vrijednosti prepušta profilu (GP-FCC 01, 4.2: „Ne postoje opća ograničenja vremena odziva ni odstupanja za S1”). Nacionalni prilog je mjesto na kojem regulator, operator sustava ili nacionalni odbor za norme određuje te vrijednosti i imenuje nacionalna pravila koja se primjenjuju. Jedan prilog po državi, ili po operatoru ako nacionalna pravila taj izbor prepuštaju operatorima.

Kopirajte ovu datoteku u `national/<country code>/ANNEX.md`, popunite svaki redak i pošaljite je kao pull request ili je objavite sami. Prazan redak znači „nije odlučeno”; profil lokacije ne može se osloniti na neodlučen parametar.

## A. Identitet

| Stavka | Unos |
|---|---|
| Država i, prema potrebi, operator ili regija | |
| Tijelo koje izdaje i njegova ovlast za izdavanje ovog priloga | |
| Navedeno izdanje i profil GP-FCC (na primjer 0.2, S1) | |
| Verzija priloga, datum i status (nacrt, savjetovanje, na snazi) | |
| Kontakt za komentare | |
| Jezik obvezujućeg teksta | |

## B. Pravna osnova i područje primjene

| ID | Odluka | Unos |
|---|---|---|
| NA-01 | Nacionalni instrument koji dopušta fleksibilne ugovore o priključenju (zakon, mrežna pravila, odluka o tarifama, pravilo operatora), s referencom | |
| NA-02 | Klase kupaca, naponske razine i priključni kapaciteti na koje se prilog primjenjuje | |
| NA-03 | Tko je „operator” i „ovlast” iz GP-FCC 01 FCC-004 (operator distribucijskog sustava, operator prijenosnog sustava, delegirana platforma) | |
| NA-04 | Nacionalna pravila koja imaju prednost pred GP-FCC (GP-FCC 01, 2.3), navedena referencom | |
| NA-05 | Funkcije izvan S1 koje nacionalna pravila dodatno zahtijevaju (ograničenje isporuke, jalova snaga, struja faze; GP-FCC 01, 1.3) i dokumenti koji ih uređuju | |

## C. Nacionalno određeni parametri

Svaki parametar je polje profila lokacije (`schemas/profile.schema.json`). Navedite fiksnu vrijednost, dopušteni raspon ili pravilo prema kojem operator određuje vrijednost za lokaciju. Navedite izvor pravila.

| ID | Polje profila | Značenje | Nacionalna vrijednost, raspon ili pravilo |
|---|---|---|---|
| NA-10 | `fallback_w` | Kako se izvodi zamjenska gornja granica F (na primjer nepromjenjivi kapacitet iz ugovora o priključenju) | |
| NA-11 | `max_import_w` | Kako se izvodi najveća gornja granica M | |
| NA-12 | `max_allowance_ms` | Najdulja valjanost jednog dopuštenja | |
| NA-13 | `detection_budget_ms` | Najdulje vrijeme za detekciju gubitka uvjeta spremnosti | |
| NA-14 | `response_budget_ms` | Najdulje vrijeme od događaja do preuzimanja na sniženom ograničenju ili ispod njega, uključujući detekciju | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Smije li preuzimanje ostati iznad sniženog ograničenja tijekom proračuna odziva i koji se prag tada primjenjuje | |
| NA-16 | `measurement_interval_ms` | Interval usrednjavanja referentnog mjerenja | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Dopuštena mjerna nesigurnost i najmanja regulacijska margina | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Razdoblje vrednovanja i najveće starosti mjerenja i ispravnosti puta prema operatoru | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Kvaliteta vremena | |
| NA-20 | `max_recovery_ramp_w_per_s` | Najbrži dopušteni porast preuzimanja nakon završetka ograničenja | |

## D. Sučelje, mjerenje i zaštita

| ID | Odluka | Unos |
|---|---|---|
| NA-30 | Sučelje daljinskog vođenja koje prenosi dopuštenje (protokol, izdanje, profil operatora) i njegovo preslikavanje na kanonsku naredbu (`schemas/command.schema.json`) | |
| NA-31 | Kako se provjerava podrijetlo naredbe i koji se sigurnosni zahtjevi primjenjuju (FCC-004) | |
| NA-32 | Prihvaćeni izvori vremena i politika gubitka sata (FCC-007) | |
| NA-33 | Referentni instrument: potreban razred točnosti, vlasništvo i smije li ga zamijeniti obračunsko brojilo (FCC-016) | |
| NA-34 | Kada se zahtijeva neovisna zaštitna funkcija i koje su završne radnje dopuštene (FCC-011, FCC-017) | |
| NA-35 | Ponovna aktivacija: tko je smije odobriti i kojim sredstvima (FCC-009, FCC-012) | |

## E. Ocjenjivanje i životni ciklus

| ID | Odluka | Unos |
|---|---|---|
| NA-40 | Razine ocjenjivanja iz GP-FCC 02 (L0 do L3) potrebne prije pogona, po klasi kupaca | |
| NA-41 | Tijela priznata za ocjenjivanje i osnova tog priznanja | |
| NA-42 | Prihvaća li se tipsko ocjenjivanje (L2) koje je provelo priznato tijelo u drugoj državi | |
| NA-43 | Interval periodične provjere i što pokreće ponovno ocjenjivanje (FCC-024) | |
| NA-44 | Razdoblje čuvanja dokaza, tko smije pristupiti zapisima i osnova za zaštitu podataka (FCC-019, FCC-021) | |
| NA-45 | Izvješćivanje o incidentima i neusklađenim intervalima: kome, koliko brzo (FCC-025) | |
| NA-46 | Posljedica neusklađenog intervala prema ugovoru o priključenju (samo referenca; komercijalni uvjeti ostaju izvan GP-FCC) | |

## F. Što prilog ne može promijeniti

Prilog određuje vrijednosti i imenuje ovlasti. Ne mijenja ponašanje zbog kojeg su dvije implementacije zamjenjive. Sljedeće vrijedi u svakoj državi (GP-FCC 01, 2.3):

1. Nevaljana, zakašnjela, ponovljena ili neautentificirana naredba nikada ne ublažava ograničenje (FCC-005).
2. Novo prihvaćeno dopuštenje u potpunosti zamjenjuje prethodno (FCC-006).
3. Bez valjanog, aktivnog dopuštenja i pune spremnosti, ograničenje je zamjenska gornja granica F (FCC-007, FCC-010).
4. Gubitak uvjeta spremnosti deaktivira regulacijski uređaj i odbacuje dopuštenje (FCC-011).
5. Ništa se ne obnavlja automatski: potrebni su nova naredba i ovlaštena ponovna aktivacija (FCC-012).
6. Usklađenost se ocjenjuje prema neovisnom mjerenju na priključnom mjestu, pri čemu nesigurnost ide na štetu lokacije (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Ishod ispitivanja, električni status i kvaliteta dokaza bilježe se zasebno (FCC-022).

Nacionalna potreba koja proturječi jednome od ovih pravila komentar je na specifikaciju, a ne unos u prilogu. Prijavite je kao issue kako bi je sljedeće izdanje moglo riješiti za sve.

## G. Odstupanja i otvorena pitanja

| Točka ili polje | Nacionalno odstupanje ili otvoreno pitanje | Razlog | Prijavljeno prema gore (poveznica na issue) |
|---|---|---|---|
| | | | |
