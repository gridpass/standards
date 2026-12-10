> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC 01 — Flexible Connection Control (elastīgā pieslēguma vadība)

**Funkcionālā un atbilstības specifikācija | Publisks darba projekts 0.2 | 2026. gada 9. decembrī**

Statuss: piedāvātā GridPass tehniskā specifikācija. Nav EN, valsts tīkla kodekss, atzīta sertifikācijas shēma, uzstādījuma apstiprinājums vai atbilstības deklarācija. Ar šo dokumentu neviena iekārta nav sertificēta. Publicēts publiskai tehniskai izskatīšanai. Ārējā izskatīšana joprojām ir atvērta. Normatīvais teksts ir 1.–11. klauzulā un 2. klauzulā uzskaitītajās shēmās; pamatinformācija un piemēri ir informatīvi, ja vien nav skaidri noteikts citādi.

## 1 Darbības joma

1.1 Šī specifikācija nosaka lietotāja pusē esošas elektroenerģijas kontroles sistēmas (PCS) novērojamo uzvedību, kas nodrošina elastīgu aktīvās jaudas ņemšanas ierobežošanu vienā deklarētā pieslēgumpunktā (PoC). Tā nosaka kopēju vadības līgumu, objekta profila datu modeli un atbilstības pierādīšanas metodi. PCS var izmantot dažādus vietējos kontrolierus, slodzes vadības ierīces vai uzkrājējus, ja novērtētā sistēma nodrošina nepieciešamo uzvedību.

1.2 Pirmais profils **S1** nodrošina fiksētu rezerves ņemšanas robežu un vienu laikā ierobežotu, operatora pilnvarotu ņemšanas atļauju. Šis profils kontrolē tikai pozitīvu neto aktīvās jaudas ņemšanu. Jauna pieņemta atļauja aizstāj iepriekšējo atļauju atomāri. Sarežģītākus grafikus var īstenot nākamais profils; šī versija nepretendē uz sadarbspēju ar kādu konkrētu pārraides protokolu.

1.3 S1 NEDRĪKST izmantot kā vienīgo vadības funkciju, ja pieslēgumam ir nepieciešama ievadīšanas tīklā ierobežošana, fāzes strāvas vai pilnās jaudas ierobežošana, sprieguma vai reaktīvās jaudas regulēšana, vairākas neatkarīgi ierobežotas barošanas līnijas vai ārkārtas robežas, kas ir zemākas par deklarēto rezerves robežu. Šādus ierobežojumus IR JĀAPKLĀJ ar atsevišķi pieņemtām funkcijām, un to mijiedarbība IR JĀNOVĒRTĒ uzstādīšanas laikā. Neatkarīgā elektriskā un personāla aizsardzība ir ārpus protokola un paliek spēkā. Šis dokuments nepiešķir jaudu, nenosaka tirgus norēķinus un neatļauj ekspluatāciju tiešsaistē.

## 2 Normatīvie dokumenti un valoda

2.1 Šim izdevumam pieder šādi faili: GP-FCC-01.md (funkcionālā uzvedība); GP-FCC-02.md (pārbaudes un novērtēšanas metode); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. References profils, testa vektori un bezsaistes orākuls ir izskaidrojoši ieviešanas palīglīdzekļi, nevis normatīva kontroliera ieviešana. Ja palīglīdzekļi ir pretrunā ar normatīvajām klauzulām vai shēmām, par neatbilstību ir jāziņo; līdz tās novēršanai neviens atbilstības apgalvojums nedrīkst balstīties uz pretrunīgo daļu. Ja teksts ir pretrunā ar normatīvu shēmu, attiecīgais apgalvojums tiek bloķēts līdz redakcionālam labojumam.

2.2 IR JĀ + darbības vārds (SHALL) nozīmē obligātu prasību; NEDRĪKST (SHALL NOT) nozīmē aizliegumu; IETEICAMS (SHOULD) nozīmē ieteicamu prasību, par atkāpi reģistrējot iemeslu; DRĪKST (MAY) nozīmē pieļaujamu rīcību. Šiem vārdiem ir normatīvs spēks tikai tad, ja tie rakstīti ar lielajiem burtiem. Numurētie prasību ID identificē pārbaudāmus apgalvojumus. Atbilstību apgalvo attiecībā pret šo konkrēto izdevumu un nosaukto profilu, nevis pret nenorādītas versijas dokumentu vai zīmolu.

