> Ez a GP-FCC 0.2.1 kiadásának (angol) gépi támogatással készült fordítása, amelyet magyar anyanyelvű mérnök még nem vizsgált át. Az egyetlen hiteles változat az angol szöveg. A javításokat szívesen fogadjuk a https://github.com/gridpass/standards oldalon.

# GP-FCC 01 — Flexible Connection Control (rugalmas csatlakozásszabályozás)

**Funkcionális és megfelelőségi specifikáció | Nyilvános munkaváltozat 0.2 | 2026. december 9.**

Státusz: javasolt GridPass műszaki specifikáció. Nem EN-szabvány, nem nemzeti hálózati szabályzat, nem elismert tanúsítási rendszer, nem létesítési jóváhagyás és nem megfelelőségi nyilatkozat. Ez a dokumentum egyetlen berendezést sem tanúsít. Nyilvános szakmai felülvizsgálatra közzétéve. A külső felülvizsgálat még nyitott. A normatív szöveg az 1–11. pontban és a 2. pontban felsorolt sémákban található; a háttér és a példák tájékoztató jellegűek, kivéve, ha kifejezetten másképp van megjelölve.

## 1 Hatály

1.1 Ez a specifikáció egy fogyasztói oldali teljesítményszabályozó rendszer (PCS) megfigyelhető viselkedését határozza meg, amely egyetlen megadott csatlakozási ponton (PoC) rugalmas hatásosteljesítmény-vételezési korlátokat érvényesít. Meghatároz egy közös szabályozási szerződést, egy telephelyi profil adatmodellt és egy megfelelőségi bizonyítási módszert. A PCS különböző helyi szabályozókat, terheléskapcsolókat vagy tárolókat használhat, feltéve, hogy az értékelt rendszer biztosítja az előírt viselkedést.

1.2 Az első profil, az **S1**, egy rögzített visszaesési vételezési korlátot és egyetlen, időben korlátozott, az üzemeltető által engedélyezett vételezési engedélyt támogat. Ez a profil kizárólag a pozitív nettó hatásosteljesítmény-vételezést szabályozza. Az újonnan elfogadott engedély atomi módon váltja fel az előző engedélyt. Összetettebb menetrendeket egy későbbi profil valósíthat meg; ez a változat nem állítja, hogy bármely konkrét átviteli protokollal együttműködik.

1.3 Az S1 NEM SZABAD, hogy egyedüli szabályozási funkcióként szolgáljon, ha a csatlakozás betáplálás-korlátozást, fázisáram- vagy látszólagosteljesítmény-korlátozást, feszültség- vagy meddőteljesítmény-szabályozást, több, egymástól függetlenül korlátozott betáplálást, illetve a megadott visszaesési korlát alatti vészkorlátokat igényel. Az ilyen korlátozásokat külön elfogadott funkcióknak KELL lefedniük, és a kölcsönhatásukat a telepítéskor értékelni KELL. A független villamos és személyi védelmek a protokollon kívül esnek, és továbbra is hatályosak. Ez a dokumentum nem oszt ki kapacitást, nem határoz meg piaci elszámolást és nem engedélyez éles üzemet.

## 2 Normatív dokumentumok és nyelv

2.1 A következő fájlok tartoznak ehhez a kiadáshoz: GP-FCC-01.md (funkcionális viselkedés); GP-FCC-02.md (vizsgálati és értékelési módszer); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. A referenciaprofil, a vizsgálati vektorok és az offline etalonmodell magyarázó megvalósítási segédeszközök, nem normatív szabályozómegvalósítások. Ha a segédeszközök ellentmondanak a normatív pontoknak vagy a sémáknak, az eltérést jelenteni kell; a feloldásig egyetlen megfelelőségi állítás sem támaszkodhat az ellentmondó részre. Ha a szöveg és egy normatív séma ellentmond egymásnak, az érintett állítás a szerkesztői helyesbítésig blokkolt.

