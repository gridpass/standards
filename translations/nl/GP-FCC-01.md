> Dit is een machinaal ondersteunde vertaling van GP-FCC editie 0.2.1 (Engels). Zij is nog niet beoordeeld door een Nederlandstalige ingenieur. De Engelse tekst is de enige authentieke versie. Correcties zijn welkom via https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Functionele en conformiteitsspecificatie | Openbaar conceptdocument 0.2 | 9 december 2026**

Status: voorgestelde technische specificatie van GridPass. Geen EN, geen nationale netcode, geen erkende certificeringsregeling, geen goedkeuring van een installatie en geen conformiteitsverklaring. Dit document certificeert geen enkele apparatuur. Gepubliceerd voor openbare technische toetsing. De externe toetsing staat nog open. De normatieve tekst staat in de clausules 1–11 en in de schema's die in clausule 2 worden genoemd; achtergrond en voorbeelden zijn informatief, tenzij uitdrukkelijk anders aangeduid.

## 1 Toepassingsgebied

1.1 Deze specificatie definieert het waarneembare gedrag van een stroombeheersingssysteem (PCS) aan de klantzijde dat flexibele limieten voor de afname van actief vermogen afdwingt op één aangegeven aansluitpunt (PoC). Zij definieert een gemeenschappelijk regelcontract, een gegevensmodel voor het locatieprofiel en een methode voor conformiteitsbewijs. Een PCS mag verschillende lokale regelaars, belastingsregelingen of opslag gebruiken, mits het beoordeelde systeem het vereiste gedrag levert.

1.2 Het eerste profiel, **S1**, ondersteunt een vast terugvalplafond voor afname en één in de tijd beperkte, door de systeembeheerder verleende toestemming voor afname. Alleen positieve netto afname van actief vermogen wordt door dit profiel geregeld. Een nieuwe geaccepteerde toestemming vervangt de voorgaande toestemming atomair. Complexere schema's kunnen worden uitgevoerd door een toekomstig profiel; deze versie claimt geen interoperabiliteit met enig specifiek communicatieprotocol.

1.3 S1 MAG NIET worden gebruikt als enige regelfunctie wanneer een aansluiting invoedingsbegrenzing, begrenzing van fasestroom of van schijnbaar vermogen, spannings- of blindvermogensregeling, meerdere onafhankelijk begrensde voedingen, of noodlimieten onder het aangegeven terugvalniveau vereist. Dergelijke beperkingen MOETEN door afzonderlijk aanvaarde functies worden gedekt en hun wisselwerking MOET bij de installatie worden beoordeeld. Onafhankelijke elektrische beveiligingen en personenbeveiligingen vallen buiten het protocol en blijven van kracht. Dit document wijst geen capaciteit toe, definieert geen marktafrekening en geeft geen toestemming voor bedrijfsvoering.

## 2 Normatieve documenten en taal

2.1 De volgende bestanden behoren tot deze editie: GP-FCC-01.md (functioneel gedrag); GP-FCC-02.md (test- en beoordelingsmethode); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Het referentieprofiel, de testvectoren en het offline orakel zijn verklarende hulpmiddelen voor implementatie en geen normatieve implementatie van een regelaar. Als de hulpmiddelen in strijd zijn met de normatieve clausules of schema's, moet de afwijking worden gemeld; zolang deze niet is opgelost, mag geen conformiteitsclaim steunen op het conflicterende deel. Als de tekst en een normatief schema in strijd zijn, wordt de betrokken bewering geblokkeerd tot een redactionele correctie.

2.2 MOET (SHALL) betekent verplicht; MAG NIET (SHALL NOT) betekent verboden; BEHOORT (SHOULD) betekent aanbevolen, met een vastgelegde reden voor afwijking; MAG (MAY) betekent toegestaan. Deze woorden hebben alleen normatieve kracht in hoofdletters. Genummerde eis-ID's identificeren toetsbare beweringen. Conformiteit wordt geclaimd ten opzichte van precies deze editie en een benoemd profiel, niet ten opzichte van een niet-geversioneerd document of een merk.

