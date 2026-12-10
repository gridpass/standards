> To je strojno podprt prevod izdaje 0.2.1 specifikacije GP-FCC (angleški izvirnik), ki ga še ni pregledal inženir, ki je materni govorec slovenščine. Edino veljavno besedilo je angleško. Popravki so dobrodošli na https://github.com/gridpass/standards.

# GP-FCC 02 — Skladnost in preverjanje

**Spremljevalni dokument k GP-FCC 01 | Javni delovni osnutek 0.2 | 9. decembra 2026**

Status: predlagana tehnična specifikacija; ni akreditiran preskusni program ali potrdilo. Vsi spodnji fizični postopki so neizvedeni. Priloženi sintetični referenčni preskusi izvajajo samo logični model in metodo opazovanja.

## 1 Ravni ocenjevanja

| Raven | Predmet ocenjevanja | Zahtevani dokazi |
|---|---|---|
| L0 | Pregled dokumentov/profila | Popoln profil, normativna uporabnost, diagrami, odgovornost in ocena tveganja. |
| L1 | Logično delovanje | Validacija sheme in semantike; deterministični vhodno-izhodni zapisi za prehode dovolila in pripravljenosti; sledljivost zahtev. |
| L2 | Opredeljena strojna oprema/sistem | Odobren načrt FAT/HIL; reprezentativna celotna veriga; neodvisno izmerjen odziv ter dokazi o okolju in varnosti znotraj prijavljenega obsega. |
| L3 | Vgrajena lokacija | Dejanska preslikava ožičenja/meritev/virov, neodvisno preverjeni fizični preskusi in sprejem operaterja pod odobrenimi pogoji. |

L0–L3 opisujejo ravni ocenjevanja, ne zakonsko določenih razredov certificiranja. Uspešno opravljena ena raven ne pomeni uspešno opravljene druge. Pooblaščeni neodvisni organ odloči, ali lahko njegova shema sprejme dokaze. Preskusni načrt MORA biti potrjen pred izvedbo. V vgrajeno inštalacijo v živo se ne sme namerno vnesti nobene električne okvare brez posebej odobrenega in zasnovanega preskusnega postopka.

## 2 Metoda odločanja

2.1 Preskusni primeri MORAJO pred izvedbo prijaviti različico profila, mejo, točno vzbujanje, časovni sklic, zahtevane odzive, metodo neodvisnega merjenja, negotovost, pokritost, ponovitve in pričakovane izide. Vsaka veljavna zahteva MORA biti povezana s preskusom ali zabeleženim pregledom; nepodprti pogoji MORAJO biti BLOCKED. Ocenjevalec MORA razlikovati DUT (preskušano napravo ali sistem) od neodvisnega vira vzbujanja in referenčne meritve.

2.2 Pri osnovni laboratorijski metodi samo za odjem neodvisni referenčni vzorci predstavljajo povprečno predznačeno moč v PoC v sosednjih polodprtih intervalih natanko `measurement_interval_ms`. Ocenjevalec zgradi dovoljeni strop C(t) iz dogovorjenega scenarija operaterja/preskusa, ne iz veljavne omejitve, ki jo sporoča sam DUT. Referenčna časovna osnova MORA biti poravnana znotraj ocenjene meje; vzorec, ki prečka spremembo C(t), je UNVERIFIED, razen če je posebej razrešen z ustreznimi neodvisnimi meritvami. Ta preskusna metoda ni primerna za profil, ki zahteva omejitve konic znotraj intervala, razen če je določena dodatna neodvisna meritev konic.

2.3 Naj bo p neodvisno izmerjena povprečna moč v W, u ≥ 0 utemeljena absolutna meja negotovosti v W in C veljavni strop v W za ves interval. Če je kakovost neveljavna, pokritost ali poravnava nezadostna ali u presega mejo profila, je interval UNVERIFIED. Sicer:

- COMPLIANT, če je p + u ≤ C.
- NON_COMPLIANT, če je p − u > C.
- UNVERIFIED v ostalih primerih (merilna negotovost se prekriva z mejo).

Intervale združi takole: NON_COMPLIANT, če je kateri koli preverjeni interval NON_COMPLIANT; sicer UNVERIFIED, če kateri koli zahtevani interval manjka, ni preverjen ali je napačno oblikovan; sicer COMPLIANT. Ene prekoračitve se ne sme izravnati z neizkoriščeno zmogljivostjo v drugem intervalu. Podvojeni ali prekrivajoči se intervali so napačno oblikovani dokazi. Preskusna presoja je odvisna od določenega pričakovanega delovanja in vseh zahtevanih opažanj, ne zgolj od električnega stanja.

