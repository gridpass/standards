> Tai mašininiu būdu padedant parengtas GP-FCC 0.2.1 redakcijos (anglų k.) vertimas, kurio dar neperžiūrėjo gimtąja lietuvių kalba kalbantis inžinierius. Vienintelė autentiška versija yra anglų kalbos tekstas. Pataisymų laukiame adresu https://github.com/gridpass/standards.

# GP-FCC nacionalinio priedo šablonas

**Informacinis | 0.2.1 redakcija | 2026 m. gruodžio 10 d.**

GP-FCC 01 nustato lankstaus prijungimo valdiklio elgseną, o skaičius palieka profiliui (GP-FCC 01, 4.2: „There are no universal S1 response-time or excursion limits“). Nacionalinis priedas yra vieta, kur reguliavimo institucija, sistemos operatorius ar nacionalinis standartizacijos komitetas nustato tuos skaičius ir įvardija taikomas nacionalines taisykles. Vienas priedas kiekvienai šaliai arba kiekvienam operatoriui, kai nacionalinės taisyklės pasirinkimą palieka operatoriams.

Nukopijuokite šį failą į `national/<country code>/ANNEX.md`, užpildykite kiekvieną eilutę ir pateikite jį kaip pull request arba paskelbkite patys. Tuščia eilutė reiškia „nenuspręsta“; objekto profilis negali remtis nenuspręstu parametru.

## A. Tapatybė

| Punktas | Įrašas |
|---|---|
| Šalis ir, kai taikoma, operatorius ar regionas | |
| Priedą išduodanti įstaiga ir jos įgaliojimas jį išduoti | |
| Nurodoma GP-FCC redakcija ir profilis (pavyzdžiui, 0.2, S1) | |
| Priedo versija, data ir statusas (projektas, konsultacija, galioja) | |
| Kontaktas pastaboms | |
| Privalomojo teksto kalba | |

## B. Teisinis pagrindas ir taikymo sritis

| ID | Sprendimas | Įrašas |
|---|---|---|
| NA-01 | Nacionalinė priemonė, kuri leidžia lankstaus prijungimo susitarimus (įstatymas, tinklo kodeksas, tarifo sprendimas, operatoriaus taisyklė), su nuoroda | |
| NA-02 | Vartotojų klasės, įtampos lygiai ir prijungimo pajėgumai, kuriems taikomas priedas | |
| NA-03 | Kas yra GP-FCC 01 FCC-004 „operatorius“ ir „įgaliojimo suteikėjas“ (skirstymo operatorius, perdavimo operatorius, deleguota platforma) | |
| NA-04 | Nacionalinės taisyklės, kurios turi viršenybę prieš GP-FCC (GP-FCC 01, 2.3), išvardytos pagal nuorodą | |
| NA-05 | S1 neapimamos funkcijos, kurių papildomai reikalauja nacionalinės taisyklės (eksporto ribojimas, reaktyvioji galia, fazės srovė; GP-FCC 01, 1.3), ir jas reglamentuojantys dokumentai | |

## C. Nacionaliniu lygiu nustatomi parametrai

Kiekvienas parametras yra objekto profilio laukas (`schemas/profile.schema.json`). Nurodykite pastovią vertę, leidžiamą intervalą arba taisyklę, pagal kurią operatorius ją nustato objektui. Nurodykite taisyklės šaltinį.

| ID | Profilio laukas | Reikšmė | Nacionalinė vertė, intervalas ar taisyklė |
|---|---|---|---|
| NA-10 | `fallback_w` | Kaip nustatoma atsarginė viršutinė riba F (pavyzdžiui, prijungimo susitarime nurodytas garantuojamasis pajėgumas) | |
| NA-11 | `max_import_w` | Kaip nustatoma didžiausia viršutinė riba M | |
| NA-12 | `max_allowance_ms` | Ilgiausias vieno leidimo galiojimas | |
| NA-13 | `detection_budget_ms` | Ilgiausias laikas parengties sąlygos praradimui aptikti | |
| NA-14 | `response_budget_ms` | Ilgiausias laikas nuo įvykio iki importo, ne didesnio už sumažintą ribą, įskaitant aptikimą | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Ar reakcijos laiko biudžeto metu importas gali likti virš sumažintos ribos ir kokia viršutinė riba tuomet taikoma | |
| NA-16 | `measurement_interval_ms` | Etaloninio matavimo vidurkinimo intervalas | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Leidžiama matavimo neapibrėžtis ir mažiausia valdymo atsarga | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Vertinimo periodas ir didžiausias matavimo bei operatoriaus ryšio būklės duomenų amžius | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Laiko kokybė | |
| NA-20 | `max_recovery_ramp_w_per_s` | Didžiausia leidžiama importo didinimo sparta pasibaigus apribojimui | |

