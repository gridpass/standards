> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# Prechod krajiny na dohody o flexibilnom pripojení

**Sprievodca pre ministerstvá, regulačné orgány a prevádzkovateľov sústav | Informatívny | Vydanie 0.2.1 | 10. decembra 2026**

Tento sprievodca nie je právnym poradenstvom. Právne a národné skutočnosti boli prečítané z uvedených zdrojov 10. decembra 2026 a môžu sa zmeniť; pred spoliehaním sa na riadok si overte zdroj.

## 1 Medzera, ktorú špecifikácia vypĺňa

Kapacita siete pre nové továrne, dátové centrá, nabíjacie stanice a akumuláciu je v značnej časti Európy nedostatočná. Dohoda o flexibilnom pripojení umožňuje lokalite pripojiť sa hneď, pod podmienkou, že obmedzí svoj výkon vtedy, keď je sieť preťažená.

Právo EÚ to už požaduje. Smernica (EÚ) 2024/1711 doplnila do smernice (EÚ) 2019/944 článok 6a. Regulačný orgán alebo iný príslušný orgán „vytvorí rámec pre prevádzkovateľov prenosových sústav a prevádzkovateľov distribučných sústav s cieľom ponúknuť možnosť uzavrieť dohody o flexibilnom pripojení v oblastiach, kde je dostupnosť kapacity siete pre nové pripojenia obmedzená alebo nie je žiadna“. Ten istý článok končí jednou technickou vetou:

> „Od používateľa sústavy, ktorý sa pripája prostredníctvom flexibilného pripojenia do siete, sa vyžaduje, aby nainštaloval systém regulácie výkonu, ktorý je certifikovaný oprávneným certifikačným orgánom.“

Smernica nedefinuje ani „systém regulácie výkonu“, ani „oprávnený certifikačný orgán“. V národných textoch, ktoré sme prečítali, požiadavku na certifikovaný regulátor opakujú iba holandský vládny návrh zákona a dánska vyhláška o dohodách o flexibilnom pripojení a žiadny text nehovorí, čo má regulátor robiť, ako rýchlo, čo sa stane, keď zlyhá spojenie s prevádzkovateľom, ani ako sa meria súlad. Každý prevádzkovateľ preto píše vlastnú odpoveď, každý výrobca vyrába podľa viacerých a certifikát z jednej krajiny nemá v ďalšej žiadnu hodnotu.

GP-FCC je hotová odpoveď na túto vetu: zmluva o správaní systému regulácie výkonu (GP-FCC 01) a metóda jeho posúdenia (GP-FCC 02). Je otvorená, voľne použiteľná a nie je viazaná na žiadneho dodávateľa ani protokol.

## 2 Kto o čom rozhoduje

| Otázka | Rozhoduje | Kde je to zapísané |
|---|---|---|
| Smú prevádzkovatelia ponúkať flexibilné pripojenia, komu a kedy sa stanú pevnými? | Zákonodarca a regulačný orgán | Národný rámec podľa článku 6a |
| Aká časť kapacity je pevná a aká flexibilná, v akých časových blokoch a za aký sieťový poplatok? | Prevádzkovateľ a zákazník v rámci rámca | Zmluva o pripojení |
| Čo musí regulátor zákazníka robiť, keď dostane limit, stratí spojenie, reštartuje sa alebo zlyhá? | **GP-FCC 01** | Požiadavky FCC-001 až FCC-025 |
| Ako rýchlo, ako presne, cez ktoré rozhranie a s ktorým meračom? | Regulačný orgán alebo prevádzkovateľ | Národná príloha (pozri `NATIONAL_ANNEX_TEMPLATE.md`) |
| Ako sa regulátor posudzuje a aké dôkazy preukazujú dodržanie limitu? | **GP-FCC 02** | Úrovne L0 až L3, postupy P01 až P07 |
| Kto smie posudzovať a certifikovať? | Členský štát | Národná príloha, položky NA-41 a NA-42 |
| Čo stojí porušenie? | Prevádzkovateľ a zákazník | Zmluva o pripojení, mimo GP-FCC |

Špecifikácia sa zámerne drží mimo prideľovania kapacity, tarifov a trhov. Krajina ju môže prijať bez zmeny čohokoľvek z toho.

## 3 Prechod v šiestich krokoch

