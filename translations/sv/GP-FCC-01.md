> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (styrning av flexibel anslutning)

**Funktions- och överensstämmelsespecifikation | Offentligt arbetsutkast 0.2 | 9 december 2026**

Status: förslag till teknisk specifikation från GridPass. Ingen EN, nationell nätkod, erkänt certifieringssystem, anläggningsgodkännande eller försäkran om överensstämmelse. Ingen utrustning är certifierad genom detta dokument. Publicerad för offentlig teknisk granskning. Extern granskning är fortfarande öppen. Den normativa texten finns i avsnitt 1–11 och i de scheman som anges i avsnitt 2; bakgrund och exempel är informativa om inget annat uttryckligen anges.

## 1 Omfattning

1.1 Denna specifikation definierar det observerbara beteendet hos ett kundsidigt effektregleringssystem (PCS) som upprätthåller flexibla gränser för import av aktiv effekt vid en angiven anslutningspunkt (PoC). Den definierar ett gemensamt styrkontrakt, en datamodell för anläggningsprofiler och en metod för underlag om överensstämmelse. Ett PCS kan använda olika lokala styrenheter, lastregleringar eller lager, förutsatt att det bedömda systemet ger det krävda beteendet.

1.2 Den första profilen, **S1**, stöder ett fast reservtak för import och en enda tidsbegränsad importtillåtelse som medgivits av operatören. Endast positiv nettoimport av aktiv effekt styrs av denna profil. En ny accepterad tillåtelse ersätter den föregående tillåtelsen atomärt. Mer komplexa scheman kan genomföras i en framtida profil; denna version gör inte anspråk på interoperabilitet med något visst ledningsprotokoll.

1.3 S1 FÅR INTE användas som enda styrfunktion där en anslutning kräver exportbegränsning, begränsning av fasström eller skenbar effekt, reglering av spänning eller reaktiv effekt, flera oberoende begränsade matningar eller nödgränser under det angivna reservtaket. Sådana begränsningar SKA omfattas av separat godkända funktioner och deras samverkan SKA bedömas vid installationen. Oberoende elektriska skydd och personskydd ligger utanför protokollet och förblir verksamma. Detta dokument fördelar inte kapacitet, definierar inte marknadsavräkning och ger inte tillstånd till drift i verkligt nät.

## 2 Normativa dokument och språk

2.1 Följande filer hör till denna utgåva: GP-FCC-01.md (funktionellt beteende); GP-FCC-02.md (metod för provning och bedömning); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referensprofilen, testvektorerna och det frånkopplade oraklet är förklarande hjälpmedel vid implementering, inte en normativ implementering av en styrenhet. Om hjälpmedlen står i strid med de normativa avsnitten eller schemana ska avvikelsen rapporteras; inget anspråk på överensstämmelse får grunda sig på den motstridiga delen förrän avvikelsen har lösts. Om texten och ett normativt schema står i strid blockeras det berörda påståendet till dess att en redaktionell rättelse har gjorts.

2.2 SKA (SHALL) betyder obligatoriskt; FÅR INTE (SHALL NOT) betyder förbjudet; BÖR (SHOULD) betyder rekommenderat, med en dokumenterad orsak till avvikelse; FÅR (MAY) betyder tillåtet. Dessa ord har normativ verkan endast när de skrivs med versaler. Numrerade krav-ID identifierar provbara påståenden. Överensstämmelse åberopas mot just denna utgåva och en namngiven profil, inte mot ett dokument utan versionsangivelse eller ett varumärke.

2.3 De externa referenserna i den informativa litteraturförteckningen vägleder vid införande. Tillämplig lag, operatörens anslutningsdokument och deras bindande säkerhetskrav har företräde. En oförenlighet SKA blockera ett anspråk på S1-installation tills den har lösts; en operatörsprofil kan inte i tysthet åsidosätta en invariant.

## 3 Termer och storheter