2.3 De externe verwijzingen in de informatieve bibliografie sturen de invoering. Toepasselijk recht, de aansluitdocumenten van de systeembeheerder en de daarin vervatte bindende veiligheidseisen gaan voor. Een onverenigbaarheid MOET een S1-installatieclaim blokkeren totdat zij is opgelost; een profiel van de systeembeheerder kan een invariant niet stilzwijgend terzijde schuiven.

## 3 Termen en grootheden

| Term | Definitie |
|---|---|
| PoC | De enkele elektrische grens die in het locatieprofiel is aangewezen, met inbegrip van de meter en alle geleiders binnen de beoordeelde meetdekking. |
| Afnamevermogen P | Actief vermogen met teken op de PoC, positief naar de klantlocatie toe; negatief duidt op invoeding. Eenheid: geheel getal in W voor commando's. |
| F | Overeengekomen bovengrens (terugvalplafond) voor afname in W. Dit plafond is geen levergarantie en geen toestemming om andere elektrische apparatuur te gebruiken. |
| M | Maximaal contractueel bovenplafond voor afname in W binnen S1; F ≤ M. |
| Toestemming | Een gevalideerd, van de systeembeheerder afkomstig plafond en een half-open UTC-geldigheidsinterval [from, until). |
| Effectieve limiet L | Logische bovengrens voor afname, berekend uit de geaccepteerde toestemming, de gereedheid en de bedrijfsmodus. |
| Regeldoel | Intern regeldoel voor de actuatoren. Het kan strenger zijn dan L om rekening te houden met onzekerheid en dynamiek. |
| Overgangsvenster | Een uitdrukkelijk aanvaarde, begrensde periode om een verlaagd plafond te bereiken, die nooit een overschrijding boven de afzonderlijk toepasselijke absolute limiet toestaat. |
| Beveiligingsverzoek | Verzoek aan de afzonderlijk beoordeelde beveiligingsfunctie. Het is geen bewijs dat galvanische scheiding of een begrensde afnametoestand is bereikt. |
| Gereedheid | Geverifieerde configuratie, metingen, capaciteit van de installaties, terugvalcapaciteit, zeggenschap over de regeling, beschikbaarheid van de bewaking en vereiste invoer van de autoriteit. |
| Testoordeel | PASS, FAIL, BLOCKED of UNVERIFIED voor een benoemde bewering onder vermelde testomstandigheden. |
| Elektrische status | COMPLIANT, NON_COMPLIANT of UNVERIFIED ten opzichte van een onafhankelijk gedefinieerde elektrische omhullende. Niet gelijkwaardig aan het testoordeel. |

## 4 Systeemgrens en locatieprofiel

**FCC-001 — Grens.** De leverancier MOET het PCS, de gateway, de gemeten PoC, de eindelementen van de regeling, de beveiligingsinterfaces, de firmware, de configuratie en de externe afhankelijkheden identificeren. Het locatieprofiel MOET de aangeslotene, de systeembeheerder en het bindende aansluitdocument identificeren. De leverancier MOET de afzonderlijk beoordeelde functies die op grond van 1.3 vereist zijn, afzonderlijk aangeven.

**FCC-002 — Profielvalidatie.** Een profiel MOET voldoen aan het profielschema en aan de semantische regels in 4.1. Vereiste velden MOGEN NIET worden afgeleid uit ontbrekende gegevens. Een laboratoriumprofiel MOET worden aangeduid als LAB; het MAG NIET worden gebruikt om een geïnstalleerde aansluiting te autoriseren. Een operationeel profiel MOET worden aangeduid als SITE en geïdentificeerde goedkeuringsdossiers bevatten. Een verwijzingsreeks naar een goedkeuring alleen toont geen goedkeuring aan.

**FCC-003 — Eenheden en grens.** Het PCS MOET plafonds interpreteren als niet-negatieve gehele getallen in W op de benoemde PoC, met positief teken voor afname. Een gateway MOET andere eenheden exact omrekenen of een niet-representeerbare of dubbelzinnige waarde afwijzen. MVA, stroom en actief vermogen MOGEN NIET als onderling verwisselbaar worden behandeld. Alle tijdvelden in commando's MOETEN gehele UTC-Unixmilliseconden zijn; het interval omvat zijn begin en sluit zijn einde uit. Tijdsduurtimers MOETEN een monotone tijdbasis gebruiken.

