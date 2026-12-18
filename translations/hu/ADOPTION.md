> Ez a GP-FCC 0.2.1 kiadásának (angol) gépi támogatással készült fordítása, amelyet magyar anyanyelvű mérnök még nem vizsgált át. Az egyetlen hiteles változat az angol szöveg. A javításokat szívesen fogadjuk a https://github.com/gridpass/standards oldalon.

# Egy ország átállítása a rugalmas hálózati csatlakozási szerződésekre

**Útmutató minisztériumok, szabályozó hatóságok és rendszerüzemeltetők számára | Tájékoztató | 0.2.1 kiadás | 2026. december 10.**

Ez az útmutató nem jogi tanácsadás. A jogi és nemzeti tényeket az idézett forrásokból 2026. december 10-én olvastuk ki, és változhatnak; egy sorra való támaszkodás előtt ellenőrizze a forrást.

## 1 A rés, amelyet ez a specifikáció betölt

Az új gyárak, adatközpontok, töltők és tárolók számára szükséges hálózati kapacitás Európa nagy részén szűkös. A rugalmas hálózati csatlakozási szerződés lehetővé teszi, hogy egy telephely már most csatlakozzon azzal a feltétellel, hogy korlátozza a teljesítményét, ha a hálózat szűk keresztmetszetbe ütközik.

Az uniós jog ezt már előírja. Az (EU) 2024/1711 irányelv a 6a. cikkel egészítette ki az (EU) 2019/944 irányelvet. A szabályozó hatóságnak, vagy ha egy tagállam így rendelkezett, más illetékes hatóságnak „keretet kell kidolgoznia ahhoz, hogy az átvitelirendszer-üzemeltetők és az elosztórendszer-üzemeltetők lehetőséget kínálhassanak rugalmas hálózati csatlakozási szerződések létesítésére olyan területeken, ahol új csatlakozások számára csak korlátozott hálózati kapacitás áll rendelkezésre vagy nem áll rendelkezésre hálózati kapacitás”. Ugyanez a cikk egyetlen műszaki mondattal zárul:

> „A rugalmas hálózati csatlakozás útján csatlakozó rendszerhasználónak bejegyzett tanúsító által tanúsított teljesítményszabályozó rendszert kell telepítenie.”

Az irányelv sem a „teljesítményszabályozó rendszert”, sem a „bejegyzett tanúsítót” nem határozza meg. Az általunk átvizsgált nemzeti szövegek közül csak a holland végrehajtási törvényjavaslat és a rugalmas hálózati csatlakozási szerződésekről szóló dán rendelet ismétli meg a tanúsított szabályozóra vonatkozó követelményt, és egyik sem mondja meg, mit kell a szabályozónak tennie, milyen gyorsan, mi történik, ha az üzemeltetővel való kapcsolat megszakad, vagy hogyan mérik a megfelelést. Ezért minden üzemeltető saját választ ír, minden gyártó többféle előírás szerint épít, és az egyik országban kiállított tanúsítvány a következőben semmit sem jelent.

A GP-FCC kész válasz erre a mondatra: viselkedési szerződés a teljesítményszabályozó rendszerre (GP-FCC 01) és annak értékelési módszere (GP-FCC 02). Nyílt, szabadon használható, és nem kötődik egyetlen gyártóhoz vagy protokollhoz sem.

## 2 Ki miről dönt

| Kérdés | Ki dönt | Hol van leírva |
|---|---|---|
| Kínálhatnak-e az üzemeltetők rugalmas csatlakozást, kinek, és mikor válik garantálttá? | Jogalkotó és szabályozó hatóság | Nemzeti keret a 6a. cikk alapján |
| Mekkora kapacitás garantált és mekkora rugalmas, mely időblokkokban, milyen hálózati díj mellett? | Üzemeltető és felhasználó, a kereten belül | Csatlakozási szerződés |
| Mit kell tennie a felhasználó szabályozójának, ha korlátot kap, elveszíti a kapcsolatot, újraindul vagy meghibásodik? | **GP-FCC 01** | FCC-001 – FCC-025 követelmények |
| Milyen gyorsan, milyen pontosan, melyik interfészen, melyik mérővel? | Szabályozó hatóság vagy üzemeltető | Nemzeti melléklet (lásd `NATIONAL_ANNEX_TEMPLATE.md`) |
| Hogyan értékelik a szabályozót, és milyen bizonyíték mutatja, hogy a korlátot betartották? | **GP-FCC 02** | L0–L3 szintek, P01–P07 eljárások |
| Ki értékelhet és tanúsíthat? | Tagállam | Nemzeti melléklet, NA-41 és NA-42 bejegyzés |
| Mennyibe kerül egy szabályszegés? | Üzemeltető és felhasználó | Csatlakozási szerződés, a GP-FCC-n kívül |

