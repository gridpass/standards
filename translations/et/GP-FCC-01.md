> Tegemist on GP-FCC väljaande 0.2.1 (inglise keeles) masinabil koostatud tõlkega, mida emakeelne insener ei ole veel läbi vaadanud. Ainus autoriteetne tekst on ingliskeelne; parandusettepanekuid ootame aadressil https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (paindliku ühenduse juhtimine)

**Funktsionaalne ja vastavusspetsifikatsioon | Avalik tööversioon 0.2 | 9. detsember 2026**

Staatus: GridPassi tehnilise spetsifikatsiooni ettepanek. Ei ole EN, riiklik võrgueeskiri, tunnustatud sertifitseerimiskava, paigaldusluba ega vastavusdeklaratsioon. Selle dokumendiga ei sertifitseerita ühtegi seadet. Avaldatud avalikuks tehniliseks läbivaatamiseks. Välisülevaatus on veel tegemata. Normatiivne tekst on punktides 1–11 ja punktis 2 loetletud skeemides; taust ja näited on informatiivsed, kui ei ole sõnaselgelt määratud teisiti.

## 1 Reguleerimisala

1.1 See spetsifikatsioon määratleb kliendipoolse energia juhtimissüsteemi (PCS) jälgitava käitumise, mis jõustab paindlikke aktiivvõimsuse impordi piiranguid ühes deklareeritud ühenduspunktis (PoC). See määratleb ühtse juhtimiskokkuleppe, objekti profiili andmemudeli ja vastavustõendite meetodi. PCS võib kasutada erinevaid kohalikke kontrollereid, koormuse juhtimist või salvestit, kui hinnatud süsteem tagab nõutud käitumise.

1.2 Esimene profiil, **S1**, toetab kindlat tagavaraimpordi ülempiiri ja ühte ajaliselt piiratud, võrguettevõtja volitatud impordi võimsusluba. Selle profiiliga juhitakse ainult positiivset aktiivvõimsuse netoimporti. Uus vastuvõetud võimsusluba asendab eelmise võimsusloa aatomiliselt. Keerukamaid ajakavasid saab rakendada tulevane profiil; see versioon ei väida koostalitlusvõimet ühegi konkreetse side-protokolliga.

1.3 S1 EI TOHI (SHALL NOT) olla ainus juhtimisfunktsioon, kui ühendus nõuab ekspordi piiramist, faasivoolu või näivvõimsuse piiramist, pinge või reaktiivvõimsuse reguleerimist, mitut sõltumatult piiratud toidet või deklareeritud tagavaralimiidist madalamaid hädapiiranguid. Sellised piirangud PEAVAD (SHALL) olema kaetud eraldi vastuvõetud funktsioonidega ja nende koostoimet PEAB (SHALL) hindama paigaldamisel. Sõltumatud elektri- ja isikukaitsed jäävad protokollist väljapoole ja toimivad edasi. See dokument ei jaga võimsust, ei määratle turuarveldust ega anna luba reaalseks käitamiseks.

## 2 Normatiivsed dokumendid ja keel

2.1 Sellesse väljaandesse kuuluvad järgmised failid: GP-FCC-01.md (funktsionaalne käitumine); GP-FCC-02.md (katse- ja hindamismeetod); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Võrdlusprofiil, testvektorid ja võrguühenduseta etalon on selgitavad rakendusabivahendid, mitte normatiivne kontrolleri teostus. Kui abivahendid on vastuolus normatiivsete punktide või skeemidega, tuleb sellest teatada; vastuolulisele osale ei tohi tugineda ükski vastavusväide enne vastuolu lahendamist. Kui tekst ja normatiivne skeem on vastuolus, blokeeritakse mõjutatud väide kuni toimetusliku parandamiseni.