2.3 Informatīvajā bibliogrāfijā minētās ārējās atsauces vada pieņemšanu. Piemērojamie tiesību akti, operatora pieslēguma dokumenti un to saistošās drošības prasības ir prioritāri. Nesaderība IR JĀBLOĶĒ S1 uzstādījuma apgalvojumu, līdz tā ir atrisināta; operatora profils nevar klusējot atcelt invariantu.

## 3 Termini un lielumi

| Termins | Definīcija |
|---|---|
| PoC | Vienīgā elektriskā robeža, kas norādīta objekta profilā, ietverot skaitītāju un visus vadītājus tā novērtētajā mērījumu aptvērumā. |
| Ņemtā jauda P | Aktīvā jauda PoC ar zīmi, pozitīva virzienā uz lietotāja objektu; negatīva norāda uz ievadīšanu tīklā. Vienība: komandās vesels skaitlis W. |
| F | Saskaņotā rezerves ņemšanas augšējā robeža W. Šī robeža nav apsolījums piegādāt elektroenerģiju vai atļauja darbināt citu elektroiekārtu. |
| M | Maksimālā līgumā noteiktā ņemšanas augšējā robeža W profilā S1; F ≤ M. |
| Atļauja | Apstiprināta operatora izdota augšējā robeža un pusatvērts UTC derīguma intervāls [from, until). |
| Efektīvā robeža L | Loģiska ņemšanas augšējā robeža, kas aprēķināta no pieņemtās atļaujas, gatavības un darbības režīma. |
| Vadības mērķis | Iekšējs izpildmehānismu vadības mērķis. Tas var būt stingrāks par L, lai ņemtu vērā nenoteiktību un dinamiku. |
| Pārejas logs | Skaidri pieņemts, ierobežots periods, lai sasniegtu samazinātu robežu; tas nekad neatļauj pārsniegumu virs atsevišķi piemērojamās absolūtās robežas. |
| Aizsardzības pieprasījums | Pieprasījums atsevišķi novērtētai aizsardzības funkcijai. Tas nav pierādījums, ka ir notikusi elektriskā atvienošana vai sasniegts ierobežots ņemšanas stāvoklis. |
| Gatavība | Pārbaudīta konfigurācija, mērījumi, aktīvu spēja, rezerves režīma spēja, vadības piederība, sargierīces pieejamība un nepieciešamie pilnvaras ievaddati. |
| Pārbaudes spriedums | PASS, FAIL, BLOCKED vai UNVERIFIED nosauktam apgalvojumam noteiktos pārbaudes apstākļos. |
| Elektriskais stāvoklis | COMPLIANT, NON_COMPLIANT vai UNVERIFIED attiecībā pret neatkarīgi definētu elektrisko aploksni. Nav līdzvērtīgs pārbaudes spriedumam. |

## 4 Sistēmas robeža un objekta profils

**FCC-001 — Robeža.** Piegādātājam IR JĀNOSAKA PCS, vārteja, mērītais PoC, gala izpildelementi, aizsardzības saskarnes, programmaparatūra, konfigurācija un ārējās atkarības. Objekta profilā IR JĀNORĀDA pieslēguma turētājs, operators un saistošais pieslēguma dokuments. Piegādātājam IR JĀDEKLARĒ atsevišķi novērtētās funkcijas, kas nepieciešamas saskaņā ar 1.3.

**FCC-002 — Profila validācija.** Profilam IR JĀATBILST profila shēmai un 4.1 minētajiem semantiskajiem noteikumiem. Obligātos laukus NEDRĪKST secināt no trūkstošiem datiem. Laboratorijas profils IR JĀATZĪMĒ kā LAB; to NEDRĪKST izmantot, lai atļautu uzstādītu pieslēgumu. Ekspluatācijas profils IR JĀATZĪMĒ kā SITE, un tajā IR JĀIEKĻAUJ identificēti apstiprinājuma ieraksti. Apstiprinājuma atsauces virkne vien nepierāda apstiprinājumu.