A specifikáció szándékosan távol marad a kapacitáselosztástól, a díjszabástól és a piacoktól. Egy ország ezek megváltoztatása nélkül is átveheti.

## 3 Az átállás hat lépésben

1. **A keret meghatározása.** A 6a. cikk átültetése: kinek lehet rugalmas csatlakozást kínálni, a garantálttá alakítás kritériumai, és mikor lehet egy rugalmas szerződés állandó.
2. **Viselkedési specifikációra hivatkozás.** A keretben vagy az üzemeltetők csatlakozási feltételeiben meg kell nevezni azt a műszaki specifikációt, amelynek a teljesítményszabályozó rendszernek meg kell felelnie. A 4. szakasz mintaszöveget ad.
3. **A nemzeti melléklet kitöltése.** Meg kell határozni a nemzetileg meghatározott értékeket: válaszidő, mérési pontosság, a korlátot továbbító interfész, a visszaesési szabály. A sablon minden döntést felsorol, összesen 29-et. Az első változat egy felhasználói osztályt fedhet le egy feszültségszinten.
4. **Az értékelők kijelölése.** El kell dönteni, mely szervezetek értékelhetnek szabályozót, és elfogadják-e egy másik tagállam értékelését. A típusértékelés (L2 szint) kölcsönös elfogadása teszi értékessé a közös specifikációt.
5. **Kísérleti üzem.** Néhány valódi csatlakozást kell üzemeltetni egy-két üzemeltetővel. Közzé kell tenni a nemzeti mellékletet, az értékelési eredményeket és a talált problémákat. A problémákat észrevételként el kell juttatni a specifikáció szerzőihez.
6. **Alapértelmezetté tétel.** A hivatkozást be kell venni a szokásos csatlakozási feltételekbe, meg kell határozni a dátumot, amelytől az új rugalmas csatlakozások ezt követik, és a mellékletet évente felül kell vizsgálni.

A 2–4. lépések a legtöbb rendszerben nem igényelnek új jogszabályt; a szabályozó hatóság által jóváhagyott üzemeltetői feltételekben szerepelnek.

## 4 Hivatkozási mintaszöveg

Szemléltető megfogalmazás a szabályozó hatóság keretéhez vagy egy üzemeltető csatlakozási feltételeihez. A nemzeti jogalkotási gyakorlathoz kell igazítani.

> **Teljesítményszabályozó rendszer.** (1) A rugalmas hálózati csatlakozási szerződés alapján csatlakozó rendszerhasználó köteles a GP-FCC [kiadás] kiadásának, [profil] profiljának megfelelő, a nemzeti melléklet [hivatkozás] szerint kiegészített teljesítményszabályozó rendszert telepíteni és fenntartani.
>
> (2) A megfelelést a nemzeti melléklet által előírt szinteken végzett értékeléssel kell igazolni, amelyet a [nemzeti szabály] szerint elismert szervezet végez. Egy másik tagállamban ugyanazon kiadás és profil alapján kiadott típusértékelést el kell fogadni azokra a részekre, amelyeket a nemzeti melléklet nem változtat meg.
>
> (3) A rendszerüzemeltető a korlátot, annak érvényességi idejét és a visszaesési kapacitást a GP-FCC által meghatározott formában közli. A korlát betartását a csatlakozási pontnál végzett mérésből, a GP-FCC 02 módszerével kell megállapítani.
>
> (4) Ez a rendelkezés nem váltja fel a csatlakozásra vonatkozó védelmi, biztonsági és villamosenergia-minőségi követelményeket.