4.1 De volgende semantische controles vullen het JSON-schema aan. `fallback_w` MOET ≤ `max_import_w` zijn. `margin_w` MOET ≤ `fallback_w` zijn. De aangegeven maximale onzekerheid MOET ≤ `margin_w` zijn. Het meetinterval MOET ≤ de detectie- en responsbudgetten zijn. De evaluatieperiode en de maximale leeftijden van meting en gezondheidsmelding van de systeembeheerder MOETEN ≤ het detectiebudget zijn. De maximale klokfout en de fout in tijdsuitlijning MOETEN kleiner zijn dan het meetinterval; de beoordelaar MOET hiermee rekening houden bij het beslissen over grensmonsters. Het detectiebudget MOET ≤ het totale responsbudget zijn. Het absolute overgangsplafond MOET ≤ `max_import_w` en ≥ `fallback_w` zijn. De identificator en de epoche van de autoriteit MOETEN overeenkomen met het in bedrijf gestelde profiel. Een SITE-profiel MOET documentverwijzingen opgeven voor de toegestane overgang, de meetmethode, de haalbaarheid van het terugvalniveau, de beveiligingscoördinatie en de reikwijdte van de onafhankelijke beoordeling. Als een van deze voorwaarden onopgelost is, MOET de flexibele bedrijfsvoering geblokkeerd blijven.

4.2 Profielen stellen waarden vast voor een bepaalde test of locatie. Er zijn geen universele S1-limieten voor responstijd of overschrijding. De meegeleverde LAB-S1-01-waarden zijn synthetisch en MOGEN NIET als netcode-eisen worden behandeld.

## 5 Toestemmingscontract van de systeembeheerder

**FCC-004 — Autoriteit.** Een PCS MOET een toestemming alleen accepteren via de autoriteit en de aansluitkoppeling die in zijn profiel in bedrijf zijn gesteld. De transportadapter MOET een onafhankelijk onderbouwd resultaat van de herkomstvalidatie leveren. JSON-velden zijn identificatoren, geen authenticatie. De leverancier MOET voor de feitelijke interface vastleggen hoe vertrouwen wordt opgebouwd, hoe de beveiligingslevenscyclus verloopt, wat de klokkwaliteit is en hoe verlies wordt gedetecteerd.

**FCC-005 — Geldig commando.** Het canonieke commando MOET voldoen aan command.schema.json; overeenkomen met de aansluiting, de autoriteit en de epoche van het profiel; een volgnummer hebben dat groter is dan de bewaarde hoogwaterstand van geaccepteerde commando's; from < until hebben; until > actuele UTC hebben; een duur ≤ `max_allowance_ms` hebben; en F ≤ plafond ≤ M hebben. Een PCS MOET een commando afwijzen dat een van deze controles niet doorstaat en de reden vastleggen. Geen enkel ongeldig commando MAG een bestaande limiet versoepelen. Een profielwijziging of een wijziging van de epoche van de autoriteit MOET plaatsvinden via een afzonderlijk geautoriseerd inbedrijfstellingsproces terwijl de flexibele bedrijfsvoering geblokkeerd is; een commando kan geen reset van de epoche aanvragen.

**FCC-006 — Atomaire vervanging.** Acceptatie MOET de hoogwaterstand van het volgnummer duurzaam vastleggen voordat het commando voor flexibel gebruik wordt toegepast. Acceptatie MOET de volledige voorgaande toestemming vervangen; er is geen samenvoeging, wachtrij of impliciete voortzetting. Een commando dat in de toekomst begint, heft de vorige flexibele toestemming onmiddellijk op; de locatie gebruikt F tot het nieuwe interval begint. Uitgevers MOETEN met deze vervangingsregel rekening houden. Afwijzing MOET de vorige geaccepteerde toestemming ongewijzigd laten, behoudens haar eigen verloop- en storingsregels.