| Term | Definition |
|---|---|
| PoC | Den enda elektriska gräns som anges i anläggningsprofilen, inklusive mätaren och alla ledare inom dess bedömda mättäckning. |
| Importeffekt P | Teckenbehäftad aktiv effekt vid PoC, positiv in i kundens anläggning; negativ anger export. Enhet: heltal i W för kommandon. |
| F | Överenskommet övre reservtak för import i W. Detta tak är inget löfte om leverans och ingen tillåtelse att driva annan elektrisk utrustning. |
| M | Högsta avtalade övre tak för import i W inom S1; F ≤ M. |
| Tillåtelse | Ett validerat tak som härrör från operatören och ett halvöppet giltighetsintervall i UTC [från, till). |
| Gällande gräns L | Logisk övre gräns för import som beräknas ur den accepterade tillåtelsen, beredskapen och driftläget. |
| Styrmål | Internt mål för ställdonsstyrningen. Det kan vara mer restriktivt än L för att ta hänsyn till osäkerhet och dynamik. |
| Övergångsfönster | En uttryckligen accepterad, avgränsad period för att nå ett sänkt tak, som aldrig ger tillåtelse till ett överskridande av den separat tillämpliga absoluta gränsen. |
| Skyddsbegäran | Begäran till den separat bedömda skyddsfunktionen. Den är inget belägg för att galvanisk frånskiljning eller ett avgränsat importtillstånd har inträffat. |
| Beredskap | Verifierad konfiguration, verifierade mätningar, tillgångarnas förmåga, reservförmåga, styrningsansvar, tillgänglighet hos vaktfunktionen och nödvändiga indata om behörighet. |
| Provningsutfall | PASS, FAIL, BLOCKED eller UNVERIFIED för ett namngivet påstående under angivna provningsvillkor. |
| Elektrisk status | COMPLIANT, NON_COMPLIANT eller UNVERIFIED mot ett oberoende definierat elektriskt gränsområde. Inte likvärdig med provningsutfall. |

## 4 Systemgräns och anläggningsprofil

**FCC-001 — Gräns.** Leverantören SKA identifiera PCS, gateway, uppmätt PoC, slutliga styrelement, skyddsgränssnitt, inbyggd programvara, konfiguration och externa beroenden. Anläggningsprofilen SKA identifiera anslutningshavaren, operatören och det bindande anslutningsdokumentet. Leverantören SKA separat deklarera de separat bedömda funktioner som krävs enligt 1.3.

**FCC-002 — Profilvalidering.** En profil SKA överensstämma med profilschemat och de semantiska reglerna i 4.1. Obligatoriska fält FÅR INTE härledas ur saknade data. En laboratorieprofil SKA betecknas LAB; den FÅR INTE användas för att ge tillåtelse till en driftsatt anslutning. En driftprofil SKA betecknas SITE och innehålla identifierade godkännandehandlingar. En enbart angiven godkännandereferens visar inte att något godkännande finns.

**FCC-003 — Enheter och gräns.** PCS SKA tolka tak som icke-negativa heltal i W vid den namngivna PoC, med positivt tecken för import. En gateway SKA omvandla andra enheter exakt eller avvisa ett värde som inte kan representeras eller som är tvetydigt. MVA, ström och aktiv effekt FÅR INTE behandlas som utbytbara. Alla tidsfält i kommandon SKA vara heltal i UTC-Unix-millisekunder; intervallet omfattar sin början och utesluter sitt slut. Varaktighetstimers SKA använda en monoton tidsbas.

4.1 Följande semantiska kontroller kompletterar JSON-schemat. `fallback_w` SKA vara ≤ `max_import_w`. `margin_w` SKA vara ≤ `fallback_w`. Den angivna högsta osäkerheten SKA vara ≤ `margin_w`. Mätintervallet SKA vara ≤ budgetarna för detektering och respons. Utvärderingsperioden och de högsta åldrarna för mätning och operatörshälsa SKA vara ≤ detekteringsbudgeten. Det högsta klockfelet och tidsjusteringsfelet SKA vara mindre än mätintervallet; bedömaren SKA ta hänsyn till dem vid avgörandet av gränsprover. Detekteringsbudgeten SKA vara ≤ den totala responsbudgeten. Det absoluta övergångstaket SKA vara ≤ `max_import_w` och ≥ `fallback_w`. Behörighetsidentifieraren och epoken SKA överensstämma med den idrifttagna profilen. En SITE-profil SKA ange dokumentreferenser för den tillåtna övergången, mätmetoden, reservens genomförbarhet, skyddskoordineringen och omfattningen av den oberoende bedömningen. Om något av dessa villkor är olöst SKA flexibel drift förbli inhiberad.

4.2 Profiler fastställer värden för ett visst prov eller en viss anläggning. Det finns inga universella gränser för responstid eller överskridande i S1. De medföljande värdena i LAB-S1-01 är syntetiska och FÅR INTE behandlas som krav i en nätkod.

