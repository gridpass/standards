> Tegemist on GP-FCC väljaande 0.2.1 (inglise keeles) masinabil koostatud tõlkega, mida emakeelne insener ei ole veel läbi vaadanud. Ainus autoriteetne tekst on ingliskeelne; parandusettepanekuid ootame aadressil https://github.com/gridpass/standards.

# GP-FCC 02 — Vastavus ja kontrollimine

**Dokumendi GP-FCC 01 kaasdokument | Avalik tööversioon 0.2 | 9. detsember 2026**

Staatus: tehnilise spetsifikatsiooni ettepanek; ei ole akrediteeritud katseprogramm ega sertifikaat. Kõik allpool kirjeldatud füüsilised menetlused on täitmata. Esitatud sünteetilised võrdlustestid katsetavad ainult loogilist mudelit ja vaatlusmeetodit.

## 1 Hindamistasemed

| Tase | Hindamisobjekt | Nõutavad tõendid |
|---|---|---|
| L0 | Dokumentide/profiili ülevaatus | Täielik profiil, normatiivne kohaldatavus, skeemid, vastutus ja riskihindamine. |
| L1 | Loogiline käitumine | Skeemi ja semantika valideerimine; deterministlikud sisend-/väljundjäljed võimsusloa ja valmisoleku üleminekute kohta; nõuete jälgitavus. |
| L2 | Identifitseeritud riistvara/süsteem | Kinnitatud FAT/HIL-kava; esinduslik täielik ahel; sõltumatult mõõdetud reaktsioon, keskkonna- ja turvatõendid deklareeritud ulatuses. |
| L3 | Paigaldatud objekt | Tegelik juhtmestiku/mõõtmise/seadmete vastendus, sõltumatult kontrollitud füüsilised katsed ja võrguettevõtja vastuvõtt kinnitatud tingimustel. |

L0–L3 kirjeldavad hindamistasemeid, mitte seadusjärgseid sertifitseerimisastmeid. Ühe taseme läbimine ei tähenda teise läbimist. Volitatud sõltumatu asutus otsustab, kas tema enda kava saab tõendeid aktsepteerida. Katsekava PEAB (SHALL) olema enne täitmist heaks kiidetud. Elavas paigalduses ei tohi tahtlikult tekitada elektririket ilma eraldi volitatud ja projekteeritud katsemenetluseta.

## 2 Otsustusmeetod

2.1 Katsejuhtumid PEAVAD (SHALL) enne täitmist deklareerima profiili versiooni, piiri, täpse ergutuse, ajaviite, nõutavad reaktsioonid, sõltumatu mõõtemeetodi, määramatuse, katte, kordused ja oodatavad tulemused. Iga kohaldatav nõue PEAB (SHALL) olema seotud katse või registreeritud kontrolliga; toetamata tingimused PEAVAD (SHALL) olema BLOCKED. Hindaja PEAB (SHALL) eristama DUT-i (katsetatav seade või süsteem) sõltumatust ergutusallikast ja etalonmõõtmisest.

2.2 Põhilise ainult impordi laborimeetodi korral esindavad sõltumatud etalonproovid märgiga PoC keskmist võimsust katkematutel poolavatud intervallidel pikkusega täpselt `measurement_interval_ms`. Hindaja koostab lubatud lae C(t) kokkulepitud võrguettevõtja/katsestsenaariumi põhjal, mitte DUT-i enda teatatud kehtiva piirangu põhjal. Etalonajaalus PEAB (SHALL) olema joondatud oma hinnatud piirides; proov, mis ületab C(t) muutuse, on UNVERIFIED, kui seda ei ole eraldi piisavate sõltumatute mõõtmistega lahendatud. See katsemeetod ei sobi profiilile, mis nõuab alamintervalli tipupiiranguid, kui ei ole täpsustatud täiendavat sõltumatut tipumõõtmist.

