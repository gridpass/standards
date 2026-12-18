> Dit is een machinaal ondersteunde vertaling van GP-FCC editie 0.2.1 (Engels). Zij is nog niet beoordeeld door een Nederlandstalige ingenieur. De Engelse tekst is de enige authentieke versie. Correcties zijn welkom via https://github.com/gridpass/standards.

# Een land laten overstappen op flexibeleaansluitovereenkomsten

**Een gids voor ministeries, regulators en systeembeheerders | Informatief | Editie 0.2.1 | 10 december 2026**

Deze gids is geen juridisch advies. Juridische en nationale feiten zijn op 10 december 2026 uit de aangehaalde bronnen gelezen en kunnen wijzigen; controleer de bron voordat u op een rij vertrouwt.

## 1 De leemte die deze specificatie vult

Netcapaciteit voor nieuwe fabrieken, datacentra, laadpunten en opslag is in een groot deel van Europa schaars. Een flexibeleaansluitovereenkomst laat een locatie nu al aansluiten, op voorwaarde dat zij haar vermogen beperkt wanneer het net congestie kent.

Het EU-recht vraagt hier al om. Richtlijn (EU) 2024/1711 heeft artikel 6 bis toegevoegd aan Richtlijn (EU) 2019/944. De regulerende instantie, of een andere bevoegde instantie, "ontwikkelt een kader waarbinnen transmissiesysteembeheerders en distributiesysteembeheerders de mogelijkheid kunnen bieden om flexibeleaansluitovereenkomsten te sluiten in gebieden waar de netwerkcapaciteit voor nieuwe aansluitingen beperkt of niet beschikbaar is". Hetzelfde artikel eindigt met één technische zin:

> "De systeemgebruiker met een flexibele aansluiting op het net moet een stroombeheersingssysteem installeren dat door een erkende certificeringsinstantie is gecertificeerd."

De richtlijn definieert noch "stroombeheersingssysteem" noch "erkende certificeringsinstantie". In de nationale teksten die wij hebben gelezen, herhalen alleen het Nederlandse wetsvoorstel en de Deense verordening over flexibele aansluitovereenkomsten de eis van een gecertificeerde regelaar, en geen enkele tekst bepaalt wat de regelaar moet doen, hoe snel, wat er gebeurt wanneer de verbinding met de systeembeheerder uitvalt, of hoe de naleving wordt gemeten. Elke systeembeheerder schrijft daarom zijn eigen antwoord, elke fabrikant bouwt voor meerdere antwoorden, en een certificaat uit het ene land betekent in het volgende niets.

GP-FCC is een kant-en-klaar antwoord op die zin: een gedragscontract voor het stroombeheersingssysteem (GP-FCC 01) en een methode om het te beoordelen (GP-FCC 02). Het is open, vrij te gebruiken en niet gebonden aan een leverancier of protocol.

## 2 Wie beslist wat

| Vraag | Beslist door | Waar het is vastgelegd |
|---|---|---|
| Mogen systeembeheerders flexibele aansluitingen aanbieden, aan wie, en wanneer worden zij vast? | Wetgever en regulator | Nationaal kader onder artikel 6 bis |
| Hoeveel capaciteit is vast en hoeveel flexibel, in welke tijdblokken, tegen welk nettarief? | Systeembeheerder en afnemer, binnen het kader | Aansluitovereenkomst |
| Wat moet de regelaar van de afnemer doen wanneer hij een limiet ontvangt, de verbinding verliest, herstart of uitvalt? | **GP-FCC 01** | Eisen FCC-001 tot en met FCC-025 |
| Hoe snel, hoe nauwkeurig, via welke interface, met welke meter? | Regulator of systeembeheerder | Nationale bijlage (zie `NATIONAL_ANNEX_TEMPLATE.md`) |
| Hoe wordt een regelaar beoordeeld, en welk bewijs toont aan dat een limiet is nageleefd? | **GP-FCC 02** | Niveaus L0 tot en met L3, procedures P01 tot en met P07 |
| Wie mag beoordelen en certificeren? | Lidstaat | Nationale bijlage, items NA-41 en NA-42 |
| Wat kost een overtreding? | Systeembeheerder en afnemer | Aansluitovereenkomst, buiten GP-FCC |

De specificatie houdt zich bewust buiten capaciteitstoewijzing, tarieven en markten. Een land kan haar invoeren zonder daar iets aan te wijzigen.

## 3 De overgang in zes stappen