2.2 A KELL (SHALL) kötelezőt jelent; a NEM SZABAD (SHALL NOT) tiltottat jelent; az AJÁNLOTT (SHOULD) azt jelenti, hogy javasolt, az eltérés indokát rögzíteni kell; a LEHET (MAY) megengedettet jelent. Ezek a szavak csak nagybetűvel írva bírnak normatív erővel. A számozott követelményazonosítók vizsgálható állításokat azonosítanak. A megfelelőséget erre a pontos kiadásra és egy megnevezett profilra kell állítani, nem verziószám nélküli dokumentumra vagy márkára.

2.3 A tájékoztató irodalomjegyzékben szereplő külső hivatkozások az átvételt segítik. A hatályos jog, az üzemeltető csatlakozási dokumentumai és azok kötelező biztonsági követelményei elsőbbséget élveznek. Az összeférhetetlenségnek az S1-telepítésre vonatkozó állítást a feloldásáig blokkolnia KELL; az üzemeltetői profil nem írhat felül csendben egy invariánst.

## 3 Fogalmak és mennyiségek

| Fogalom | Meghatározás |
|---|---|
| PoC | A telephelyi profilban megjelölt egyetlen villamos határ, beleértve a mérőt és az értékelt mérési lefedettségén belüli összes vezetőt. |
| Vételezett teljesítmény P | Előjeles hatásos teljesítmény a PoC-nál, pozitív a fogyasztói telephely felé; a negatív érték betáplálást jelöl. Mértékegység: egész szám W a parancsokban. |
| F | Az egyeztetett visszaesési felső vételezési korlát W-ban. Ez a korlát nem ígéret az ellátásra, és nem engedély más villamos berendezések üzemeltetésére. |
| M | A szerződött legnagyobb felső vételezési korlát W-ban az S1-en belül; F ≤ M. |
| Engedély | Az üzemeltetőtől származó, érvényesített korlát és egy balról zárt, jobbról nyitott UTC érvényességi intervallum [from, until). |
| Tényleges korlát L | Az elfogadott engedélyből, az üzemkészségből és az üzemmódból számított logikai felső vételezési korlát. |
| Szabályozási célérték | Belső beavatkozószervi szabályozási cél. A bizonytalanság és a dinamika figyelembevétele miatt szigorúbb lehet, mint L. |
| Átmeneti ablak | Kifejezetten elfogadott, korlátos időszak egy csökkentett korlát eléréséhez, amely soha nem jogosít fel a külön érvényes abszolút határ túllépésére. |
| Védelmi kérés | Kérés a külön értékelt védelmi funkció felé. Nem bizonyítéka annak, hogy villamos leválasztás vagy korlátos vételezési állapot létrejött. |
| Üzemkészség | Ellenőrzött konfiguráció, mérések, eszközképesség, visszaesési képesség, szabályozási felelősség, őrfunkció-rendelkezésre állás és a szükséges jogosultsági bemenetek. |
| Vizsgálati ítélet | PASS, FAIL, BLOCKED vagy UNVERIFIED egy megnevezett állításra, megadott vizsgálati feltételek mellett. |
| Villamos státusz | COMPLIANT, NON_COMPLIANT vagy UNVERIFIED egy függetlenül meghatározott villamos burkológörbéhez képest. Nem egyenértékű a vizsgálati ítélettel. |

## 4 Rendszerhatár és telephelyi profil

**FCC-001 — Határ.** A szállítónak azonosítania KELL a PCS-t, az átjárót, a mért PoC-t, a végső szabályozó elemeket, a védelmi interfészeket, a firmware-t, a konfigurációt és a külső függőségeket. A telephelyi profilnak azonosítania KELL a csatlakozás jogosultját, az üzemeltetőt és a kötelező csatlakozási dokumentumot. A szállítónak külön nyilatkoznia KELL az 1.3 pont szerint szükséges, külön értékelt funkciókról.