A hivatkozásnak pontos kiadást kell megneveznie. A GP-FCC jelenleg munkaváltozat; kísérleti üzem hivatkozhat rá, a kötelező általános feltételeknek azonban stabil kiadásra kell várniuk (7. szakasz).

## 5 Hol tart Európa

A Bizottság hatékony és időszerű hálózati csatlakozásokról szóló iránymutatása (C/2025/6703, 2025. december) szerint 15 tagállamban létezik valamilyen rugalmas hálózati csatlakozási szerződés, üzemben vagy előkészítés alatt. A táblázat azt mutatja, mit kell a felhasználó berendezésének tennie fogyasztói csatlakozások esetén, az általunk megnyitható szövegekben. A követelmények nem csupán értékükben, hanem jellegükben is eltérnek.

| Ország | Eszköz | Mit kell a felhasználó berendezésének tennie | Forrás |
|---|---|---|---|
| Hollandia | A szabályozó hatóság kódexhatározatai a nem garantált szállítási jogokról; végrehajtási törvényjavaslat 36 990 | Törvényjavaslat: tanúsított teljesítményszabályozó rendszer az átadási pont mögött. Jelenlegi gyakorlat: szállítási jog az órák legalább 85%-ában, a korlátozást egy nappal előre bejelentik, nincs eszközspecifikáció | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Németország | Energiaipari törvény, 17. § (2b) bekezdés, rugalmas hálózati csatlakozási szerződés; 14a. § kis szabályozható terhelésekre | A szerződés a vételezés vagy betáplálás korlátozására vonatkozó műszaki követelményeket tartalmaz, üzemeltetőnként meghatározva | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Ausztria | Villamosenergia-ipari törvény 2025, 103. és 104. § | Statikus vagy dinamikus alapjel a nettó teljesítményre a csatlakozási pontnál, az üzemeltető jelzésével | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgium, Flandria | Üzemeltetői termék 100 kVA-tól induló középfeszültségű csatlakozásokra | Távvezérlő szekrény, valós idejű csökkentési jel, válasz 3 percen belül, feszültségcsökkenés-védelmi relé, éves vizsgálat | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgium, Vallónia | 2026 júniusában jóváhagyott szabványos középfeszültségű szerződések | Garantált és rugalmas kapacitás; a rugalmas rész inaktív, amíg az üzemeltetők nem rendelkeznek valós idejű szabályozással | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dánia | 890/2026. sz. rendelet a rugalmas hálózati csatlakozási szerződésekről; üzemeltetői feltételek korlátozott hálózati hozzáférésű csatlakozásra | Rendelet: tanúsított teljesítményszabályozó rendszer, amelynek tulajdonságait és teljesítményét az üzemeltetők módszerei határozzák meg. Üzemeltetői feltételek: az üzemeltető lekapcsolhatja vagy csökkentheti a létesítményt; a távoli jel elvesztése lekapcsolja; külön mérés. Az átvitelirendszer-üzemeltető bejelentett módszere az elosztóhálózati fogyasztásra: csökkentés 12,5 percen belül, vizsgálat naptári évenként legfeljebb egyszer | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Lengyelország | 2026-ban módosított energiajog, rugalmas hálózati csatlakozási szerződés | A törvény nem határozza meg; a csatlakozási feltételekre bízza | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Franciaország | Az átvitelirendszer-üzemeltető optimalizált csatlakozási ajánlata | Szezonális menetrend azokról az órákról, amelyekben a betáplálás vagy a vételezés nem megengedett; nincs élő jel | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finnország | Az átvitelirendszer-üzemeltető feltételes csatlakozási szerződése, előkészítés alatt | Üzemeltetői szabályozójelek, közvetlen szabályozási kapcsolat, valós idejű mérések | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Írország | Nagy energiafelhasználók csatlakozási politikája, 2025. december | Az üzemeltetők csökkenthetik a vételezési kapacitást vagy nem garantált státuszba helyezhetik; nincs szabályozóspecifikáció | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Svédország | Az átvitelirendszer-üzemeltető tanulmánya a feltételes szerződésekről, 2025. június | Terheléscsökkentés, ha túlterhelés fenyeget; nincs jel- vagy eszközspecifikáció | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Nagy-Britannia (az Unión kívül) | G100 mérnöki ajánlás, vételezés- és betáplálás-korlátozó rendszerek | A kilengés alapértelmezés szerint 1 percen belül korrigálva; hibabiztos állapot a hiba után 15 s-on belül; típusvizsgálat | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanyolországban, Olaszországban, Portugáliában és Magyarországon szintén vannak vagy készülnek eszközök; a fogyasztói csatlakozásokra vonatkozó elsődleges szövegeiket még nem olvastuk el, ezért kihagyjuk őket. A javításokat és kiegészítéseket szívesen fogadjuk észrevételként.