1. **Stel het kader vast.** Zet artikel 6 bis om: wie een flexibele aansluiting kan worden aangeboden, de criteria voor omzetting naar een vaste aansluiting, en wanneer een flexibele overeenkomst permanent mag zijn.
2. **Verwijs naar een gedragsspecificatie.** Noem in het kader of in de aansluitvoorwaarden van de systeembeheerders de technische specificatie waaraan het stroombeheersingssysteem moet voldoen. Hoofdstuk 4 geeft een modeltekst.
3. **Vul de nationale bijlage in.** Stel de nationaal vast te stellen waarden vast: responstijd, meetnauwkeurigheid, de interface die de limiet overbrengt, de terugvalregel. Het sjabloon somt elk besluit op, in totaal 29. Een eerste versie kan één afnemersklasse op één spanningsniveau beslaan.
4. **Wijs de beoordelaars aan.** Bepaal welke instanties een regelaar mogen beoordelen en of een beoordeling uit een andere lidstaat wordt aanvaard. Wederzijdse aanvaarding van de typebeoordeling (niveau L2) maakt een gemeenschappelijke specificatie de moeite waard.
5. **Voer een proef uit.** Laat een klein aantal echte aansluitingen draaien met een of twee systeembeheerders. Publiceer de nationale bijlage, de beoordelingsresultaten en de gevonden problemen. Stuur de problemen als commentaar op de specificatie terug.
6. **Maak er de standaard van.** Neem de verwijzing op in de standaard aansluitvoorwaarden, stel een datum vast vanaf wanneer nieuwe flexibele aansluitingen haar volgen, en herzie de bijlage elk jaar.

Stap 2 tot en met 4 vereisen in de meeste stelsels geen nieuwe wet; zij horen thuis in de voorwaarden van de systeembeheerder die door de regulator worden goedgekeurd.

## 4 Modelverwijzingstekst

Illustratieve formulering voor het kader van een regulator of de aansluitvoorwaarden van een systeembeheerder. Pas haar aan de nationale redactiepraktijk aan.

> **Stroombeheersingssysteem.** (1) Een systeemgebruiker die is aangesloten op grond van een flexibeleaansluitovereenkomst, moet een stroombeheersingssysteem installeren en onderhouden dat voldoet aan GP-FCC, editie [editie], profiel [profiel], zoals aangevuld door de nationale bijlage [verwijzing].
>
> (2) Conformiteit moet worden aangetoond door een beoordeling op de niveaus die de nationale bijlage vereist, uitgevoerd door een instantie die is erkend op grond van [nationale regel]. Een typebeoordeling die in een andere lidstaat is afgegeven voor dezelfde editie en hetzelfde profiel, moet worden aanvaard voor de onderdelen die de nationale bijlage niet wijzigt.
>
> (3) De systeembeheerder moet de limiet, de geldigheidsduur ervan en de terugvalcapaciteit vermelden in de vorm die GP-FCC definieert. Naleving van een limiet wordt vastgesteld aan de hand van meting op het aansluitpunt, volgens de methode van GP-FCC 02.
>
> (4) Deze clausule vervangt niet de eisen voor beveiliging, veiligheid en spanningskwaliteit die op de aansluiting van toepassing zijn.

Een verwijzing moet een exacte editie noemen. GP-FCC is thans een conceptdocument; een proef mag ernaar verwijzen, en bindende algemene voorwaarden moeten op een stabiele editie wachten (hoofdstuk 7).

## 5 Waar Europa staat

De richtsnoeren van de Commissie over efficiënte en tijdige netaansluitingen (C/2025/6703, december 2025) tellen 15 lidstaten met enige vorm van flexibeleaansluitovereenkomst, in werking of in voorbereiding. De tabel toont wat voor afnameaansluitingen van de apparatuur van de afnemer wordt geëist, in de teksten die wij konden openen. De eisen verschillen van aard, niet alleen van waarde.