1. **Stanovte rámec.** Transponujte článok 6a: komu možno ponúknuť flexibilné pripojenie, kritériá prechodu na pevné pripojenie a kedy môže byť flexibilná dohoda trvalá.
2. **Odkážte na špecifikáciu správania.** V rámci alebo v pripojovacích podmienkach prevádzkovateľov uveďte technickú špecifikáciu, ktorú musí systém regulácie výkonu spĺňať. Oddiel 4 uvádza vzorové znenie.
3. **Vyplňte národnú prílohu.** Určte národne stanovené hodnoty: čas odozvy, presnosť merania, rozhranie, ktoré prenáša limit, pravidlo pre záložný režim. Šablóna uvádza všetky rozhodnutia, spolu 29. Prvá verzia môže pokrývať jednu triedu zákazníkov na jednej napäťovej úrovni.
4. **Určte posudzovateľov.** Rozhodnite, ktoré orgány smú posudzovať regulátor a či sa akceptuje posúdenie z iného členského štátu. Vzájomné uznávanie typového posúdenia (úroveň L2) je to, čo robí spoločnú špecifikáciu užitočnou.
5. **Pilot.** Spustite malý počet skutočných pripojení s jedným alebo dvoma prevádzkovateľmi. Zverejnite národnú prílohu, výsledky posúdenia a zistené problémy. Problémy pošlite späť ako pripomienky k špecifikácii.
6. **Urobte z nej štandard.** Zaraďte odkaz do štandardných pripojovacích podmienok, určte dátum, od ktorého sa nové flexibilné pripojenia riadia ňou, a prílohu každý rok preskúmajte.

Kroky 2 až 4 vo väčšine systémov nevyžadujú nový zákon; patria do podmienok prevádzkovateľa schválených regulačným orgánom.

## 4 Vzorový referenčný text

Ilustratívne znenie pre rámec regulačného orgánu alebo pripojovacie podmienky prevádzkovateľa. Prispôsobte ho národnej legislatívnej praxi.

> **Systém regulácie výkonu.** (1) Používateľ sústavy pripojený na základe dohody o flexibilnom pripojení musí nainštalovať a udržiavať systém regulácie výkonu, ktorý zodpovedá GP-FCC, vydanie [vydanie], profil [profil], ako je doplnený národnou prílohou [odkaz].
>
> (2) Zhoda sa preukazuje posúdením na úrovniach požadovaných národnou prílohou, vykonaným orgánom uznaným podľa [národné pravidlo]. Typové posúdenie vydané v inom členskom štáte pre to isté vydanie a profil sa akceptuje v častiach, ktoré národná príloha nemení.
>
> (3) Prevádzkovateľ sústavy uvedie limit, dobu jeho platnosti a záložnú kapacitu vo forme definovanej v GP-FCC. Dodržanie limitu sa určuje meraním v mieste pripojenia metódou podľa GP-FCC 02.
>
> (4) Toto ustanovenie nenahrádza požiadavky na ochranu, bezpečnosť a kvalitu elektriny, ktoré sa na pripojenie vzťahujú.

Odkaz musí uvádzať presné vydanie. GP-FCC je dnes pracovný návrh; pilot sa naň môže odvolávať, no záväzné všeobecné podmienky by mali počkať na stabilné vydanie (oddiel 7).

## 5 Kde stojí Európa

Usmernenie Komisie o účinných a včasných pripojeniach do siete (C/2025/6703, december 2025) uvádza 15 členských štátov s určitou formou dohody o flexibilnom pripojení, v prevádzke alebo v príprave. Tabuľka ukazuje, čo sa od zariadenia zákazníka vyžaduje pri odberných pripojeniach v textoch, ktoré sme mohli otvoriť. Požiadavky sa líšia druhom, nielen hodnotou.

| Krajina | Nástroj | Čo musí zariadenie zákazníka robiť | Zdroj |
|---|---|---|---|
| Holandsko | Rozhodnutia regulátora o kódexe k nepevným prenosovým právam; vládny návrh zákona 36 990 | Návrh zákona: certifikovaný systém regulácie výkonu za odovzdávacím miestom. Súčasná prax: prenosové právo aspoň po dobu 85 % hodín, obmedzenie oznámené deň vopred, bez špecifikácie zariadenia | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Nemecko | Zákon o energetike, § 17 ods. 2b, dohoda o flexibilnom pripojení do siete; § 14a pre malé riaditeľné záťaže | Dohoda obsahuje technické požiadavky na obmedzenie odberu alebo dodávky, stanovené podľa prevádzkovateľa | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Rakúsko | Zákon o elektroenergetike 2025, §§ 103 a 104 | Statická alebo dynamická žiadaná hodnota čistého výkonu v mieste pripojenia, signalizovaná prevádzkovateľom | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgicko, Flámsko | Produkt prevádzkovateľa pre pripojenia na strednom napätí od 100 kVA | Skriňa diaľkového riadenia, signál zníženia v reálnom čase, odozva do 3 minút, podpäťové relé, ročná skúška | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgicko, Valónsko | Štandardné zmluvy na strednom napätí schválené v júni 2026 | Pevná plus flexibilná kapacita; flexibilná časť je neaktívna, kým prevádzkovatelia nemajú riadenie v reálnom čase | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dánsko | Vyhláška 890/2026 o dohodách o flexibilnom pripojení; podmienky prevádzkovateľa pre pripojenie s obmedzeným prístupom k sieti | Vyhláška: certifikovaný systém regulácie výkonu, ktorého vlastnosti a výkonnosť určujú metódy prevádzkovateľov. Podmienky prevádzkovateľa: prevádzkovateľ môže zariadenie odpojiť alebo znížiť jeho výkon; strata diaľkového signálu zariadenie odpojí; samostatné meranie. Oznámená metóda prevádzkovateľa prenosovej sústavy pre odber v distribučných sústavách: obmedzenie do 12,5 minúty, skúška najviac raz za kalendárny rok | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Poľsko | Energetický zákon v znení zmien z roku 2026, dohoda o flexibilnom pripojení | V zákone nie je upravené; ponechané na pripojovacie podmienky | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francúzsko | Optimalizovaná ponuka pripojenia od prevádzkovateľa prenosovej sústavy | Sezónny harmonogram hodín, v ktorých nie je dovolená dodávka ani odber; bez signálu v reálnom čase | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Fínsko | Podmienená dohoda o pripojení od prevádzkovateľa prenosovej sústavy, v príprave | Riadiace signály prevádzkovateľa, priame riadiace spojenie, merania v reálnom čase | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Írsko | Politika pripájania veľkých spotrebiteľov energie, december 2025 | Prevádzkovatelia môžu znížiť odberovú kapacitu alebo ju previesť do nepevného stavu; bez špecifikácie regulátora | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Švédsko | Štúdia prevádzkovateľa prenosovej sústavy o podmienených dohodách, jún 2025 | Zníženie záťaže, keď hrozí preťaženie; bez špecifikácie signálu alebo zariadenia | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Veľká Británia (mimo EÚ) | Inžinierske odporúčanie G100, systémy obmedzenia odberu a dodávky | Prekročenie opravené predvolene do 1 minúty; bezpečný stav do 15 s po poruche; typové skúšky | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Španielsko, Taliansko, Portugalsko a Maďarsko majú nástroje tiež alebo ich pripravujú; ich primárne texty pre odberné pripojenia sme zatiaľ nečítali a vynechávame ich. Opravy a doplnenia sú vítané ako problémy (issues) na GitHube.