**FCC-003 — Vienības un robeža.** PCS IR JĀINTERPRETĒ augšējās robežas kā nenegatīvus veselus skaitļus W nosauktajā PoC, ar pozitīvu ņemšanas zīmi. Vārtejai IR JĀPĀRVEIDO citas vienības precīzi vai IR JĀNORAIDA nepārveidojama vai nepārprotama vērtība. MVA, strāvu un aktīvo jaudu NEDRĪKST uzskatīt par savstarpēji aizvietojamiem. Visiem laika laukiem komandās IR JĀBŪT veseliem UTC Unix milisekunžu skaitļiem; intervāls ietver savu sākumu un neietver savu beigu brīdi. Ilguma taimeriem IR JĀIZMANTO monotons laika pamats.

4.1 Šādas semantiskās pārbaudes papildina JSON shēmu. `fallback_w` IR JĀBŪT ≤ `max_import_w`. `margin_w` IR JĀBŪT ≤ `fallback_w`. Deklarētajai maksimālajai nenoteiktībai IR JĀBŪT ≤ `margin_w`. Mērījuma intervālam IR JĀBŪT ≤ konstatēšanas un reakcijas laika budžetiem. Izvērtēšanas periodam un mērījuma un operatora veselības datu maksimālajam vecumam IR JĀBŪT ≤ konstatēšanas laika budžetam. Maksimālajai pulksteņa kļūdai un laika izlīdzināšanas kļūdai IR JĀBŪT mazākai par mērījuma intervālu; novērtētājam IR JĀŅEM VĒRĀ šīs kļūdas, risinot robežparaugu jautājumus. Konstatēšanas laika budžetam IR JĀBŪT ≤ kopējam reakcijas laika budžetam. Pārejas absolūtajai augšējai robežai IR JĀBŪT ≤ `max_import_w` un ≥ `fallback_w`. Pilnvaras identifikatoram un laikposma numuram IR JĀSAKRĪT ar nodoto ekspluatācijā profilu. SITE profilā IR JĀNORĀDA dokumentu atsauces par pieļaujamo pāreju, mērīšanas metodi, rezerves režīma īstenojamību, aizsardzības koordināciju un neatkarīgās novērtēšanas jomu. Ja kāds no šiem nosacījumiem nav atrisināts, elastīgajai darbībai IR JĀPALIEK bloķētai.

4.2 Profili nosaka vērtības konkrētam testam vai objektam. Nav universālu S1 reakcijas laika vai pārsnieguma robežu. Piegādātās LAB-S1-01 vērtības ir sintētiskas, un tās NEDRĪKST uzskatīt par tīkla kodeksa prasībām.

## 5 Operatora atļaujas līgums

**FCC-004 — Pilnvara.** PCS IR JĀPIEŅEM atļauja tikai ar tās profilā nodotās ekspluatācijā pilnvaras un pieslēguma kartējuma starpniecību. Pārraides adapterim IR JĀNODROŠINA neatkarīgi pamatots izcelsmes validācijas rezultāts. JSON lauki ir identifikatori, nevis autentifikācija. Piegādātājam IR JĀDOKUMENTĒ uzticības izveide, drošības dzīves cikls, pulksteņa kvalitāte un zuduma konstatēšana faktiskajai saskarnei.

**FCC-005 — Derīga komanda.** Kanoniskajai komandai IR JĀATBILST command.schema.json; IR JĀSAKRĪT ar profila pieslēgumu, pilnvaru un laikposma numuru; tās secības numuram IR JĀBŪT lielākam par saglabāto pieņemto augšējo atzīmi; IR JĀBŪT from < until; IR JĀBŪT until > pašreizējam UTC; ilgumam IR JĀBŪT ≤ `max_allowance_ms`; un IR JĀBŪT F ≤ augšējā robeža ≤ M. PCS IR JĀNORAIDA komanda, kas neatbilst kādai pārbaudei, un IR JĀREĢISTRĒ iemesls. Neviena nederīga komanda NEDRĪKST atslābināt esošo robežu. Profila vai pilnvaras laikposma izmaiņām IR JĀIZMANTO atsevišķi pilnvarots nodošanas ekspluatācijā process, kamēr elastīgā darbība ir bloķēta; komanda nevar pieprasīt laikposma numura atiestatīšanu.