## 5 Operatörens tillåtelsekontrakt

**FCC-004 — Behörighet.** Ett PCS SKA acceptera en tillåtelse endast genom den behörighet och anslutningskoppling som har tagits i drift i dess profil. Transportadaptern SKA tillhandahålla ett oberoende motiverat resultat av ursprungsvalidering. JSON-fält är identifierare, inte autentisering. Leverantören SKA dokumentera upprättande av förtroende, säkerhetslivscykel, klockkvalitet och detektering av förlust för det faktiska gränssnittet.

**FCC-005 — Giltigt kommando.** Det kanoniska kommandot SKA uppfylla command.schema.json; överensstämma med profilens anslutning, behörighet och epok; ha en sekvens som är större än det bevarade accepterade högsta sekvensvärdet (high-water mark); ha från < till; ha till > aktuell UTC; ha varaktighet ≤ `max_allowance_ms`; och ha F ≤ tak ≤ M. Ett PCS SKA avvisa ett kommando som inte klarar någon av kontrollerna och registrera orsaken. Inget ogiltigt kommando FÅR lätta på en befintlig gräns. En profiländring eller ändring av behörighetsepok SKA ske genom en separat godkänd idrifttagningsprocess medan flexibel drift är inhiberad; ett kommando kan inte begära en nollställning av epoken.

**FCC-006 — Atomär ersättning.** Vid acceptans SKA det högsta sekvensvärdet beständigt sparas innan kommandot används flexibelt. Acceptans SKA ersätta hela den föregående tillåtelsen; det finns ingen sammanslagning, kö eller underförstådd fortsättning. Ett kommando som börjar gälla i framtiden tar bort den tidigare flexibla tillåtelsen omedelbart; anläggningen använder F tills det nya intervallet börjar. Utfärdare SKA ta hänsyn till denna ersättningsregel. Avvisning SKA lämna den tidigare accepterade tillåtelsen oförändrad, med förbehåll för dess egen utgång och dess felregler.

**FCC-007 — Tidsgiltighet.** Vid exakt början av ett giltigt intervall blir tillåtelsen tillämplig; vid exakt slut upphör den att vara tillämplig. Saknad, ogiltig, utgången eller ännu inte aktiv tillåtelse FÅR INTE medföra tillgång till M. PCS SKA inhibera flexibel användning när klockkvaliteten är ogiltig, och FÅR INTE återställa en ersatt tillåtelse efter en tidskorrigering. En omstart SKA bevara det accepterade sekvensgolvet men SKA kassera den gamla tillåtelsen och kräva ett nytt kommando och en återaktivering. Om sekvensgolvet inte kan fastställas SKA PCS inhibera flexibel användning tills en ny godkänd idrifttagningsprocess har slutförts.

## 6 Driftbeteende

**FCC-008 — Beredskap.** PCS SKA övervaka och redovisa följande booleska beslut: idrifttagen profil och beständigt sekvenstillstånd giltiga; operatörsvägen fungerar; klockan fungerar; mätningen vid PoC fungerar; ställdonens tillgänglighet tillräcklig; oberoende vaktfunktion klar när den krävs; exklusivt styrningsansvar giltigt; hållbar reserv genomförbar. Varje beslut SKA ha en dokumenterad källa och giltighetstid. Ett saknat, inaktuellt eller osäkert nödvändigt beslut SKA behandlas som falskt. Nödvändiga uppdateringar av mätningens och operatörsvägens hälsa SKA ske inom profilens åldersgränser. PCS SKA utvärdera nödvändig beredskap och gällande gräns minst en gång inom varje angiven utvärderingsperiod, inklusive vid den angivna schemagränsen inom dess tidstolerans. Klockans och mättidens noggrannhet ska bedömas mot de angivna gränserna. En nödvändig vaktfunktion blir inte oberoende enbart genom att en andra process körs.

**FCC-009 — Uppstart och aktivering.** Uppstart och omstart SKA börja avaktiverade, utan någon aktiv tillåtelse. En uttrycklig lokal behörig återaktivering SKA accepteras endast om alla nödvändiga beredskapsbeslut är sanna och en giltig, icke utgången tillåtelse har accepterats sedan uppstarten eller det senaste felet. Återaktivering FÅR INTE i sig höja taket. En avvisad återaktivering FÅR INTE ändra det befintliga aktiverade tillståndet. PCS SKA genomföra endast de kombinationer av driftläge och gräns som anges i tabell 1.

