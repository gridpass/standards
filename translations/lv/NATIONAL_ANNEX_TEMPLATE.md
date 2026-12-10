> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC valsts pielikuma veidne

**Informatīvs | Izdevums 0.2.1 | 2026. gada 10. decembrī**

GP-FCC 01 nosaka elastīgā pieslēguma kontroliera uzvedību, bet skaitļus atstāj profilam (GP-FCC 01, 4.2: "Nav universālu S1 reakcijas laika vai pārsnieguma robežu"). Valsts pielikums ir vieta, kur regulators, sistēmas operators vai valsts standartizācijas komiteja nosaka šos skaitļus un norāda piemērojamos valsts noteikumus. Viens pielikums katrai valstij vai katram operatoram, ja valsts noteikumi izvēli atstāj operatoriem.

Nokopējiet šo failu uz `national/<country code>/ANNEX.md`, aizpildiet katru rindu un nosūtiet to kā pull request vai publicējiet pats. Tukša rinda nozīmē "nav izlemts"; objekta profils nedrīkst balstīties uz neizlemtu parametru.

## A. Identitāte

| Postenis | Ieraksts |
|---|---|
| Valsts un, ja piemērojams, operators vai reģions | |
| Izdevēja institūcija un tās pilnvaras izdot šo pielikumu | |
| Norādītais GP-FCC izdevums un profils (piemēram, 0.2, S1) | |
| Pielikuma versija, datums un statuss (projekts, apspriešana, spēkā) | |
| Kontaktpersona atsauksmēm | |
| Saistošā teksta valoda | |

## B. Tiesiskais pamats un darbības joma

| ID | Lēmums | Ieraksts |
|---|---|---|
| NA-01 | Valsts tiesību akts, kas pieļauj elastīga pieslēguma līgumus (likums, tīkla kodekss, tarifu lēmums, operatora noteikums), ar atsauci | |
| NA-02 | Klientu klases, sprieguma līmeņi un pieslēguma jaudas, uz kurām attiecas pielikums | |
| NA-03 | Kas ir GP-FCC 01 FCC-004 minētais "operators" un "pilnvara" (sadales operators, pārvades operators, deleģēta platforma) | |
| NA-04 | Valsts noteikumi, kas ir prioritāri pār GP-FCC (GP-FCC 01, 2.3), uzskaitīti ar atsauci | |
| NA-05 | Funkcijas ārpus S1, ko valsts noteikumi prasa papildus (ievadīšanas tīklā ierobežošana, reaktīvā jauda, fāzes strāva; GP-FCC 01, 1.3), un dokumenti, kas tās regulē | |

## C. Valsts līmenī noteiktie parametri

Katrs parametrs ir objekta profila lauks (`schemas/profile.schema.json`). Norādiet fiksētu vērtību, pieļaujamo diapazonu vai noteikumu, pēc kura operators to nosaka objektam. Norādiet noteikuma avotu.

| ID | Profila lauks | Nozīme | Valsts vērtība, diapazons vai noteikums |
|---|---|---|---|
| NA-10 | `fallback_w` | Kā tiek noteikta rezerves robeža F (piemēram, konstantā jauda pieslēguma līgumā) | |
| NA-11 | `max_import_w` | Kā tiek noteikta maksimālā robeža M | |
| NA-12 | `max_allowance_ms` | Vienas atļaujas ilgākais derīguma termiņš | |
| NA-13 | `detection_budget_ms` | Ilgākais laiks, lai konstatētu gatavības nosacījuma zudumu | |
| NA-14 | `response_budget_ms` | Ilgākais laiks no notikuma līdz brīdim, kad jaudas ņemšana ir vienāda ar samazināto robežu vai zemāka par to, ieskaitot konstatēšanu | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Vai jaudas ņemšana reakcijas laika budžeta laikā drīkst palikt virs samazinātās robežas un kāda augšējā robeža tad ir spēkā | |
| NA-16 | `measurement_interval_ms` | References mērījuma vidējošanas intervāls | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Pieļaujamā mērījuma nenoteiktība un minimālā vadības rezerve | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Izvērtēšanas periods un mērījuma un operatora ceļa veselības datu maksimālais vecums | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Laika kvalitāte | |
| NA-20 | `max_recovery_ramp_w_per_s` | Ātrākais pieļaujamais jaudas ņemšanas pieaugums pēc ierobežojuma beigām | |