**FCC-007 — Geldigheid in de tijd.** Op het exacte begin van een geldig interval komt de toestemming in aanmerking; op het exacte einde komt zij niet meer in aanmerking. Ontbrekende, ongeldige, verlopen of nog niet actieve toestemming MAG NIET impliceren dat toegang tot M bestaat. Het PCS MOET flexibel gebruik blokkeren wanneer de klokkwaliteit ongeldig is, en MAG NIET een vervangen toestemming herstellen na een tijdcorrectie. Een herstart MOET de ondergrens van het geaccepteerde volgnummer behouden maar MOET de oude toestemming verwerpen en een nieuw commando en een nieuwe heractivering vereisen. Als de ondergrens van het volgnummer niet kan worden vastgesteld, MOET het PCS flexibel gebruik blokkeren totdat een nieuw geautoriseerd inbedrijfstellingsproces is voltooid.

## 6 Bedrijfsgedrag

**FCC-008 — Gereedheid.** Het PCS MOET de volgende Booleaanse beslissingen bewaken en beschikbaar stellen: in bedrijf gesteld profiel en duurzame volgnummertoestand geldig; pad naar de systeembeheerder gezond; klok gezond; PoC-meting gezond; beschikbaarheid van actuatoren voldoende; onafhankelijke bewaking gereed indien vereist; exclusieve zeggenschap over de regeling geldig; houdbaar terugvalniveau haalbaar. Elke beslissing MOET een gedocumenteerde bron en geldigheidsduur hebben. Een ontbrekende, verouderde of onzekere vereiste beslissing MOET als onwaar worden behandeld. Updates van vereiste meting en van de gezondheid van het pad naar de systeembeheerder MOETEN binnen de leeftijdsgrenzen van het profiel vallen. Het PCS MOET de vereiste gereedheid en de effectieve limiet ten minste eenmaal binnen elke aangegeven evaluatieperiode evalueren, ook op de aangegeven schemagrens binnen de bijbehorende tijdstolerantie. De nauwkeurigheid van klok en meettijd moet worden beoordeeld ten opzichte van de aangegeven grenzen. Een vereiste bewaking wordt niet onafhankelijk doordat een tweede proces draait.

**FCC-009 — Opstarten en activeren.** Opstarten en herstarten MOETEN gedeactiveerd beginnen, zonder actieve toestemming. Een uitdrukkelijke lokale bevoegde heractivering MAG alleen worden geaccepteerd als alle vereiste gereedheidsbeslissingen waar zijn en sinds het opstarten of de laatste storing een geldige, niet-verlopen toestemming is geaccepteerd. Heractivering MAG NIET op zichzelf het plafond vergroten. Een afgewezen heractivering MAG NIET de bestaande geactiveerde toestand wijzigen. Het PCS MOET alleen de combinaties van modus en limiet uit tabel 1 implementeren.

**FCC-010 — Limietkeuze.** Wanneer alle gereedheidsbeslissingen waar zijn en het PCS geactiveerd is, MOET L gelijk zijn aan het actuele plafond van de toestemming binnen haar geldigheidsinterval; anders MOET L gelijk zijn aan F. Als een beveiligingsverzoek vereist is, blijft het logische plafond F, maar de elektrische toestand wordt door die uitgang niet vastgesteld. Het PCS MOET voorkomen dat een optimalisatie-, toezichts- of installatieverzoek L verhoogt. Het interne doel MOET rekening houden met de ingestelde marge en de aangegeven bedrijfsbeperkingen; het doel is geen bewijs van naleving.

**FCC-011 — Storingsafhandeling.** Verlies van een vereiste gereedheidsbeslissing MOET het PCS deactiveren en de huidige toestemming verwerpen voordat zij verdere flexibele rechten kan verlenen. Het PCS MOET een afzonderlijk beoordeelde beveiligingsreactie aanvragen als de geldigheid van configuratie of volgnummer, de meting, de capaciteit van de actuatoren, de bewaking, de zeggenschap over de regeling of het houdbare terugvalniveau niet beschikbaar is. Wanneer alleen de gereedheid van verbinding of klok onwaar is en alle voorwaarden voor terugval vervuld zijn, MOET het PCS terugvalbegrenzing aanvragen. De detectie van verlies MOET voldoen aan het detectiebudget van het profiel. De onafhankelijke fysieke reactie MOET voldoen aan het volledige responsbudget, gemeten vanaf het in de test gedefinieerde optreden van de storing en niet slechts vanaf het alarm van de regelaar.