2.3 Olgu p sõltumatult mõõdetud keskmine W, u ≥ 0 põhjendatud absoluutne määramatuse piir W ja C kohaldatav lagi W kogu intervalli jooksul. Kui kvaliteet on kehtetu, kate või joondus on ebapiisav või u ületab profiili piiri, on intervall UNVERIFIED. Vastasel juhul:

- COMPLIANT, kui p + u ≤ C.
- NON_COMPLIANT, kui p − u > C.
- UNVERIFIED muul juhul (mõõtemääramatus kattub piiriga).

Intervallide ühendamine: NON_COMPLIANT, kui mõni kontrollitud intervall on NON_COMPLIANT; vastasel juhul UNVERIFIED, kui mõni nõutav intervall puudub, on kontrollimata või vigase kujuga; vastasel juhul COMPLIANT. Ärge tasaarvestage ühte ületust teises intervallis kasutamata jäänud võimsusega. Dubleeritud või kattuvad intervallid on vigased tõendid. Katsehinnang sõltub määratud oodatavast käitumisest ja kõigist nõutavatest vaatlustest, mitte ainult elektrilisest olekust.

2.4 Allapoole suunatud piirangu muutuse korral etalonajal t0 võib profiil sõnaselgelt lubada üleminekulae ajavahemikus [t0, t0 + response_budget_ms). S1 puhul on etalonlagi aknas eelneva kehtiva piirangu ja `transition_ceiling_w` madalam; tähtajal ja pärast seda kehtib vähendatud piirang. Profiili puhul, millel ei ole üleminekuluba, kehtib vähendatud piirang hetkest t0. Koostage sõltumatu etalonajajoon järgmiselt: alustage algse kokkulepitud piirangu. Lisage iga tõhusa vähendamise kohta kohustus oma alguse ja tähtajaga. Igal hetkel on lagi kõigi kehtivate kohustuste miinimum; enne esimest vähendamist on see algne piirang. Sõltumatult volitatud tõhusa suurendamise korral kõrvaldage varasemad kohustused ja kasutage uut piirangut. Hilisem vähendamine ei lähtesta kunagi varasemaid tähtaegu. Häire, tagasi lükatud käsk või taasühendamine ei ole suurendamine. Kõik absoluutsed elektripiirangud on endiselt ülimuslikud. Rikete korral on t0 katsekavas määratud sõltumatult täheldatud tekkimine; eelarve hõlmab avastamist. Tavapärase ajakava aegumise või asendamise korral on t0 tõhus üleminekuhetk. Profiili puhul, mis ei anna üleminekut, kehtib uus lagi kohe. Tegelik absoluutne elektripiirang võib olla rangem ja on alati ülimuslik. Katsekava PEAB (SHALL) enne katset sõnaselgelt loetlema oodatavad laeintervallid. Üleminekulagi ei ole üldine luba lepingut ületada.

2.5 FAIL on täidetud katse, mis rikub oma oodatavat tulemust. BLOCKED tähendab, et nõutav eeltingimus või kinnitatud menetlus puudub. UNVERIFIED tähendab, et täidetud katse tõendid ei toeta otsust. PASS tähendab, et kõik määratud vaatlused vastasid otsustusreeglile. Negatiivses katses võib oodatav kaitsetaotlus loogiliselt läbida, samal ajal kui füüsiline vastavus on eraldi UNVERIFIED. Kasutage loogilise väite ja füüsilise tulemuse jaoks eraldi kirjeid.

## 3 Laborivõrdluskonfiguratsioon (informatiivsed väärtused)

LAB-S1-01 on sünteetiline profiil. Maksimum 10 kW, tagavara 6 kW, vaatlusintervall 100 ms, avastamise ajaeelarve 200 ms, reageerimise kogu ajaeelarve 1 000 ms, ülemineku lagi 10 kW, absoluutse määramatuse piir 100 W, sihtvaru 200 W, võimsusloa maksimaalne kestus 60 s. Arvväärtused ei ole riiklikud nõuded ega välisseadistused. Need määratlevad taastoodetava katsejuhtumi, mitte riistvara valiku. Tarkvaraliste fikstuuride sõltumatud arvestijäljed on väljamõeldud.

