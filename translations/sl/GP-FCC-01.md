> To je strojno podprt prevod izdaje 0.2.1 specifikacije GP-FCC (angleški izvirnik), ki ga še ni pregledal inženir, ki je materni govorec slovenščine. Edino veljavno besedilo je angleško. Popravki so dobrodošli na https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Funkcionalna specifikacija in specifikacija skladnosti | Javni delovni osnutek 0.2 | 9. decembra 2026**

Status: predlagana tehnična specifikacija GridPass. Ni standard EN, nacionalna omrežna pravila, priznana shema certificiranja, odobritev inštalacije ali izjava o skladnosti. Ta dokument ne certificira nobene opreme. Objavljena je za javni tehnični pregled. Zunanji pregled ostaja odprt. Normativno besedilo je v točkah 1–11 in v shemah, navedenih v točki 2; ozadje in primeri so informativni, razen če je izrecno določeno drugače.

## 1 Področje uporabe

1.1 Ta specifikacija določa opazljivo delovanje sistema za nadzor električne energije (PCS) na strani odjemalca, ki izvaja prožne omejitve odjema delovne moči na eni prijavljeni priključni točki (PoC). Določa skupno pogodbo o krmiljenju, podatkovni model profila lokacije in metodo dokazovanja skladnosti. PCS lahko uporablja različne lokalne krmilnike, krmiljenje bremen ali hranilnike energije, če ocenjeni sistem zagotavlja zahtevano delovanje.

1.2 Prvi profil, **S1**, podpira fiksno nadomestno zgornjo mejo odjema in eno samo časovno omejeno dovolilo za odjem, ki ga odobri operater. Ta profil nadzoruje samo pozitiven neto odjem delovne moči. Novo sprejeto dovolilo atomarno nadomesti prejšnje dovolilo. Zahtevnejše razporede je mogoče izvesti v prihodnjem profilu; ta različica ne zagotavlja interoperabilnosti z nobenim posebnim komunikacijskim protokolom.

1.3 S1 se NE SME (SHALL NOT) uporabljati kot edina krmilna funkcija, kadar priključitev zahteva omejevanje oddaje, omejevanje faznega toka ali navidezne moči, regulacijo napetosti ali jalove moči, več neodvisno omejenih napajanj ali izredne omejitve pod prijavljeno nadomestno mejo. Take omejitve MORAJO biti zajete s posebej sprejetimi funkcijami, njihovo součinkovanje pa MORA biti ocenjeno ob inštalaciji. Neodvisne električne in osebne zaščite so zunaj protokola in ostajajo v veljavi. Ta dokument ne dodeljuje zmogljivosti, ne določa tržnega poravnavanja in ne dovoljuje obratovanja v živo.

## 2 Normativni dokumenti in jezik

2.1 Naslednje datoteke pripadajo tej izdaji: GP-FCC-01.md (funkcionalno delovanje); GP-FCC-02.md (preskusna in ocenjevalna metoda); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referenčni profil, preskusni vektorji in orakelj brez povezave so pojasnjevalni pripomočki za izvedbo, ne normativna izvedba krmilnika. Če so pripomočki v nasprotju z normativnimi točkami ali shemami, je treba nasprotje sporočiti; dokler ni razrešeno, se nobena izjava o skladnosti ne sme opirati na nasprotujoči del. Če sta besedilo in normativna shema v nasprotju, je prizadeta trditev blokirana do uredniškega popravka.

2.2 MORA (SHALL) pomeni obvezno; NE SME (SHALL NOT) pomeni prepovedano; BI MORAL (SHOULD) pomeni priporočeno, z zabeleženim razlogom za odstopanje; SME (MAY) pomeni dovoljeno. Te besede imajo normativno težo samo, kadar so zapisane z velikimi črkami. Oštevilčene identifikacijske oznake zahtev označujejo preskusljive trditve. Skladnost se izjavlja glede na točno to izdajo in poimenovan profil, ne glede na nerazlikovan dokument ali blagovno znamko.