**FCC-002 — Profil érvényesítése.** A profilnak meg KELL felelnie a profilsémának és a 4.1 pontban foglalt szemantikai szabályoknak. A kötelező mezőket hiányzó adatokból következtetni NEM SZABAD. A laboratóriumi profilt LAB-bal kell jelölni; NEM SZABAD telepített csatlakozás engedélyezésére használni. Az üzemi profilt SITE-tal kell jelölni, és azonosított jóváhagyási nyilvántartásokat KELL tartalmaznia. A jóváhagyásra hivatkozó karakterlánc önmagában nem bizonyítja a jóváhagyást.

**FCC-003 — Mértékegységek és határ.** A PCS-nek a korlátokat nemnegatív egész számként, W-ban, a megnevezett PoC-nál, pozitív vételezési előjellel KELL értelmeznie. Az átjárónak a más mértékegységeket pontosan át KELL számolnia, vagy az át nem váltható vagy kétértelmű értéket el KELL utasítania. Az MVA, az áram és a hatásos teljesítmény NEM SZABAD, hogy egymással felcserélhetőnek minősüljön. A parancsokban minden időmezőnek egész számú UTC Unix-ezredmásodpercnek KELL lennie; az intervallum tartalmazza a kezdetét és nem tartalmazza a végét. Az időtartam-időzítőknek monoton időalapot KELL használniuk.

4.1 A következő szemantikai ellenőrzések kiegészítik a JSON-sémát. A `fallback_w` értékének ≤ `max_import_w` KELL lennie. A `margin_w` értékének ≤ `fallback_w` KELL lennie. A megadott legnagyobb bizonytalanság értékének ≤ `margin_w` KELL lennie. A mérési intervallum értékének ≤ az észlelési és a válaszidő-keretek értékének KELL lennie. Az értékelési periódus, valamint a mérések és az üzemeltetői állapotjelzések legnagyobb életkora értékének ≤ az észlelési keret értékének KELL lennie. A legnagyobb óraeltérésnek és az időigazítási hibának kisebbnek KELL lennie a mérési intervallumnál; az értékelőnek a határmintáknál ezeket figyelembe KELL vennie. Az észlelési keret értékének ≤ a teljes válaszidő-keret értékének KELL lennie. Az átmeneti abszolút felső határ értékének ≤ `max_import_w` és ≥ `fallback_w` KELL lennie. A jogosultsági azonosítónak és az epochnak egyeznie KELL az üzembe helyezett profillal. A SITE profilnak dokumentumhivatkozásokat KELL megadnia az engedélyezett átmenetre, a mérési módszerre, a visszaesési megvalósíthatóságra, a védelmi összehangolásra és a független értékelés hatókörére. Ha e feltételek bármelyike megoldatlan, a rugalmas üzemnek tiltott állapotban KELL maradnia.

4.2 A profilok egy adott vizsgálatra vagy telephelyre állapítanak meg értékeket. Nincsenek általános S1 válaszidő- vagy túllépési határok. A mellékelt LAB-S1-01 értékek szintetikusak, és NEM SZABAD hálózati szabályzati követelménynek tekinteni őket.

## 5 Az üzemeltetői engedély szerződése

**FCC-004 — Jogosultság.** A PCS-nek az engedélyt kizárólag a profiljában üzembe helyezett jogosultságon és csatlakozás-leképezésen keresztül KELL elfogadnia. Az átviteli adapternek függetlenül indokolt eredetvalidálási eredményt KELL szolgáltatnia. A JSON-mezők azonosítók, nem hitelesítés. A szállítónak dokumentálnia KELL a bizalom kiépítését, a biztonsági életciklust, az óra minőségét és a kimaradás-észlelést a tényleges interfészre.