## D. Saskarne, mērīšana un aizsardzība

| ID | Lēmums | Ieraksts |
|---|---|---|
| NA-30 | Televadības saskarne, kas pārraida atļauju (protokols, izdevums, operatora profils), un tās kartēšana uz kanonisko komandu (`schemas/command.schema.json`) | |
| NA-31 | Kā tiek validēta komandas izcelsme un kādas drošības prasības ir piemērojamas (FCC-004) | |
| NA-32 | Pieņemtie laika avoti un pulksteņa zuduma politika (FCC-007) | |
| NA-33 | References instruments: nepieciešamā precizitātes klase, piederība un tas, vai var izmantot norēķinu skaitītāju (FCC-016) | |
| NA-34 | Kad ir nepieciešama neatkarīga aizsardzības funkcija un kādas gala darbības ir pieļaujamas (FCC-011, FCC-017) | |
| NA-35 | Atkārtota bruņošana: kas to drīkst pilnvarot un ar kādiem līdzekļiem (FCC-009, FCC-012) | |

## E. Novērtēšana un dzīves cikls

| ID | Lēmums | Ieraksts |
|---|---|---|
| NA-40 | GP-FCC 02 novērtēšanas līmeņi (no L0 līdz L3), kas nepieciešami pirms ekspluatācijas, katrai klientu klasei | |
| NA-41 | Struktūras, kas atzītas novērtēšanai, un šīs atzīšanas pamats | |
| NA-42 | Vai tiek pieņemta citā valstī atzītas struktūras veikta tipa novērtēšana (L2) | |
| NA-43 | Periodiskās pārbaudes intervāls un tas, kas izraisa atkārtotu novērtēšanu (FCC-024) | |
| NA-44 | Pierādījumu glabāšanas termiņš, kas drīkst piekļūt ierakstiem, un datu aizsardzības pamats (FCC-019, FCC-021) | |
| NA-45 | Incidentu un neatbilstošu intervālu ziņošana: kam un cik ātri (FCC-025) | |
| NA-46 | Neatbilstoša intervāla sekas pieslēguma līguma ietvaros (tikai atsauce; komerciālie noteikumi paliek ārpus GP-FCC) | |

## F. Ko pielikums nevar mainīt

Pielikums nosaka vērtības un nosauc pilnvarotās institūcijas. Tas nemaina uzvedību, kas padara divas ieviešanas savstarpēji aizvietojamas. Turpmāk minētais ir spēkā katrā valstī (GP-FCC 01, 2.3):

1. Nederīga, novēlota, atkārtota vai neautentificēta komanda nekad neatslābina robežu (FCC-005).
2. Jauna pieņemta atļauja pilnībā aizstāj iepriekšējo (FCC-006).
3. Ja nav derīgas, aktīvas atļaujas un pilnas gatavības, robeža ir rezerves robeža F (FCC-007, FCC-010).
4. Gatavības nosacījuma zudums atbruņo kontrolieri un atmet atļauju (FCC-011).
5. Nekas netiek atjaunots automātiski: ir nepieciešama jauna komanda un pilnvarota atkārtota bruņošana (FCC-012).
6. Atbilstību vērtē pēc neatkarīga mērījuma pieslēgumpunktā, mērījuma nenoteiktību ieskaitot pret objektu (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Pārbaudes spriedums, elektriskais stāvoklis un pierādījumu kvalitāte tiek ierakstīti atsevišķi (FCC-022).

Valsts vajadzība, kas ir pretrunā ar kādu no šiem noteikumiem, ir komentārs par specifikāciju, nevis pielikuma ieraksts. Iesniedziet to kā issue, lai nākamais izdevums to varētu atrisināt visiem.

## G. Atkāpes un atklātie jautājumi

| Klauzula vai lauks | Valsts atkāpe vai atklātais jautājums | Iemesls | Iesniegts augšupējai pusei (issue saite) |
|---|---|---|---|
| | | | |
