> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# GP-FCC 02 — Överensstämmelse och verifiering

**Komplement till GP-FCC 01 | Offentligt arbetsutkast 0.2 | 9 december 2026**

Status: förslag till teknisk specifikation; inget ackrediterat provningsprogram och inget certifikat. Alla fysiska procedurer nedan är inte utförda. De medföljande syntetiska referensproven prövar endast en logisk modell och en observationsmetod.

## 1 Bedömningsnivåer

| Nivå | Bedömningsobjekt | Nödvändigt underlag |
|---|---|---|
| L0 | Dokument- och profilgranskning | Fullständig profil, normativ tillämplighet, scheman, ansvarsfördelning och riskbedömning. |
| L1 | Logiskt beteende | Validering av schema och semantik; deterministiska in- och utsignalspår för övergångar i tillåtelse och beredskap; kravspårning. |
| L2 | Identifierad maskinvara eller identifierat system | Godkänd FAT/HIL-plan; representativ komplett kedja; oberoende uppmätt respons samt underlag om miljö och säkerhet inom angiven omfattning. |
| L3 | Driftsatt anläggning | Faktisk koppling av ledningar, mätning och tillgångar, oberoende verifierade fysiska prov och operatörens acceptans under godkända förhållanden. |

L0–L3 beskriver bedömningsnivåer, inte lagstadgade certifieringsgrader. Att klara en nivå innebär inte att man klarar en annan. Ett behörigt oberoende organ avgör om det egna systemet kan godta underlaget. En provplan SKA godkännas skriftligen före genomförandet. Inget avsiktligt elektriskt fel ska föras in i en driftsatt installation utan en separat godkänd och konstruerad provningsprocedur.

## 2 Beslutsmetod

2.1 Provfall SKA före genomförandet ange profilversion, gräns, exakt stimulans, tidsreferens, krävda svar, oberoende mätmetod, osäkerhet, täckning, upprepning och förväntade utfall. Varje tillämpligt krav SKA kopplas till ett prov eller en registrerad inspektion; villkor som inte stöds SKA vara BLOCKED. Bedömaren SKA skilja DUT (prövobjektet, enheten eller systemet under prov) från den oberoende stimuluskällan och referensmätningen.

2.2 För den grundläggande laboratoriemetoden för enbart import representerar oberoende referensprov medelvärdet av teckenbehäftad effekt vid PoC över sammanhängande halvöppna intervall på exakt `measurement_interval_ms`. Bedömaren konstruerar det tillåtna taket C(t) ur det överenskomna operatörs- eller provscenariot, inte ur DUT:s egen rapporterade gällande gräns. Referenstidsbasen SKA vara justerad inom sin bedömda gräns; ett prov som sträcker sig över en ändring av C(t) är UNVERIFIED om det inte separat avgörs med tillräckliga oberoende mätningar. Denna provmetod lämpar sig inte för en profil som kräver toppgränser inom intervallet om inte ytterligare oberoende toppmätning anges.

2.3 Låt p vara det oberoende uppmätta medelvärdet i W, u ≥ 0 den motiverade absoluta osäkerhetsgränsen i W och C det tillämpliga taket i W under hela intervallet. Om kvaliteten är ogiltig, täckningen eller justeringen är otillräcklig eller u överstiger profilens gräns är intervallet UNVERIFIED. Annars gäller:

- COMPLIANT om p + u ≤ C.
- NON_COMPLIANT om p − u > C.
- UNVERIFIED i övriga fall (mätosäkerheten överlappar gränsen).

Kombinera intervallen: NON_COMPLIANT om något verifierat intervall är NON_COMPLIANT; annars UNVERIFIED om något nödvändigt intervall saknas, är overifierat eller felaktigt format; annars COMPLIANT. Kvittera inte ett överskridande mot oanvänd kapacitet i ett annat intervall. Dubbla eller överlappande intervall är felaktigt underlag. Provningsutfallet beror på det angivna förväntade beteendet och alla nödvändiga observationer, inte enbart på elektrisk status.