**FCC-005 — Érvényes parancs.** A kanonikus parancsnak meg KELL felelnie a command.schema.json-nak; egyeznie KELL a profil szerinti csatlakozással, jogosultsággal és epochkal; a sorszámának nagyobbnak KELL lennie a megőrzött, elfogadott legmagasabb értéknél; teljesülnie KELL a from < until feltételnek; teljesülnie KELL az until > aktuális UTC feltételnek; az időtartam értékének ≤ `max_allowance_ms` KELL lennie; és teljesülnie KELL az F ≤ korlát ≤ M feltételnek. A PCS-nek el KELL utasítania minden olyan parancsot, amely bármely ellenőrzésen megbukik, és az okot rögzítenie KELL. Egyetlen érvénytelen parancs sem lazíthat meg egy fennálló korlátot. A profilváltozást vagy a jogosultsági epoch változását külön engedélyezett üzembe helyezési folyamattal KELL elvégezni, amíg a rugalmas üzem tiltott; a parancs nem kérhet epoch-visszaállítást.

**FCC-006 — Atomi csere.** Az elfogadásnak a parancs rugalmas használata előtt tartósan rögzítenie KELL a sorszám legmagasabb értékét. Az elfogadásnak a teljes korábbi engedélyt fel KELL váltania; nincs összefésülés, sor vagy hallgatólagos folytatás. A jövőben kezdődő parancs azonnal megszünteti a korábbi rugalmas jogosultságot; a telephely az új intervallum kezdetéig F-et használja. A kiadóknak ezt a felváltási szabályt figyelembe KELL venniük. Az elutasításnak a korábbi elfogadott engedélyt változatlanul KELL hagynia, a saját lejárati és hibaszabályai szerint.

**FCC-007 — Időbeli érvényesség.** Egy érvényes intervallum pontos kezdetén az engedély jogosulttá válik; pontos végén megszűnik jogosult lenni. A hiányzó, érvénytelen, lejárt vagy még nem aktív engedély NEM SZABAD, hogy M-hez való hozzáférést jelentsen. A PCS-nek a rugalmas használatot tiltania KELL, ha az óra minősége érvénytelen, és időkorrekció után NEM SZABAD visszaállítania a felváltott engedélyt. Az újraindításnak meg KELL őriznie az elfogadott sorszámküszöböt, de el KELL vetnie a régi engedélyt, és új parancsot és újraélesítést KELL megkövetelnie. Ha a sorszámküszöb nem állapítható meg, a PCS-nek a rugalmas használatot tiltania KELL egy új, engedélyezett üzembe helyezési folyamat befejezéséig.

## 6 Üzemi viselkedés

**FCC-008 — Üzemkészség.** A PCS-nek figyelnie és közzé tennie KELL a következő logikai döntéseket: üzembe helyezett profil és tartós sorszámállapot érvényes; üzemeltetői útvonal ép; óra ép; PoC-mérés ép; beavatkozószerv-rendelkezésre állás elégséges; független őrfunkció kész, ha szükséges; kizárólagos szabályozási felelősség érvényes; fenntartható visszaesés megvalósítható. Minden döntésnek dokumentált forrással és érvényességi idővel KELL rendelkeznie. A hiányzó, elavult vagy bizonytalan szükséges döntést hamisnak KELL tekinteni. A szükséges mérési és üzemeltetői útvonal-állapotfrissítéseknek a profil életkorhatárain belül KELL érkezniük. A PCS-nek a szükséges üzemkészséget és a tényleges korlátot legalább egyszer ki KELL értékelnie minden megadott értékelési perióduson belül, beleértve a megadott menetrendi határt is az időzítési tűrésén belül. Az óra és a mérési idő pontosságát a megadott határok szerint kell értékelni. A szükséges őrfunkciót nem teszi függetlenné az, hogy egy második folyamat fut.

**FCC-009 — Indítás és élesítés.** Az indításnak és az újraindításnak élesítetlen állapotban, aktív engedély nélkül KELL kezdődnie. Kifejezett, helyi, engedélyezett újraélesítést csak akkor szabad elfogadni, ha minden szükséges üzemkészségi döntés igaz, és az indítás vagy az utolsó hiba óta érvényes, le nem járt engedélyt fogadtak el. Az újraélesítés önmagában NEM SZABAD, hogy növelje a korlátot. Az elutasított újraélesítés NEM SZABAD, hogy megváltoztassa a fennálló élesített állapotot. A PCS-nek kizárólag az 1. táblázatban szereplő üzemmód–korlát kombinációkat KELL megvalósítania.

