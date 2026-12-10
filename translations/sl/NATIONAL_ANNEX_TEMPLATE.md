> To je strojno podprt prevod izdaje 0.2.1 specifikacije GP-FCC (angleški izvirnik), ki ga še ni pregledal inženir, ki je materni govorec slovenščine. Edino veljavno besedilo je angleško. Popravki so dobrodošli na https://github.com/gridpass/standards.

# Predloga nacionalnega dodatka GP-FCC

**Informativno | Izdaja 0.2.1 | 10. decembra 2026**

GP-FCC 01 določa delovanje krmilnika prožne priključitve, številke pa prepušča profilu (GP-FCC 01, 4.2: „Splošnih mejnih vrednosti odzivnega časa ali prekoračitev za S1 ni“). Nacionalni dodatek je mesto, kjer regulativni organ, operater sistema ali nacionalni odbor za standardizacijo določi te številke in navede nacionalna pravila, ki veljajo. En dodatek na državo ali na operaterja, kjer nacionalna pravila izbiro prepuščajo operaterjem.

To datoteko kopirajte v `national/<country code>/ANNEX.md`, izpolnite vsako vrstico in jo pošljite kot zahtevek za združitev (pull request) ali objavite sami. Prazna vrstica pomeni „ni odločeno“; profil lokacije se ne more opirati na neodločen parameter.

## A. Identiteta

| Postavka | Vnos |
|---|---|
| Država in, kjer je primerno, operater ali regija | |
| Izdajatelj in njegovo pooblastilo za izdajo tega dodatka | |
| Navedena izdaja in profil GP-FCC (na primer 0.2, S1) | |
| Različica dodatka, datum in status (osnutek, posvetovanje, v veljavi) | |
| Kontakt za pripombe | |
| Jezik zavezujočega besedila | |

## B. Pravna podlaga in področje uporabe

| ID | Odločitev | Vnos |
|---|---|---|
| NA-01 | Nacionalni instrument, ki dovoljuje sporazume o prožni priključitvi (zakon, omrežna pravila, odločitev o tarifah, pravilo operaterja), s sklicem | |
| NA-02 | Razredi odjemalcev, napetostne ravni in priključne zmogljivosti, za katere se dodatek uporablja | |
| NA-03 | Kdo je „operater“ in „pooblastilo“ iz GP-FCC 01 FCC-004 (operater distribucijskega sistema, operater prenosnega sistema, pooblaščena platforma) | |
| NA-04 | Nacionalna pravila, ki imajo prednost pred GP-FCC (GP-FCC 01, 2.3), našteta s sklici | |
| NA-05 | Funkcije zunaj S1, ki jih nacionalna pravila zahtevajo dodatno (omejevanje oddaje, jalova moč, fazni tok; GP-FCC 01, 1.3), in dokumenti, ki jih urejajo | |

## C. Nacionalno določeni parametri

Vsak parameter je polje profila lokacije (`schemas/profile.schema.json`). Navedite fiksno vrednost, dovoljeno območje ali pravilo, po katerem jo operater določi za lokacijo. Navedite vir pravila.

| ID | Polje profila | Pomen | Nacionalna vrednost, območje ali pravilo |
|---|---|---|---|
| NA-10 | `fallback_w` | Kako se izpelje nadomestna zgornja meja F (na primer iz fiksne zmogljivosti v priključni pogodbi) | |
| NA-11 | `max_import_w` | Kako se izpelje največja zgornja meja M | |
| NA-12 | `max_allowance_ms` | Najdaljša veljavnost enega dovolila | |
| NA-13 | `detection_budget_ms` | Najdaljši čas za zaznavanje izgube pogoja pripravljenosti | |
| NA-14 | `response_budget_ms` | Najdaljši čas od dogodka do odjema na znižani omejitvi ali pod njo, vključno z zaznavanjem | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Ali lahko odjem med proračunom odziva ostane nad znižano omejitvijo in kateri strop potem velja | |
| NA-16 | `measurement_interval_ms` | Interval povprečenja referenčne meritve | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Dovoljena merilna negotovost in najmanjša krmilna rezerva | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Obdobje vrednotenja in največji starosti meritve in brezhibnosti poti do operaterja | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Kakovost časa | |
| NA-20 | `max_recovery_ramp_w_per_s` | Največja dovoljena hitrost naraščanja odjema po koncu omejitve | |