2.2 PEAB (SHALL) tähendab kohustuslikku; EI TOHI (SHALL NOT) tähendab keelatut; PEAKS (SHOULD) tähendab soovitatavat, kusjuures kõrvalekaldumise põhjus tuleb dokumenteerida; VÕIB (MAY) tähendab lubatut. Need sõnad on normatiivse jõuga ainult suurtähtedega kirjutatuna. Nummerdatud nõuete tunnused identifitseerivad kontrollitavaid väiteid. Vastavust väidetakse selle täpse väljaande ja nimetatud profiili suhtes, mitte versioonita dokumendi ega kaubamärgi suhtes.

2.3 Informatiivses kirjanduse loetelus esitatud välisviited suunavad kasutuselevõttu. Kohaldatav õigus, võrguettevõtja ühendamisdokumendid ja nende siduvad ohutusnõuded on ülimuslikud. Kokkusobimatus PEAB (SHALL) blokeerima S1 paigalduse väite, kuni see on lahendatud; võrguettevõtja profiil ei saa vaikimisi tühistada invarianti.

## 3 Mõisted ja suurused

| Mõiste | Määratlus |
|---|---|
| PoC | Objekti profiilis kindlaks määratud ainus elektriline piir, sealhulgas arvesti ja kõik juhid selle hinnatud mõõtekattes. |
| Impordivõimsus P | Märgiga aktiivvõimsus ühenduspunktis, positiivne kliendi objekti suunas; negatiivne tähistab eksporti. Ühik: käskudes täisarv W. |
| F | Kokkulepitud tagavara impordi ülempiir W. See piir ei ole tarnelubadus ega luba käitada muid elektriseadmeid. |
| M | Lepinguline maksimaalne impordi ülempiir W profiilis S1; F ≤ M. |
| Võimsusluba | Kinnitatud võrguettevõtjalt pärinev ülempiir ja poolavatud UTC kehtivusvahemik [from, until). |
| Kehtiv piirang L | Loogiline impordi ülempiir, mis arvutatakse vastuvõetud võimsusloa, valmisoleku ja töörežiimi põhjal. |
| Juhtimise sihtväärtus | Täiturite sisemine juhtimiseesmärk. See võib olla L-ist rangem, et arvestada määramatuse ja dünaamikaga. |
| Üleminekuaken | Sõnaselgelt vastuvõetud piiratud ajavahemik vähendatud ülempiirini jõudmiseks, mis ei anna kunagi luba ületada eraldi kohaldatavat absoluutpiiri. |
| Kaitsetaotlus | Taotlus eraldi hinnatud kaitsefunktsioonile. See ei ole tõend selle kohta, et elektriline eraldamine või piiratud impordi olek on saavutatud. |
| Valmisolek | Kontrollitud konfiguratsioon, mõõtmised, seadmete võimekus, tagavaravõimekus, juhtimise omandus, valvefunktsiooni kättesaadavus ja nõutud volitusandmed. |
| Katsehinnang | PASS, FAIL, BLOCKED või UNVERIFIED nimetatud väite kohta määratud katsetingimustel. |
| Elektriline olek | COMPLIANT, NON_COMPLIANT või UNVERIFIED sõltumatult määratletud elektrilise ümbriku suhtes. Ei ole samaväärne katsehinnanguga. |

## 4 Süsteemi piir ja objekti profiil

**FCC-001 — Piir.** Tarnija PEAB (SHALL) identifitseerima PCS-i, lüüsi, mõõdetava ühenduspunkti, lõppjuhtelemendid, kaitseliidesed, püsivara, konfiguratsiooni ja välised sõltuvused. Objekti profiil PEAB (SHALL) identifitseerima ühenduse valdaja, võrguettevõtja ja siduva ühendamisdokumendi. Tarnija PEAB (SHALL) deklareerima punktis 1.3 nõutud eraldi hinnatud funktsioonid.

**FCC-002 — Profiili valideerimine.** Profiil PEAB (SHALL) vastama profiiliskeemile ja punkti 4.1 semantilistele reeglitele. Nõutavaid välju EI TOHI (SHALL NOT) järeldada puuduvatest andmetest. Laborprofiil PEAB (SHALL) olema tähistatud LAB; seda EI TOHI (SHALL NOT) kasutada paigaldatud ühenduse lubamiseks. Tööprofiil PEAB (SHALL) olema tähistatud SITE ja sisaldama identifitseeritud kinnituskirjeid. Pelk kinnitusviite sõne ei tõenda kinnitust.

