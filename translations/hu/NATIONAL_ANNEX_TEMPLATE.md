> Ez a GP-FCC 0.2.1 kiadásának (angol) gépi támogatással készült fordítása, amelyet magyar anyanyelvű mérnök még nem vizsgált át. Az egyetlen hiteles változat az angol szöveg. A javításokat szívesen fogadjuk a https://github.com/gridpass/standards oldalon.

# GP-FCC nemzeti melléklet sablonja

**Tájékoztató | 0.2.1 kiadás | 2026. december 10.**

A GP-FCC 01 rögzíti a rugalmas csatlakozást szabályozó eszköz viselkedését, a számértékeket pedig profilra bízza (GP-FCC 01, 4.2: „Nincsenek általános S1 válaszidő- vagy túllépési határok”). A nemzeti melléklet az a hely, ahol egy szabályozó hatóság, egy rendszerüzemeltető vagy egy nemzeti szabványügyi bizottság megállapítja ezeket a számértékeket, és megnevezi az alkalmazandó nemzeti szabályokat. Egy melléklet készül országonként, vagy üzemeltetőnként, ha a nemzeti szabályok a választást az üzemeltetőkre hagyják.

Ezt a fájlt `national/<country code>/ANNEX.md` néven kell másolni, minden sorát ki kell tölteni, majd pull requestként el kell küldeni, vagy saját kezűleg közzé kell tenni. Az üres sor azt jelenti: „nincs eldöntve”; a telephelyi profil nem támaszkodhat eldöntetlen paraméterre.

## A. Azonosítás

| Tétel | Bejegyzés |
|---|---|
| Ország és adott esetben az üzemeltető vagy a régió | |
| A kiadó szervezet és jogköre e melléklet kiadására | |
| Hivatkozott GP-FCC kiadás és profil (például 0.2, S1) | |
| A melléklet verziója, dátuma és státusza (tervezet, konzultáció, hatályos) | |
| Kapcsolattartó az észrevételekhez | |
| A kötelező erejű szöveg nyelve | |

## B. Jogalap és hatály

| Azonosító | Döntés | Bejegyzés |
|---|---|---|
| NA-01 | Nemzeti jogi eszköz, amely lehetővé teszi a rugalmas hálózati csatlakozási szerződéseket (törvény, hálózati szabályzat, díjszabási határozat, üzemeltetői szabály), hivatkozással | |
| NA-02 | Felhasználói osztályok, feszültségszintek és csatlakozási kapacitások, amelyekre a melléklet vonatkozik | |
| NA-03 | Ki a GP-FCC 01 FCC-004 szerinti „üzemeltető” és „jogosultság” (elosztó-üzemeltető, átviteli üzemeltető, megbízott platform) | |
| NA-04 | A GP-FCC-vel szemben elsőbbséget élvező nemzeti szabályok (GP-FCC 01, 2.3), hivatkozással felsorolva | |
| NA-05 | Az S1-en kívüli funkciók, amelyeket a nemzeti szabályok ezen felül előírnak (betáplálás-korlátozás, meddőteljesítmény, fázisáram; GP-FCC 01, 1.3), és az azokat szabályozó dokumentumok | |

## C. Nemzetileg meghatározott paraméterek

Minden paraméter a telephelyi profil egy mezője (`schemas/profile.schema.json`). Meg kell adni rögzített értéket, megengedett tartományt, vagy azt a szabályt, amely szerint az üzemeltető egy telephelyre beállítja. Meg kell nevezni a szabály forrását.

| Azonosító | Profilmező | Jelentés | Nemzeti érték, tartomány vagy szabály |
|---|---|---|---|
| NA-10 | `fallback_w` | Hogyan származtatják az F visszaesési korlátot (például a csatlakozási szerződésben szereplő garantált kapacitásból) | |
| NA-11 | `max_import_w` | Hogyan származtatják az M legnagyobb korlátot | |
| NA-12 | `max_allowance_ms` | Egy engedély leghosszabb érvényessége | |
| NA-13 | `detection_budget_ms` | Egy üzemkészségi feltétel elvesztése észlelésének leghosszabb ideje | |
| NA-14 | `response_budget_ms` | Leghosszabb idő az eseménytől addig, hogy a vételezés a csökkentett korlát alatt vagy azon legyen, az észlelést is beleértve | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Maradhat-e a vételezés a csökkentett korlát felett a válaszidő-keret alatt, és melyik felső határ érvényes ekkor | |
| NA-16 | `measurement_interval_ms` | A vonatkoztatási mérés átlagolási intervalluma | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Megengedett mérési bizonytalanság és a minimális szabályozási ráhagyás | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Értékelési periódus, valamint a mérés és az üzemeltetői útvonal állapotjelzésének legnagyobb életkora | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Időminőség | |
| NA-20 | `max_recovery_ramp_w_per_s` | A vételezés leggyorsabb megengedett növelése a korlátozás megszűnése után | |