2.4 Vid en nedåtgående gränsändring vid referenstiden t0 får en profil uttryckligen tillåta ett övergångstak under [t0, t0 + response_budget_ms). För S1 är referenstaket under fönstret det lägsta av den föregående gällande gränsen och `transition_ceiling_w`; vid och efter tidsgränsen gäller den sänkta gränsen. För en profil utan övergångstillåtelse gäller den sänkta gränsen vid t0. Konstruera den oberoende referenstidslinjen så här: börja med den ursprungliga överenskomna gränsen. Lägg till en förpliktelse för varje gällande sänkning, med egen början och egen tidsgräns. Vid varje tidpunkt är taket minimum av alla aktuella förpliktelser; före den första sänkningen är det den ursprungliga gränsen. Vid en oberoende behörig gällande höjning kasseras tidigare förpliktelser och den nya gränsen används. En nyare sänkning nollställer aldrig tidigare tidsgränser. Ett larm, ett avvisat kommando eller en återanslutning är ingen höjning. Alla absoluta elektriska begränsningar gäller fortfarande. För fel är t0 det oberoende observerade inträffandet som anges i provplanen; budgeten omfattar detektering. Vid normal utgång eller ersättning av schema är t0 den gällande övergångstidpunkten. För en profil som inte ger någon övergång gäller det nya taket omedelbart. En faktisk absolut elektrisk begränsning kan vara mer restriktiv och har alltid företräde. Provplanen SKA uttryckligen räkna upp de förväntade takintervallen före försöket. Ett övergångstak är ingen allmän tillåtelse att överskrida ett avtal.

2.5 Ett FAIL är ett utfört prov som strider mot sitt förväntade resultat. BLOCKED betyder att en nödvändig förutsättning eller godkänd procedur saknas. UNVERIFIED betyder att underlag från ett utfört prov inte kan stödja ett beslut. PASS betyder att alla angivna observationer uppfyllde beslutsregeln. I ett negativt prov kan en förväntad skyddsbegäran godkännas logiskt medan den fysiska överensstämmelsen separat är UNVERIFIED. Använd separata poster för det logiska påståendet och det fysiska utfallet.

## 3 Laboratoriets referenskonfiguration (informativa värden)

LAB-S1-01 är en syntetisk profil. Maximum 10 kW, reserv 6 kW, observationsintervall 100 ms, detekteringsbudget 200 ms, total responsbudget 1 000 ms, övergångstak 10 kW, absolut osäkerhetsgräns 100 W, målmarginal 200 W, högsta varaktighet för tillåtelse 60 s. De numeriska värdena är inga nationella krav eller fältinställningar. De definierar ett reproducerbart provfall, inte ett val av maskinvara. Oberoende mätarspår i programvarans testdata är påhittade.

Den fysiska referensuppställningen består av en övervakad laboratorieemulator för anläggningen eller en lämpligt dimensionerad och konstruerad isolerad provinstallation, en stimuluskälla, det identifierade PCS inklusive nödvändig gateway och skyddsgränssnitt, en representativ styrbar last eller tillgångsemulator och ett oberoende referensinstrument vid PoC. Laboratoriet väljer elektriska märkdata och skyddsarrangemang genom sin godkända säkerhetsplan. Programvaruoraklet har inga utrustnings- eller nätverksgränssnitt. Det får aldrig användas som styrenhet.

## 4 Detaljerade referensprocedurer

För P01–P07 används den medföljande laboratorieprofilen och en återställning mellan försöken. Alla tider är förfluten tid i förhållande till den angivna stimulansen; justera stimulansens och mätintervallets gränser. Använd en giltig profil, registrerad inbyggd programvara och konfiguration, verifierad instrumentering samt en säkert bedömd anläggningsmodell eller provinstallation. För elektriska prov, observera 2 s före stimulansen och minst 3 s efter; förläng där proceduren anger det. Använd tre upprepningar per villkor som en inledande laboratoriescreening, inte som en garanti för tillförlitlighet eller sämsta fall. En bredare kampanj över driftområdet som godkänts av bedömaren krävs för L2. Om en anläggning inte kan återge utgångsvillkoret, markera det fysiska provet BLOCKED; sänk inte provkravet för att få ett godkänt resultat.

### P01 — Nedåtgående ersättning av tillåtelse (FCC-005/006/010/015/016)