**FCC-003 — Ühikud ja piir.** PCS PEAB (SHALL) tõlgendama ülempiire mittenegatiivsete täisarvuliste W-dena nimetatud ühenduspunktis, positiivse impordimärgiga. Lüüs PEAB (SHALL) teisendama muud ühikud täpselt või lükkama tagasi esitamatu või mitmetähendusliku väärtuse. MVA-d, voolu ja aktiivvõimsust EI TOHI (SHALL NOT) käsitleda omavahel asendatavatena. Kõik käskude ajaväljad PEAVAD (SHALL) olema täisarvulised UTC Unixi millisekundid; vahemik sisaldab algust ja jätab lõpu välja. Kestuse taimerid PEAVAD (SHALL) kasutama monotoonset ajaalust.

4.1 Järgmised semantilised kontrollid täiendavad JSON-skeemi. `fallback_w` PEAB (SHALL) olema ≤ `max_import_w`. `margin_w` PEAB (SHALL) olema ≤ `fallback_w`. Deklareeritud maksimaalne määramatus PEAB (SHALL) olema ≤ `margin_w`. Mõõteintervall PEAB (SHALL) olema ≤ avastamise ja reageerimise ajaeelarved. Hindamisperiood ning mõõtmiste ja võrguettevõtja seisundiandmete maksimaalne vanus PEAVAD (SHALL) olema ≤ avastamise ajaeelarve. Maksimaalne kellaviga ja ajalise joonduse viga PEAVAD (SHALL) olema väiksemad kui mõõteintervall; hindaja PEAB (SHALL) neid piirproovide lahendamisel arvestama. Avastamise ajaeelarve PEAB (SHALL) olema ≤ reageerimise kogu ajaeelarve. Ülemineku absoluutne lagi PEAB (SHALL) olema ≤ `max_import_w` ja ≥ `fallback_w`. Volituse tunnus ja epohh PEAVAD (SHALL) vastama kasutusele võetud profiilile. SITE-profiil PEAB (SHALL) täpsustama dokumendiviited lubatud ülemineku, mõõtemeetodi, tagavara teostatavuse, kaitse koordineerimise ja sõltumatu hindamise ulatuse kohta. Kui mõni neist tingimustest on lahendamata, PEAB (SHALL) paindlik töö jääma keelatuks.

4.2 Profiilid kehtestavad väärtused konkreetse katse või objekti jaoks. S1 jaoks ei ole üldiseid reageerimisaja ega ülekoormuse piire. Esitatud LAB-S1-01 väärtused on sünteetilised ja neid EI TOHI (SHALL NOT) käsitleda võrgueeskirja nõuetena.

## 5 Võrguettevõtja võimsusloa kokkulepe

**FCC-004 — Volitus.** PCS PEAB (SHALL) võtma võimsusloa vastu ainult oma profiilis kasutusele võetud volituse ja ühenduse vastenduse kaudu. Transpordiadapter PEAB (SHALL) esitama sõltumatult põhjendatud päritolu valideerimise tulemuse. JSON-väljad on tunnused, mitte autentimine. Tarnija PEAB (SHALL) dokumenteerima usalduse loomise, turvalisuse elutsükli, kella kvaliteedi ja kadumise avastamise tegeliku liidese jaoks.

**FCC-005 — Kehtiv käsk.** Kanooniline käsk PEAB (SHALL) vastama failile command.schema.json, ühtima profiili ühenduse, volituse ja epohhiga ning vastama järgmistele tingimustele: järjenumber on suurem kui säilitatud vastuvõetud kõrgeim tase; from < until; until > praegune UTC; kestus ≤ `max_allowance_ms`; F ≤ ülempiir ≤ M. PCS PEAB (SHALL) lükkama tagasi käsu, mis ei läbi mõnda kontrolli, ja registreerima põhjuse. Ükski kehtetu käsk EI TOHI (SHALL NOT) leevendada kehtivat piirangut. Profiili muutmine või volituse epohhi muutmine PEAB (SHALL) toimuma eraldi volitatud kasutuselevõtu protsessis, kui paindlik töö on keelatud; käsuga ei saa taotleda epohhi lähtestamist.