2.3 Zunanji viri v informativni bibliografiji usmerjajo uvajanje. Veljavna zakonodaja, priključni dokumenti operaterja in njihove zavezujoče varnostne zahteve imajo prednost. Nezdružljivost MORA ustaviti izjavo o skladnosti inštalacije S1, dokler ni razrešena; profil operaterja ne more tiho razveljaviti invariante.

## 3 Izrazi in količine

| Izraz | Opredelitev |
|---|---|
| PoC | Enotna električna meja, določena v profilu lokacije, vključno z merilnikom in vsemi vodniki znotraj ocenjenega merilnega območja. |
| Moč odjema P | Predznačena delovna moč v PoC, pozitivna v smeri v odjemalčevo lokacijo; negativna vrednost pomeni oddajo. Enota: celo število W za ukaze. |
| F | Dogovorjena nadomestna zgornja meja odjema v W. Ta meja ni obljuba oskrbe ali dovoljenje za obratovanje druge električne opreme. |
| M | Največja pogodbena zgornja meja odjema v W znotraj S1; F ≤ M. |
| Dovolilo | Preverjena zgornja meja, ki izhaja od operaterja, in polodprti interval veljavnosti v UTC [from, until). |
| Veljavna omejitev L | Logična zgornja omejitev odjema, izračunana iz sprejetega dovolila, pripravljenosti in načina delovanja. |
| Krmilni cilj | Notranji krmilni cilj aktuatorjev. Lahko je strožji od L zaradi upoštevanja negotovosti in dinamike. |
| Prehodno okno | Izrecno sprejeto, omejeno obdobje za dosego znižane meje, ki nikoli ne dovoljuje preseganja posebej veljavne absolutne omejitve. |
| Zaščitna zahteva | Zahteva, naslovljena na posebej ocenjeno zaščitno funkcijo. Ni dokaz, da je nastala električna izolacija ali omejeno stanje odjema. |
| Pripravljenost | Preverjena konfiguracija, meritve, zmogljivost virov, zmožnost nadomestnega omejevanja, lastništvo krmiljenja, razpoložljivost varovalne funkcije in zahtevani vhodi pooblastila. |
| Preskusna presoja | PASS, FAIL, BLOCKED ali UNVERIFIED za poimenovano trditev pod navedenimi preskusnimi pogoji. |
| Električno stanje | COMPLIANT, NON_COMPLIANT ali UNVERIFIED glede na neodvisno opredeljeno električno ovojnico. Ni enakovredno preskusni presoji. |

## 4 Meja sistema in profil lokacije

**FCC-001 — Boundary.** Dobavitelj MORA opredeliti PCS, komunikacijski prehod, merjeno PoC, končne krmilne elemente, vmesnike zaščite, strojno programsko opremo, konfiguracijo in zunanje odvisnosti. Profil lokacije MORA opredeliti imetnika priključka, operaterja in zavezujoči priključni dokument. Dobavitelj MORA posebej prijaviti ločeno ocenjene funkcije, ki jih zahteva točka 1.3.

**FCC-002 — Profile validation.** Profil MORA biti skladen s shemo profila in semantičnimi pravili iz točke 4.1. Zahtevanih polj se NE SME izpeljevati iz manjkajočih podatkov. Laboratorijski profil MORA biti označen z LAB; NE SME se uporabljati za odobritev delovanja vgrajene priključitve. Obratovalni profil MORA biti označen s SITE in vključevati opredeljene zapise o odobritvi. Sam sklic na odobritev v obliki niza ne dokazuje odobritve.

**FCC-003 — Units and boundary.** PCS MORA razlagati zgornje meje kot nenegativna cela števila W na poimenovani PoC, s pozitivnim predznakom za odjem. Komunikacijski prehod MORA druge enote pretvoriti natančno ali zavrniti vrednost, ki je ni mogoče predstaviti ali je dvoumna. MVA, tok in delovne moči se NE SMEJO obravnavati kot zamenljivi. Vsa časovna polja v ukazih MORAJO biti cela števila milisekund unixovega časa UTC; interval vključuje svoj začetek in izključuje svoj konec. Časovniki trajanja MORAJO uporabljati monotono časovno osnovo.