**FCC-010 — Val av gräns.** När alla beredskapsbeslut är sanna och PCS är aktiverat SKA L vara lika med den aktuella tillåtelsens tak inom dess giltighetsintervall; annars SKA L vara lika med F. Om en skyddsbegäran krävs förblir den logiska gränsen F, men det elektriska tillståndet fastställs inte av den utsignalen. PCS SKA hindra en optimerings-, övervaknings- eller tillgångsbegäran från att höja L. Det interna målet SKA ta hänsyn till den konfigurerade marginalen och angivna driftbegränsningar; målet är inget bevis på överensstämmelse.

**FCC-011 — Felhantering.** Förlust av något nödvändigt beredskapsbeslut SKA avaktivera PCS och kassera den aktuella tillåtelsen innan den kan ge ytterligare flexibla rättigheter. PCS SKA begära ett separat bedömt skyddssvar om konfigurationens eller sekvensens giltighet, mätning, ställdonsförmåga, vaktfunktion, styrningsansvar eller hållbar reserv inte är tillgänglig. När endast länk- eller klockberedskapen är falsk och alla förutsättningar för reserven är uppfyllda SKA PCS begära begränsning till reservgränsen. Detektering av förlust SKA uppfylla profilens detekteringsbudget. Det oberoende fysiska svaret SKA uppfylla hela responsbudgeten, mätt från det provdefinierade felinträffandet och inte enbart från styrenhetens larm.

**FCC-012 — Återgång.** Återställande av kommunikation, tidssynkronisering eller en annan förutsättning FÅR INTE återinföra en kasserad tillåtelse eller automatiskt återaktivera systemet. PCS SKA kräva ett nytt giltigt kommando och en uttrycklig behörig återaktivering sedan beredskapen har återvänt. Det högsta sekvensvärdet SKA bestå genom felet. PCS SKA avvisa kommandon så länge något beredskapsbeslut är falskt. Normal utgång av en tillåtelse utan fel avaktiverar inte PCS; senare accepterade giltiga tillåtelser kan bli tillämpliga medan PCS förblir aktiverat.

**FCC-013 — Styrningsansvar och överlämning.** Den bedömda installationen SKA säkerställa att endast den behöriga styrvägen kan ge eller behålla flexibel drift. Överföring av styrningen, planerat underhåll och avstängning SKA avaktivera eller överföra till en verifierad avgränsad tillämpningsväg innan behörigheten frisläpps; mottagaren och dess gällande gräns SKA verifieras. Fördröjda åtgärder från den tidigare ansvarige FÅR INTE höja den accepterade gränsen. Installationen SKA bedöma gemensamma beroenden och slutelementens faktiska svar.

**Tabell 1 — Ordnat val av driftläge vid varje utvärdering.** Utvärdera uppifrån och ned. En mer restriktiv skyddsfunktion förblir styrande oavsett dessa driftlägen. Ett fast F är ett logiskt tak även om fysisk tillämpning inte är tillgänglig.

| Villkor | Driftläge | L | Aktiverad / tillåtelse |
|---|---|---|---|
| Beredskapen för konfiguration/sekvens, mätning, ställdon, vaktfunktion, styrningsansvar eller reserv är falsk | PROTECTIVE_REQUESTED | F | Falskt / rensad |
| I övrigt är länk eller klocka falsk | FALLBACK | F | Falskt / rensad |
| Allt klart; inte aktiverad | INHIBITED | F | Falskt / behålls endast om nyss accepterad |
| Allt klart; aktiverad; tillåtelse aktiv | ENFORCING | Tillåtelsens tak | Sant / behålls |
| Allt klart; aktiverad; ingen aktiv tillåtelse | FALLBACK | F | Sant / behålls till utgång |

6.1 Vid ett enskilt utvärderingstillfälle tillämpas först omstart; därefter beredskap och utgång; därefter kommandovalidering och atomär ersättning; därefter behörig återaktivering; därefter val av driftläge och L. Ett fel vid det tillfället har företräde framför kommando eller återaktivering. Beredskapen utvärderas innan någon fysisk flexibel last aktiveras. Den logiska referensmodellen förbrukar validerade beredskapsbeslut och syntetiska tidsstämplar; den implementerar ingen verklig gateway, watchdog eller skyddande ställdon.

## 7 Fysisk prestanda och hållbart medgivande