**FCC-006 — Aatomiline asendamine.** Vastuvõtmine PEAB (SHALL) salvestama järjenumbri kõrgeima taseme püsivalt enne käsu paindlikku kasutamist. Vastuvõtmine PEAB (SHALL) asendama kogu eelmise võimsusloa; ühendamist, järjekorda ega kaudset jätkamist ei ole. Tulevikus algav käsk eemaldab eelmise paindliku loa kohe; objekt kasutab F-i, kuni uus vahemik algab. Väljastajad PEAVAD (SHALL) selle asendamisreegliga arvestama. Tagasilükkamine PEAB (SHALL) jätma eelmise vastuvõetud võimsusloa muutmata, arvestades selle enda aegumise ja rikke reegleid.

**FCC-007 — Ajaline kehtivus.** Kehtiva vahemiku täpsel algusel muutub võimsusluba kõlblikuks; täpsel lõpul lakkab see olemast kõlblik. Puuduv, kehtetu, aegunud või veel mitte aktiivne luba EI TOHI (SHALL NOT) tähendada juurdepääsu M-ile. PCS PEAB (SHALL) keelama paindliku kasutamise, kui kella kvaliteet on kehtetu, ning EI TOHI (SHALL NOT) taastada asendatud luba pärast aja parandamist. Taaskäivitus PEAB (SHALL) säilitama vastuvõetud järjenumbri alampiiri, kuid PEAB (SHALL) kõrvaldama vana võimsusloa ning nõudma uut käsku ja taasaktiveerimist. Kui järjenumbri alampiiri ei saa kindlaks teha, PEAB (SHALL) PCS keelama paindliku kasutamise, kuni uus volitatud kasutuselevõtu protsess on lõpule viidud.

## 6 Tööomadused

**FCC-008 — Valmisolek.** PCS PEAB (SHALL) jälgima ja avaldama järgmised tõeväärtusotsused: kasutusele võetud profiil ja püsiv järjenumbri olek kehtivad; võrguettevõtja tee korras; kell korras; PoC mõõtmine korras; täiturite kättesaadavus piisav; sõltumatu valvefunktsioon valmis, kui see on nõutav; ainujuhtimise omandus kehtiv; jätkusuutlik tagavara teostatav. Igal otsusel PEAB (SHALL) olema dokumenteeritud allikas ja kehtivusaeg. Puuduvat, vananenud või ebakindlat nõutavat otsust PEAB (SHALL) käsitlema väärana. Nõutavad mõõtmise ja võrguettevõtja tee seisundi uuendused PEAVAD (SHALL) jääma profiili vanusepiiridesse. PCS PEAB (SHALL) hindama nõutavat valmisolekut ja kehtivat piirangut vähemalt kord igas deklareeritud hindamisperioodis, sealhulgas deklareeritud ajakava piiril selle ajatolerantsi piires. Kella ja mõõtmisaja täpsust tuleb hinnata deklareeritud piiride suhtes. Nõutavat valvefunktsiooni ei muuda sõltumatuks see, et käivitatakse teine protsess.

**FCC-009 — Käivitamine ja aktiveerimine.** Käivitamine ja taaskäivitamine PEAVAD (SHALL) algama deaktiveeritud olekus, ilma aktiivse võimsusloata. PCS PEAB (SHALL) võtma vastu sõnaselge kohaliku volitatud taasaktiveerimise ainult siis, kui kõik nõutavad valmisoleku otsused on tõesed ning pärast käivitamist või viimast viga on vastu võetud kehtiv, aegumata võimsusluba. Taasaktiveerimine EI TOHI (SHALL NOT) iseenesest ülempiiri suurendada. Tagasilükatud taasaktiveerimine EI TOHI (SHALL NOT) muuta olemasolevat aktiveeritud olekut. PCS PEAB (SHALL) rakendama ainult tabelis 1 esitatud režiimi ja piirangu kombinatsioone.