4.1 Naslednja semantična preverjanja dopolnjujejo shemo JSON. `fallback_w` MORA biti ≤ `max_import_w`. `margin_w` MORA biti ≤ `fallback_w`. Prijavljena največja negotovost MORA biti ≤ `margin_w`. Merilni interval MORA biti ≤ časovnima proračunoma zaznavanja in odziva. Obdobje vrednotenja ter največji starosti meritev in stanja brezhibnosti operaterja MORAJO biti ≤ proračunu zaznavanja. Največja napaka ure in napaka časovne poravnave MORATA biti manjši od merilnega intervala; ocenjevalec ju MORA upoštevati pri razreševanju mejnih vzorcev. Proračun zaznavanja MORA biti ≤ skupnemu proračunu odziva. Absolutni strop prehoda MORA biti ≤ `max_import_w` in ≥ `fallback_w`. Identifikator pooblastila in epoha MORATA ustrezati profilu, prevzetemu v obratovanje. Profil SITE MORA določiti sklice na dokumente za dovoljeni prehod, merilno metodo, izvedljivost nadomestnega omejevanja, usklajevanje zaščite in obseg neodvisnega ocenjevanja. Če kateri od teh pogojev ni razrešen, prožno obratovanje MORA ostati onemogočeno.

4.2 Profili določajo vrednosti za posamezen preskus ali lokacijo. Splošnih mejnih vrednosti odzivnega časa ali prekoračitev za S1 ni. Priložene vrednosti LAB-S1-01 so sintetične in se NE SMEJO obravnavati kot zahteve omrežnih pravil.

## 5 Pogodba o dovolilu, ki ga izda operater

**FCC-004 — Authority.** PCS MORA sprejeti dovolilo samo prek pooblastila in preslikave priključka, prevzetih v obratovanje v njegovem profilu. Prenosni adapter MORA zagotoviti neodvisno utemeljen rezultat potrjevanja izvora. Polja JSON so identifikatorji, ne overjanje pristnosti. Dobavitelj MORA dokumentirati vzpostavitev zaupanja, življenjski cikel varnosti, kakovost ure in zaznavanje izgube za dejanski vmesnik.

**FCC-005 — Valid command.** Kanonični ukaz MORA izpolnjevati command.schema.json; ustrezati priključku, pooblastilu in epohi profila; imeti zaporedno številko, večjo od shranjene najvišje sprejete vrednosti; imeti from < until; imeti until > trenutni UTC; imeti trajanje ≤ `max_allowance_ms`; in imeti F ≤ cap ≤ M. PCS MORA zavrniti ukaz, ki ne zadosti kateremu koli preverjanju, in zabeležiti razlog. Noben neveljaven ukaz se NE SME uporabiti za sprostitev obstoječe omejitve. Sprememba profila ali sprememba epohe pooblastila MORA uporabiti posebej odobren postopek prevzema v obratovanje, medtem ko je prožno obratovanje onemogočeno; ukaz ne more zahtevati ponastavitve epohe.

**FCC-006 — Atomic replacement.** Sprejem MORA trajno zapisati najvišjo vrednost zaporedne številke, preden se ukaz uporabi za prožno obratovanje. Sprejem MORA nadomestiti celotno prejšnje dovolilo; ni združevanja, čakalne vrste ali implicitnega nadaljevanja. Ukaz, ki se začne v prihodnosti, takoj odstrani prejšnje prožno dovoljenje; lokacija uporablja F, dokler se novi interval ne začne. Izdajatelji MORAJO upoštevati to pravilo nadomeščanja. Zavrnitev MORA pustiti prejšnje sprejeto dovolilo nespremenjeno, ob upoštevanju njegovega izteka in pravil za okvare.

**FCC-007 — Time validity.** Ob točnem začetku veljavnega intervala dovolilo postane upravičeno do uporabe; ob točnem koncu preneha biti upravičeno. Manjkajoče, neveljavno, pretečeno ali še ne aktivno dovoljenje NE SME pomeniti dostopa do M. PCS MORA onemogočiti prožno uporabo, kadar je kakovost ure neveljavna, in NE SME obnoviti nadomeščenega dovoljenja po popravku časa. Ponovni zagon MORA ohraniti sprejeti prag zaporednih številk, vendar MORA zavreči staro dovolilo in zahtevati nov ukaz ter ponovno aktivacijo. Če praga zaporednih številk ni mogoče vzpostaviti, PCS MORA onemogočiti prožno uporabo, dokler se ne konča nov pooblaščeni postopek prevzema v obratovanje.