## 6 Vzťah k existujúcim normám

GP-FCC nenahrádza sieťový kódex, ochrannú normu ani komunikačný protokol. Definuje správanie medzi nimi.

- **Komunikačné protokoly** (IEC 60870-5-104, IEC 61850, OpenADR 3, národné rozhrania v reálnom čase) prenášajú limit. Národná príloha pomenúva protokol a mapuje ho na pridelenie GP-FCC (položka NA-30).
- **prEN 50763** (CENELEC, v roku 2026 v pripomienkovom konaní) sa týka posudzovania flexibilných služieb z pohľadu siete. Týka sa služieb, nie regulátora flexibilného pripojenia. Porovnanie po jednotlivých článkoch je otvorená práca.
- **CLC/prTS 50783-1** (požiadavky na riaditeľné záťaže, nový projekt) je najbližšia európska pracovná položka o riadení na strane záťaže. Jej text zatiaľ nie je verejný.
- **ENA EREC G100** je najúplnejšie existujúce národné pravidlo pre obmedzenie odberu. GP-FCC preberá jeho oddelenie prevádzkových stavov, typového overenia a overenia inštalácie.

Nenašli sme žiadnu európsku ani medzinárodnú pracovnú položku o systéme regulácie výkonu podľa článku 6a ani o jeho certifikácii. Ak nejaká existuje, dajte nám vedieť.

## 7 Od návrhu k norme

Vláda by nemala závisieť od dokumentu jednej spoločnosti. Plánovaná cesta:

1. **Verejné pripomienkovanie** tohto návrhu, otvorené do 8. januára 2027, so zverejnením každej pripomienky a spôsobu jej vybavenia.
2. **Pilotné projekty a nezávislé implementácie.** Neskoršie vydanie sa nazve stabilným až po aspoň dvoch nezávisle vytvorených implementáciách a jednej posúdenej inštalácii.
3. **Dohoda CENELEC Workshop Agreement.** Workshop je otvorený každej zainteresovanej strane, vedie ho národný výbor a výsledkom je dokument platný 3 roky, ktorý sa neskôr môže stať technickou špecifikáciou alebo európskou normou. Musí ho hostiť národný výbor; prevádzkovatelia a regulačné orgány, ktoré túto cestu chcú, to môžu uviesť v problému (issue).
4. **Odovzdanie.** Keď prácu prevezme uznaný orgán, rozhodujúci je jeho text a toto úložisko sa stane jeho testovacou súpravou.

## 8 Čo tento návrh zatiaľ neposkytuje

- Prvý profil, S1, pokrýva jedno miesto pripojenia, odber činného výkonu, jedno časovo obmedzené pridelenie naraz a pevný záložný režim. Harmonogramy v časových blokoch na celý rok, obmedzenia dodávky a viac napájacích vedení vyžadujú neskorší profil.
- Podľa neho nebolo posúdené žiadne zariadenie ani lokalita. Referenčných 36 testov je offline a syntetických.
- Žiadny posudzovací orgán nesúhlasil s certifikáciou podľa neho.
- Preklady sú strojovo podporované a zatiaľ ich neskontrolovali inžinieri, ktorých materinským jazykom je príslušný jazyk. Rozhodujúci je anglický text.
