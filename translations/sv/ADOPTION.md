> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# Att föra ett land över till avtal om flexibel anslutning

**En guide för ministerier, tillsynsmyndigheter och systemansvariga | Informativ | Utgåva 0.2.1 | 10 december 2026**

Denna guide är ingen juridisk rådgivning. Rättsliga och nationella uppgifter lästes från de angivna källorna den 10 december 2026 och kan ändras; kontrollera källan innan du förlitar dig på en rad.

## 1 Det glapp som denna specifikation fyller

Nätkapaciteten för nya fabriker, datacenter, laddare och lager är knapp i stora delar av Europa. Ett avtal om flexibel anslutning gör att en anläggning kan anslutas nu, på villkor att den begränsar sin effekt när nätet är ansträngt.

EU-rätten kräver redan detta. Genom direktiv (EU) 2024/1711 infördes artikel 6a i direktiv (EU) 2019/944. Tillsynsmyndigheten, eller en annan behörig myndighet, ”ska utarbeta en ram för systemansvariga för överföringssystem och systemansvariga för distributionssystem i syfte att erbjuda möjlighet att ingå avtal om flexibel anslutning i områden där det finns begränsad eller ingen nätkapacitet för nya anslutningar”. Samma artikel slutar med en teknisk mening:

> ”Systemanvändaren som ansluter genom en flexibel nätanslutning ska vara skyldig att installera ett effektregleringssystem som är certifierat av en bemyndigad certifierare.”

Direktivet definierar varken ”effektregleringssystem” eller ”bemyndigad certifierare”. I de nationella texter vi har läst upprepar endast det nederländska genomförandeförslaget och den danska förordningen om avtal om flexibel anslutning kravet på certifierad styrenhet, och ingen av dem anger vad styrenheten måste göra, hur snabbt, vad som händer när länken till operatören bryts eller hur överensstämmelse mäts. Varje operatör skriver därför sitt eget svar, varje tillverkare bygger för flera, och ett certifikat från ett land betyder ingenting i nästa.

GP-FCC är ett färdigt svar på den meningen: ett beteendekontrakt för effektregleringssystemet (GP-FCC 01) och en metod för att bedöma det (GP-FCC 02). Det är öppet, fritt att använda och inte bundet till någon leverantör eller något protokoll.

## 2 Vem beslutar vad

| Fråga | Beslutas av | Var det skrivs |
|---|---|---|
| Får operatörer erbjuda flexibla anslutningar, till vem, och när blir de fasta? | Lagstiftare och tillsynsmyndighet | Nationell ram enligt artikel 6a |
| Hur stor del av kapaciteten är fast och hur stor är flexibel, i vilka tidsblock och till vilken nätavgift? | Operatör och kund, inom ramen | Anslutningsavtal |
| Vad måste kundens styrenhet göra när den tar emot en gräns, förlorar länken, startar om eller felar? | **GP-FCC 01** | Kraven FCC-001 till FCC-025 |
| Hur snabbt, hur noggrant, över vilket gränssnitt, med vilken mätare? | Tillsynsmyndighet eller operatör | Nationell bilaga (se `NATIONAL_ANNEX_TEMPLATE.md`) |
| Hur bedöms en styrenhet, och vilket underlag visar att en gräns har hållits? | **GP-FCC 02** | Nivåerna L0 till L3, procedurerna P01 till P07 |
| Vem får bedöma och certifiera? | Medlemsstaten | Nationell bilaga, posterna NA-41 och NA-42 |
| Vad kostar ett åsidosättande? | Operatör och kund | Anslutningsavtal, utanför GP-FCC |

Specifikationen avstår medvetet från kapacitetstilldelning, tariffer och marknader. Ett land kan anta den utan att ändra något av detta.

## 3 Övergången i sex steg