## 6 Obratovalno delovanje

**FCC-008 — Readiness.** PCS MORA spremljati in izpostaviti naslednje logične odločitve: profil, prevzet v obratovanje, in trajno stanje zaporednih številk veljavna; pot do operaterja brezhibna; ura brezhibna; meritev PoC brezhibna; razpoložljivost aktuatorjev zadostna; neodvisna varovalna funkcija pripravljena, kadar je zahtevana; izključno lastništvo krmiljenja veljavno; vzdržno nadomestno omejevanje izvedljivo. Vsaka odločitev MORA imeti dokumentiran vir in obdobje veljavnosti. Manjkajoča, zastarela ali negotova zahtevana odločitev se MORA obravnavati kot neresnična. Zahtevane posodobitve stanja brezhibnosti meritev in poti do operaterja MORAJO biti v mejah starosti iz profila. PCS MORA vrednotiti zahtevano pripravljenost in veljavno omejitev vsaj enkrat v vsakem prijavljenem obdobju vrednotenja, vključno z mejo prijavljenega razporeda v okviru njegove časovne tolerance. Točnost ure in časa meritve mora biti ocenjena glede na prijavljene meje. Zahtevana varovalna funkcija ni neodvisna zgolj zato, ker teče drugi proces.

**FCC-009 — Startup and arming.** Zagon in ponovni zagon MORATA začeti v deaktiviranem stanju, brez aktivnega dovolila. Izrecna lokalna pooblaščena ponovna aktivacija MORA biti sprejeta samo, če so vse zahtevane odločitve o pripravljenosti resnične in je bilo od zagona ali zadnje okvare sprejeto veljavno, nepretečeno dovolilo. Ponovna aktivacija sama po sebi NE SME povečati zgornje meje. Zavrnjena ponovna aktivacija NE SME spremeniti obstoječega aktiviranega stanja. PCS MORA izvajati samo kombinacije načina in omejitve iz preglednice 1.

**FCC-010 — Limit selection.** Kadar so vse odločitve o pripravljenosti resnične in je PCS aktiviran, MORA biti L enak veljavni zgornji meji dovolila znotraj njegovega intervala veljavnosti; sicer MORA biti L enak F. Če je zahtevana zaščitna zahteva, logični strop ostane F, vendar ta izhod ne vzpostavi električnega stanja. PCS MORA preprečiti, da bi zahteva optimizacije, nadzornega sistema ali vira povečala L. Notranji cilj MORA upoštevati nastavljeno rezervo in prijavljene obratovalne omejitve; cilj ni dokaz skladnosti.

**FCC-011 — Fault handling.** Izguba katere koli zahtevane odločitve o pripravljenosti MORA deaktivirati PCS in zavreči trenutno dovolilo, preden lahko podeli nadaljnje prožne pravice. PCS MORA zahtevati posebej ocenjen zaščitni odziv, če konfiguracija/veljavnost zaporednih številk, meritev, zmožnost aktuatorjev, varovalna funkcija, lastništvo krmiljenja ali vzdržno nadomestno omejevanje ni na voljo. Kadar je neresnična samo pripravljenost povezave ali ure in veljajo vsi predpogoji za nadomestno omejevanje, MORA PCS zahtevati nadomestno omejevanje. Zaznavanje izgube MORA izpolnjevati proračun zaznavanja iz profila. Neodvisni fizični odziv MORA izpolnjevati celotni proračun odziva, merjen od nastopa okvare, določenega s preskusom, ne zgolj od alarma krmilnika.