**FCC-006 — Atomāra aizstāšana.** Pieņemšanas laikā IR JĀFIKSĒ secības augšējā atzīme nemainīgā atmiņā, pirms komandu izmanto elastīgai darbībai. Pieņemšanai IR JĀAIZSTĀJ visa iepriekšējā atļauja; nav apvienošanas, rindas vai netiešas turpināšanas. Komanda, kas sākas nākotnē, nekavējoties atceļ iepriekšējo elastīgo atļauju; objekts izmanto F, līdz sākas jaunais intervāls. Izdevējiem IR JĀŅEM VĒRĀ šis aizstāšanas noteikums. Noraidīšanai IR JĀATSTĀJ iepriekš pieņemtā atļauja nemainīta, ievērojot tās pašas derīguma beigu un kļūmju noteikumus.

**FCC-007 — Laika derīgums.** Derīga intervāla precīzā sākuma brīdī atļauja kļūst piemērota; precīzā beigu brīdī tā zaudē piemērotību. Trūkstoša, nederīga, beigusies vai vēl neaktīva atļauja NEDRĪKST nozīmēt piekļuvi M. PCS IR JĀBLOĶĒ elastīgā izmantošana, ja pulksteņa kvalitāte nav derīga, un NEDRĪKST atjaunot aizstātu atļauju pēc laika korekcijas. Pārstartēšanas laikā IR JĀSAGLABĀ pieņemtā secības apakšējā robeža, bet IR JĀATMET vecā atļauja un IR JĀPIEPRASA jauna komanda un atkārtota bruņošana. Ja secības apakšējo robežu nevar noteikt, PCS IR JĀBLOĶĒ elastīgā izmantošana, līdz tiek pabeigts jauns pilnvarots nodošanas ekspluatācijā process.

## 6 Darbības uzvedība

**FCC-008 — Gatavība.** PCS IR JĀUZRAUGA un IR JĀPARĀDA šādi Būla lēmumi: nodotais ekspluatācijā profils un nemainīgais secības stāvoklis ir derīgi; operatora ceļš ir darba kārtībā; pulkstenis ir darba kārtībā; PoC mērījums ir darba kārtībā; izpildmehānismu pieejamība ir pietiekama; neatkarīgā sargierīce ir gatava, kad tā ir nepieciešama; ekskluzīvā vadības piederība ir derīga; ilgtspējīga rezerves režīma īstenošana ir iespējama. Katram lēmumam IR JĀBŪT dokumentētam avotam un derīguma periodam. Trūkstošu, novecojušu vai nenoteiktu nepieciešamo lēmumu IR JĀUZSKATA par nepatiesu. Nepieciešamajiem mērījuma un operatora ceļa veselības datu atjauninājumiem IR JĀBŪT profila vecuma robežās. PCS IR JĀIZVĒRTĒ nepieciešamā gatavība un efektīvā robeža vismaz vienu reizi katrā deklarētajā izvērtēšanas periodā, ietverot deklarēto grafika robežu tā laika pielaides ietvaros. Pulksteņa un mērījuma laika precizitāte jānovērtē pret deklarētajām robežām. Nepieciešamā sargierīce nekļūst neatkarīga vienīgi tāpēc, ka darbojas otrs process.

**FCC-009 — Palaišana un bruņošana.** Palaišanai un pārstartēšanai IR JĀSĀKAS atbruņotā stāvoklī, bez aktīvas atļaujas. Skaidru vietēju pilnvarotu atkārtotu bruņošanu IR JĀPIEŅEM tikai tad, ja visi nepieciešamie gatavības lēmumi ir patiesi un kopš palaišanas vai pēdējās kļūmes ir pieņemta derīga, nebeigusies atļauja. Atkārtota bruņošana NEDRĪKST pati par sevi palielināt augšējo robežu. Noraidīta atkārtota bruņošana NEDRĪKST mainīt esošo bruņoto stāvokli. PCS IR JĀĪSTENO tikai 1. tabulā norādītās režīma un robežas kombinācijas.