## D. Vmesnik, meritve in zaščita

| ID | Odločitev | Vnos |
|---|---|---|
| NA-30 | Telekrmilni vmesnik, ki prenaša dovolilo (protokol, izdaja, profil operaterja), in njegova preslikava na kanonični ukaz (`schemas/command.schema.json`) | |
| NA-31 | Kako se potrdi izvor ukaza in katere varnostne zahteve veljajo (FCC-004) | |
| NA-32 | Sprejeti viri časa in politika ob izgubi ure (FCC-007) | |
| NA-33 | Referenčni instrument: zahtevani razred točnosti, lastništvo in ali lahko služi obračunski merilnik (FCC-016) | |
| NA-34 | Kdaj je zahtevana neodvisna zaščitna funkcija in katera končna dejanja so dovoljena (FCC-011, FCC-017) | |
| NA-35 | Ponovna aktivacija: kdo jo sme odobriti in na kakšen način (FCC-009, FCC-012) | |

## E. Ocenjevanje in življenjski cikel

| ID | Odločitev | Vnos |
|---|---|---|
| NA-40 | Ravni ocenjevanja iz GP-FCC 02 (L0 do L3), zahtevane pred obratovanjem, po razredih odjemalcev | |
| NA-41 | Organi, priznani za ocenjevanje, in podlaga za to priznanje | |
| NA-42 | Ali se sprejme tipsko ocenjevanje (L2), ki ga je opravil priznan organ v drugi državi | |
| NA-43 | Interval periodičnega preverjanja in kaj sproži ponovno ocenjevanje (FCC-024) | |
| NA-44 | Obdobje hrambe dokazov, kdo ima dostop do zapisov in podlaga za varstvo podatkov (FCC-019, FCC-021) | |
| NA-45 | Poročanje o incidentih in neskladnih intervalih: komu in kako hitro (FCC-025) | |
| NA-46 | Posledica neskladnega intervala po priključni pogodbi (samo sklic; komercialni pogoji ostajajo zunaj GP-FCC) | |

## F. Česar dodatek ne more spremeniti

Dodatek določa vrednosti in imenuje pristojne organe. Ne spreminja delovanja, zaradi katerega sta dve izvedbi zamenljivi. Naslednje velja v vsaki državi (GP-FCC 01, 2.3):

1. Neveljaven, zakasnel, ponovljen ali neoverjen ukaz nikoli ne sprosti omejitve (FCC-005).
2. Novo sprejeto dovolilo popolnoma nadomesti prejšnje (FCC-006).
3. Brez veljavnega, aktivnega dovolila in polne pripravljenosti je omejitev nadomestna zgornja meja F (FCC-007, FCC-010).
4. Izguba pogoja pripravljenosti deaktivira krmilnik in zavrže dovolilo (FCC-011).
5. Nič se ne obnovi samodejno: potrebna sta nov ukaz in pooblaščena ponovna aktivacija (FCC-012).
6. Skladnost se presoja po neodvisni meritvi v priključni točki, pri čemer gre negotovost v breme lokacije (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Preskusna presoja, električno stanje in kakovost dokazov se beležijo ločeno (FCC-022).

Nacionalna potreba, ki je v nasprotju s katero od teh točk, je pripomba k specifikaciji, ne vnos v dodatek. Podajte jo kot prijavo (issue), da jo lahko naslednja izdaja razreši za vse.

## G. Odstopanja in odprte točke

| Točka ali polje | Nacionalno odstopanje ali odprto vprašanje | Razlog | Poslano navzgor (povezava do prijave) |
|---|---|---|---|
| | | | |