**FCC-012 — Recovery.** Obnovitev komunikacije, časovne sinhronizacije ali drugega predpogoja NE SME obnoviti zavrženega dovolila ali samodejno ponovno aktivirati sistema. PCS MORA po vrnitvi pripravljenosti zahtevati nov veljaven ukaz in izrecno pooblaščeno ponovno aktivacijo. Najvišja vrednost zaporednih številk MORA preživeti okvaro. PCS MORA zavračati ukaze, dokler je katera koli odločitev o pripravljenosti neresnična. Običajni iztek dovolila brez okvare ne deaktivira PCS; pozneje sprejeta veljavna dovolila lahko postanejo upravičena, dokler PCS ostaja aktiviran.

**FCC-013 — Ownership and handover.** Ocenjena inštalacija MORA zagotoviti, da lahko samo pooblaščena krmilna pot podeli ali ohrani prožno obratovanje. Prenos krmiljenja, načrtovano vzdrževanje in zaustavitev MORAJO deaktivirati ali prenesti na preverjeno omejeno izvršilno pot, preden se pooblastilo sprosti; prejemnik in njegova veljavna omejitev MORATA biti preverjena. Zakasnjena dejanja prejšnjega lastnika NE SMEJO povečati sprejete omejitve. Inštalacija MORA oceniti skupne odvisnosti in dejanski odziv končnih elementov.

**Preglednica 1 — Urejena izbira načina ob vsakem vrednotenju.** Vrednoti od zgoraj navzdol. Strožja zaščitna funkcija ostaja merodajna ne glede na te načine. Fiksni F je logični strop, tudi če fizično izvrševanje ni na voljo.

| Pogoj | Način | L | Aktiviran / dovolilo |
|---|---|---|---|
| Pripravljenost konfiguracije/zaporednih številk, meritev, aktuatorjev, varovalne funkcije, lastništva ali nadomestnega omejevanja neresnična | PROTECTIVE_REQUESTED | F | Neresnično / izbrisano |
| Sicer povezava ali ura neresnična | FALLBACK | F | Neresnično / izbrisano |
| Vse pripravljeno; ni aktiviran | INHIBITED | F | Neresnično / ohranjeno samo, če je novo sprejeto |
| Vse pripravljeno; aktiviran; dovolilo aktivno | ENFORCING | Zgornja meja dovolila | Resnično / ohranjeno |
| Vse pripravljeno; aktiviran; ni aktivnega dovolila | FALLBACK | F | Resnično / ohranjeno do izteka |

6.1 V enem samem trenutku vrednotenja uporabi najprej ponovni zagon; nato pripravljenost in iztek; nato preverjanje ukaza in atomarno nadomestitev; nato pooblaščeno ponovno aktivacijo; nato izbiro načina in L. Okvara v tem trenutku ima prednost pred ukazom ali ponovno aktivacijo. Pripravljenost se vrednoti, preden se omogoči kakršno koli fizično prožno breme. Logični referenčni model uporablja potrjene odločitve o pripravljenosti in sintetične časovne žige; ne izvaja dejanskega komunikacijskega prehoda, nadzorne ure ali zaščitnega aktuatorja.

## 7 Fizična zmogljivost in vzdržen sprejem

**FCC-014 — Admission case.** Pred omogočitvijo prožnega obratovanja MORA inštalacija dokazati izvedljiv omejen odziv za dogovorjeno trajanje in najslabše ocenjene pogoje, z dejanskimi krmiljenimi viri, uporabno energijo, močjo, odzivom in rezervami. Primer nadomestnega omejevanja MORA opredeliti vzdržno končno stanje po izčrpanju končnega hranilnika. Neznana ali nezadostna zmogljivost MORA onemogočiti prožno obratovanje. Sama nazivna moč s tablice ali napoved optimizacije NE SMETA veljati za dokaz zmogljivosti.

**FCC-015 — Measured response.** PCS in njegove ocenjene zunanje funkcije MORAJO doseči neodvisno vzpostavljeno električno ovojnico iz GP-FCC-02. Celotni odzivni čas vključuje zaznavanje okvare, komunikacijo, krmiljenje, premik aktuatorja in umiritev. Profil MORA določiti referenčni dogodek, proračun zaznavanja, popoln proračun odziva in dovoljeno ovojnico prehoda. Vsako znižanje omejitve se MORA obravnavati neodvisno; poznejše znižanje NE SME podaljšati roka prejšnjega odziva. Pooblaščeno povečanje lahko nadomesti samo ustrezno prejšnjo obveznost, ko novo dovoljenje dejansko postane veljavno. Če nobeno prehodno dovolilo ni izrecno sprejeto (`transition_allowed=false`), se nobeno ne predpostavlja.