**FCC-010 — Korlát kiválasztása.** Ha minden üzemkészségi döntés igaz és a PCS élesített, L-nek az érvényességi intervallumán belüli aktuális engedélykorláttal KELL egyenlőnek lennie; egyébként L-nek F-fel KELL egyenlőnek lennie. Ha védelmi kérés szükséges, a logikai felső határ F marad, de a villamos állapotot e kimenet nem állapítja meg. A PCS-nek meg KELL akadályoznia, hogy optimalizálási, felügyeleti vagy eszközkérés növelje L-t. A belső célértéknek a beállított ráhagyást és a megadott üzemi korlátozásokat figyelembe KELL vennie; a célérték nem bizonyítja a megfelelést.

**FCC-011 — Hibakezelés.** Bármely szükséges üzemkészségi döntés elvesztésének ki KELL élesítenie a PCS-t, és el KELL vetnie az aktuális engedélyt, mielőtt az további rugalmas jogosultságot adhatna. A PCS-nek külön értékelt védelmi választ KELL kérnie, ha a konfiguráció/sorszám érvényessége, a mérés, a beavatkozószervi képesség, az őrfunkció, a szabályozási felelősség vagy a fenntartható visszaesés nem áll rendelkezésre. Ha csak a kapcsolat vagy az óra üzemkészsége hamis, és minden visszaesési előfeltétel teljesül, a PCS-nek visszaesési korlátozást KELL kérnie. Az elvesztés észlelésének meg KELL felelnie a profil észlelési keretének. A független fizikai válasznak meg KELL felelnie a teljes válaszidő-keretnek, amelyet a vizsgálatban meghatározott hibaeseménytől kell mérni, nem csupán a szabályozó riasztásától.

**FCC-012 — Helyreállás.** A kommunikáció, az időszinkronizáció vagy más előfeltétel helyreállása NEM SZABAD, hogy visszaállítsa az elvetett engedélyt vagy automatikusan újraélesítse a rendszert. A PCS-nek az üzemkészség visszatérése után új érvényes parancsot és kifejezett, engedélyezett újraélesítést KELL megkövetelnie. A legmagasabb sorszámnak túl KELL élnie a hibát. A PCS-nek el KELL utasítania a parancsokat, amíg bármely üzemkészségi döntés hamis. Az engedély hiba nélküli, szokásos lejárta nem élesíti ki a PCS-t; a későbbi elfogadott érvényes engedélyek jogosulttá válhatnak, miközben az élesítve marad.

**FCC-013 — Felelősség és átadás.** Az értékelt telepítésnek biztosítania KELL, hogy kizárólag a jogosult szabályozási útvonal adhasson meg vagy tarthasson fenn rugalmas üzemet. A szabályozás átadásának, a tervezett karbantartásnak és a leállításnak ki KELL élesítenie, vagy ellenőrzött, korlátos érvényesítési útvonalra KELL átadnia a felelősséget a jogosultság elengedése előtt; az átvevőt és annak tényleges korlátját ellenőrizni KELL. A korábbi tulajdonos késleltetett műveletei NEM SZABAD, hogy növeljék az elfogadott korlátot. A telepítésnek értékelnie KELL a közös függőségeket és a tényleges végső szervi választ.

**1. táblázat — Rendezett üzemmód-kiválasztás minden értékeléskor.** Értékelés felülről lefelé. A szigorúbb védelmi funkció e módoktól függetlenül mértékadó marad. A rögzített F logikai felső határ akkor is, ha a fizikai érvényesítés nem áll rendelkezésre.

