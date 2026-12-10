> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# Mall för nationell bilaga till GP-FCC

**Informativ | Utgåva 0.2.1 | 10 december 2026**

GP-FCC 01 fastställer beteendet hos en styrenhet för flexibel anslutning och överlåter siffrorna åt en profil (GP-FCC 01, 4.2: ”Det finns inga universella gränser för responstid eller överskridande i S1”). En nationell bilaga är det ställe där en tillsynsmyndighet, en systemansvarig eller en nationell standardiseringskommitté fastställer dessa siffror och anger de nationella regler som gäller. En bilaga per land, eller per operatör där de nationella reglerna överlåter valet åt operatörerna.

Kopiera denna fil till `national/<country code>/ANNEX.md`, fyll i varje rad och skicka den som en pull request eller publicera den själv. En tom rad betyder ”inte beslutat”; en anläggningsprofil kan inte förlita sig på en obeslutad parameter.

## A. Identitet

| Post | Uppgift |
|---|---|
| Land och, i förekommande fall, operatör eller region | |
| Utfärdande organ och dess behörighet att utfärda denna bilaga | |
| Refererad utgåva och profil av GP-FCC (till exempel 0.2, S1) | |
| Bilagans version, datum och status (utkast, samråd, i kraft) | |
| Kontaktperson för synpunkter | |
| Språk för den bindande texten | |

## B. Rättslig grund och tillämpningsområde

| ID | Beslut | Uppgift |
|---|---|---|
| NA-01 | Nationellt instrument som tillåter avtal om flexibel anslutning (lag, nätkod, tariffbeslut, operatörsregel), med hänvisning | |
| NA-02 | Kundklasser, spänningsnivåer och anslutningskapaciteter som bilagan gäller för | |
| NA-03 | Vem som är ”operatören” och ”behörigheten” i GP-FCC 01 FCC-004 (systemansvarig för distributionssystem, systemansvarig för överföringssystem, en delegerad plattform) | |
| NA-04 | Nationella regler som har företräde framför GP-FCC (GP-FCC 01, 2.3), förtecknade genom hänvisning | |
| NA-05 | Funktioner utanför S1 som de nationella reglerna kräver utöver detta (exportbegränsning, reaktiv effekt, fasström; GP-FCC 01, 1.3) och de dokument som styr dem | |

## C. Nationellt bestämda parametrar

Varje parameter är ett fält i anläggningsprofilen (`schemas/profile.schema.json`). Ange ett fast värde, ett tillåtet intervall eller den regel enligt vilken operatören fastställer det för en anläggning. Ange regelns källa.

| ID | Profilfält | Betydelse | Nationellt värde, intervall eller regel |
|---|---|---|---|
| NA-10 | `fallback_w` | Hur reservtaket F härleds (till exempel den fasta kapaciteten i anslutningsavtalet) | |
| NA-11 | `max_import_w` | Hur det högsta taket M härleds | |
| NA-12 | `max_allowance_ms` | Längsta giltighetstid för en tillåtelse | |
| NA-13 | `detection_budget_ms` | Längsta tid för att detektera förlust av ett beredskapsvillkor | |
| NA-14 | `response_budget_ms` | Längsta tid från händelsen till import vid eller under den sänkta gränsen, detektering inräknad | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Om importen får ligga kvar över den sänkta gränsen under responsbudgeten, och vilket tak som då gäller | |
| NA-16 | `measurement_interval_ms` | Medelvärdesintervall för referensmätningen | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Tillåten mätosäkerhet och den minsta styrmarginalen | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Utvärderingsperiod och högsta åldrar för mätning och för operatörsvägens hälsa | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Tidskvalitet | |
| NA-20 | `max_recovery_ramp_w_per_s` | Snabbaste tillåtna ökning av importen efter att en begränsning upphört | |

## D. Gränssnitt, mätning och skydd

| ID | Beslut | Uppgift |
|---|---|---|
| NA-30 | Fjärrstyrningsgränssnitt som bär tillåtelsen (protokoll, utgåva, operatörsprofil) och dess koppling till det kanoniska kommandot (`schemas/command.schema.json`) | |
| NA-31 | Hur ett kommandos ursprung valideras och vilka säkerhetskrav som gäller (FCC-004) | |
| NA-32 | Godtagna tidskällor och policy vid klockbortfall (FCC-007) | |
| NA-33 | Referensinstrument: krävd noggrannhetsklass, ägande och om debiteringsmätaren får användas (FCC-016) | |
| NA-34 | När en oberoende skyddsfunktion krävs och vilka slutliga åtgärder som är tillåtna (FCC-011, FCC-017) | |
| NA-35 | Återaktivering: vem som får godkänna den och med vilka medel (FCC-009, FCC-012) | |

## E. Bedömning och livscykel

| ID | Beslut | Uppgift |
|---|---|---|
| NA-40 | De bedömningsnivåer i GP-FCC 02 (L0 till L3) som krävs före drift, per kundklass | |
| NA-41 | Organ som erkänns för att bedöma, och grunden för erkännandet | |
| NA-42 | Om en typbedömning (L2) av ett erkänt organ i ett annat land godtas | |
| NA-43 | Intervall för periodisk verifiering och vad som utlöser ny bedömning (FCC-024) | |
| NA-44 | Lagringstid för underlag, vem som får ta del av registren och den dataskyddsrättsliga grunden (FCC-019, FCC-021) | |
| NA-45 | Rapportering av incidenter och av intervall som inte uppfyller kraven: till vem, hur snabbt (FCC-025) | |
| NA-46 | Följd av ett intervall som inte uppfyller kraven enligt anslutningsavtalet (endast hänvisning; kommersiella villkor ligger utanför GP-FCC) | |

## F. Vad en bilaga inte kan ändra

En bilaga fastställer värden och anger myndigheter. Den ändrar inte det beteende som gör två implementeringar utbytbara. Följande gäller i varje land (GP-FCC 01, 2.3):

1. Ett ogiltigt, försenat, återuppspelat eller icke autentiserat kommando lättar aldrig på en gräns (FCC-005).
2. En ny accepterad tillåtelse ersätter den föregående helt (FCC-006).
3. Utan en giltig, aktiv tillåtelse och full beredskap är gränsen reservtaket F (FCC-007, FCC-010).
4. Förlust av ett beredskapsvillkor avaktiverar styrenheten och kasserar tillåtelsen (FCC-011).
5. Ingenting återställs automatiskt: ett nytt kommando och en behörig återaktivering krävs (FCC-012).
6. Överensstämmelse bedöms utifrån en oberoende mätning vid anslutningspunkten, med osäkerheten räknad till anläggningens nackdel (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Provningsutfall, elektrisk status och underlagets kvalitet registreras separat (FCC-022).

Ett nationellt behov som strider mot något av dessa är en synpunkt på specifikationen, inte en post i bilagan. Ta upp det som ett issue så att nästa utgåva kan avgöra frågan för alla.

## G. Avvikelser och öppna frågor

| Avsnitt eller fält | Nationell avvikelse eller öppen fråga | Skäl | Lyft uppströms (länk till issue) |
|---|---|---|---|
| | | | |