**FCC-016 — Measurement assurance.** Lokacija MORA zagotoviti neodvisno referenčno meritev za preverjanje v PoC. Merilno območje, predznak, razmerja CT/VT, negotovost, časovna poravnava, interval, kakovost in ravnanje z manjkajočimi podatki MORAJO biti preverjeni. Potrditev, zahtevana moč vira in izračunana moč hranilnika NE SMEJO nadomestiti izmerjenega odjema v PoC. Ne sme se predpostavljati, da je instrument točen zgolj zato, ker se dva programska procesa ujemata.

**FCC-017 — Final action.** Inštalacija MORA preveriti celoten omejen odziv, vključno z delnim ali neuspelim delovanjem aktuatorjev, izgubo izvajanja krmilnika ali krmilnega napajanja, izgubo zahtevane meritve in ustreznimi skupnimi odvisnostmi. Zaščitna zahteva ali alarm se NE SME obravnavati kot dosežena električna skladnost. Zaščitna zasnova MORA upoštevati veljavne zahteve glede varnosti osebja, električne zaščite in kritičnih bremen. Če jih ni mogoče uskladiti, inštalacija ni upravičena do tega profila.

**FCC-018 — Restoration and service quality.** PCS MORA med obnovitvijo in ponovnim polnjenjem upoštevati trenutno veljavno omejitev. Profil MORA navesti dovoljeno hitrost obnovitve in posebej ocenjeno politiko obnovitve. Ukazano povečanje notranjega ciljne moči NE SME preseči največjega naklona povrnitve iz profila; lokacija z drugačno zahtevano metodo povrnitve mora dokumentirati odobreno medsebojno delovanje in ostati znotraj te meje. Inštalacija MORA ločeno od skladnosti z električno omejitvijo beležiti uporabno dodatno zmogljivost, trajanje omejitve, razpoložljivost, energijsko rezervo in prekinitve odjemalcev; izjava o skladnosti S1 ne implicira nobene najmanjše uporabne zmogljivosti.

## 8 Dokazi in odločitve

**FCC-019 — Event records.** PCS MORA hraniti ali izvoziti časovno poravnan zapis identitete profila in konfiguracije, prejetega dovolila in rezultata potrjevanja, prehodov pripravljenosti, veljavne omejitve, načina delovanja, ukaznih dejanj, končne povratne informacije, vzorcev merilnika in kakovosti podatkov. Izvorni in izpeljani podatki MORAJO biti razločljivi. Neodvisne preskusne meritve MORAJO biti ločene od meritev, ki jih sporoča krmilnik.

**FCC-020 — Coverage and uncertainty.** Ocenjevalec MORA uporabiti pravila opazovanja iz GP-FCC-02. Manjkajoči, zastareli, neporavnani ali negotovi podatki NE SMEJO utemeljiti skladnosti. Opažena kršitev MORA ostati vidna, tudi če so drugi intervali nepreverjeni. Povprečenje meritev NE SME prikriti kršitev znotraj okna opazovanja, določenega v profilu.

**FCC-021 — Evidence integrity and availability.** Dokazi MORAJO biti povezani s točno preskušeno izvedbo, konfiguracijo, vzbujanjem, instrumentom in časovno osnovo. Ocenjevalec MORA zabeležiti kontrolne vsote in hrambo izvoženih zapisov. Okvara beleženja MORA biti prijavljena in NE SME onemogočiti zahtevanega izvrševanja. Z izgubo zahtevanih dokazov se ravna po dogovorjeni obratovalni politiki; kontrolna vsota ne dokazuje fizične resnice.