## D. Interfész, mérés és védelem

| Azonosító | Döntés | Bejegyzés |
|---|---|---|
| NA-30 | Az engedélyt továbbító távvezérlési interfész (protokoll, kiadás, üzemeltetői profil) és leképezése a kanonikus parancsra (`schemas/command.schema.json`) | |
| NA-31 | Hogyan validálják a parancs eredetét, és mely biztonsági követelmények érvényesek (FCC-004) | |
| NA-32 | Elfogadott időforrások és az óraelvesztési szabályzat (FCC-007) | |
| NA-33 | Vonatkoztatási műszer: előírt pontossági osztály, tulajdonlás, és használható-e erre az elszámolási mérő (FCC-016) | |
| NA-34 | Mikor szükséges független védelmi funkció, és mely végső beavatkozások megengedettek (FCC-011, FCC-017) | |
| NA-35 | Újraélesítés: ki engedélyezheti, és milyen módon (FCC-009, FCC-012) | |

## E. Értékelés és életciklus

| Azonosító | Döntés | Bejegyzés |
|---|---|---|
| NA-40 | A GP-FCC 02 értékelési szintjei (L0–L3), amelyek az üzemelés előtt szükségesek, felhasználói osztályonként | |
| NA-41 | Az értékelésre elismert szervezetek és az elismerés alapja | |
| NA-42 | Elfogadják-e egy másik országban elismert szervezet típusértékelését (L2) | |
| NA-43 | Az időszakos ellenőrzés intervalluma és az újraértékelést kiváltó okok (FCC-024) | |
| NA-44 | A bizonyítékok megőrzési ideje, ki férhet hozzá a nyilvántartásokhoz, és az adatvédelmi jogalap (FCC-019, FCC-021) | |
| NA-45 | Az incidensek és a nem megfelelő intervallumok jelentése: kinek, milyen gyorsan (FCC-025) | |
| NA-46 | A nem megfelelő intervallum következménye a csatlakozási szerződés alapján (csak hivatkozás; a kereskedelmi feltételek a GP-FCC-n kívül maradnak) | |

## F. Amit egy melléklet nem változtathat meg

Egy melléklet értékeket állapít meg, és jogosultságokat nevez meg. Nem változtatja meg azt a viselkedést, amely két megvalósítást egymással felcserélhetővé tesz. Az alábbiak minden országban érvényesek (GP-FCC 01, 2.3):

1. Az érvénytelen, késői, visszajátszott vagy nem hitelesített parancs soha nem lazít meg korlátot (FCC-005).
2. Az újonnan elfogadott engedély teljesen felváltja az előzőt (FCC-006).
3. Érvényes, aktív engedély és teljes üzemkészség nélkül a korlát az F visszaesési korlát (FCC-007, FCC-010).
4. Egy üzemkészségi feltétel elvesztése kiélesíti a szabályozót, és elveti az engedélyt (FCC-011).
5. Semmi nem áll helyre automatikusan: új parancs és engedélyezett újraélesítés szükséges (FCC-012).
6. A megfelelést a csatlakozási pontnál végzett független mérés alapján ítélik meg, a bizonytalanságot a telephely terhére számítva (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. A vizsgálati ítéletet, a villamos státuszt és a bizonyíték minőségét külön rögzítik (FCC-022).

Az ezek egyikével ütköző nemzeti igény a specifikációhoz fűzött észrevétel, nem melléklet-bejegyzés. Jelezze észrevételként, hogy a következő kiadás mindenki számára rendezhesse.

## G. Eltérések és nyitott pontok

| Pont vagy mező | Nemzeti eltérés vagy nyitott kérdés | Indok | Felterjesztve (észrevétel hivatkozása) |
|---|---|---|---|
| | | | |