| Feltétel | Üzemmód | L | Élesítve / engedély |
|---|---|---|---|
| Konfiguráció/sorszám, mérés, beavatkozószerv, őrfunkció, felelősség vagy visszaesés üzemkészsége hamis | PROTECTIVE_REQUESTED | F | Hamis / törölve |
| Egyébként a kapcsolat vagy az óra hamis | FALLBACK | F | Hamis / törölve |
| Minden kész; nem élesített | INHIBITED | F | Hamis / csak akkor megtartva, ha újonnan elfogadott |
| Minden kész; élesített; az engedély aktív | ENFORCING | Engedélykorlát | Igaz / megtartva |
| Minden kész; élesített; nincs aktív engedély | FALLBACK | F | Igaz / megtartva a lejáratig |

6.1 Egyetlen értékelési időpontban először az újraindítást, majd az üzemkészséget és a lejáratot, majd a parancs érvényesítését és az atomi cserét, majd az engedélyezett újraélesítést, végül az üzemmód és L kiválasztását kell alkalmazni. Az ebben az időpontban fellépő hiba elsőbbséget élvez a paranccsal vagy az újraélesítéssel szemben. Az üzemkészséget bármely fizikai rugalmas terhelés engedélyezése előtt ki kell értékelni. A logikai referenciamodell érvényesített üzemkészségi döntéseket és szintetikus időbélyegeket használ fel; nem valósít meg valódi átjárót, őrjáratot (watchdog) vagy védelmi beavatkozószervet.

## 7 Fizikai teljesítmény és fenntartható befogadás

**FCC-014 — Befogadási eset.** A rugalmas üzem engedélyezése előtt a telepítésnek igazolnia KELL a megvalósítható, korlátos választ az egyeztetett időtartamra és a legrosszabb értékelt körülményekre, a ténylegesen szabályozható eszközök, a hasznosítható energia, a teljesítmény, a válaszidő és a tartalékok felhasználásával. A visszaesési esetnek azonosítania KELL a fenntartható végállapotot a véges tároló kimerülése után. Ismeretlen vagy elégtelen képesség esetén a rugalmas üzemet tiltani KELL. A névleges teljesítményadat vagy egy optimalizálási előrejelzés önmagában NEM SZABAD, hogy képességi bizonyítéknak számítson.

**FCC-015 — Mért válasz.** A PCS-nek és az értékelt külső funkcióinak el KELL érniük a GP-FCC-02-ben függetlenül megállapított villamos burkológörbét. A teljes válaszidő magában foglalja a hiba észlelését, a kommunikációt, a szabályozást, a beavatkozószerv mozgását és a beállást. A profilnak meg KELL határoznia az esemény vonatkoztatási pontját, az észlelési keretet, a teljes válaszidő-keretet és a megengedett átmeneti burkológörbét. Minden lefelé irányuló korlátváltozást függetlenül KELL kezelni; egy későbbi lefelé irányuló változás NEM SZABAD, hogy kitolja a korábbi válasz határidejét. Egy engedélyezett növelés csak az érvényes korábbi kötelezettséget válthatja fel, amikor az új engedély ténylegesen érvényessé válik. Ha átmeneti engedély kifejezetten nincs elfogadva (`transition_allowed=false`), azt nem szabad feltételezni.

**FCC-016 — Mérésbiztosítás.** A telephelynek független vonatkoztatási mérést KELL biztosítania az ellenőrzéshez a PoC-nál. A mérési lefedettséget, az előjelet, a CT/VT áttételeket, a bizonytalanságot, az időigazítást, az intervallumot, a minőséget és a hiányzó adatok kezelését ellenőrizni KELL. A nyugtázás, a kért eszközteljesítmény és a számított akkumulátorteljesítmény NEM SZABAD, hogy helyettesítse a mért PoC-vételezést. A műszer pontosságát nem szabad pusztán azért feltételezni, mert két szoftverfolyamat egyezik.