**FCC-010 — Robežas izvēle.** Kad visi gatavības lēmumi ir patiesi un PCS ir bruņota, L IR JĀBŪT vienādai ar pašreizējās atļaujas augšējo robežu tās derīguma intervālā; pretējā gadījumā L IR JĀBŪT vienādai ar F. Ja ir nepieciešams aizsardzības pieprasījums, loģiskā augšējā robeža paliek F, bet elektrisko stāvokli šī izeja nenodrošina. PCS IR JĀNOVĒR, ka optimizācijas, uzraudzības vai aktīva pieprasījums palielina L. Iekšējam mērķim IR JĀŅEM VĒRĀ konfigurētā rezerve un deklarētie darbības ierobežojumi; mērķis nav atbilstības pierādījums.

**FCC-011 — Kļūmju apstrāde.** Jebkura nepieciešamā gatavības lēmuma zudums IR JĀATBRUŅO PCS un IR JĀATMET pašreizējā atļauja, pirms tā var piešķirt turpmākas elastīgās tiesības. PCS IR JĀPIEPRASA atsevišķi novērtēta aizsardzības reakcija, ja nav pieejama konfigurācijas/secības derīgums, mērījums, izpildmehānisma spēja, sargierīce, vadības piederība vai ilgtspējīgs rezerves režīms. Ja nepatiesa ir tikai savienojuma vai pulksteņa gatavība un visi rezerves režīma priekšnosacījumi ir izpildīti, PCS IR JĀPIEPRASA rezerves ierobežošana. Zuduma konstatēšanai IR JĀATBILST profila konstatēšanas laika budžetam. Neatkarīgajai fiziskajai reakcijai IR JĀATBILST pilnajam reakcijas laika budžetam, kas mērīts no testā definētā kļūmes rašanās brīža, nevis tikai no kontroliera trauksmes.

**FCC-012 — Atjaunošana.** Sakaru, laika sinhronizācijas vai cita priekšnosacījuma atjaunošana NEDRĪKST atjaunot atmestu atļauju vai automātiski atkārtoti bruņot sistēmu. PCS IR JĀPIEPRASA jauna derīga komanda un skaidra pilnvarota atkārtota bruņošana pēc gatavības atgriešanās. Augšējai atzīmei IR JĀPĀRDZĪVO kļūme. PCS IR JĀNORAIDA komandas, kamēr kāds gatavības lēmums ir nepatiess. Parasta atļaujas derīguma beigšanās bez kļūmes PCS neatbruņo; vēlāk pieņemtas derīgas atļaujas var kļūt piemērotas, kamēr tā paliek bruņota.

**FCC-013 — Piederība un nodošana.** Novērtētajam uzstādījumam IR JĀNODROŠINA, ka tikai pilnvarots vadības ceļš var piešķirt vai saglabāt elastīgo darbību. Vadības nodošanai, plānotai apkopei un izslēgšanai IR JĀATBRUŅO vai IR JĀNODOD pārbaudītam ierobežotas izpildes ceļam, pirms pilnvara tiek atbrīvota; saņēmējs un tā efektīvā robeža IR JĀPĀRBAUDA. Iepriekšējā īpašnieka aizkavētas darbības NEDRĪKST palielināt pieņemto robežu. Uzstādījumam IR JĀNOVĒRTĒ kopējās atkarības un faktiskā gala elementu reakcija.

**1. tabula — Sakārtota režīma izvēle katrā izvērtēšanā.** Izvērtējiet no augšas uz leju. Stingrāka aizsardzības funkcija paliek noteicošā neatkarīgi no šiem režīmiem. Fiksēta F ir loģiska augšējā robeža arī tad, ja fiziskā izpilde nav pieejama.

| Nosacījums | Režīms | L | Bruņota / atļauja |
|---|---|---|---|
| Konfigurācijas/secības, mērījuma, izpildmehānisma, sargierīces, piederības vai rezerves režīma gatavība nepatiesa | PROTECTIVE_REQUESTED | F | Nē / izdzēsta |
| Pretējā gadījumā savienojums vai pulkstenis nepatiess | FALLBACK | F | Nē / izdzēsta |
| Viss gatavs; nav bruņota | INHIBITED | F | Nē / saglabāta tikai tad, ja nesen pieņemta |
| Viss gatavs; bruņota; atļauja aktīva | ENFORCING | Atļaujas augšējā robeža | Jā / saglabāta |
| Viss gatavs; bruņota; nav aktīvas atļaujas | FALLBACK | F | Jā / saglabāta līdz derīguma beigām |