1. **Fastställ ramen.** Införliva artikel 6a: vem som får erbjudas en flexibel anslutning, kriterierna för övergång till fast anslutning och när ett flexibelt avtal får vara permanent.
2. **Hänvisa till en beteendespecifikation.** Ange i ramen eller i operatörernas anslutningsvillkor den tekniska specifikation som effektregleringssystemet måste uppfylla. Avsnitt 4 ger förslag till formulering.
3. **Fyll i den nationella bilagan.** Fastställ de nationellt bestämda värdena: responstid, mätnoggrannhet, det gränssnitt som bär gränsen och regeln för reservläget. Mallen listar varje beslut, 29 sammanlagt. En första version kan omfatta en kundklass på en spänningsnivå.
4. **Utse bedömarna.** Besluta vilka organ som får bedöma en styrenhet och om en bedömning från en annan medlemsstat godtas. Ömsesidigt godtagande av typbedömningen (nivå L2) är det som gör en gemensam specifikation värd att ha.
5. **Pilotera.** Genomför ett fåtal verkliga anslutningar med en eller två operatörer. Publicera den nationella bilagan, bedömningsresultaten och de problem som hittats. Skicka problemen uppströms som synpunkter på specifikationen.
6. **Gör den till norm.** Ta in hänvisningen i de standardiserade anslutningsvillkoren, bestäm ett datum från vilket nya flexibla anslutningar följer den och se över bilagan varje år.

Steg 2 till 4 kräver ingen ny lagstiftning i de flesta system; de ryms i operatörsvillkor som godkänns av tillsynsmyndigheten.

## 4 Förslag till referenstext

Exempel på formulering för en tillsynsmyndighets ram eller en operatörs anslutningsvillkor. Anpassa den till nationell lagstiftningsteknik.

> **Effektregleringssystem.** (1) En systemanvändare som är ansluten enligt ett avtal om flexibel anslutning ska installera och underhålla ett effektregleringssystem som överensstämmer med GP-FCC, utgåva [utgåva], profil [profil], kompletterad med den nationella bilagan [referens].
>
> (2) Överensstämmelse ska visas genom en bedömning på de nivåer som den nationella bilagan kräver, utförd av ett organ som erkänns enligt [nationell regel]. En typbedömning som utfärdats i en annan medlemsstat för samma utgåva och profil ska godtas för de delar som den nationella bilagan inte ändrar.
>
> (3) Systemansvarig ska ange gränsen, dess giltighetstid och reservkapaciteten i den form som definieras av GP-FCC. Efterlevnad av en gräns ska fastställas genom mätning vid anslutningspunkten, med metoden i GP-FCC 02.
>
> (4) Denna bestämmelse ersätter inte de krav på skydd, säkerhet och elkvalitet som gäller för anslutningen.

En hänvisning måste ange en exakt utgåva. GP-FCC är i dag ett arbetsutkast; en pilot kan hänvisa till det, men bindande allmänna villkor bör vänta på en stabil utgåva (avsnitt 7).

## 5 Hur läget ser ut i Europa

Kommissionens vägledning om effektiva och snabba nätanslutningar (C/2025/6703, december 2025) räknar 15 medlemsstater med någon form av avtal om flexibel anslutning, i drift eller under förberedelse. Tabellen visar vad kundens utrustning måste göra, för uttagsanslutningar, i de texter vi kunde öppna. Kraven skiljer sig åt till sin art, inte bara i värde.

| Land | Instrument | Vad kundens utrustning måste göra | Källa |
|---|---|---|---|
| Nederländerna | Tillsynsmyndighetens koderingsbeslut om icke-fasta transporträttigheter; genomförandeförslag 36 990 | Förslaget: ett certifierat effektregleringssystem bakom överlämningspunkten. Nuvarande praxis: transporträtt under minst 85 % av timmarna, begränsning aviserad en dag i förväg, ingen specifikation av utrustning | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Tyskland | Energiewirtschaftsgesetz, 17 § (2b), avtal om flexibel nätanslutning; 14a § för små styrbara laster | Avtalet innehåller tekniska krav för begränsning av uttag eller inmatning, fastställda per operatör | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Österrike | Elwirtschaftsgesetz 2025, 103 och 104 §§ | Statiskt eller dynamiskt börvärde för nettoeffekt vid anslutningspunkten, signalerat av operatören | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgien, Flandern | Operatörsprodukt för mellanspänningsanslutningar från 100 kVA | Fjärrstyrningsskåp, reduktionssignal i realtid, respons inom 3 minuter, underspänningsrelä, årligt prov | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgien, Wallonien | Standardavtal för mellanspänning godkända i juni 2026 | Fast plus flexibel kapacitet; den flexibla delen är inaktiv tills operatörerna har realtidsstyrning | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danmark | Förordning 890/2026 om avtal om flexibel anslutning; operatörsvillkor för anslutning med begränsad nätåtkomst | Förordningen: ett certifierat effektregleringssystem, vars egenskaper och prestanda fastställs i operatörernas metoder. Operatörsvillkor: operatören kan koppla från eller minska anläggningen; förlust av fjärrsignalen kopplar från den; separat mätning. Den systemansvariges för överföringssystemet anmälda metod för förbrukning i distributionsnät: minskning inom 12,5 minuter, ett prov högst en gång per kalenderår | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polen | Energilagen i dess lydelse från 2026, avtal om flexibel anslutning | Anges inte i lagen; överlåts åt anslutningsvillkoren | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Frankrike | Stamnätsoperatörens optimerade anslutningserbjudande | Ett säsongsbundet schema över timmar då inmatning eller uttag inte är tillåtet; ingen levande signal | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finland | Stamnätsoperatörens villkorade anslutningsavtal, under förberedelse | Operatörens styrsignaler, direkt styrlänk, mätningar i realtid | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irland | Policy för anslutning av stora energianvändare, december 2025 | Operatörer får minska importkapaciteten eller flytta den till icke-fast status; ingen specifikation av styrenhet | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Sverige | Stamnätsoperatörens studie om villkorade avtal, juni 2025 | Lastminskning när överbelastning hotar; ingen specifikation av signal eller utrustning | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Storbritannien (utanför EU) | Engineering Recommendation G100, system för begränsning av import och export | Avvikelse korrigerad inom 1 minut som standard; felsäkert tillstånd inom 15 s efter ett fel; typprovning | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanien, Italien, Portugal och Ungern har också, eller förbereder, instrument; vi har ännu inte läst deras primära texter för uttagsanslutningar och lämnar dem utanför. Rättelser och tillägg är välkomna som issues.