2.4 Pri znižanju omejitve ob referenčnem času t0 profil lahko izrecno dovoli prehodni strop med [t0, t0 + response_budget_ms). Za S1 je referenčni strop med oknom nižji od prejšnje veljavne omejitve in `transition_ceiling_w`; ob roku in po njem velja znižana omejitev. Za profil brez prehodnega dovolila velja znižana omejitev ob t0. Neodvisno referenčno časovnico zgradi takole: začni z začetno dogovorjeno omejitvijo. Za vsako veljavno znižanje dodaj obveznost z lastnim začetkom in rokom. V vsakem trenutku je strop najmanjša vrednost vseh trenutnih obveznosti; pred prvim znižanjem je to začetna omejitev. Ob neodvisno pooblaščenem veljavnem povečanju zavrzi prejšnje obveznosti in uporabi novo omejitev. Novejše znižanje nikoli ne ponastavi prejšnjih rokov. Alarm, zavrnjen ukaz ali ponovna povezava ni povečanje. Vse absolutne električne omejitve še vedno prevladajo. Pri okvarah je t0 neodvisno opaženi nastop, določen v preskusnem načrtu; proračun vključuje zaznavanje. Pri običajnem izteku ali nadomestitvi razporeda je t0 trenutek veljavnega prehoda. Za profil, ki ne dovoljuje prehoda, novi strop velja takoj. Dejanska absolutna električna omejitev je lahko strožja in vedno prevlada. Preskusni načrt MORA pred poskusom izrecno našteti pričakovane intervale stropa. Prehodni strop ni splošno dovoljenje za preseganje pogodbe.

2.5 FAIL je izveden preskus, ki krši pričakovani rezultat. BLOCKED pomeni, da manjka zahtevani predpogoj ali odobreni postopek. UNVERIFIED pomeni, da dokazi izvedenega preskusa ne morejo podpreti odločitve. PASS pomeni, da so vsa določena opažanja izpolnila pravilo odločanja. Pri negativnem preskusu lahko pričakovana zaščitna zahteva logično uspe, medtem ko je fizična skladnost ločeno UNVERIFIED. Za logično trditev in fizični izid uporabi ločena zapisa.

## 3 Laboratorijska referenčna konfiguracija (informativne vrednosti)

LAB-S1-01 je sintetičen profil. Največ 10 kW, nadomestna meja 6 kW, interval opazovanja 100 ms, proračun zaznavanja 200 ms, skupni proračun odziva 1 000 ms, prehodni strop 10 kW, absolutna meja negotovosti 100 W, ciljna rezerva 200 W, največje trajanje dovolila 60 s. Številčne vrednosti niso nacionalne zahteve ali nastavitve na terenu. Določajo ponovljiv preskusni primer, ne izbire strojne opreme. Neodvisni zapisi merilnika v programskih preskusnih podatkih so izmišljeni.

Fizična referenčna postavitev je sestavljena iz nadzorovanega laboratorijskega emulatorja naprave ali ustrezno dimenzionirane in zasnovane izolirane preskusne inštalacije, vira vzbujanja, opredeljenega PCS z zahtevanim komunikacijskim prehodom in zaščitnim vmesnikom, reprezentativnega krmiljenega bremena ali emulatorja vira in neodvisnega referenčnega instrumenta v PoC. Laboratorij izbere električne nazivne vrednosti in zaščitne ureditve v okviru svojega odobrenega varnostnega načrta. Programski orakelj nima vmesnikov do opreme ali omrežja. Nikoli se ne sme uporabiti kot krmilnik.

## 4 Podrobni referenčni preskusni postopki

Za P01–P07 uporabi priloženi laboratorijski profil in med poskusi ponastavitev. Vsi časi so pretečeni časi glede na navedeno vzbujanje; mejo vzbujanja in merilnega intervala poravnaj. Uporabi veljaven profil, zabeleženo strojno programsko opremo/konfiguracijo, preverjeno instrumentacijo ter varno ocenjen model naprave ali preskusno inštalacijo. Pri električnih preskusih opazuj 2 s pred vzbujanjem in vsaj 3 s po njem; podaljšaj, kjer to določa postopek. Uporabi tri ponovitve na pogoj kot začetni laboratorijski presejalni načrt, ne kot zagotovilo zanesljivosti ali najslabšega primera. Za L2 je potrebna širša kampanja v obratovalnem območju, ki jo odobri ocenjevalec. Če naprava ne more doseči začetnega pogoja, označi fizični preskus kot BLOCKED; zahtevnosti preskusa se ne sme zmanjšati zaradi doseganja uspeha.

### P01 — Znižanje z nadomestitvijo dovolila (FCC-005/006/010/015/016)