**FCC-022 — Separate verdicts.** Zapis rezultata MORA biti skladen z result.schema.json in razlikovati preskusno presojo, opaženo električno stanje, zmogljivost, način delovanja in kakovost dokazov. Negativni preskus lahko uspe, ker je bila okvara pravilno zavrnjena ali obravnavana, tudi če je opaženo električno stanje NON_COMPLIANT. Nobena trditev o preskusu se NE SME opirati na neizveden ali blokiran preskus.

## 9 Ocenjevanje in življenjski cikel

**FCC-023 — Claim scope.** Dobavitelj MORA prijaviti podprto izdajo in profil, preskušeno strojno opremo/programsko opremo/konfiguracijo, vmesnik, mejo inštalacije, izključitve in dokaze. Rezultat logičnega preskusa skladnosti ni fizično tipsko ocenjevanje, prevzem lokacije ali zakonsko določeno potrdilo. Navedba MORA določiti, katera raven ocenjevanja iz GP-FCC-02 je zaključena.

**FCC-024 — Changes.** Dobavitelj in lastnik lokacije MORATA vzdrževati razvrstitev sprememb: A, parameter znotraj že ocenjenega območja z dokumentirano validacijo; B, sprememba delovanja/programske opreme, ki zahteva regresijo in prizadete fizične preskuse; C, sprememba lokacije ali vira/topologije, ki zahteva pregled inštalacije in prizadete preskuse prevzema v obratovanje; D, sprememba obsega ocenjevanja, ki zahteva odločitev neodvisnega organa. Nerazvrščene spremembe MORAJO začasno ustaviti prožno omogočitev ali prizadeto navedbo do pregleda. Operater in kateri koli certifikator ohranita svojo pristojnost za odobritev sprememb.

**FCC-025 — Operational responsibility.** Imetnik priključka MORA ohraniti odgovornost za priključitev in sprejeti obratovalni načrt lokacije. Dobavitelj MORA zagotoviti dokumentirane postopke za prevzem v obratovanje, periodično preverjanje, poročanje o incidentih, podporo in obnovitev konfiguracije. Veljavni operater in neodvisni ocenjevalni organ MORATA sama določiti svoj sprejem in priznavanje. Odobritev lokacije je zunaj pristojnosti avtorja.

## 10 Uvedba in razširitev

10.1 Izvedbe lahko uporabljajo druge notranje predstavitve in vmesnike, če ponovijo semantiko S1 in zagotovijo zahtevane dokaze. S1 ne določa komunikacijskega protokola, ravni celovitosti varnosti, nazivnih vrednosti opreme ali certifikacijske oznake. Dejanski profil telekrmiljenja in njegovo varnostno oceno obravnava postopek odobritve lokacije. Za izvedbo kanoničnih zapisov ni potrebna nobena lastniška storitev GridPass.

10.2 Prihodnji profil za razporejena večintervalna dovolila, dvosmerno moč, omejitve več PoC ali dinamično nadomestno omejevanje mora opredeliti lastno shemo, semantiko in preskuse. Ne sme se predstavljati kot S1 pod nespremenjeno različico.

## 11 Izjava o skladnosti

Izvedba MORA navesti, katere veljavne zahteve FCC so bile ocenjene. Izjava o skladnosti MORA navesti vsako zahtevo in rezultat njenega preskusa ali pregleda, vključno z izključitvami in ovirami, ter opredeliti točen profil in mejo ocenjevanja. Samo popolno veljavno ocenjevanje lahko podpre trditev o skladnosti za ta obseg. Javni osnutek, potrjevanje sheme ali uspešen nabor preskusov referenčnega oraklja se NE SME opisovati kot potrdilo o izdelku ali dovoljenje za priključitev.

## Informativna bibliografija

Ti viri so vplivali na ločevanje zahtev, podatkovnih modelov in preverjanja. Niso povzeti v celoti, njihove avtorske pravice pa ostajajo pri njihovih lastnikih. Ne zatrjuje se skladnost s kakršnim koli EN po posameznih točkah.

- ENA EREC G100 Issue 2 Amendment 2 (april 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification in https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Direktiva (EU) 2024/1711, sprememba z vstavitvijo člena 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18. novembra 2026), official public scope (samo severnoameriški sklic): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 in RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ in https://www.rfc-editor.org/info/rfc8174/