**FCC-017 — Végső beavatkozás.** A telepítésnek ellenőriznie KELL a teljes korlátos választ, beleértve a részleges vagy sikertelen beavatkozást, a szabályozó végrehajtásának vagy a vezérlőtáplálásnak az elvesztését, a szükséges mérés elvesztését és a releváns közös függőségeket. A védelmi kérést vagy a riasztást NEM SZABAD elért villamos megfelelésnek tekinteni. A védelmi kialakításnak tiszteletben KELL tartania az alkalmazandó személyi biztonsági, villamosvédelmi és kritikus terhelési követelményeket. Ha ezek nem egyeztethetők össze, a telepítés nem jogosult erre a profilra.

**FCC-018 — Visszaterhelés és szolgáltatásminőség.** A PCS-nek a visszaterhelés és az újratöltés során be KELL tartania az aktuális tényleges korlátot. A profilnak meg KELL állapítania a megengedett visszaterhelési ütemet és a külön értékelt visszaterhelési szabályzatot. A belső teljesítmény-célérték parancsolt növelése NEM SZABAD, hogy meghaladja a profil legnagyobb visszaterhelési meredekségét; az eltérő visszaterhelési módszert igénylő telephelynek dokumentálnia KELL a jóváhagyott kölcsönhatást, és e határon belül kell maradnia. A telepítésnek a hasznosítható többletkapacitást, a korlátozás időtartamát, a rendelkezésre állást, az energiatartalékot és a fogyasztói megszakításokat a villamos korlát betartásától külön KELL rögzítenie; az S1 megfelelőségi állítás nem jelent minimális hasznosítható kapacitást.

## 8 Bizonyítékok és döntések

**FCC-019 — Eseménynaplók.** A PCS-nek meg KELL őriznie vagy exportálnia KELL időben igazított nyilvántartást a profil és a konfiguráció azonosságáról, a kapott engedélyről és az érvényesítési eredményről, az üzemkészségi átmenetekről, a tényleges korlátról, az üzemmódról, a parancsműveletekről, a végső visszajelzésről, a mérői mintákról és az adatminőségről. A forrásadatoknak és a származtatott adatoknak megkülönböztethetőknek KELL lenniük. A független vizsgálati méréseket a szabályozó által jelentett mérésektől külön KELL tárolni.

**FCC-020 — Lefedettség és bizonytalanság.** Az értékelőnek alkalmaznia KELL a GP-FCC-02 megfigyelési szabályait. A hiányzó, elavult, nem igazított vagy bizonytalan adat NEM SZABAD, hogy megfelelést állapítson meg. A megfigyelt szabálysértésnek látható KELL maradnia akkor is, ha más intervallumok nem ellenőrzöttek. A mérés átlagolása NEM SZABAD, hogy elfedje a szabálysértéseket a profilban meghatározott megfigyelési ablakon belül.

**FCC-021 — A bizonyítékok integritása és elérhetősége.** A bizonyítékot a pontosan vizsgált megvalósításhoz, konfigurációhoz, gerjesztéshez, műszerhez és időalaphoz kell kapcsolni. Az értékelőnek rögzítenie KELL az exportált nyilvántartások ellenőrző összegeit és felügyeleti láncát. A naplózási hibát deklarálni KELL, és az NEM SZABAD, hogy letiltsa a szükséges érvényesítést. A szükséges bizonyíték elvesztését az egyeztetett üzemeltetési szabályzat szerint KELL kezelni; az ellenőrző összeg nem állapítja meg a fizikai valóságot.

**FCC-022 — Külön ítéletek.** Az eredménynyilvántartásnak meg KELL felelnie a result.schema.json-nak, és meg KELL különböztetnie a vizsgálati ítéletet, a megfigyelt villamos státuszt, a képességet, az üzemmódot és a bizonyíték minőségét. Egy negatív vizsgálat azért is megfelelhet, mert a hibát helyesen elutasították vagy kezelték, akkor is, ha a megfigyelt villamos státusz NON_COMPLIANT. Végre nem hajtott vagy blokkolt vizsgálatra NEM SZABAD vizsgálati állítást alapozni.

## 9 Értékelés és életciklus