Füüsiline võrdluskatseseade koosneb järelevalve all olevast laboratoorsest süsteemiemulaatorist või sobiva nimivõimsusega ja projekteeritud isoleeritud katsepaigaldusest, ergutusallikast, identifitseeritud PCS-ist koos nõutava lüüsi ja kaitseliidesega, esindusliku juhitava koormuse või seadme emulaatorist ning sõltumatust PoC etaloninstrumendist. Labor valib elektrilised nimiandmed ja kaitsemeetmed oma kinnitatud ohutuskava kaudu. Tarkvaraline etalon ei sisalda seadme- ega võrguliideseid. Seda ei tohi kunagi kasutada kontrollerina.

## 4 Üksikasjalikud võrdluskatsemenetlused

Menetluste P01–P07 jaoks kasutage esitatud laboriprofiili ja lähtestust katsete vahel. Kõik ajad on möödunud aeg näidatud ergutuse suhtes; joondage ergutuse ja mõõteintervalli piirid. Kasutage kehtivat profiili, registreeritud püsivara/konfiguratsiooni, kontrollitud instrumente ning ohutult hinnatud süsteemimudelit või katsepaigaldust. Elektrikatsete puhul vaadelge 2 s enne ergutust ja vähemalt 3 s pärast seda; pikendage, kui menetlus seda nõuab. Kasutage kolme kordust tingimuse kohta esialgse laborisõelumiskavana, mitte töökindluse ega halvima juhtumi garantiina. Tasemel L2 on nõutav laiem hindaja kinnitatud töövahemiku kampaania. Kui süsteem ei suuda algtingimust realiseerida, märkige füüsiline katse BLOCKED; ärge vähendage katse nõudlust, et saada läbimist.

### P01 — Allapoole suunatud võimsusloa asendamine (FCC-005/006/010/015/016)

Algseis: aktiveeritud 10 kW loaga, etalonimport nominaalselt 9 kW, kehtiv kell, kõik valmisolekud tõesed. Hetkel t0 väljastage kehtiv suurema järjenumbriga käsk, mis on aktiivne hetkest t0, ülempiir 6 kW, kestus 20 s. Vaadelge valideerimist, järjenumbri salvestamist, asendamist, režiimi ja kehtivat ülempiiri. Oodatav loogiline L = 6 kW käsu hindamisel; füüsiline C = 10 kW enne t0+1 000 ms, seejärel 6 kW kogu vaatlusperioodi jooksul. Punktis 2.3 esitatud instrumendi otsustusreeglit kohaldatakse igale intervallile. Registreerige käsu vastuvõtmise ja lõpliku piiratud reaktsiooni täpne möödunud aeg. Korrake lubatud täiturite olekutega deklareeritud vahemiku piiridel, sealhulgas aeglaseima hinnatud reaktsiooniga. Loogiline ja füüsiline katse saavad eraldi hinnangu.

### P02 — Sidekadu, taastumine ja taasaktiveerimine (FCC-008/011/012/015/017)

Algseis: P01 algtingimus. Hetkel t0 simuleerige nõutava võrguettevõtja tee kadu kinnitatud laboriliidese kaudu; hoidke muud valmisoleku otsused tõesena. Oodatav avastamine 200 ms jooksul; deaktiveeritud, vana võimsusluba kustutatud ja loogiline F avastamise tähtajaks. C = 10 kW kuni t0+1 000 ms, seejärel 6 kW. Taastage side hetkel t0+2 s; ärge väljastage uut käsku. Lagi jääb 6 kW. Esitage värske volitatud 10 kW võimsusluba hetkel t0+3 s ilma taasaktiveerimiseta; jääge blokeerituks. Hetkel t0+4 s väljastage volitatud taasaktiveerimine; alles siis võib ülempiir tõusta, kui võimsusluba on veel aktiivne. Vaadelge kuni hetkeni t0+7 s. Registreerige sõltumatu side/rikke ergutus, valmisolek, kehtiv piirang ja arvesti jälg. Naasmine 10 kW-le enne taasaktiveerimist ebaõnnestub loogilises katses, isegi kui nõudlus jäi madalaks.