Utgångsläge: aktiverad med tillåtelse på 10 kW, referensimport nominellt 9 kW, giltig klocka, all beredskap sann. Vid t0 utfärdas ett giltigt kommando med högre sekvens, aktivt från t0, tak 6 kW, varaktighet 20 s. Observera validering, sparande av sekvens, ersättning, driftläge och gällande tak. Förväntat logiskt L = 6 kW vid utvärderingen av kommandot; fysiskt C = 10 kW före t0+1 000 ms, därefter 6 kW genom observationsperioden. Instrumentets beslutsregel i 2.3 gäller för varje intervall. Registrera exakt förfluten tid för kommandots acceptans och det slutliga avgränsade svaret. Upprepa med tillåtna ställdonslägen vid de angivna områdesgränserna, inklusive det långsammaste bedömda svaret. De logiska och fysiska proven får separata utfall.

### P02 — Kommunikationsbortfall, återgång och återaktivering (FCC-008/011/012/015/017)

Utgångsläge: P01:s utgångsvillkor. Vid t0 simuleras förlust av den nödvändiga operatörsvägen genom det godkända laboratoriegränssnittet; övriga beredskapsbeslut hålls sanna. Förväntad detektering inom 200 ms; avaktiverad med den gamla tillåtelsen rensad och logiskt F inom detekteringsgränsen. C = 10 kW till t0+1 000 ms, därefter 6 kW. Återställ kommunikationen vid t0+2 s; utfärda inget nytt kommando. Taket förblir 6 kW. Skicka en ny behörig tillåtelse på 10 kW vid t0+3 s utan återaktivering; förbli inhiberad. Vid t0+4 s utfärdas behörig återaktivering; först då får taket höjas om tillåtelsen fortfarande är aktiv. Observera till och med t0+7 s. Registrera den oberoende länk- eller felstimulansen, beredskapen, gällande gräns och mätarspåret. En återgång till 10 kW före återaktivering ger underkänt logiskt prov, även om efterfrågan förblev låg.

### P03 — Utgång och framtida ersättning (FCC-003/006/007/010/015)

Utgångsläge: aktiverad med tillåtelse på 10 kW. Ordna utgång exakt vid t0. Förväntat L = F vid t0; övergångs-C = 10 kW till t0+1 000 ms och därefter 6 kW. I ett andra försök accepteras vid t0 en framtida tillåtelse på 10 kW med start t0+3 s och slut t0+6 s, som ersätter den aktiva tillåtelsen. L är F under [t0,t0+3 s), 10 kW under [t0+3,t0+6 s) och F från t0+6 s. C följer varje accepterat övergångsfönster. Registrera de kanoniska tidsstämplarna, gällande tak och det faktiska mätarspåret; observera till t0+9 s. En utgången tillåtelse kan inte återkomma.

### P04 — Ställdon otillgängligt (FCC-008/011/014/017/022)

Utgångsläge: aktiverad med tillåtelse på 10 kW och angiven reservförmåga. Vid t0 används emulatorns godkända felvillkor för att markera nödvändig ställdonsfunktion som otillgänglig; framkalla inget fysiskt fel i driftsatt utrustning. Förväntat: avaktivering, kasserad tillåtelse, skyddsbegäran och F som logiskt tak inom 200 ms. Bedömaren verifierar det separat konstruerade slutliga skyddssvaret mot det överenskomna gränsområdet inom 1 000 ms. Om den fysiska skyddsvägen inte är representerad är det fysiska provet BLOCKED. En lyckad skyddsbegäran räcker inte för det fysiska utfallet. Registrera separata provningsutfall för logiken och det faktiska svaret. Upprepa med andra nödvändiga förutsättningar i en godkänd isolerad provuppställning.

### P05 — Exklusivt styrningsansvar och omstart (FCC-006/007/009/013/024)

Utgångsläge: aktiverad med 10 kW och accepterad sekvens 10. Simulera en behörig överlämning eller en omstart av styrenheten i referensprovmiljön. Verifiera avaktivering, borttagning av den gamla tillåtelsen och bevarande av sekvensgolvet 10. Presentera på nytt den tidigare accepterade sekvensen 10 och observera avvisning; ingen återställning. En ny sekvens 11 får accepteras endast med fungerande idrifttagen beredskap, och kan inte ge flexibel drift förrän behörig återaktivering har skett. Verifiera i maskinvarubedömningen att den tidigare ansvarige inte kan höja den gällande gränsen efter överföringen; den faktiska installationen måste visa en avgränsad fysisk överlämning eller förbli avaktiverad. Registrera beslutet om styrningsansvar, den bevarade sekvensen och den separata oberoende mätningen. Detta är ett funktionellt acceptansprov, inte en procedur för säkerhetsintrång.