## 6 Förhållande till befintliga standarder

GP-FCC ersätter inte en nätkod, en skyddsstandard eller ett kommunikationsprotokoll. Det definierar beteendet mellan dem.

- **Kommunikationsprotokoll** (IEC 60870-5-104, IEC 61850, OpenADR 3, nationella realtidsgränssnitt) bär gränsen. Den nationella bilagan namnger protokollet och kopplar det till GP-FCC-tillåtelsen (post NA-30).
- **prEN 50763** (CENELEC, under enkät 2026) omfattar bedömning av flexibilitetstjänster ur nätperspektiv. Den gäller tjänster, inte styrenheten för en flexibel anslutning. En jämförelse avsnitt för avsnitt är ett pågående arbete.
- **CLC/prTS 50783-1** (krav på styrbara laster, nytt projekt) är det närmaste europeiska arbetsobjektet om styrning på lastsidan. Dess text är ännu inte offentlig.
- **ENA EREC G100** är den mest kompletta befintliga nationella regeln för importbegränsning. GP-FCC tar över dess uppdelning i driftlägen, typverifiering och installationsverifiering.

Vi har inte funnit något europeiskt eller internationellt arbetsobjekt om effektregleringssystemet enligt artikel 6a eller om dess certifiering. Om ett sådant finns, tala om det för oss.

## 7 Från utkast till standard

En regering ska inte behöva vara beroende av ett enskilt företags dokument. Den planerade vägen:

1. **Offentlig granskning** av detta utkast, öppen till den 8 januari 2027, med alla synpunkter och deras hantering publicerade.
2. **Piloter och oberoende implementeringar.** En senare utgåva kallas stabil först efter minst två oberoende byggda implementeringar och en bedömd installation.
3. **Ett CENELEC Workshop Agreement.** En workshop är öppen för alla berörda parter, leds av en nationell kommitté och ger ett dokument som gäller i 3 år och som senare kan bli en teknisk specifikation eller en europeisk standard. En nationell kommitté måste stå värd; operatörer och tillsynsmyndigheter som vill ha denna väg kan säga det i ett issue.
4. **Överlämning.** När ett erkänt organ bär arbetet har organets text företräde och detta arkiv blir dess provsvit.

## 8 Vad detta utkast ännu inte ger dig

- Den första profilen, S1, omfattar en anslutningspunkt, import av aktiv effekt, en tidsbegränsad tillåtelse i taget och ett fast reservtak. Tidsblocksscheman för ett helt år, exportgränser och flera matningar kräver en senare profil.
- Ingen maskinvara och ingen anläggning har bedömts mot det. De 36 referensproven körs frånkopplade och är syntetiska.
- Inget bedömningsorgan har gått med på att certifiera mot det.
- Översättningarna är maskinassisterade och har ännu inte granskats av ingenjörer med respektive språk som modersmål. Den engelska texten har företräde.