6.1 Vienā izvērtēšanas brīdī vispirms piemēro pārstartēšanu; tad gatavību un derīguma beigšanos; tad komandas validāciju un atomāro aizstāšanu; tad pilnvaroto atkārtoto bruņošanu; tad režīma un L izvēli. Kļūmei šajā brīdī ir prioritāte pār komandu vai atkārtotu bruņošanu. Gatavību izvērtē pirms jebkuras fiziskas elastīgās slodzes iespējošanas. Loģiskais references modelis izmanto apstiprinātus gatavības lēmumus un sintētiskus laikspiedolus; tas neīsteno reālu vārteju, sargtaimeri vai aizsardzības izpildmehānismu.

## 7 Fiziskā veiktspēja un ilgtspējīga pielaide

**FCC-014 — Pielaides gadījums.** Pirms elastīgās darbības iespējošanas uzstādījumam IR JĀDEMONSTRĒ īstenojama ierobežota reakcija saskaņotajam ilgumam un sliktākajiem novērtētajiem apstākļiem, izmantojot faktiskos vadāmos aktīvus, izmantojamo enerģiju, jaudu, reakciju un rezerves. Rezerves režīma gadījumā IR JĀNORĀDA ilgtspējīgs gala stāvoklis pēc ierobežotā uzkrājēja izsīkšanas. Nezināma vai nepietiekama spēja IR JĀBLOĶĒ elastīgā darbība. Vienīgi plāksnītes jaudas vērtība vai optimizācijas prognoze NEDRĪKST tikt uzskaitīta kā spējas pierādījums.

**FCC-015 — Izmērīta reakcija.** PCS un tās novērtētajām ārējām funkcijām IR JĀSASNIEDZ neatkarīgi noteiktā elektriskā aploksne, kas dota GP-FCC-02. Pilnais reakcijas laiks ietver kļūmes konstatēšanu, sakarus, vadību, izpildmehānisma kustību un nostabilizēšanos. Profilā IR JĀDEFINĒ notikuma references brīdis, konstatēšanas laika budžets, pilnais reakcijas laika budžets un pieļaujamā pārejas aploksne. Katra augšējās robežas samazināšana IR JĀAPSTRĀDĀ neatkarīgi; vēlāka samazināšana NEDRĪKST pagarināt agrākās reakcijas termiņu. Pilnvarots palielinājums var aizstāt tikai piemērojamo agrāko pienākumu, kad jaunā atļauja faktiski kļūst derīga. Ja pārejas atļauja nav skaidri pieņemta (`transition_allowed=false`), tā netiek pieņemta.

**FCC-016 — Mērījumu nodrošinājums.** Objektam IR JĀNODROŠINA neatkarīgs references mērījums pārbaudei PoC. Mērījuma aptvērums, zīme, strāvas/sprieguma transformatoru attiecības, nenoteiktība, laika izlīdzināšana, intervāls, kvalitāte un trūkstošo datu apstrāde IR JĀPĀRBAUDA. Apstiprinājums, pieprasītā aktīva jauda un aprēķinātā akumulatora jauda NEDRĪKST aizstāt izmērīto PoC jaudas ņemšanu. Nedrīkst pieņemt, ka instruments ir precīzs, tikai tāpēc, ka divi programmatūras procesi sakrīt.

**FCC-017 — Gala darbība.** Uzstādījumam IR JĀPĀRBAUDA pilnā ierobežotā reakcija, ietverot daļēju vai neveiksmīgu izpildmehānisma darbību, kontroliera izpildes vai vadības barošanas zudumu, nepieciešamā mērījuma zudumu un būtiskās kopējās atkarības. Aizsardzības pieprasījumu vai trauksmi NEDRĪKST uzskatīt par sasniegtu elektrisko atbilstību. Aizsardzības risinājumam IR JĀIEVĒRO piemērojamās personāla drošības, elektriskās aizsardzības un kritisko slodžu prasības. Ja tās nevar saskaņot, uzstādījums neatbilst šim profilam.