### P03 — Aegumine ja tulevane asendamine (FCC-003/006/007/010/015)

Algseis: aktiveeritud 10 kW luba. Korraldage aegumine täpselt hetkel t0. Oodatav L = F hetkel t0; üleminek C = 10 kW kuni t0+1 000 ms ja seejärel 6 kW. Teises katses võtke hetkel t0 vastu tulevane 10 kW luba, mille algus on t0+3 s ja lõpp t0+6 s ning mis asendab aktiivse loa. L on F vahemikus [t0,t0+3 s), 10 kW vahemikus [t0+3,t0+6 s) ja F alates hetkest t0+6 s. C järgib iga vastuvõetud üleminekuakent. Registreerige kanoonilised ajatemplid, kehtiv ülempiir ja tegelik arvesti jälg; vaadelge kuni hetkeni t0+9 s. Aegunud võimsusluba ei saa uuesti ilmuda.

### P04 — Täitur ei ole kättesaadav (FCC-008/011/014/017/022)

Algseis: aktiveeritud 10 kW luba deklareeritud tagavaravõimekusega. Hetkel t0 kasutage kinnitatud emulaatori rikketingimust, et märkida nõutav täiturite käitamine kättesaamatuks; ärge tekitage füüsilist riket elavas seadmes. Oodatav deaktiveerimine, kõrvaldatud võimsusluba, kaitsetaotlus ja loogiline lagi F 200 ms jooksul. Hindaja kontrollib eraldi projekteeritud lõplikku kaitsereaktsiooni kokkulepitud ümbriku suhtes 1 000 ms jooksul. Kui füüsilist kaitseteed ei esindata, on see füüsiline katse BLOCKED. Edukas kaitsetaotlus ei piisa füüsilise hinnangu jaoks. Registreerige loogika ja tegeliku reaktsiooni jaoks eraldi katsehinnangud. Korrake teiste nõutavate eeldustega kinnitatud isoleeritud katseseadmes.

### P05 — Ainujuhtimise omandus ja taaskäivitus (FCC-006/007/009/013/024)

Algseis: aktiveeritud 10 kW vastuvõetud järjenumbriga 10. Simuleerige võrdluskatsekeskkonnas volitatud üleandmist või kontrolleri taaskäivitust. Kontrollige deaktiveerimist, vana võimsusloa eemaldamist ja järjenumbri alampiiri 10 säilimist. Esitage uuesti varem vastuvõetud järjenumber 10 ja vaadelge tagasilükkamist; taastamist ei toimu. Uue järjenumbri 11 võib vastu võtta ainult kasutusele võetud valmisoleku korral ning see ei saa anda paindlikku tööd enne volitatud taasaktiveerimist. Riistvarahindamisel kontrollige, et endine omanik ei saa pärast üleandmist kehtivat piirangut suurendada; tegelik paigaldus peab tõendama piiratud füüsilist üleandmist või jääma deaktiveerituks. Registreerige omandiotsus, säilitatud järjenumber ja eraldi sõltumatu mõõtmine. See on funktsionaalne vastuvõtukatse, mitte turvanõrkuse ärakasutamise menetlus.

### P06 — Jätkusuutliku tagavara lubamine (FCC-008/014/017/018)