**FCC-010 — Piirangu valik.** Kui kõik valmisoleku otsused on tõesed ja PCS on aktiveeritud, PEAB (SHALL) L võrduma praeguse võimsusloa ülempiiriga selle kehtivusvahemikus; vastasel juhul PEAB (SHALL) L võrduma F-iga. Kui kaitsetaotlus on nõutav, jääb loogiline lagi F-iks, kuid selle väljundiga ei kehtestata elektrilist olekut. PCS PEAB (SHALL) takistama optimeerimise, järelevalve või seadme taotlusel L suurendamist. Sisemine sihtväärtus PEAB (SHALL) arvestama seadistatud varu ja deklareeritud tööpiiranguid; sihtväärtus ei ole vastavuse tõend.

**FCC-011 — Rikete käsitlemine.** Mis tahes nõutava valmisoleku otsuse kadumine PEAB (SHALL) deaktiveerima PCS-i ja kõrvaldama praeguse võimsusloa enne, kui see saab anda täiendavaid paindlikke õigusi. PCS PEAB (SHALL) taotlema eraldi hinnatud kaitsereaktsiooni, kui konfiguratsiooni või järjenumbri kehtivus, mõõtmine, täituri võimekus, valvefunktsioon, juhtimise omandus või jätkusuutlik tagavara ei ole kättesaadav. Kui ainult side või kella valmisolek on väär ja kõik tagavara eeldused on täidetud, PEAB (SHALL) PCS taotlema tagavarapiiramist. Kadumise avastamine PEAB (SHALL) vastama profiili avastamise ajaeelarvele. Sõltumatu füüsiline reaktsioon PEAB (SHALL) vastama kogu reageerimise ajaeelarvele, mõõdetuna katses määratletud rikke tekkimisest, mitte ainult kontrolleri häirest.

**FCC-012 — Taastumine.** Side, ajasünkroniseerimise või muu eelduse taastumine EI TOHI (SHALL NOT) taastada kõrvaldatud võimsusluba ega süsteemi automaatselt taasaktiveerida. PCS PEAB (SHALL) nõudma uut kehtivat käsku ja sõnaselget volitatud taasaktiveerimist pärast valmisoleku naasmist. Kõrgeim tase PEAB (SHALL) rikke üle elama. PCS PEAB (SHALL) lükkama käsud tagasi, kuni mõni valmisoleku otsus on väär. Tavapärane võimsusloa aegumine ilma veata ei deaktiveeri PCS-i; hilisemad vastuvõetud kehtivad võimsusload võivad muutuda kõlblikeks, kuni see jääb aktiveerituks.

**FCC-013 — Omandus ja üleandmine.** Hinnatud paigaldus PEAB (SHALL) tagama, et paindlikku tööd saab anda või säilitada ainult volitatud juhtimistee. Juhtimise üleandmine, plaaniline hooldus ja seiskamine PEAVAD (SHALL) deaktiveerima või andma üle kontrollitud piiratud jõustamisteele enne volituse vabastamist; saajat ja tema kehtivat piirangut PEAB (SHALL) kontrollima. Endise omaniku hilinenud toimingud EI TOHI (SHALL NOT) suurendada vastuvõetud piirangut. Paigaldus PEAB (SHALL) hindama ühiseid sõltuvusi ja tegelikku lõppelemendi reaktsiooni.

**Tabel 1 — Järjestatud režiimi valik igal hindamisel.** Hinnake ülalt alla. Rangem kaitsefunktsioon jääb nendest režiimidest sõltumata ülimuslikuks. Kindel F on loogiline lagi isegi siis, kui füüsiline jõustamine ei ole kättesaadav.