**FCC-018 — Atjaunošana un pakalpojuma kvalitāte.** PCS IR JĀIEVĒRO pašreizējā efektīvā robeža atjaunošanas un uzlādes laikā. Profilā IR JĀNORĀDA pieļaujamais atjaunošanas ātrums un atsevišķi novērtēta atjaunošanas politika. Komandēts iekšējā jaudas mērķa palielinājums NEDRĪKST pārsniegt profila maksimālo atjaunošanas ātruma ierobežojumu; objektam ar citu nepieciešamo atjaunošanas metodi jādokumentē apstiprinātā mijiedarbība un jāpaliek šī ierobežojuma robežās. Uzstādījumam IR JĀREĢISTRĒ izmantojamā papildu jauda, ierobežojuma ilgums, pieejamība, enerģijas rezerve un klientu pārtraukumi atsevišķi no elektriskās robežas atbilstības; S1 atbilstības apgalvojums nenozīmē minimālu noderīgu jaudu.

## 8 Pierādījumi un lēmumi

**FCC-019 — Notikumu ieraksti.** PCS IR JĀSAGLABĀ vai IR JĀEKSPORTĒ laikā saskaņots ieraksts par profila un konfigurācijas identitāti, saņemto atļauju un validācijas iznākumu, gatavības pārejām, efektīvo robežu, darbības režīmu, komandu darbībām, gala atgriezenisko saiti, skaitītāja paraugiem un datu kvalitāti. Avota dati un atvasinātie dati IR JĀATŠĶIR. Neatkarīgie testa mērījumi IR JĀGLABĀ atsevišķi no kontroliera ziņotajiem mērījumiem.

**FCC-020 — Aptvērums un nenoteiktība.** Novērtētājam IR JĀPIEMĒRO GP-FCC-02 novērošanas noteikumi. Trūkstoši, novecojuši, neizlīdzināti vai nenoteikti dati NEDRĪKST pierādīt atbilstību. Novērots pārkāpums IR JĀPALIEK redzams pat tad, ja citi intervāli nav pārbaudīti. Mērījumu vidējošana NEDRĪKST slēpt pārkāpumus profilā definētajā novērošanas logā.

**FCC-021 — Pierādījumu integritāte un pieejamība.** Pierādījumiem IR JĀBŪT saistītiem ar precīzu pārbaudīto ieviešanu, konfigurāciju, stimulu, instrumentu un laika bāzi. Novērtētājam IR JĀREĢISTRĒ eksportēto ierakstu kontrolsummas un glabāšanas ķēde. Reģistrēšanas kļūme IR JĀDEKLARĒ un NEDRĪKST atspējot nepieciešamo izpildi. Nepieciešamo pierādījumu zudums IR JĀAPSTRĀDĀ saskaņā ar saskaņoto darbības politiku; kontrolsumma nenosaka fizisko patiesību.

**FCC-022 — Atsevišķi spriedumi.** Rezultāta ierakstam IR JĀATBILST result.schema.json un IR JĀATŠĶIR pārbaudes spriedums, novērotais elektriskais stāvoklis, spēja, darbības režīms un pierādījumu kvalitāte. Negatīva pārbaude var būt sekmīga, jo kļūme tika pareizi noraidīta vai apstrādāta, pat ja novērotais elektriskais stāvoklis ir NON_COMPLIANT. Neviens pārbaudes apgalvojums NEDRĪKST balstīties uz neizpildītu vai bloķētu pārbaudi.

## 9 Novērtēšana un dzīves cikls

**FCC-023 — Apgalvojuma joma.** Piegādātājam IR JĀDEKLARĒ atbalstītais izdevums un profils, pārbaudītā aparatūra/programmatūra/konfigurācija, saskarne, uzstādījuma robeža, izņēmumi un pierādījumi. Loģiskas atbilstības testa rezultāts nav fiziska tipa novērtēšana, objekta pieņemšana vai likumā noteikts sertifikāts. Apgalvojumā IR JĀNORĀDA, kurš GP-FCC-02 novērtēšanas līmenis ir pabeigts.