## D. Sąsaja, matavimas ir apsauga

| ID | Sprendimas | Įrašas |
|---|---|---|
| NA-30 | Televaldymo sąsaja, perduodanti leidimą (protokolas, redakcija, operatoriaus profilis), ir jos susiejimas su kanonine komanda (`schemas/command.schema.json`) | |
| NA-31 | Kaip patikrinama komandos kilmė ir kokie saugumo reikalavimai taikomi (FCC-004) | |
| NA-32 | Priimami laiko šaltiniai ir laikrodžio praradimo tvarka (FCC-007) | |
| NA-33 | Etaloninis prietaisas: reikalaujama tikslumo klasė, nuosavybė ir ar gali būti naudojamas atsiskaitomasis skaitiklis (FCC-016) | |
| NA-34 | Kada reikalinga nepriklausoma apsaugos funkcija ir kokie galutiniai veiksmai leidžiami (FCC-011, FCC-017) | |
| NA-35 | Pakartotinis aktyvavimas: kas gali jį leisti ir kokiomis priemonėmis (FCC-009, FCC-012) | |

## E. Vertinimas ir gyvavimo ciklas

| ID | Sprendimas | Įrašas |
|---|---|---|
| NA-40 | GP-FCC 02 vertinimo lygiai (nuo L0 iki L3), reikalaujami prieš eksploatavimą, pagal vartotojų klasę | |
| NA-41 | Vertinti pripažintos įstaigos ir to pripažinimo pagrindas | |
| NA-42 | Ar pripažįstamas kitos šalies pripažintos įstaigos atliktas tipo vertinimas (L2) | |
| NA-43 | Periodinės patikros intervalas ir kas lemia pakartotinį vertinimą (FCC-024) | |
| NA-44 | Įrodymų saugojimo laikotarpis, kas gali susipažinti su įrašais ir duomenų apsaugos pagrindas (FCC-019, FCC-021) | |
| NA-45 | Pranešimas apie incidentus ir apie neatitinkančius intervalus: kam ir per kiek laiko (FCC-025) | |
| NA-46 | Neatitinkančio intervalo pasekmė pagal prijungimo susitarimą (tik nuoroda; komercinės sąlygos lieka už GP-FCC ribų) | |

## F. Ko priedas negali keisti

Priedas nustato vertes ir įvardija institucijas. Jis nekeičia elgsenos, dėl kurios du įgyvendinimai yra tarpusavyje pakeičiami. Toliau nurodyta galioja kiekvienoje šalyje (GP-FCC 01, 2.3):

1. Negaliojanti, pavėluota, pakartota ar nepatvirtinto autentiškumo komanda niekada nepanaikina ribos (FCC-005).
2. Naujas priimtas leidimas visiškai pakeičia ankstesnį (FCC-006).
3. Kai nėra galiojančio, aktyvaus leidimo ir visos parengties, riba yra atsarginė viršutinė riba F (FCC-007, FCC-010).
4. Praradus parengties sąlygą, valdiklis deaktyvuojamas, o leidimas panaikinamas (FCC-011).
5. Niekas neatkuriama savaime: reikia naujos komandos ir įgalioto pakartotinio aktyvavimo (FCC-012).
6. Atitiktis vertinama pagal nepriklausomą matavimą prijungimo taške, o neapibrėžtis skaičiuojama objekto nenaudai (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Bandymo išvada, elektrinė būsena ir įrodymų kokybė registruojamos atskirai (FCC-022).

Nacionalinis poreikis, prieštaraujantis vienai iš šių nuostatų, yra pastaba dėl specifikacijos, o ne priedo įrašas. Pateikite ją kaip issue, kad kita redakcija galėtų tai išspręsti visiems.

## G. Nukrypimai ir neišspręsti klausimai

| Punktas ar laukas | Nacionalinis nukrypimas arba neišspręstas klausimas | Priežastis | Pateikta rengėjams (issue nuoroda) |
|---|---|---|---|
| | | | |
