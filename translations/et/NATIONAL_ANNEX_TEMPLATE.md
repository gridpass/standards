> Tegemist on GP-FCC väljaande 0.2.1 (inglise keeles) masinabil koostatud tõlkega, mida emakeelne insener ei ole veel läbi vaadanud. Ainus autoriteetne tekst on ingliskeelne; parandusettepanekuid ootame aadressil https://github.com/gridpass/standards.

# GP-FCC riikliku lisa mall

**Informatiivne | Väljaanne 0.2.1 | 10. detsember 2026**

GP-FCC 01 määrab paindliku ühenduse kontrolleri käitumise ja jätab arvud profiilile (GP-FCC 01, 4.2: „S1 jaoks ei ole üldiseid reageerimisaja ega ülekoormuse piire“). Riiklik lisa on koht, kus reguleerija, võrguettevõtja või riiklik standardimiskomitee kehtestab need arvud ja nimetab kohaldatavad riiklikud reeglid. Üks lisa riigi kohta või võrguettevõtja kohta, kui riiklikud reeglid jätavad valiku võrguettevõtjatele.

Kopeerige see fail asukohta `national/<country code>/ANNEX.md`, täitke iga rida ja saatke see tõmbepäringuna või avaldage ise. Tühi rida tähendab „otsustamata“; objekti profiil ei tohi tugineda otsustamata parameetrile.

## A. Identiteet

| Kirje | Sisu |
|---|---|
| Riik ja vajaduse korral võrguettevõtja või piirkond | |
| Väljaandja asutus ja tema volitus selle lisa väljaandmiseks | |
| Viidatud GP-FCC väljaanne ja profiil (näiteks 0.2, S1) | |
| Lisa versioon, kuupäev ja staatus (kavand, konsultatsioon, jõus) | |
| Märkuste kontakt | |
| Siduva teksti keel | |

## B. Õiguslik alus ja kohaldamisala

| ID | Otsus | Sisu |
|---|---|---|
| NA-01 | Riiklik õigusakt, mis lubab paindlikke ühendamislepinguid (seadus, võrgueeskiri, tariifiotsus, võrguettevõtja reegel), koos viitega | |
| NA-02 | Kliendiklassid, pingetasemed ja ühendusvõimsused, millele lisa kohaldub | |
| NA-03 | Kes on dokumendi GP-FCC 01 FCC-004 „võrguettevõtja“ ja „volitus“ (jaotusvõrguettevõtja, põhivõrguettevõtja, delegeeritud platvorm) | |
| NA-04 | Riiklikud reeglid, mis on GP-FCC suhtes ülimuslikud (GP-FCC 01, 2.3), loetletud viidetega | |
| NA-05 | Funktsioonid väljaspool S1, mida riiklikud reeglid lisaks nõuavad (ekspordi piiramine, reaktiivvõimsus, faasivool; GP-FCC 01, 1.3) ja neid reguleerivad dokumendid | |

## C. Riiklikult kehtestatavad parameetrid

Iga parameeter on objekti profiili väli (`schemas/profile.schema.json`). Esitage kindel väärtus, lubatud vahemik või reegel, mille järgi võrguettevõtja selle objekti jaoks määrab. Märkige reegli allikas.

| ID | Profiili väli | Tähendus | Riiklik väärtus, vahemik või reegel |
|---|---|---|---|
| NA-10 | `fallback_w` | Kuidas tagavara ülempiir F tuletatakse (näiteks ühendamislepingus sätestatud kindel võimsus) | |
| NA-11 | `max_import_w` | Kuidas maksimaalne ülempiir M tuletatakse | |
| NA-12 | `max_allowance_ms` | Ühe võimsusloa pikim kehtivus | |
| NA-13 | `detection_budget_ms` | Pikim aeg valmisoleku tingimuse kadumise avastamiseks | |
| NA-14 | `response_budget_ms` | Pikim aeg sündmusest kuni impordini vähendatud piirangul või sellest allpool, avastamine kaasa arvatud | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Kas import võib reageerimise ajaeelarve jooksul jääda vähendatud piirangust kõrgemaks ja milline lagi siis kehtib | |
| NA-16 | `measurement_interval_ms` | Etalonmõõtmise keskmistamise intervall | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Lubatud mõõtemääramatus ja minimaalne juhtimisvaru | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Hindamisperiood ning mõõtmise ja võrguettevõtja tee seisundi maksimaalne vanus | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Aja kvaliteet | |
| NA-20 | `max_recovery_ramp_w_per_s` | Impordi kiireim lubatud kasv pärast piirangu lõppu | |