**FCC-012 — Herstel.** Herstel van communicatie, tijdsynchronisatie of een andere voorwaarde MAG NIET een verworpen toestemming herstellen of het systeem automatisch heractiveren. Het PCS MOET na terugkeer van de gereedheid een nieuw geldig commando en een uitdrukkelijke bevoegde heractivering vereisen. De hoogwaterstand MOET de storing overleven. Het PCS MOET commando's afwijzen zolang een gereedheidsbeslissing onwaar is. Normaal verloop van een toestemming zonder storing deactiveert het PCS niet; latere geaccepteerde geldige toestemmingen kunnen in aanmerking komen zolang het PCS geactiveerd blijft.

**FCC-013 — Zeggenschap en overdracht.** De beoordeelde installatie MOET waarborgen dat alleen het bevoegde regelpad flexibele bedrijfsvoering kan verlenen of behouden. Overdracht van de regeling, gepland onderhoud en uitschakeling MOETEN het PCS deactiveren of overdragen aan een geverifieerd begrensd afdwingingspad voordat de zeggenschap wordt vrijgegeven; de ontvanger en zijn effectieve limiet MOETEN worden geverifieerd. Vertraagde handelingen van de vorige eigenaar MOGEN NIET de geaccepteerde limiet verhogen. De installatie MOET gemeenschappelijke afhankelijkheden en de feitelijke reactie van de eindelementen beoordelen.

**Tabel 1 — Geordende modusselectie bij elke evaluatie.** Evalueer van boven naar beneden. Een strengere beveiligingsfunctie blijft gezaghebbend, ongeacht deze modi. Een vaste F is een logisch plafond, ook als fysieke afdwinging niet beschikbaar is.

| Voorwaarde | Modus | L | Geactiveerd / toestemming |
|---|---|---|---|
| Gereedheid van configuratie/volgnummer, meting, actuator, bewaking, zeggenschap of terugvalniveau onwaar | PROTECTIVE_REQUESTED | F | Onwaar / gewist |
| Anders verbinding of klok onwaar | FALLBACK | F | Onwaar / gewist |
| Alles gereed; niet geactiveerd | INHIBITED | F | Onwaar / alleen behouden indien nieuw geaccepteerd |
| Alles gereed; geactiveerd; toestemming actief | ENFORCING | Plafond van de toestemming | Waar / behouden |
| Alles gereed; geactiveerd; geen actieve toestemming | FALLBACK | F | Waar / behouden tot verloop |

6.1 Op één evaluatietijdstip wordt eerst de herstart toegepast; dan gereedheid en verloop; dan commandovalidatie en atomaire vervanging; dan bevoegde heractivering; dan de keuze van modus en L. Een storing op dat tijdstip gaat voor op commando of heractivering. De gereedheid wordt geëvalueerd voordat een fysieke flexibele belasting wordt vrijgegeven. Het logische referentiemodel verwerkt gevalideerde gereedheidsbeslissingen en synthetische tijdstempels; het implementeert geen echte gateway, watchdog of beveiligende actuator.

## 7 Fysieke prestaties en houdbare toelating

**FCC-014 — Toelatingscase.** Voordat flexibele bedrijfsvoering wordt vrijgegeven, MOET de installatie een haalbare begrensde reactie aantonen voor de overeengekomen duur en de ongunstigste beoordeelde omstandigheden, met gebruik van de feitelijke regelbare installaties, bruikbare energie, vermogen, respons en reserves. De terugvalcase MOET de houdbare eindtoestand vaststellen nadat eindige opslag is uitgeput. Onbekende of ontoereikende capaciteit MOET flexibele bedrijfsvoering blokkeren. Een vermogen op het typeplaatje of een optimalisatievoorspelling alleen MOGEN NIET als bewijs van capaciteit gelden.

**FCC-015 — Gemeten respons.** Het PCS en de bijbehorende beoordeelde externe functies MOETEN de onafhankelijk vastgestelde elektrische omhullende in GP-FCC-02 halen. De volledige responstijd omvat storingsdetectie, communicatie, regeling, beweging van de actuator en uitregeling. Het profiel MOET de gebeurtenisreferentie, het detectiebudget, het volledige responsbudget en de toegestane overgangsomhullende vastleggen. Elke verlaging van de limiet MOET onafhankelijk worden behandeld; een latere verlaging MAG NIET de responstermijn van een eerdere verlengen. Een bevoegde verhoging mag alleen de toepasselijke eerdere verplichting vervangen wanneer de nieuwe toestemming daadwerkelijk geldig wordt. Als geen overgangstoestemming uitdrukkelijk is geaccepteerd (`transition_allowed=false`), wordt er geen afgeleid.

