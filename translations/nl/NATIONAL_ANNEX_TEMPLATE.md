> Dit is een machinaal ondersteunde vertaling van GP-FCC editie 0.2.1 (Engels). Zij is nog niet beoordeeld door een Nederlandstalige ingenieur. De Engelse tekst is de enige authentieke versie. Correcties zijn welkom via https://github.com/gridpass/standards.

# Sjabloon voor de nationale bijlage bij GP-FCC

**Informatief | Editie 0.2.1 | 10 december 2026**

GP-FCC 01 legt het gedrag van een regelaar voor flexibele aansluitingen vast en laat de getallen over aan een profiel (GP-FCC 01, 4.2: "Er zijn geen universele S1-limieten voor responstijd of overschrijding"). In een nationale bijlage stellen een regulator, een systeembeheerder of een nationaal normalisatiecomité die getallen vast en benoemen zij de nationale regels die van toepassing zijn. Eén bijlage per land, of per systeembeheerder wanneer de nationale regels de keuze aan systeembeheerders overlaten.

Kopieer dit bestand naar `national/<country code>/ANNEX.md`, vul elke rij in en stuur het in als pull request of publiceer het zelf. Een lege rij betekent "niet besloten"; een locatieprofiel kan niet steunen op een niet-besloten parameter.

## A. Identiteit

| Item | Invulling |
|---|---|
| Land en, indien van toepassing, systeembeheerder of regio | |
| Uitgevende instantie en haar bevoegdheid om deze bijlage uit te geven | |
| Aangehaalde GP-FCC-editie en -profiel (bijvoorbeeld 0.2, S1) | |
| Versie, datum en status van de bijlage (concept, consultatie, van kracht) | |
| Contactpersoon voor commentaar | |
| Taal van de bindende tekst | |

## B. Rechtsgrond en toepassingsgebied

| ID | Besluit | Invulling |
|---|---|---|
| NA-01 | Nationaal instrument dat flexibeleaansluitovereenkomsten toestaat (wet, netcode, tariefbesluit, regel van de systeembeheerder), met verwijzing | |
| NA-02 | Afnemersklassen, spanningsniveaus en aansluitcapaciteiten waarop de bijlage van toepassing is | |
| NA-03 | Wie de "systeembeheerder" en de "autoriteit" van GP-FCC 01 FCC-004 is (distributiesysteembeheerder, transmissiesysteembeheerder, een gedelegeerd platform) | |
| NA-04 | Nationale regels die voorrang hebben boven GP-FCC (GP-FCC 01, 2.3), per verwijzing opgesomd | |
| NA-05 | Functies buiten S1 die de nationale regels aanvullend vereisen (invoedingsbegrenzing, blindvermogen, fasestroom; GP-FCC 01, 1.3) en de documenten die daarvoor gelden | |

## C. Nationaal vast te stellen parameters

Elke parameter is een veld van het locatieprofiel (`schemas/profile.schema.json`). Geef een vaste waarde, een toegestaan bereik of de regel waarmee de systeembeheerder haar voor een locatie vaststelt. Vermeld de bron van de regel.

| ID | Profielveld | Betekenis | Nationale waarde, bereik of regel |
|---|---|---|---|
| NA-10 | `fallback_w` | Hoe het terugvalplafond F wordt afgeleid (bijvoorbeeld uit het vaste vermogen in de aansluitovereenkomst) | |
| NA-11 | `max_import_w` | Hoe het maximumplafond M wordt afgeleid | |
| NA-12 | `max_allowance_ms` | Langste geldigheid van één toestemming | |
| NA-13 | `detection_budget_ms` | Langste tijd om het verlies van een gereedheidsvoorwaarde te detecteren | |
| NA-14 | `response_budget_ms` | Langste tijd van de gebeurtenis tot afname op of onder de verlaagde limiet, detectie inbegrepen | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Of de afname tijdens het responsbudget boven de verlaagde limiet mag blijven, en het plafond dat dan geldt | |
| NA-16 | `measurement_interval_ms` | Middelingsinterval van de referentiemeting | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Toegestane meetonzekerheid en de minimale regelmarge | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Evaluatieperiode en maximale leeftijd van de meting en van de gezondheid van het pad naar de systeembeheerder | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Tijdkwaliteit | |
| NA-20 | `max_recovery_ramp_w_per_s` | Snelst toegestane toename van de afname nadat een beperking eindigt | |