Algvõimekuse juhtum: sünteetiline piiramatu koormus 8 kW; tagavarapiirang 6 kW; kasutatav vahelduvvoolu energia 1 kWh; muud lubatud toidet ega jätkusuutlikku koormuse vähendamist ei ole. 2 kW puudujääk tarbiks 1 kWh 30 minutiga esitatud ideaalsel vahelduvvoolu piiril. Deklareerige nõutav pikaajaline tagavara kestus 45 minutit ilma kinnitatud jätkusuutliku sihtolekuta. Enne mis tahes lubavat toimingut peab objekti teostatavuse ülevaatus selle juhtumi tagasi lükkama. Määrake loogilises võrdluskatses `fallback_ready=false`: paindlik lubamine on keelatud; oodatakse kaitsetaotlust ja lage F. Ärge püüdke ammendumist elavas taristus demonstreerida. Hinnake eraldi teostatavat paigaldust, mille jätkusuutlik sihtolek on dokumenteeritud; tehke kestuskatse kinnitatud tingimustel ning arvestage reserve, kadusid ja mõõtemääramatust. Registreerige teostatavuse tulemus eraldi tööaja hinnangust.

### P07 — Sõltumatud tõendid ja negatiivse katse hinnang (FCC-019/020/021/022)

Kasutage 6 kW lage ja 100 W määramatust. Nelja sõltumatu 100 ms intervalli jaoks esitage vastavalt 5 800 W kehtiv, 5 950 W kehtiv, 6 200 W kehtiv ja puuduvad andmed. Oodatavad intervallide otsused: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Üldine elektriline olek NON_COMPLIANT; korrektselt toimiv tõendite hindaja saab katsehinnangu PASS. Korrake juhtumiga, kus teadaolevat rikkumist ei ole, kuid üks intervall puudub; üldine UNVERIFIED. Kasutage fikseeritud vaatlusvõrku; ärge asendage seda ühe sündmuse keskmise võimsusega. Registreerige toor-fikstuur, intervallide kaupa otsused ja üldine tulemus. Füüsilise mõõtmise jaoks kasutage kalibreeritud etaloni ja objekti poolt kinnitatud määramatuse mudelit.

## 5 Ülejäänud kvalifitseerimine enne väljaväidet

Laborivõrdlusmenetlused on alguskomplekt. Tarnija ja hindaja PEAVAD (SHALL) viima lõpule kohaldatavate nõuete katte, sealhulgas instrumentide kalibreerimise, esindusliku koormuse/seadme dünaamika, kattuvad allapoole suunatud kohustused, aja kvaliteedi, juhtimistoite kao, lõppelemendi rikke, ühised sõltuvused, taastamise, uuenduste/muudatuste klassifikatsiooni, tõendite kättesaadavuse ja säilitamise. Hindaja PEAB (SHALL) valima töö äärmused, katse kestuse ja kordused, mis on põhjendatud deklareeritud ulatuse ja ohtudega; ainult võrdlusväärtused ei tõenda halvima juhtumi toimivust. Jälgitavusmaatriks identifitseerib kontrolli-/katsepuudused. Füüsilised L2/L3 katsed on selles väljalaske tööversioonis NOT RUN.

## 6 Kirjed ja väljalaskekriteeriumid

Normatiivne tulemusskeem määratleb masinloetava kirje miinimumi. Üks kirje identifitseerib ühe katse/kontrolli ja hinnangu; mitu kirjet võivad jagada katse tunnust. Nõutavad tõendid hõlmavad teostuse tunnust, profiili räsi, katse tunnust, hindamistaset, tõendi liiki, elektrilist olekut, võimekust, režiimi, tõendite kvaliteeti ja viiteid toortulemustele. Tegelikud välised kinnitused ja sertifikaadi ulatus jäävad eraldi.

Enne väidet antud tasemel vaadake üle nõuete täielik kate ja kinnitage iga kohaldatav väide. Registreerige iga välistus ja selle põhjendus. Tooteülevaate aruanne PEAB (SHALL) identifitseerima hinnatud funktsiooni riistvara/tarkvara/konfiguratsiooni ja piirid. SITE-hindamine PEAB (SHALL) lisaks identifitseerima võrguettevõtja kinnitatud profiili ja paigalduse. Katsekomplekti avaldamine ei kehtesta sõltumatu sertifitseerija volitust artikli 6a ega riigisisese õiguse alusel.