**FCC-024 — Izmaiņas.** Piegādātājam un objekta īpašniekam IR JĀUZTUR izmaiņu klasifikācija: A, parametrs jau novērtētā diapazonā ar dokumentētu validāciju; B, uzvedības/programmatūras izmaiņa, kurai nepieciešama regresijas pārbaude un skartās fiziskās pārbaudes; C, objekta vai aktīvu/topoloģijas izmaiņa, kurai nepieciešama uzstādījuma pārskatīšana un skartās nodošanas ekspluatācijā pārbaudes; D, novērtēšanas jomas izmaiņa, kurai nepieciešams neatkarīgās struktūras lēmums. Neklasificētas izmaiņas IR JĀAPTURA elastīgā iespējošana vai skartais apgalvojums līdz to pārskatīšanai. Operatoram un jebkuram sertifikētājam saglabājas sava izmaiņu apstiprināšanas pilnvara.

**FCC-025 — Darbības atbildība.** Pieslēguma turētājam IR JĀSAGLABĀ atbildība par pieslēgumu un pieņemto objekta ekspluatācijas plānu. Piegādātājam IR JĀNODROŠINA dokumentētas nodošanas ekspluatācijā, periodiskās pārbaudes, incidentu ziņošanas, atbalsta un konfigurācijas atjaunošanas procedūras. Piemērojamajam operatoram un neatkarīgajai novērtēšanas struktūrai IR JĀNOSAKA sava pieņemšana un atzīšana. Objekta apstiprināšana ir ārpus autora pilnvarām.

## 10 Pieņemšana un paplašināšana

10.1 Ieviešanas drīkst izmantot citus iekšējos attēlojumus un saskarnes, ja tās atražo S1 semantiku un nodrošina nepieciešamos pierādījumus. S1 nenosaka pārraides protokolu, drošības integritātes līmeni, iekārtu nominālvērtības vai sertifikācijas zīmi. Faktiskais televadības profils un tā drošības novērtējums pieder objekta apstiprināšanas procesam. Kanonisko ierakstu ieviešanai nav nepieciešams neviens patentēts GridPass pakalpojums.

10.2 Nākamajam profilam ar vairāku intervālu grafika piešķīrumiem, divvirzienu jaudu, vairāku PoC ierobežojumiem vai dinamisku rezerves režīmu ir jādefinē sava shēma, semantika un testi. To nedrīkst pasniegt kā S1 ar nemainītu versiju.

## 11 Atbilstības paziņojums

Ieviešanai IR JĀNORĀDA, kuras piemērojamās FCC prasības ir novērtētas. Atbilstības paziņojumā IR JĀUZSKAITA katra prasība un tās pārbaudes vai inspekcijas rezultāts, ietverot izņēmumus un šķēršļus, un IR JĀNORĀDA precīzs profils un novērtēšanas robeža. Tikai pilnīga piemērojamā novērtēšana var pamatot atbilstības apgalvojumu šai jomai. Publisku projektu, shēmas validāciju vai sekmīgu references orākula komplektu NEDRĪKST aprakstīt kā produkta sertifikātu vai atļauju pieslēgties.

## Informatīvā bibliogrāfija

Šie avoti ietekmēja prasību, datu modeļu un pārbaudes nodalīšanu. Tie nav pārņemti pilnībā, un to autortiesības paliek attiecīgajiem īpašniekiem. Netiek apgalvota atbilstība EN pa klauzulām.

- ENA EREC G100 Issue 2 Amendment 2 (2023. gada aprīlis), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 tehniskā pakete un verifikācijas plāns (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifikācijas un sertifikācija: https://www.openadr.org/specification un https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 projekta ieraksts (projekts): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Direktīva (ES) 2024/1711, grozījums, kas ievieš 6.a pantu: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, 1. izdevums (2026. gada 18. novembris), oficiālā publiskā darbības joma (tikai atsauce Ziemeļamerikai): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (struktūra un izstrāde): https://www.iso.org/directives-and-policies.html
- RFC 2119 un RFC 8174, prasību līmeņu terminoloģija: https://www.rfc-editor.org/info/rfc2119/ un https://www.rfc-editor.org/info/rfc8174/