**FCC-014 — Medgivandeunderlag.** Innan flexibel drift aktiveras SKA installationen visa ett genomförbart avgränsat svar för den överenskomna varaktigheten och de sämsta bedömda förhållandena, med faktiska styrbara tillgångar, användbar energi, effekt, respons och reserver. Reservfallet SKA identifiera det hållbara slutläget sedan ändligt lager har förbrukats. Okänd eller otillräcklig förmåga SKA inhibera flexibel drift. Enbart en märkeffekt eller en prognos från optimering FÅR INTE räknas som underlag för förmåga.

**FCC-015 — Uppmätt respons.** PCS och dess bedömda externa funktioner SKA uppnå det oberoende fastställda elektriska gränsområdet i GP-FCC-02. Den fullständiga responstiden omfattar felavkänning, kommunikation, styrning, ställdonsrörelse och insvängning. Profilen SKA definiera händelsereferens, detekteringsbudget, fullständig responsbudget och tillåtet övergångsområde. Varje nedåtgående gränsändring SKA behandlas oberoende; en senare nedåtgående ändring FÅR INTE förlänga en tidigare svarstidsgräns. En behörig höjning får ersätta endast den tillämpliga tidigare förpliktelsen när den nya tillåtelsen faktiskt blir giltig. Om ingen övergångstillåtelse uttryckligen har accepterats (`transition_allowed=false`) antas ingen.

**FCC-016 — Mätsäkerhet.** Anläggningen SKA tillhandahålla en oberoende referensmätning för verifiering vid PoC. Mättäckning, tecken, CT/VT-omsättningar, osäkerhet, tidsjustering, intervall, kvalitet och hantering av saknade data SKA verifieras. Kvittens, begärd tillgångseffekt och beräknad batterieffekt FÅR INTE ersätta uppmätt PoC-import. Instrumentet ska inte antas vara noggrant enbart för att två programprocesser överensstämmer.

**FCC-017 — Slutlig åtgärd.** Installationen SKA verifiera det fullständiga avgränsade svaret, inklusive delvis eller misslyckad ställdonsåtgärd, förlust av styrenhetens exekvering eller styrmatning, förlust av nödvändig mätning och relevanta gemensamma beroenden. En skyddsbegäran eller ett larm FÅR INTE behandlas som uppnådd elektrisk överensstämmelse. Skyddskonstruktionen SKA respektera tillämpliga krav på personsäkerhet, elektriskt skydd och kritisk last. Om de inte kan förenas är installationen inte behörig för denna profil.

**FCC-018 — Återställning och servicekvalitet.** PCS SKA beakta den aktuella gällande gränsen under återställning och återladdning. Profilen SKA ange den tillåtna återställningstakten och en separat bedömd återställningspolicy. En beordrad höjning av det interna effektmålet FÅR INTE överstiga profilens högsta återgångsramp; en anläggning med en annan nödvändig återgångsmetod ska dokumentera den godkända samverkan och förbli inom denna gräns. Installationen SKA registrera användbar ytterligare kapacitet, begränsningens varaktighet, tillgänglighet, energireserv och avbrott för kunden separat från överensstämmelsen med den elektriska gränsen; ingen lägsta användbar kapacitet underförstås av ett anspråk på överensstämmelse med S1.

## 8 Underlag och beslut

**FCC-019 — Händelseregister.** PCS SKA spara eller exportera en tidsjusterad registrering av profilens och konfigurationens identitet, mottagen tillåtelse och valideringsresultat, beredskapsövergångar, gällande gräns, driftläge, kommandoåtgärder, slutlig återkoppling, mätvärden och datakvalitet. Källdata och härledda data SKA kunna särskiljas. Oberoende provningsmätningar SKA hållas åtskilda från mätningar som styrenheten rapporterar.

**FCC-020 — Täckning och osäkerhet.** Bedömaren SKA tillämpa observationsreglerna i GP-FCC-02. Saknade, inaktuella, ojusterade eller osäkra data FÅR INTE fastställa överensstämmelse. En observerad överträdelse SKA förbli synligt även om andra intervall är overifierade. Medelvärdesbildning av mätningar FÅR INTE dölja överträdelser inom det observationsfönster som anges i profilen.