## D. Liides, mõõtmine ja kaitse

| ID | Otsus | Sisu |
|---|---|---|
| NA-30 | Telejuhtimisliides, mis edastab võimsusloa (protokoll, väljaanne, võrguettevõtja profiil), ja selle vastendus kanoonilise käsuga (`schemas/command.schema.json`) | |
| NA-31 | Kuidas käsu päritolu valideeritakse ja millised turvanõuded kehtivad (FCC-004) | |
| NA-32 | Aktsepteeritavad ajaallikad ja kellakao poliitika (FCC-007) | |
| NA-33 | Etaloninstrument: nõutav täpsusklass, omand ja kas arveldusarvesti võib seda täita (FCC-016) | |
| NA-34 | Millal on nõutav sõltumatu kaitsefunktsioon ja millised lõpptoimingud on lubatud (FCC-011, FCC-017) | |
| NA-35 | Taasaktiveerimine: kes võib seda volitada ja mil viisil (FCC-009, FCC-012) | |

## E. Hindamine ja elutsükkel

| ID | Otsus | Sisu |
|---|---|---|
| NA-40 | Dokumendi GP-FCC 02 hindamistasemed (L0 kuni L3), mis on enne käitamist nõutavad kliendiklassi kaupa | |
| NA-41 | Hindamiseks tunnustatud asutused ja tunnustamise alus | |
| NA-42 | Kas teises riigis tunnustatud asutuse tüübihindamist (L2) aktsepteeritakse | |
| NA-43 | Perioodilise kontrolli intervall ja mis käivitab uuestihindamise (FCC-024) | |
| NA-44 | Tõendite säilitamise tähtaeg, kes pääseb kirjetele ligi ja andmekaitse alus (FCC-019, FCC-021) | |
| NA-45 | Intsidentidest ja mittevastavatest intervallidest teatamine: kellele, kui kiiresti (FCC-025) | |
| NA-46 | Mittevastava intervalli tagajärg ühendamislepingu alusel (ainult viide; ärilised tingimused jäävad GP-FCC-st välja) | |

## F. Mida lisa muuta ei saa

Lisa kehtestab väärtusi ja nimetab asutusi. See ei muuda käitumist, mis teeb kaks teostust vahetatavaks. Järgmine kehtib igas riigis (GP-FCC 01, 2.3):

1. Kehtetu, hilinenud, korduv või autentimata käsk ei leevenda kunagi piirangut (FCC-005).
2. Uus vastuvõetud võimsusluba asendab eelmise täielikult (FCC-006).
3. Kehtiva aktiivse võimsusloata ja täieliku valmisolekuta on piiranguks tagavara ülempiir F (FCC-007, FCC-010).
4. Valmisoleku tingimuse kadumine deaktiveerib kontrolleri ja kõrvaldab võimsusloa (FCC-011).
5. Midagi ei taastata automaatselt: vaja on uut käsku ja volitatud taasaktiveerimist (FCC-012).
6. Vastavust hinnatakse sõltumatu mõõtmise põhjal ühenduspunktis, määramatus loetakse objekti kahjuks (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Katsehinnang, elektriline olek ja tõendite kvaliteet registreeritakse eraldi (FCC-022).

Riiklik vajadus, mis on vastuolus ühega neist, on märkus spetsifikatsioonile, mitte lisa kirje. Tõstatage see teemana, et järgmine väljaanne saaks selle kõigi jaoks lahendada.

## G. Kõrvalekalded ja lahtised punktid

| Punkt või väli | Riiklik kõrvalekalle või lahtine küsimus | Põhjus | Tõstatatud ülespoole (teema link) |
|---|---|---|---|
| | | | |