Začetno stanje: aktiviran z dovoljenjem 10 kW, referenčni odjem nominalno 9 kW, veljavna ura, vse pripravljenosti resnične. Ob t0 izdaj veljaven ukaz z višjo zaporedno številko, aktiven od t0, zgornja meja 6 kW, trajanje 20 s. Opazuj validacijo, potrditev zaporedne številke, nadomestitev, način in veljavno zgornjo mejo. Pričakovani logični L = 6 kW ob vrednotenju ukaza; fizični C = 10 kW pred t0+1 000 ms, nato 6 kW do konca obdobja opazovanja. Pravilo odločanja za instrument iz točke 2.3 velja za vsak interval. Zabeleži točen pretečeni čas sprejema ukaza in končnega omejenega odziva. Ponovi z dovoljenimi stanji aktuatorjev na mejah prijavljenega območja, vključno z najpočasnejšim ocenjenim odzivom. Logični in fizični preskus prejmeta ločeni presoji.

### P02 — Izguba komunikacije, obnovitev in ponovna aktivacija (FCC-008/011/012/015/017)

Začetno stanje: začetni pogoj P01. Ob t0 simuliraj izgubo zahtevane poti do operaterja prek odobrenega laboratorijskega vmesnika; druge odločitve o pripravljenosti naj ostanejo resnične. Pričakovano zaznavanje do 200 ms; deaktiviran s počiščenim starim dovolilom in logičnim F do roka zaznavanja. C = 10 kW do t0+1 000 ms, nato 6 kW. Komunikacijo obnovi ob t0+2 s; ne izdaj novega ukaza. Strop ostane 6 kW. Ob t0+3 s predloži novo pooblaščeno dovolilo 10 kW brez ponovne aktivacije; ostane onemogočeno. Ob t0+4 s izdaj pooblaščeno ponovno aktivacijo; šele nato se sme zgornja meja zvišati, če je dovolilo še aktivno. Opazuj do t0+7 s. Zabeleži neodvisno vzbujanje povezave/okvare, pripravljenost, veljavno omejitev in zapis merilnika. Vrnitev na 10 kW pred ponovno aktivacijo pomeni neuspeh logičnega preskusa, tudi če je povpraševanje ostalo nizko.

### P03 — Iztek in prihodnja nadomestitev (FCC-003/006/007/010/015)

Začetno stanje: aktiviran z dovoljenjem 10 kW. Uredi iztek natanko ob t0. Pričakovano L = F ob t0; prehodni C = 10 kW do t0+1 000 ms in nato 6 kW. V drugem poskusu ob t0 sprejmi prihodnje dovoljenje 10 kW z začetkom t0+3 s in koncem t0+6 s, ki nadomesti aktivno dovoljenje. L je F za [t0,t0+3 s), 10 kW za [t0+3,t0+6 s) in F od t0+6 s. C sledi vsakemu sprejetemu prehodnemu oknu. Zabeleži kanonične časovne žige, veljavno zgornjo mejo in dejanski zapis merilnika; opazuj do t0+9 s. Pretečeno dovolilo se ne more znova pojaviti.

### P04 — Aktuatorji niso na voljo (FCC-008/011/014/017/022)

Začetno stanje: aktiviran z dovoljenjem 10 kW in prijavljeno zmožnostjo nadomestnega omejevanja. Ob t0 uporabi odobreni pogoj okvare emulatorja, da zahtevano delovanje aktuatorjev označiš kot nerazpoložljivo; ne povzročaj fizične okvare na opremi v živo. Pričakovano: deaktivacija, zavrženo dovolilo, zaščitna zahteva in logični strop F do 200 ms. Ocenjevalec preveri posebej zasnovan končni zaščitni odziv glede na dogovorjeno ovojnico do 1 000 ms. Če fizična zaščitna pot ni predstavljena, je ta fizični preskus BLOCKED. Uspešna zaščitna zahteva ni zadosten pogoj za fizično presojo. Zabeleži ločeni preskusni presoji za logiko in dejanski odziv. Ponovi z drugimi zahtevanimi predpogoji z odobreno izolirano preskusno postavitvijo.

### P05 — Izključno lastništvo in ponovni zagon (FCC-006/007/009/013/024)

Začetno stanje: aktiviran z 10 kW s sprejeto zaporedno številko 10. Simuliraj pooblaščeno predajo ali ponovni zagon krmilnika v referenčnem preskusnem okolju. Preveri deaktivacijo, odstranitev starega dovolila in ohranitev praga zaporednih številk 10. Ponovno predloži prej sprejeto zaporedno številko 10 in opazuj zavrnitev; brez obnovitve. Novo zaporedno številko 11 je mogoče sprejeti samo ob brezhibni pripravljenosti po prevzemu v obratovanje in ne more podeliti prožnega obratovanja do pooblaščene ponovne aktivacije. Pri ocenjevanju strojne opreme preveri, da prejšnji lastnik po prenosu ne more povečati veljavne omejitve; dejanska inštalacija mora dokazati omejeno fizično predajo ali ostati deaktivirana. Zabeleži odločitev o lastništvu, ohranjeno zaporedno številko in ločeno neodvisno meritev. To je preskus funkcionalnega sprejema, ne postopek za izkoriščanje varnostnih ranljivosti.