**FCC-021 — Underlagets integritet och tillgänglighet.** Underlaget SKA kopplas till den exakta provade implementeringen, konfigurationen, stimulansen, instrumentet och tidsbasen. Bedömaren SKA registrera kontrollsummor och förvaring av exporterade register. Fel i loggningen SKA deklareras och FÅR INTE inaktivera nödvändig tillämpning. Förlust av nödvändigt underlag SKA hanteras enligt den överenskomna driftpolicyn; en kontrollsumma fastställer inte fysisk sanning.

**FCC-022 — Separata utfall.** Resultatposten SKA överensstämma med result.schema.json och särskilja provningsutfall, observerad elektrisk status, förmåga, driftläge och underlagets kvalitet. Ett negativt prov kan godkännas därför att ett fel korrekt avvisades eller hanterades även när observerad elektrisk status är NON_COMPLIANT. Inget provningsanspråk FÅR grundas på ett prov som inte har utförts eller som är blockerat.

## 9 Bedömning och livscykel

**FCC-023 — Anspråkets omfattning.** Leverantören SKA deklarera den utgåva och profil som stöds, provad maskinvara, programvara och konfiguration, gränssnitt, installationsgräns, undantag och underlag. Ett resultat från ett logiskt överensstämmelseprov är ingen fysisk typbedömning, anläggningsacceptans eller lagstadgat certifikat. Ett anspråk SKA ange vilken bedömningsnivå i GP-FCC-02 som har slutförts.

**FCC-024 — Ändringar.** Leverantören och anläggningsägaren SKA upprätthålla en ändringsklassificering: A, parameter inom ett redan bedömt intervall med dokumenterad validering; B, beteende- eller programvaruändring som kräver regressionsprov och berörda fysiska prov; C, ändring av anläggning, tillgång eller topologi som kräver installationsgranskning och berörda idrifttagningsprov; D, ändring av bedömningens omfattning som kräver det oberoende organets beslut. Oklassificerade ändringar SKA upphäva flexibel aktivering eller det berörda anspråket tills de har granskats. Operatören och en eventuell certifierare behåller sin egen behörighet att godkänna ändringar.

**FCC-025 — Driftansvar.** Anslutningshavaren SKA behålla ansvaret för anslutningen och den accepterade driftplanen för anläggningen. Leverantören SKA tillhandahålla dokumenterade förfaranden för idrifttagning, periodisk verifiering, incidentrapportering, support och återställning av konfiguration. Den tillämpliga operatören och det oberoende bedömningsorganet SKA själva avgöra sin acceptans och sitt erkännande. Godkännande av anläggningen ligger utanför upphovsmannens behörighet.

## 10 Införande och utvidgning

10.1 Implementeringar får använda andra interna representationer och gränssnitt om de återger S1-semantiken och tillhandahåller det underlag som krävs. S1 anger inget ledningsprotokoll, ingen säkerhetsintegritetsnivå, inga utrustningsmärkdata och inget certifieringsmärke. Den faktiska fjärrstyrningsprofilen och dess säkerhetsbedömning hör till anläggningens godkännandeprocess. Ingen proprietär tjänst från GridPass krävs för att implementera de kanoniska posterna.

10.2 En framtida profil för schemalagda tillåtelser över flera intervall, dubbelriktad effekt, begränsningar för flera PoC eller dynamisk reserv måste definiera egna scheman, egen semantik och egna prov. Den får inte presenteras som S1 under en oförändrad version.

## 11 Försäkran om överensstämmelse

En implementering SKA ange vilka tillämpliga FCC-krav som har bedömts. Försäkran om överensstämmelse SKA lista varje krav och dess prov- eller inspektionsresultat, inklusive undantag och hinder, och identifiera den exakta profilen och bedömningsgränsen. Endast en fullständig tillämplig bedömning kan stödja ett anspråk på överensstämmelse för den omfattningen. Ett offentligt utkast, schemavalidering eller en godkänd svit av referensoraklet FÅR INTE beskrivas som ett produktcertifikat eller ett tillstånd att ansluta.

## Informativ litteraturförteckning

Dessa källor låg till grund för uppdelningen i krav, datamodeller och verifiering. De har inte antagits i sin helhet, och upphovsrätten ligger kvar hos respektive innehavare. Ingen överensstämmelse med EN avsnitt för avsnitt görs gällande.

- ENA EREC G100 Issue 2 Amendment 2 (april 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification och https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Direktiv (EU) 2024/1711, ändring genom vilken artikel 6a införs: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 november 2026), officiellt offentligt tillämpningsområde (endast nordamerikansk referens): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 och RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ och https://www.rfc-editor.org/info/rfc8174/