| Tingimus | Režiim | L | Aktiveeritud / võimsusluba |
|---|---|---|---|
| Konfiguratsiooni/järjenumbri, mõõtmise, täituri, valvefunktsiooni, omandi või tagavara valmisolek väär | PROTECTIVE_REQUESTED | F | Väär / kustutatud |
| Muul juhul side või kell väär | FALLBACK | F | Väär / kustutatud |
| Kõik valmis; ei ole aktiveeritud | INHIBITED | F | Väär / säilitatud ainult siis, kui just vastu võetud |
| Kõik valmis; aktiveeritud; võimsusluba aktiivne | ENFORCING | Võimsusloa ülempiir | Tõene / säilitatud |
| Kõik valmis; aktiveeritud; aktiivset võimsusluba ei ole | FALLBACK | F | Tõene / säilitatud kuni aegumiseni |

6.1 Ühel hindamishetkel rakendage esmalt taaskäivitus; seejärel valmisolek ja aegumine; seejärel käsu valideerimine ja aatomiline asendamine; seejärel volitatud taasaktiveerimine; seejärel režiimi ja L valik. Sel hetkel esinev rike on ülimuslik käsu või taasaktiveerimise ees. Valmisolekut hinnatakse enne füüsilise paindliku koormuse lubamist. Loogiline võrdlusmudel tarbib kinnitatud valmisoleku otsuseid ja sünteetilisi ajatempleid; see ei teosta tegelikku lüüsi, valvetaimerit ega kaitsetäiturit.

## 7 Füüsiline toimivus ja jätkusuutlik lubamine

**FCC-014 — Lubamise juhtum.** Enne paindliku töö lubamist PEAB (SHALL) paigaldus tõendama teostatavat piiratud reaktsiooni kokkulepitud kestuse ja halvimate hinnatud tingimuste jaoks, kasutades tegelikke juhitavaid seadmeid, kasutatavat energiat, võimsust, reageerimist ja reserve. Tagavara juhtum PEAB (SHALL) identifitseerima jätkusuutliku lõppoleku pärast piiratud salvestatud energia ammendumist. Tundmatu või ebapiisav võimekus PEAB (SHALL) keelama paindliku töö. Pelk seadme nimivõimsus või optimeerimise prognoos EI TOHI (SHALL NOT) lugeda võimekuse tõendiks.

**FCC-015 — Mõõdetud reaktsioon.** PCS ja selle hinnatud välisfunktsioonid PEAVAD (SHALL) saavutama dokumendis GP-FCC-02 sõltumatult kehtestatud elektrilise ümbriku. Täielik reageerimisaeg hõlmab rikke avastamist, sidet, juhtimist, täituri liikumist ja stabiliseerumist. Profiil PEAB (SHALL) määratlema sündmuse viite, avastamise ajaeelarve, täieliku reageerimise ajaeelarve ja lubatud ülemineku ümbriku. Iga allapoole suunatud piirangu muutust PEAB (SHALL) käsitlema iseseisvalt; hilisem allapoole suunatud muutus EI TOHI (SHALL NOT) pikendada varasemat reageerimistähtaega. Volitatud suurendamine võib asendada ainult kohaldatava varasema kohustuse, kui uus luba tegelikult kehtima hakkab. Kui üleminekuluba ei ole sõnaselgelt vastu võetud (`transition_allowed=false`), siis seda ei järeldata.

**FCC-016 — Mõõtmise kindlustamine.** Objekt PEAB (SHALL) tagama sõltumatu etalonmõõtmise kontrollimiseks ühenduspunktis. Mõõtekate, märk, CT/VT ülekandesuhted, määramatus, ajaline joondus, intervall, kvaliteet ja puuduvate andmete käsitlemine PEAVAD (SHALL) olema kontrollitud. Kinnitus, taotletud seadme võimsus ja arvutatud aku võimsus EI TOHI (SHALL NOT) asendada mõõdetud PoC importi. Instrumenti ei tohi eeldada täpsena üksnes seetõttu, et kaks tarkvaraprotsessi on ühel meelel.

