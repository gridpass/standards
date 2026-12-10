> Aceasta este o traducere asistată automat a ediției 0.2.1 (în limba engleză) a GP-FCC, care nu a fost încă revizuită de un inginer vorbitor nativ de limbă română. Singura versiune autorizată este textul în limba engleză. Corecturile sunt binevenite la https://github.com/gridpass/standards.

# Șablon de anexă națională GP-FCC

**Informativ | Ediția 0.2.1 | 10 decembrie 2026**

GP-FCC 01 fixează comportamentul unui controler de racordare flexibilă și lasă valorile numerice în seama unui profil (GP-FCC 01, 4.2: „Nu există limite universale S1 pentru timpul de răspuns sau pentru abatere”). O anexă națională este locul în care o autoritate de reglementare, un operator de sistem sau un comitet național de standardizare stabilește aceste valori și numește regulile naționale aplicabile. O anexă pentru fiecare țară sau pentru fiecare operator, atunci când regulile naționale lasă alegerea la latitudinea operatorilor.

Copiați acest fișier în `national/<country code>/ANNEX.md`, completați fiecare rând și trimiteți-l ca pull request sau publicați-l singuri. Un rând gol înseamnă „nedecis”; un profil de amplasament nu se poate baza pe un parametru nedecis.

## A. Identitate

| Element | Intrare |
|---|---|
| Țara și, după caz, operatorul sau regiunea | |
| Organismul emitent și competența sa de a emite această anexă | |
| Ediția și profilul GP-FCC la care se face trimitere (de exemplu 0.2, S1) | |
| Versiunea anexei, data și statutul (proiect, consultare, în vigoare) | |
| Persoana de contact pentru comentarii | |
| Limba textului obligatoriu | |

## B. Temei juridic și domeniu de aplicare

| ID | Decizie | Intrare |
|---|---|---|
| NA-01 | Instrumentul național care permite acorduri flexibile de racordare (lege, cod de rețea, decizie tarifară, regulă a operatorului), cu trimitere | |
| NA-02 | Categoriile de clienți, nivelurile de tensiune și capacitățile de racordare cărora li se aplică anexa | |
| NA-03 | Cine este „operatorul” și „autoritatea” din GP-FCC 01 FCC-004 (operator de distribuție, operator de transport, o platformă delegată) | |
| NA-04 | Regulile naționale care prevalează asupra GP-FCC (GP-FCC 01, 2.3), enumerate prin trimitere | |
| NA-05 | Funcțiile din afara S1 pe care regulile naționale le cer în plus (limitarea exportului, putere reactivă, curent de fază; GP-FCC 01, 1.3) și documentele care le reglementează | |

## C. Parametri stabiliți la nivel național

Fiecare parametru este un câmp al profilului de amplasament (`schemas/profile.schema.json`). Indicați o valoare fixă, un domeniu permis sau regula prin care operatorul îl stabilește pentru un amplasament. Precizați sursa regulii.

| ID | Câmpul profilului | Semnificație | Valoare, domeniu sau regulă națională |
|---|---|---|---|
| NA-10 | `fallback_w` | Cum se deduce plafonul de rezervă F (de exemplu capacitatea fermă din acordul de racordare) | |
| NA-11 | `max_import_w` | Cum se deduce plafonul maxim M | |
| NA-12 | `max_allowance_ms` | Cea mai lungă valabilitate a unei permisiuni | |
| NA-13 | `detection_budget_ms` | Cel mai lung timp de detectare a pierderii unei condiții de pregătire | |
| NA-14 | `response_budget_ms` | Cel mai lung timp de la eveniment până la un import la limita redusă sau sub ea, detectarea inclusă | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Dacă importul poate rămâne peste limita redusă în timpul bugetului de răspuns și care este plafonul aplicabil atunci | |
| NA-16 | `measurement_interval_ms` | Intervalul de mediere al măsurării de referință | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Incertitudinea de măsurare permisă și marja minimă de control | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Perioada de evaluare și vârstele maxime ale măsurării și ale stării de sănătate a căii către operator | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Calitatea timpului | |
| NA-20 | `max_recovery_ramp_w_per_s` | Cea mai rapidă creștere permisă a importului după încheierea unei restricții | |

## D. Interfață, măsurare și protecție

| ID | Decizie | Intrare |
|---|---|---|
| NA-30 | Interfața de telecontrol care transmite permisiunea (protocol, ediție, profil al operatorului) și corespondența ei cu comanda canonică (`schemas/command.schema.json`) | |
| NA-31 | Cum se validează originea unei comenzi și ce cerințe de securitate se aplică (FCC-004) | |
| NA-32 | Sursele de timp acceptate și politica în caz de pierdere a ceasului (FCC-007) | |
| NA-33 | Instrumentul de referință: clasa de precizie cerută, titularul și dacă poate fi folosit contorul de facturare (FCC-016) | |
| NA-34 | Când este necesară o funcție de protecție independentă și ce acțiuni finale sunt permise (FCC-011, FCC-017) | |
| NA-35 | Rearmarea: cine o poate autoriza și prin ce mijloace (FCC-009, FCC-012) | |

## E. Evaluare și ciclu de viață

| ID | Decizie | Intrare |
|---|---|---|
| NA-40 | Nivelurile de evaluare din GP-FCC 02 (L0 până la L3) cerute înainte de exploatare, pe categorii de clienți | |
| NA-41 | Organismele recunoscute pentru evaluare și temeiul acestei recunoașteri | |
| NA-42 | Dacă o evaluare de tip (L2) făcută de un organism recunoscut din altă țară este acceptată | |
| NA-43 | Intervalul de verificare periodică și ce declanșează reevaluarea (FCC-024) | |
| NA-44 | Perioada de păstrare a dovezilor, cine are acces la înregistrări și temeiul protecției datelor (FCC-019, FCC-021) | |
| NA-45 | Raportarea incidentelor și a intervalelor neconforme: către cine, în cât timp (FCC-025) | |
| NA-46 | Consecința unui interval neconform în temeiul acordului de racordare (doar trimitere; condițiile comerciale rămân în afara GP-FCC) | |

## F. Ce nu poate schimba o anexă

O anexă stabilește valori și numește autorități. Ea nu modifică comportamentul care face două implementări interschimbabile. Următoarele sunt valabile în fiecare țară (GP-FCC 01, 2.3):

1. O comandă invalidă, tardivă, reluată sau neautentificată nu relaxează niciodată o limită (FCC-005).
2. O permisiune nouă acceptată o înlocuiește complet pe cea anterioară (FCC-006).
3. Fără o permisiune valabilă, activă și fără pregătire completă, limita este plafonul de rezervă F (FCC-007, FCC-010).
4. Pierderea unei condiții de pregătire dezarmează controlerul și anulează permisiunea (FCC-011).
5. Nimic nu se restabilește automat: sunt necesare o comandă nouă și o rearmare autorizată (FCC-012).
6. Conformitatea se apreciază pe baza unei măsurări independente la punctul de racordare, cu incertitudinea luată în dezavantajul amplasamentului (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Verdictul încercării, starea electrică și calitatea dovezilor se consemnează separat (FCC-022).

O nevoie națională care contravine uneia dintre acestea este un comentariu la specificație, nu o intrare de anexă. Ridicați-o ca issue, astfel încât următoarea ediție să o poată soluționa pentru toți.

## G. Abateri și puncte deschise

| Clauza sau câmpul | Abatere națională sau întrebare deschisă | Motiv | Ridicat în amonte (legătură către issue) |
|---|---|---|---|
| | | | |