**FCC-016 — Meetzekerheid.** De locatie MOET een onafhankelijke referentiemeting voor verificatie op de PoC verschaffen. Meetdekking, teken, CT/VT-verhoudingen, onzekerheid, tijdsuitlijning, interval, kwaliteit en behandeling van ontbrekende gegevens MOETEN worden geverifieerd. Een bevestiging, het gevraagde vermogen van een installatie en het berekende batterijvermogen MOGEN NIET in de plaats komen van de gemeten PoC-afname. Het instrument moet niet als nauwkeurig worden aangenomen alleen omdat twee softwareprocessen overeenstemmen.

**FCC-017 — Eindactie.** De installatie MOET de volledige begrensde reactie verifiëren, met inbegrip van gedeeltelijke of mislukte aansturing, verlies van uitvoering door de regelaar of van de regelvoeding, verlies van vereiste meting en relevante gemeenschappelijke afhankelijkheden. Een beveiligingsverzoek of alarm MAG NIET worden behandeld als bereikte elektrische naleving. Het beveiligingsontwerp MOET voldoen aan de toepasselijke eisen voor personenveiligheid, elektrische beveiliging en kritieke belastingen. Als die niet te verzoenen zijn, komt de installatie niet in aanmerking voor dit profiel.

**FCC-018 — Herstel van bedrijf en dienstkwaliteit.** Het PCS MOET de actuele effectieve limiet in acht nemen tijdens het herstel van bedrijf en het herladen. Het profiel MOET de toegestane herstelsnelheid en het afzonderlijk beoordeelde herstelbeleid vastleggen. Een gecommandeerde verhoging van het interne vermogensdoel MAG NIET de maximale herstelhelling van het profiel overschrijden; een locatie met een andere vereiste herstelmethode moet de goedgekeurde wisselwerking documenteren en binnen deze grens blijven. De installatie MOET de bruikbare extra capaciteit, de duur van de beperking, de beschikbaarheid, de energiereserve en de onderbrekingen voor klanten afzonderlijk van de naleving van de elektrische limiet registreren; een S1-conformiteitsclaim impliceert geen minimale bruikbare capaciteit.

## 8 Bewijs en beslissingen

**FCC-019 — Gebeurtenisregistraties.** Het PCS MOET een in de tijd uitgelijnd verslag bewaren of exporteren van de identiteit van profiel en configuratie, de ontvangen toestemming en de validatieuitkomst, de overgangen van de gereedheid, de effectieve limiet, de bedrijfsmodus, de commandohandelingen, de eindterugmelding, de metermonsters en de gegevenskwaliteit. Brongegevens en afgeleide gegevens MOETEN te onderscheiden zijn. Onafhankelijke testmetingen MOETEN gescheiden worden bewaard van door de regelaar gerapporteerde metingen.

**FCC-020 — Dekking en onzekerheid.** De beoordelaar MOET de waarnemingsregels in GP-FCC-02 toepassen. Ontbrekende, verouderde, niet-uitgelijnde of onzekere gegevens MOGEN NIET naleving aantonen. Een waargenomen overtreding MOET zichtbaar blijven, ook als andere intervallen niet zijn geverifieerd. Middeling van metingen MAG NIET overtredingen verhullen binnen het in het profiel gedefinieerde waarnemingsvenster.

**FCC-021 — Integriteit en beschikbaarheid van bewijs.** Bewijs MOET worden gekoppeld aan de exacte geteste implementatie, configuratie, stimulus, het instrument en de tijdbasis. De beoordelaar MOET controlesommen en bewaarketen van geëxporteerde registraties vastleggen. Uitval van de logging MOET worden gemeld en MAG NIET de vereiste afdwinging uitschakelen. Verlies van vereist bewijs MOET worden behandeld volgens het overeengekomen bedrijfsbeleid; een controlesom stelt geen fysieke waarheid vast.