**FCC-017 — Lõpptoiming.** Paigaldus PEAB (SHALL) kontrollima täielikku piiratud reaktsiooni, sealhulgas osalist või ebaõnnestunud täiturite käitamist, kontrolleri täitmise või juhtimistoite kadu, nõutava mõõtmise kadu ja asjakohaseid ühiseid sõltuvusi. Kaitsetaotlust või häiret EI TOHI (SHALL NOT) käsitleda saavutatud elektrilise vastavusena. Kaitsekavand PEAB (SHALL) arvestama kohaldatavaid isikuohutuse, elektrikaitse ja kriitilise koormuse nõudeid. Kui neid ei saa ühildada, ei sobi paigaldus sellele profiilile.

**FCC-018 — Taastamine ja teenuse kvaliteet.** PCS PEAB (SHALL) järgima kehtivat piirangut taastamise ja laadimise ajal. Profiil PEAB (SHALL) sätestama lubatud taastamiskiiruse ja eraldi hinnatud taastamispoliitika. Sisemise võimsuse sihtväärtuse käsklusega suurendamine EI TOHI (SHALL NOT) ületada profiili maksimaalset taastamise tõusukiirust; objekt, mis vajab teistsugust taastamismeetodit, peab dokumenteerima kinnitatud koostoime ja jääma selle piiri sisse. Paigaldus PEAB (SHALL) registreerima kasutatava lisavõimsuse, piirangu kestuse, kättesaadavuse, energiareservi ja kliendikatkestused eraldi elektrilise piirangu vastavusest; S1 vastavusväide ei eelda mingit minimaalset kasulikku võimsust.

## 8 Tõendid ja otsused

**FCC-019 — Sündmuste registrid.** PCS PEAB (SHALL) säilitama või eksportima ajaliselt joondatud registri profiili ja konfiguratsiooni identiteedi, vastuvõetud võimsusloa ja valideerimise tulemuse, valmisoleku üleminekute, kehtiva piirangu, töörežiimi, käsutoimingute, lõppsiirde, arvestiproovide ja andmekvaliteedi kohta. Algandmed ja tuletatud andmed PEAVAD (SHALL) olema eristatavad. Sõltumatud katsemõõtmised PEAVAD (SHALL) säilima eraldi kontrolleri teatatud mõõtmistest.

**FCC-020 — Kate ja määramatus.** Hindaja PEAB (SHALL) kohaldama dokumendi GP-FCC-02 vaatlusreegleid. Puuduvad, vananenud, joondamata või ebakindlad andmed EI TOHI (SHALL NOT) tõendada vastavust. Täheldatud rikkumine PEAB (SHALL) jääma nähtavaks isegi siis, kui teised intervallid on kontrollimata. Mõõtmiste keskmistamine EI TOHI (SHALL NOT) varjata rikkumisi profiilis määratletud vaatlusaknas.

**FCC-021 — Tõendite terviklikkus ja kättesaadavus.** Tõendid PEAVAD (SHALL) olema seotud täpse katsetatud teostuse, konfiguratsiooni, ergutuse, instrumendi ja ajaalusega. Hindaja PEAB (SHALL) registreerima eksporditud registrite kontrollsummad ja hoidmisahela. Logimise tõrge PEAB (SHALL) olema deklareeritud ja EI TOHI (SHALL NOT) keelata nõutavat jõustamist. Nõutavate tõendite kadumist PEAB (SHALL) käsitlema kokkulepitud käitamispoliitika kohaselt; kontrollsumma ei tõenda füüsilist tõde.

**FCC-022 — Eraldi hinnangud.** Tulemuskirje PEAB (SHALL) vastama failile result.schema.json ning eristama katsehinnangut, täheldatud elektrilist olekut, võimekust, töörežiimi ja tõendite kvaliteeti. Negatiivne katse võib läbida seetõttu, et rike lükati õigesti tagasi või käsitleti, isegi kui täheldatud elektriline olek on NON_COMPLIANT. Ükski katseväide EI TOHI (SHALL NOT) põhineda täitmata või blokeeritud katsel.