### P06 — Sprejem vzdržnega nadomestnega omejevanja (FCC-008/014/017/018)

Začetni primer zmogljivosti: sintetično breme, ki ga ni mogoče omejiti, 8 kW; nadomestna omejitev 6 kW; uporabna izmenična energija 1 kWh; brez drugega dovoljenega napajanja ali vzdržnega razbremenjevanja. Primanjkljaj 2 kW bi porabil 1 kWh v 30 minutah pri navedeni idealni izmenični meji. Prijavi zahtevano trajanje vzdržnega nadomestnega omejevanja 45 minut brez odobrenega vzdržnega cilja. Pred kakršnim koli dejanjem omogočitve mora pregled izvedljivosti lokacije ta primer zavrniti. V logičnem referenčnem preskusu nastavi `fallback_ready=false`: prožna omogočitev je prepovedana; pričakovana sta zaščitna zahteva in strop F. Izčrpanja ne poskušaj dokazovati na infrastrukturi v živo. Ločeno oceni izvedljivo inštalacijo z dokumentiranim vzdržnim ciljem; izvedi preskus trajanja pod odobrenimi pogoji in upoštevaj rezerve, izgube in merilno negotovost. Rezultat izvedljivosti zabeleži ločeno od presoje trajanja delovanja.

### P07 — Neodvisni dokazi in presoja negativnega preskusa (FCC-019/020/021/022)

Uporabi strop 6 kW in negotovost 100 W. Za štiri neodvisne intervale po 100 ms podaj zaporedoma 5 800 W veljavno, 5 950 W veljavno, 6 200 W veljavno in manjkajoče podatke. Pričakovane odločitve po intervalih: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Skupno električno stanje NON_COMPLIANT; pravilno delujoč vrednotilnik dokazov prejme preskusni PASS. Ponovi brez znane kršitve, vendar z manjkajočim intervalom; skupno stanje UNVERIFIED. Uporabi fiksno mrežo opazovanja; ne nadomeščaj je z eno samo povprečno močjo dogodka. Zabeleži izvirni preskusni nabor, odločitve po intervalih in skupni rezultat. Za fizično meritev uporabi kalibriran referenčni instrument in model negotovosti, ki ga odobri lokacija.

## 5 Preostala kvalifikacija pred navedbo na terenu

Laboratorijski referenčni postopki so začetni nabor. Dobavitelj in ocenjevalec MORATA dopolniti pokritost za veljavne zahteve, vključno s kalibracijo instrumentov, dinamiko reprezentativnih bremen/virov, prekrivajočimi se obveznostmi znižanja, kakovostjo časa, izgubo krmilnega napajanja, okvaro končnega elementa, skupnimi odvisnostmi, obnovitvijo, razvrščanjem posodobitev/sprememb, razpoložljivostjo in hrambo dokazov. Ocenjevalec MORA izbrati obratovalne skrajnosti, trajanje preskusov in ponovitve, utemeljene z določenim obsegom in nevarnostmi; same referenčne vrednosti ne dokazujejo zmogljivosti v najslabšem primeru. Matrika sledljivosti določa vrzeli pri pregledih/preskusih. Fizični preskusi L2/L3 v tem osnutku izdaje NOT RUN.

## 6 Zapisi in merila za izdajo

Normativna shema rezultata določa najmanjši strojno berljiv zapis. En zapis opredeljuje en preskus/pregled in presojo; več zapisov lahko deli isti ID poskusa. Zahtevani dokazi vključujejo ID izvedbe, izvleček profila, ID preskusa, raven ocenjevanja, vrsto dokaza, električno stanje, zmogljivost, način, kakovost dokazov in sklice na neobdelane rezultate. Dejanske zunanje odobritve in obseg potrdila ostajajo ločeni.

Pred navedbo na dani ravni pregledaj popolno pokritost zahtev in potrdi vsako veljavno trditev. Zabeleži vsako izključitev in njeno utemeljitev. Poročilo o ocenjevanju izdelka mora opredeliti strojno opremo/programsko opremo/konfiguracijo in meje ocenjene funkcije. Ocenjevanje SITE mora dodatno opredeliti profil in inštalacijo, ki ju je odobril operater. Objava preskusnega nabora ne vzpostavlja pristojnosti neodvisnega certifikatorja po členu 6a ali nacionalnem pravu.