**FCC-023 — Az állítás hatálya.** A szállítónak nyilatkoznia KELL a támogatott kiadásról és profilról, a vizsgált hardver/szoftver/konfigurációról, az interfészről, a telepítési határról, a kizárásokról és a bizonyítékokról. A logikai megfelelőségi vizsgálati eredmény nem fizikai típusértékelés, telephelyi átvétel vagy jogszabályi tanúsítvány. Az állításnak meg KELL jelölnie, hogy a GP-FCC-02 szerinti értékelés melyik szintje fejeződött be.

**FCC-024 — Változások.** A szállítónak és a telephely tulajdonosának változásbesorolást KELL fenntartania: A, dokumentált érvényesítéssel az már értékelt tartományon belüli paraméter; B, viselkedési/szoftveres változás, amely regressziós és az érintett fizikai vizsgálatokat igényel; C, telephelyi vagy eszköz-/topológiaváltozás, amely telepítési felülvizsgálatot és az érintett üzembe helyezési vizsgálatokat igényel; D, az értékelési hatókör változása, amely a független szervezet döntését igényli. A besorolatlan változásoknak fel KELL függeszteniük a rugalmas engedélyezést vagy az érintett állítást a felülvizsgálatig. Az üzemeltető és bármely tanúsító megtartja saját változásjóváhagyási jogkörét.

**FCC-025 — Üzemeltetési felelősség.** A csatlakozás jogosultjának meg KELL tartania a felelősséget a csatlakozásért és az elfogadott telephelyi üzemeltetési tervért. A szállítónak dokumentált üzembe helyezési, időszakos ellenőrzési, eseményjelentési, támogatási és konfiguráció-helyreállítási eljárásokat KELL biztosítania. Az illetékes üzemeltetőnek és a független értékelő szervezetnek saját elfogadásukat és elismerésüket maguknak KELL meghatározniuk. A telephely jóváhagyása a szerző hatáskörén kívül esik.

## 10 Átvétel és bővítés

10.1 A megvalósítások más belső ábrázolásokat és interfészeket is használhatnak, ha megismétlik az S1 szemantikáját és biztosítják a szükséges bizonyítékokat. Az S1 nem ír elő átviteli protokollt, biztonsági integritási szintet, berendezési névleges adatokat vagy tanúsítási jelet. A tényleges távvezérlési profil és annak biztonsági értékelése a telephelyi jóváhagyási folyamathoz tartozik. A kanonikus nyilvántartások megvalósításához nincs szükség saját fejlesztésű GridPass-szolgáltatásra.

10.2 Az ütemezett többintervallumú engedélyek, a kétirányú teljesítmény, a több PoC-s korlátozások vagy a dinamikus visszaesés későbbi profiljának saját sémát, szemantikát és vizsgálatokat kell meghatároznia. Nem szabad változatlan verzió alatt S1-ként bemutatni.

## 11 Megfelelőségi nyilatkozat

A megvalósításnak nyilatkoznia KELL arról, hogy az alkalmazandó FCC-követelmények közül melyeket értékelték. A megfelelőségi nyilatkozatnak fel KELL sorolnia minden követelményt és annak vizsgálati vagy ellenőrzési eredményét, beleértve a kizárásokat és az akadályokat, és meg KELL jelölnie a pontos profilt és az értékelési határt. Csak a teljes, alkalmazandó értékelés támaszthat alá az adott hatókörre vonatkozó megfelelőségi állítást. Nyilvános tervezetet, sémaérvényesítést vagy a referencia-etalonmodell sikeres vizsgálatsorozatát NEM SZABAD termékbizonyítványként vagy csatlakozási engedélyként leírni.

## Tájékoztató irodalomjegyzék

Ezek a források segítették a követelmények, az adatmodellek és az ellenőrzés szétválasztását. Nem kerültek teljes egészében átvételre, és szerzői jogaik a jogosultjaiknál maradnak. Pontról pontra történő EN-megfelelés nem állítható.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