## D. Interface, meting en beveiliging

| ID | Besluit | Invulling |
|---|---|---|
| NA-30 | Telebesturingsinterface die de toestemming overbrengt (protocol, editie, profiel van de systeembeheerder) en de koppeling ervan aan het canonieke commando (`schemas/command.schema.json`) | |
| NA-31 | Hoe de herkomst van een commando wordt gevalideerd en welke beveiligingseisen van toepassing zijn (FCC-004) | |
| NA-32 | Aanvaarde tijdbronnen en het beleid bij klokverlies (FCC-007) | |
| NA-33 | Referentie-instrument: vereiste nauwkeurigheidsklasse, eigendom, en of de factuurmeter mag dienen (FCC-016) | |
| NA-34 | Wanneer een onafhankelijke beveiligingsfunctie vereist is, en welke eindacties zijn toegestaan (FCC-011, FCC-017) | |
| NA-35 | Heractivering: wie haar mag autoriseren en met welke middelen (FCC-009, FCC-012) | |

## E. Beoordeling en levenscyclus

| ID | Besluit | Invulling |
|---|---|---|
| NA-40 | Beoordelingsniveaus van GP-FCC 02 (L0 tot en met L3) die vóór bedrijfsvoering vereist zijn, per afnemersklasse | |
| NA-41 | Instanties die erkend zijn om te beoordelen, en de grondslag van die erkenning | |
| NA-42 | Of een typebeoordeling (L2) door een erkende instantie in een ander land wordt aanvaard | |
| NA-43 | Interval van periodieke verificatie en wat herbeoordeling teweegbrengt (FCC-024) | |
| NA-44 | Bewaartermijn van bewijs, wie toegang tot registraties heeft, en de grondslag voor gegevensbescherming (FCC-019, FCC-021) | |
| NA-45 | Melding van incidenten en van niet-conforme intervallen: aan wie, hoe snel (FCC-025) | |
| NA-46 | Gevolg van een niet-conform interval onder de aansluitovereenkomst (alleen verwijzing; commerciële voorwaarden blijven buiten GP-FCC) | |

## F. Wat een bijlage niet kan wijzigen

Een bijlage stelt waarden vast en benoemt autoriteiten. Zij wijzigt niet het gedrag dat twee implementaties onderling verwisselbaar maakt. Het volgende geldt in elk land (GP-FCC 01, 2.3):

1. Een ongeldig, te laat, opnieuw afgespeeld of niet-geauthenticeerd commando versoepelt nooit een limiet (FCC-005).
2. Een nieuwe geaccepteerde toestemming vervangt de vorige volledig (FCC-006).
3. Zonder geldige, actieve toestemming en volledige gereedheid is de limiet het terugvalplafond F (FCC-007, FCC-010).
4. Verlies van een gereedheidsvoorwaarde deactiveert de regelaar en verwerpt de toestemming (FCC-011).
5. Niets wordt automatisch hersteld: een nieuw commando en een bevoegde heractivering zijn nodig (FCC-012).
6. Naleving wordt beoordeeld op basis van een onafhankelijke meting op het aansluitpunt, waarbij de onzekerheid ten nadele van de locatie telt (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Testoordeel, elektrische status en bewijskwaliteit worden afzonderlijk vastgelegd (FCC-022).

Een nationale behoefte die met een van deze punten botst, is een commentaar op de specificatie en geen invulling van de bijlage. Meld haar als issue, zodat de volgende editie haar voor iedereen kan regelen.

## G. Afwijkingen en openstaande punten

| Clausule of veld | Nationale afwijking of open vraag | Reden | Stroomopwaarts gemeld (link naar issue) |
|---|---|---|---|
| | | | |