## 6 Viszony a meglévő szabványokhoz

A GP-FCC nem váltja fel a hálózati szabályzatot, a védelmi szabványt vagy a kommunikációs protokollt. Az ezek közötti viselkedést határozza meg.

- **A kommunikációs protokollok** (IEC 60870-5-104, IEC 61850, OpenADR 3, nemzeti valós idejű interfészek) szállítják a korlátot. A nemzeti melléklet megnevezi a protokollt, és leképezi a GP-FCC engedélyre (NA-30 bejegyzés).
- **A prEN 50763** (CENELEC, 2026-ban véleményezési szakaszban) a rugalmassági szolgáltatások értékelését fedi le a hálózat szemszögéből. Szolgáltatásokra vonatkozik, nem a rugalmas csatlakozás szabályozójára. A pontról pontra történő összehasonlítás nyitott feladat.
- **A CLC/prTS 50783-1** (diszpécserelhető terhelések követelményei, új projekt) a terhelési oldali szabályozás legközelebbi európai munkatétele. A szövege még nem nyilvános.
- **Az ENA EREC G100** a vételezés korlátozására a legteljesebb meglévő nemzeti szabály. A GP-FCC átveszi az üzemi állapotok, a típusellenőrzés és a telepítési ellenőrzés szétválasztását.

Nem találtunk európai vagy nemzetközi munkatételt a 6a. cikk szerinti teljesítményszabályozó rendszerre vagy annak tanúsítására vonatkozóan. Ha van ilyen, kérjük, jelezze nekünk.

## 7 A tervezettől a szabványig

Egy kormánynak nem kell egyetlen vállalat dokumentumától függenie. A tervezett út:

1. **Nyilvános felülvizsgálat** e tervezetre, 2027. január 8-ig nyitva, minden észrevétel és annak elbírálása közzétételével.
2. **Kísérleti üzemek és független megvalósítások.** Egy későbbi kiadást csak legalább két egymástól függetlenül épített megvalósítás és egy értékelt telepítés után nevezünk stabilnak.
3. **CENELEC műhelymegállapodás (CWA).** A műhely minden érdekelt fél számára nyitott, nemzeti bizottság vezeti, és 3 évig érvényes dokumentumot eredményez, amely később műszaki specifikációvá vagy európai szabvánnyá válhat. Egy nemzeti bizottságnak kell vállalnia a lebonyolítást; az ezt az utat kívánó üzemeltetők és szabályozó hatóságok ezt jelezhetik egy észrevételben.
4. **Átadás.** Amint egy elismert szervezet átveszi a munkát, annak a szervezetnek a szövege az irányadó, és ez az adattár annak vizsgálati készletévé válik.

## 8 Mit nem ad még ez a tervezet

- Az első profil, az S1, egy csatlakozási pontot, a hatásosteljesítmény-vételezést, egyszerre egy időben korlátozott engedélyt és rögzített visszaesést fed le. Az egész évre szóló időblokk-menetrendekhez, a betáplálási korlátokhoz és a több betáplálású esetekhez későbbi profil szükséges.
- Egyetlen hardvert vagy telephelyet sem értékeltek ez alapján. A 36 referenciavizsgálat offline és szintetikus.
- Egyetlen értékelő szervezet sem vállalta, hogy ez alapján tanúsít.
- A fordítások gépi támogatással készültek, és magyar anyanyelvű mérnökök még nem vizsgálták át őket. Az angol szöveg az irányadó.