## 9 Hindamine ja elutsükkel

**FCC-023 — Väite ulatus.** Tarnija PEAB (SHALL) deklareerima toetatud väljaande ja profiili, katsetatud riistvara/tarkvara/konfiguratsiooni, liidese, paigalduse piiri, välistused ja tõendid. Loogilise vastavuskatse tulemus ei ole füüsiline tüübihindamine, objekti vastuvõtt ega seadusjärgne sertifikaat. Väide PEAB (SHALL) identifitseerima, milline dokumendi GP-FCC-02 hindamistase on lõpule viidud.

**FCC-024 — Muudatused.** Tarnija ja objekti omanik PEAVAD (SHALL) pidama muudatuste klassifikatsiooni: A, parameeter juba hinnatud vahemikus dokumenteeritud valideerimisega; B, käitumuslik/tarkvaramuudatus, mis vajab regressiooni- ja mõjutatud füüsilisi katseid; C, objekti või seadme/topoloogia muudatus, mis vajab paigalduse ülevaatust ja mõjutatud kasutuselevõtukatseid; D, hindamisulatuse muudatus, mis nõuab sõltumatu asutuse otsust. Klassifitseerimata muudatused PEAVAD (SHALL) peatama paindliku lubamise või mõjutatud väite kuni läbivaatamiseni. Võrguettevõtja ja iga sertifitseerija säilitavad oma muudatuste kinnitamise pädevuse.

**FCC-025 — Käitamise vastutus.** Ühenduse valdaja PEAB (SHALL) säilitama vastutuse ühenduse ja vastuvõetud objekti käitamiskava eest. Tarnija PEAB (SHALL) tagama dokumenteeritud kasutuselevõtu, perioodilise kontrolli, intsidentidest teatamise, toe ja konfiguratsiooni taastamise menetlused. Kohaldatav võrguettevõtja ja sõltumatu hindamisasutus PEAVAD (SHALL) ise otsustama oma vastuvõtu ja tunnustamise üle. Objekti kinnitamine jääb autori pädevusest väljapoole.

## 10 Kasutuselevõtt ja laiendamine

10.1 Teostused võivad kasutada muid sisemisi esitusviise ja liideseid, kui nad taastoodavad S1 semantikat ja annavad nõutavad tõendid. S1 ei määra side-protokolli, ohutuse terviklikkuse taset, seadmete nimiandmeid ega sertifitseerimismärki. Tegelik telejuhtimise profiil ja selle turvahindamine kuuluvad objekti kinnitamise protsessi. Kanooniliste kirjete teostamiseks ei ole vaja ühtegi GridPassi omandiõigusega teenust.

10.2 Tulevane profiil ajastatud mitmeintervallilistele lubadele, kahesuunalisele võimsusele, mitme PoC piirangutele või dünaamilisele tagavarale peab määratlema oma skeemi, semantika ja testid. Seda ei tohi esitada S1-na muutmata versiooni all.

## 11 Vastavusavaldus

Teostus PEAB (SHALL) esitama, milliseid kohaldatavaid FCC nõudeid on hinnatud. Vastavusavaldus PEAB (SHALL) loetlema iga nõude ja selle katse- või kontrollitulemuse, sealhulgas välistused ja takistused, ning identifitseerima täpse profiili ja hindamise piiri. Ainult täielik kohaldatav hindamine võib toetada vastavusväidet selles ulatuses. Avalikku tööversiooni, skeemi valideerimist või läbitud võrdlusetaloni komplekti EI TOHI (SHALL NOT) kirjeldada tootesertifikaadi ega ühendamisloana.

## Informatiivne kirjanduse loetelu

Need allikad mõjutasid nõuete, andmemudelite ja kontrollimise eraldamist. Neid ei võeta üle tervikuna ja nende autoriõigus jääb vastavatele omanikele. Punkt-punktilist EN-vastavust ei väideta.

- ENA EREC G100 Issue 2 Amendment 2 (aprill 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18. november 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