| Land | Instrument | Wat de apparatuur van de afnemer moet doen | Bron |
|---|---|---|---|
| Nederland | Codebesluiten van de regulator over non-firm transportrechten; wetsvoorstel 36 990 | Wetsvoorstel: een gecertificeerd stroombeheersingssysteem achter het overdrachtspunt. Huidige praktijk: transportrecht gedurende ten minste 85% van de uren, beperking een dag vooraf aangekondigd, geen specificatie van het apparaat | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Duitsland | Energiewirtschaftsgesetz, artikel 17, lid 2b, flexibele netaansluitingsovereenkomst; artikel 14a voor kleine regelbare belastingen | De overeenkomst bevat technische eisen voor het begrenzen van afname of invoeding, per systeembeheerder vastgesteld | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Oostenrijk | Elektrizitätswirtschaftsgesetz 2025, artikelen 103 en 104 | Statisch of dynamisch setpoint voor het netto vermogen op het aansluitpunt, door de systeembeheerder gesignaleerd | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| België, Vlaanderen | Product van de systeembeheerder voor middenspanningsaansluitingen vanaf 100 kVA | Telebesturingskast, realtime reductiesignaal, respons binnen 3 minuten, onderspanningsrelais, jaarlijkse test | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| België, Wallonië | Standaardcontracten voor middenspanning, goedgekeurd in juni 2026 | Vast plus flexibel vermogen; het flexibele deel is inactief totdat de systeembeheerders realtimeregeling hebben | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Denemarken | Verordening 890/2026 over flexibele aansluitovereenkomsten; voorwaarden van de systeembeheerder voor aansluiting met beperkte nettoegang | Verordening: een gecertificeerd stroombeheersingssysteem, waarvan de eigenschappen en prestaties in de methoden van de systeembeheerders worden vastgelegd. Voorwaarden van de systeembeheerder: de systeembeheerder kan de installatie afschakelen of verminderen; verlies van het afstandssignaal schakelt haar af; afzonderlijke meting. Aangemelde methode van de transmissiesysteembeheerder voor verbruik in distributienetten: vermindering binnen 12,5 minuten, een test ten hoogste één keer per kalenderjaar | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polen | Energierecht zoals gewijzigd in 2026, flexibeleaansluitovereenkomst | Niet gespecificeerd in de wet; overgelaten aan de aansluitvoorwaarden | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Frankrijk | Geoptimaliseerd aansluitaanbod van de transmissiesysteembeheerder | Een seizoensgebonden tijdschema van uren waarin invoeding of afname niet is toegestaan; geen live signaal | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finland | Voorwaardelijke aansluitovereenkomst van de transmissiesysteembeheerder, in voorbereiding | Regelsignalen van de systeembeheerder, directe regelverbinding, realtimemetingen | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Ierland | Aansluitbeleid voor grote energiegebruikers, december 2025 | Systeembeheerders mogen afnamecapaciteit verminderen of naar non-firm status verplaatsen; geen specificatie van de regelaar | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Zweden | Studie van de transmissiesysteembeheerder over voorwaardelijke overeenkomsten, juni 2025 | Belastingvermindering wanneer overbelasting dreigt; geen specificatie van signaal of apparaat | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Groot-Brittannië (buiten de EU) | Engineering Recommendation G100, begrenzingsschema's voor afname en invoeding | Overschrijding standaard binnen 1 minuut gecorrigeerd; fail-safe toestand binnen 15 s na een storing; typetests | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanje, Italië, Portugal en Hongarije hebben ook instrumenten of bereiden die voor; wij hebben hun primaire teksten voor afnameaansluitingen nog niet gelezen en laten ze buiten beschouwing. Correcties en aanvullingen zijn welkom als issues.

## 6 Verhouding tot bestaande normen

GP-FCC vervangt geen netcode, geen beveiligingsnorm en geen communicatieprotocol. Het definieert het gedrag daartussen.

- **Communicatieprotocollen** (IEC 60870-5-104, IEC 61850, OpenADR 3, nationale realtimeinterfaces) brengen de limiet over. De nationale bijlage noemt het protocol en koppelt het aan de GP-FCC-toestemming (item NA-30).
- **prEN 50763** (CENELEC, in 2026 in enquêtefase) behandelt de beoordeling van flexibiliteitsdiensten vanuit het netperspectief. Het gaat om diensten en niet om de regelaar van een flexibele aansluiting. Een vergelijking per clausule is nog te verrichten.
- **CLC/prTS 50783-1** (eisen voor regelbare belastingen, nieuw project) is het naaste Europese werkitem over regeling aan de belastingzijde. De tekst is nog niet openbaar.
- **ENA EREC G100** is de meest complete bestaande nationale regel voor afnamebegrenzing. GP-FCC neemt haar scheiding van bedrijfstoestanden, typeverificatie en installatieverificatie over.

Wij hebben geen Europees of internationaal werkitem gevonden over het stroombeheersingssysteem van artikel 6 bis of over de certificering ervan. Als er een bestaat, laat het ons weten.

## 7 Van concept tot norm

Een overheid mag niet afhankelijk zijn van het document van één bedrijf. De geplande route:

1. **Openbare consultatie** van dit concept, open tot 8 januari 2027, waarbij elk commentaar en de afhandeling ervan worden gepubliceerd.
2. **Proeven en onafhankelijke implementaties.** Een latere editie heet pas stabiel na ten minste twee onafhankelijk gebouwde implementaties en één beoordeelde installatie.
3. **Een CENELEC Workshop Agreement.** Een workshop staat open voor elke belanghebbende, wordt geleid door een nationaal comité en levert een document op dat 3 jaar geldig is en later een Technische Specificatie of een Europese Norm kan worden. Een nationaal comité moet haar organiseren; systeembeheerders en regulators die deze route willen, kunnen dat in een issue aangeven.
4. **Overdracht.** Zodra een erkende instantie het werk voortzet, prevaleert de tekst van die instantie en wordt deze repository haar testsuite.

## 8 Wat dit concept u nog niet biedt

- Het eerste profiel, S1, behandelt één aansluitpunt, afname van actief vermogen, één in de tijd beperkte toestemming tegelijk en een vast terugvalniveau. Tijdblokschema's voor een heel jaar, invoedingsgrenzen en meerdere voedingen vereisen een later profiel.
- Er is geen hardware of locatie aan beoordeeld. De 36 referentietests zijn offline en synthetisch.
- Geen enkele beoordelingsinstantie heeft ermee ingestemd tegen dit document te certificeren.
- De vertalingen zijn machinaal ondersteund en nog niet beoordeeld door Nederlandstalige ingenieurs. De Engelse tekst prevaleert.