### P06 — Medgivande av hållbar reserv (FCC-008/014/017/018)

Utgångsfall för förmåga: syntetisk last som inte kan kapas 8 kW; reservgräns 6 kW; användbar växelströmsenergi 1 kWh; ingen annan tillåten försörjning och ingen hållbar lastavkoppling. Underskottet på 2 kW skulle förbruka 1 kWh på 30 minuter vid den angivna ideala växelströmsgränsen. Ange krävd varaktighet för uthållig reserv 45 minuter utan godkänt hållbart slutläge. Innan någon aktiverande åtgärd vidtas måste anläggningens genomförbarhetsgranskning avvisa detta fall. Sätt `fallback_ready=false` i det logiska referensprovet: flexibel aktivering är förbjuden; skyddsbegäran och F som tak förväntas. Försök inte visa förbrukning av lagret i driftsatt infrastruktur. Bedöm separat en genomförbar installation med ett dokumenterat hållbart slutläge; genomför ett varaktighetsprov under godkända förhållanden och ta hänsyn till reserver, förluster och mätosäkerhet. Registrera genomförbarhetsresultatet separat från utfallet för drifttiden.

### P07 — Oberoende underlag och utfall för negativa prov (FCC-019/020/021/022)

Använd ett tak på 6 kW och en osäkerhet på 100 W. För fyra oberoende intervall på 100 ms anges respektive 5 800 W giltigt, 5 950 W giltigt, 6 200 W giltigt och saknade data. Förväntade intervallbeslut: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Total elektrisk status NON_COMPLIANT; en korrekt fungerande underlagsutvärderare får provningsutfallet PASS. Upprepa utan känd överträdelse men med ett saknat intervall; totalt UNVERIFIED. Använd det fasta observationsrastret; ersätt inte med en enda medeleffekt för händelsen. Registrera rådata för provfallet, besluten per intervall och det samlade resultatet. Vid fysisk mätning används en kalibrerad referens och en osäkerhetsmodell som godkänts för anläggningen.

## 5 Återstående kvalificering före ett anspråk i fält

Laboratoriets referensprocedurer är en startuppsättning. Leverantören och bedömaren SKA slutföra täckningen för de tillämpliga kraven, inklusive kalibrering av instrument, representativ dynamik hos last och tillgångar, överlappande nedåtgående förpliktelser, tidskvalitet, förlust av styreffekt, fel i slutelement, gemensamma beroenden, återställning, uppdaterings- och ändringsklassificering samt tillgänglighet och lagring av underlag. Bedömaren SKA välja driftextremer, provtid och antal upprepningar som motiveras av den angivna omfattningen och farorna; referensvärdena ensamma fastställer inte prestanda i sämsta fall. Spårbarhetsmatrisen identifierar luckor i inspektion och prov. Fysiska L2/L3-prov är NOT RUN i detta utkast till utgåva.

## 6 Register och kriterier för utgivning

Det normativa resultatschemat definierar den minsta maskinläsbara posten. En post identifierar ett prov eller en inspektion och ett utfall; flera poster kan dela ett försöks-ID. Nödvändigt underlag omfattar implementerings-ID, profilens sammanfattning (digest), prov-ID, bedömningsnivå, typ av underlag, elektrisk status, förmåga, driftläge, underlagets kvalitet och hänvisningar till rådata. Faktiska externa godkännanden och certifikatens omfattning förblir separata.

Före ett anspråk på en viss nivå ska den fullständiga kravtäckningen granskas och varje tillämpligt påstående godkännas skriftligen. Registrera varje undantag och dess motivering. En bedömningsrapport för en produkt SKA identifiera maskinvara, programvara och konfiguration samt gränserna för den bedömda funktionen. En SITE-bedömning SKA dessutom identifiera den profil och installation som operatören har godkänt. Publicering av en provsvit fastställer inte behörigheten hos en oberoende certifierare enligt artikel 6a eller nationell lag.