**FCC-022 — Gescheiden oordelen.** Het resultaatverslag MOET voldoen aan result.schema.json en het testoordeel, de waargenomen elektrische status, de capaciteit, de bedrijfsmodus en de bewijskwaliteit onderscheiden. Een negatieve test kan slagen omdat een storing terecht is afgewezen of afgehandeld, ook wanneer de waargenomen elektrische status NON_COMPLIANT is. Geen enkele testclaim MAG berusten op een niet uitgevoerde of geblokkeerde test.

## 9 Beoordeling en levenscyclus

**FCC-023 — Reikwijdte van de claim.** De leverancier MOET de ondersteunde editie en het ondersteunde profiel, de geteste hardware/software/configuratie, de interface, de installatiegrens, de uitsluitingen en het bewijs aangeven. Een logisch conformiteitstestresultaat is geen fysieke typebeoordeling, geen locatieacceptatie en geen wettelijk certificaat. Een claim MOET vermelden welk beoordelingsniveau uit GP-FCC-02 is voltooid.

**FCC-024 — Wijzigingen.** De leverancier en de locatie-eigenaar MOETEN een wijzigingsclassificatie bijhouden: A, parameter binnen een reeds beoordeeld bereik met gedocumenteerde validatie; B, gedrags-/softwarewijziging waarvoor regressietests en de betrokken fysieke tests nodig zijn; C, wijziging van locatie of installatie/topologie waarvoor een installatiebeoordeling en de betrokken inbedrijfstellingstests nodig zijn; D, wijziging van de beoordelingsreikwijdte waarvoor een besluit van de onafhankelijke instantie vereist is. Niet-geclassificeerde wijzigingen MOETEN de flexibele vrijgave of de betrokken claim opschorten tot zij zijn beoordeeld. De systeembeheerder en elke certificeerder behouden hun eigen goedkeuringsbevoegdheid voor wijzigingen.

**FCC-025 — Operationele verantwoordelijkheid.** De aangeslotene MOET verantwoordelijk blijven voor de aansluiting en het geaccepteerde bedrijfsplan van de locatie. De leverancier MOET gedocumenteerde procedures verschaffen voor inbedrijfstelling, periodieke verificatie, incidentmelding, ondersteuning en configuratieherstel. De toepasselijke systeembeheerder en de onafhankelijke beoordelingsinstantie MOETEN hun eigen aanvaarding en erkenning bepalen. Goedkeuring van een locatie valt buiten de bevoegdheid van de auteur.

## 10 Invoering en uitbreiding

10.1 Implementaties mogen andere interne representaties en interfaces gebruiken als zij de S1-semantiek reproduceren en het vereiste bewijs leveren. S1 specificeert geen communicatieprotocol, geen veiligheidsintegriteitsniveau, geen apparaatwaarden en geen certificeringsmerk. Het feitelijke telebesturingsprofiel en de beveiligingsbeoordeling ervan horen bij het goedkeuringsproces van de locatie. Geen enkele eigen dienst van GridPass is vereist om de canonieke registraties te implementeren.

10.2 Een toekomstig profiel voor geplande toekenningen met meerdere intervallen, bidirectioneel vermogen, beperkingen voor meerdere PoC's of dynamisch terugvalniveau moet zijn eigen schema, semantiek en tests definiëren. Het mag niet onder een ongewijzigde versie als S1 worden gepresenteerd.

## 11 Conformiteitsverklaring

Een implementatie MOET vermelden welke toepasselijke FCC-eisen zijn beoordeeld. De conformiteitsverklaring MOET elke eis en het bijbehorende test- of inspectieresultaat opsommen, met inbegrip van uitsluitingen en belemmeringen, en het exacte profiel en de beoordelingsgrens identificeren. Alleen een volledige toepasselijke beoordeling kan een claim van conformiteit voor die reikwijdte ondersteunen. Een openbaar concept, schemavalidatie of een slagende suite van het referentieorakel MOGEN NIET worden omschreven als productcertificaat of toestemming om aan te sluiten.

## Informatieve bibliografie

Deze bronnen hebben de scheiding van eisen, gegevensmodellen en verificatie mede bepaald. Zij zijn niet integraal overgenomen en het auteursrecht blijft bij hun respectieve eigenaars. Er wordt geen conformiteit met een EN per clausule geclaimd.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
