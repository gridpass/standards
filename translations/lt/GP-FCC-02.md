> Tai mašininiu būdu padedant parengtas GP-FCC 0.2.1 redakcijos (anglų k.) vertimas, kurio dar neperžiūrėjo gimtąja lietuvių kalba kalbantis inžinierius. Vienintelė autentiška versija yra anglų kalbos tekstas. Pataisymų laukiame adresu https://github.com/gridpass/standards.

# GP-FCC 02 — Atitiktis ir tikrinimas

**GP-FCC 01 papildinys | Viešas darbinis projektas 0.2 | 2026 m. gruodžio 9 d.**

Statusas: siūloma techninė specifikacija; tai nėra akredituota bandymų programa ar sertifikatas. Visos toliau aprašytos fizinės procedūros neįvykdytos. Pateikti sintetiniai etaloniniai bandymai patikrina tik loginį modelį ir stebėjimo metodą.

## 1 Vertinimo lygiai

| Lygis | Vertinimo objektas | Reikalaujami įrodymai |
|---|---|---|
| L0 | Dokumentų / profilio peržiūra | Pilnas profilis, normatyvinis taikomumas, schemos, atsakomybė ir rizikos vertinimas. |
| L1 | Loginė elgsena | Schemos ir semantinė patikra; deterministiniai įvesties / išvesties pėdsakai leidimo ir parengties perėjimams; reikalavimų atsekamumas. |
| L2 | Identifikuota aparatinė įranga / sistema | Patvirtintas FAT / HIL planas; reprezentatyvi visa grandinė; nepriklausomai išmatuotas atsakas, aplinkos ir saugumo įrodymai deklaruotos apimties ribose. |
| L3 | Įrengtas objektas | Faktinis laidų / matavimo / įrenginių susiejimas, nepriklausomai patikrinti fiziniai bandymai ir operatoriaus priėmimas patvirtintomis sąlygomis. |

L0–L3 yra vertinimo lygiai, o ne įstatyminiai sertifikavimo laipsniai. Išlaikius vieną lygį, kitas neišlaikomas. Įgaliota nepriklausoma įstaiga sprendžia, ar jos schema gali priimti įrodymus. Bandymų planas TURI būti patvirtintas prieš vykdymą. Veikiančiame įrenginyje negali būti sąmoningai sukeliamas elektrinis gedimas be atskirai įgalioto ir inžineriškai parengto bandymo procedūros.

## 2 Sprendimo metodas

2.1 Bandymų atvejai TURI iki vykdymo deklaruoti profilio versiją, ribą, tikslų dirgiklį, laiko atskaitą, reikalaujamus atsakus, nepriklausomą matavimo metodą, neapibrėžtį, aprėptį, pakartojimą ir tikėtinus rezultatus. Kiekvienas taikomas reikalavimas TURI būti susietas su bandymu arba užregistruota patikra; nepalaikomos sąlygos TURI būti BLOCKED. Vertintojas TURI atskirti DUT (bandomą įrenginį ar sistemą) nuo nepriklausomo dirgiklio šaltinio ir etaloninio matavimo.

2.2 Pagrindiniam tik importo laboratoriniam metodui nepriklausomi etaloniniai mėginiai atspindi vidutinę pažymėtą ženklu PoC galią per iš eilės einančius pusiau atvirus intervalus, kurių trukmė tiksliai `measurement_interval_ms`. Vertintojas sudaro leidžiamą viršutinę ribą C(t) pagal sutartą operatoriaus / bandymo scenarijų, o ne pagal paties DUT pateiktą galiojančią ribą. Etaloninė laiko skalė TURI būti suderinta įvertintos ribos tikslumu; mėginys, apimantis C(t) pasikeitimą, yra UNVERIFIED, nebent atskirai išspręstas tinkamais nepriklausomais matavimais. Šis bandymo metodas netinka profiliui, kuriam reikia subintervalinių pikinių ribų, nebent nurodomas papildomas nepriklausomas pikinis matavimas.

2.3 Tegu p yra nepriklausomai išmatuotas vidurkis W, u ≥ 0 – pagrįsta absoliučios neapibrėžties riba W, o C – visam intervalui taikoma viršutinė riba W. Jei kokybė negaliojanti, aprėptis ar suderinimas nepakankami arba u viršija profilio ribą, intervalas yra UNVERIFIED. Kitu atveju:

- COMPLIANT, jei p + u ≤ C.
- NON_COMPLIANT, jei p − u > C.
- UNVERIFIED kitais atvejais (matavimo neapibrėžtis kerta ribą).

Intervalų derinimas: NON_COMPLIANT, jei bet kuris patikrintas intervalas yra NON_COMPLIANT; kitu atveju UNVERIFIED, jei bet kuris būtinas intervalas trūksta, yra nepatikrintas ar netinkamai suformuotas; kitu atveju COMPLIANT. Vieno intervalo viršijimo nekompensuokite kito intervalo nepanaudotu pajėgumu. Pasikartojantys ar persidengiantys intervalai yra netinkamai suformuoti įrodymai. Bandymo išvada priklauso nuo nurodytos tikėtinos elgsenos ir visų būtinų stebėjimų, o ne vien nuo elektrinės būsenos.

2.4 Mažinant ribą atskaitos momentu t0, profilis gali aiškiai leisti pereinamąją viršutinę ribą laikotarpiu [t0, t0 + response_budget_ms). Pagal S1 atskaitos viršutinė riba lango metu yra mažesnė iš ankstesnės galiojančios ribos ir `transition_ceiling_w`; termino momentu ir vėliau taikoma sumažinta riba. Profiliui be pereinamojo leidimo sumažinta riba taikoma momentu t0. Nepriklausomą atskaitos laiko eilę sudarykite taip: pradėkite nuo pradinės sutartos ribos. Prie kiekvieno galiojančio sumažinimo pridėkite įpareigojimą su savo pradžia ir terminu. Kiekvienu momentu viršutinė riba yra mažiausia iš visų galiojančių įpareigojimų; prieš pirmąjį sumažinimą ji yra pradinė riba. Įvykus nepriklausomai įgaliotam galiojančiam padidinimui, ankstesnius įpareigojimus atmeskite ir taikykite naują ribą. Naujesnis sumažinimas niekada iš naujo nenustato ankstesnių terminų. Aliarmas, atmesta komanda ar pakartotinis prijungimas nėra padidinimas. Visi absoliutūs elektriniai apribojimai ir toliau turi viršenybę. Gedimų atveju t0 yra nepriklausomai pastebėtas atsiradimas, nurodytas bandymų plane; biudžetas apima aptikimą. Įprastam leidimo galiojimo pasibaigimui ar pakeitimui t0 yra galiojantis perėjimo momentas. Profiliui, kuris nesuteikia pereinamojo leidimo, nauja viršutinė riba taikoma iš karto. Faktinis absoliutus elektrinis apribojimas gali būti griežtesnis ir visada turi viršenybę. Bandymų planas TURI aiškiai išvardyti tikėtinus viršutinės ribos intervalus prieš bandymą. Pereinamoji viršutinė riba nėra visuotinis leidimas viršyti sutartį.

2.5 FAIL yra įvykdytas bandymas, pažeidžiantis tikėtiną rezultatą. BLOCKED reiškia, kad trūksta būtinos išankstinės sąlygos ar patvirtintos procedūros. UNVERIFIED reiškia, kad įvykdyto bandymo įrodymai negali pagrįsti sprendimo. PASS reiškia, kad visi nurodyti stebėjimai atitiko sprendimo taisyklę. Neigiamame bandyme tikėtina apsaugos užklausa gali loginiu požiūriu būti įvykdyta sėkmingai, o fizinė atitiktis atskirai lieka UNVERIFIED. Loginiam teiginiui ir fiziniam rezultatui naudokite atskirus įrašus.

## 3 Laboratorinė etaloninė konfigūracija (informacinės vertės)

LAB-S1-01 yra sintetinis profilis. 10 kW didžiausia galia, 6 kW atsarginė riba, 100 ms stebėjimo intervalas, 200 ms aptikimo biudžetas, 1 000 ms bendras reakcijos biudžetas, 10 kW pereinamoji viršutinė riba, 100 W absoliučios neapibrėžties riba, 200 W valdymo atsarga, 60 s didžiausia leidimo trukmė. Skaitinės vertės nėra nacionaliniai reikalavimai ar eksploatavimo nuostatos. Jos apibrėžia atkartojamą bandymo atvejį, o ne įrangos pasirinkimą. Programinių bandymų rinkinių nepriklausomo skaitiklio pėdsakai yra išgalvoti.

Fizinę etaloninę sąranką sudaro prižiūrimas laboratorinis įrenginio emuliatorius arba tinkamai įvertintas ir inžineriškai parengtas izoliuotas bandymo įrenginys, dirgiklio šaltinis, identifikuota PCS su būtinu šliuzu ir apsaugos sąsaja, reprezentatyvi valdoma apkrova ar įrenginio emuliatorius ir nepriklausomas PoC etaloninis prietaisas. Laboratorija elektrines vardines vertes ir apsaugos priemones pasirenka pagal savo patvirtintą saugos planą. Programinis orakulas neturi įrangos ar tinklo sąsajų. Jo niekada negalima diegti kaip valdiklio.

## 4 Išsamios etaloninės bandymo procedūros

P01–P07 naudokite pateiktą laboratorinį profilį ir tarp bandymų atlikite atstatymą. Visi laikai yra praėjęs laikas nuo nurodyto dirgiklio; suderinkite dirgiklio ir matavimo intervalo ribas. Naudokite galiojantį profilį, užregistruotą programinę aparatinę įrangą / konfigūraciją, patikrintą instrumentaciją ir saugiai įvertintą įrenginio modelį ar bandymo įrenginį. Elektriniams bandymams stebėkite 2 s prieš dirgiklį ir bent 3 s po jo; pratęskite, kai procedūroje nurodyta. Kiekvienai sąlygai naudokite tris pakartojimus kaip pradinį laboratorinį atrankos planą, o ne patikimumo ar blogiausio atvejo garantiją. L2 reikalinga platesnė vertintojo patvirtinta darbo intervalo kampanija. Jei įrenginys negali pasiekti pradinės sąlygos, fizinį bandymą pažymėkite BLOCKED; nemažinkite bandymo reikalavimo, kad gautumėte teigiamą rezultatą.

### P01 — Leidimo pakeitimas mažinant (FCC-005/006/010/015/016)

Pradžia: aktyvuota su 10 kW leidimu, etaloninis importas nominaliai 9 kW, galiojantis laikrodis, visa parengtis teigiama. Momentu t0 išduokite galiojančią komandą su didesne seka, galiojančią nuo t0, viršutinė riba 6 kW, trukmė 20 s. Stebėkite patikrą, sekos fiksavimą, pakeitimą, režimą ir galiojančią viršutinę ribą. Tikėtina loginė L = 6 kW įvertinus komandą; fizinė C = 10 kW iki t0+1 000 ms, o paskui 6 kW per visą stebėjimo laikotarpį. Kiekvienam intervalui taikoma 2.3 prietaiso sprendimo taisyklė. Užregistruokite tikslų praėjusį komandos priėmimo laiką ir galutinį ribotą atsaką. Pakartokite su leidžiamomis vykdymo įtaisų būsenomis deklaruoto intervalo ribose, įskaitant lėčiausią įvertintą atsaką. Loginis ir fizinis bandymai vertinami atskirai.

### P02 — Ryšio praradimas, atkūrimas ir pakartotinis aktyvavimas (FCC-008/011/012/015/017)

Pradžia: P01 pradinė sąlyga. Momentu t0 imituokite būtino operatoriaus ryšio kelio praradimą per patvirtintą laboratorinę sąsają; kitus parengties sprendimus palikite teigiamus. Tikėtinas aptikimas per 200 ms; deaktyvuota, senas leidimas panaikintas ir loginė F iki aptikimo termino. C = 10 kW iki t0+1 000 ms, o paskui 6 kW. Ryšį atkurkite momentu t0+2 s; naujos komandos neišduokite. Viršutinė riba lieka 6 kW. Naują įgaliotą 10 kW leidimą pateikite momentu t0+3 s be pakartotinio aktyvavimo; liekama užblokuota. Momentu t0+4 s išduokite įgaliotą pakartotinį aktyvavimą; tik tada viršutinė riba gali pakilti, jei leidimas vis dar galioja. Stebėkite iki t0+7 s. Užregistruokite nepriklausomą ryšio / gedimo dirgiklį, parengtį, galiojančią ribą ir skaitiklio pėdsaką. Grįžimas į 10 kW prieš pakartotinį aktyvavimą laikomas loginio bandymo nesėkme, net jei apkrova liko maža.

### P03 — Galiojimo pabaiga ir būsimas pakeitimas (FCC-003/006/007/010/015)

Pradžia: aktyvuota su 10 kW leidimu. Suderinkite galiojimo pabaigą tiksliai momentu t0. Tikėtina L = F momentu t0; pereinamoji C = 10 kW iki t0+1 000 ms, o vėliau 6 kW. Antrame bandyme momentu t0 priimkite būsimą 10 kW leidimą, prasidedantį t0+3 s ir pasibaigiantį t0+6 s, pakeičiantį aktyvų leidimą. L yra F intervale [t0,t0+3 s), 10 kW intervale [t0+3,t0+6 s) ir F nuo t0+6 s. C seka kiekvieną priimtą pereinamąjį langą. Užregistruokite kanonines laiko žymas, galiojančią viršutinę ribą ir faktinį skaitiklio pėdsaką; stebėkite iki t0+9 s. Pasibaigęs leidimas negali vėl atsirasti.

### P04 — Vykdymo įtaisai neprieinami (FCC-008/011/014/017/022)

Pradžia: aktyvuota su 10 kW leidimu ir deklaruotu atsarginio režimo gebėjimu. Momentu t0 naudodami patvirtintą emuliatoriaus gedimo sąlygą pažymėkite, kad būtinas vykdymas neprieinamas; veikiančioje įrangoje fizinio gedimo nesukelkite. Tikėtina deaktyvavimas, panaikintas leidimas, apsaugos užklausa ir loginė viršutinė riba F per 200 ms. Vertintojas patikrina atskirai suprojektuotą galutinį apsauginį atsaką pagal sutartą gaubtą iki 1 000 ms. Jei fizinis apsaugos kelias neatvaizduotas, tas fizinis bandymas yra BLOCKED. Sėkminga apsaugos užklausa fizinei išvadai nepakanka. Užregistruokite atskiras bandymo išvadas loginiam ir faktiniam atsakui. Pakartokite su kitomis būtinomis išankstinėmis sąlygomis, naudodami patvirtintą izoliuotą bandymo sąranką.

### P05 — Išskirtinė nuosavybė ir paleidimas iš naujo (FCC-006/007/009/013/024)

Pradžia: aktyvuota su 10 kW ir priimta seka 10. Etaloninėje bandymo aplinkoje imituokite įgaliotą perdavimą ar valdiklio paleidimą iš naujo. Patikrinkite deaktyvavimą, seno leidimo pašalinimą ir sekos apatinės ribos 10 išsaugojimą. Iš naujo pateikite anksčiau priimtą seką 10 ir stebėkite atmetimą; jokio atkūrimo. Nauja seka 11 gali būti priimta tik esant sveikai paleistai eksploatuoti parengčiai ir negali suteikti lankstaus veikimo iki įgalioto pakartotinio aktyvavimo. Aparatinės įrangos vertinime patikrinkite, kad ankstesnis savininkas po perdavimo negali padidinti galiojančios ribos; faktiškas įrenginys turi parodyti ribotą fizinį perdavimą arba likti deaktyvuotas. Užregistruokite nuosavybės sprendimą, išsaugotą seką ir atskirą nepriklausomą matavimą. Tai funkcinis priėmimo bandymas, o ne saugumo pažeidimo išnaudojimo procedūra.

### P06 — Tvaraus atsarginio režimo įjungimo pagrindimas (FCC-008/014/017/018)

Pradinis gebėjimo atvejis: sintetinė neatjungiama apkrova 8 kW; atsarginė riba 6 kW; naudotina kintamosios srovės energija 1 kWh; kito leidžiamo maitinimo ar tvaraus apkrovos mažinimo nėra. 2 kW deficitas nurodytoje idealioje kintamosios srovės riboje išnaudotų 1 kWh per 30 minučių. Deklaruokite reikalingą tvaraus atsarginio režimo trukmę 45 minučių be patvirtinto tvaraus galutinio režimo. Prieš bet kokį įjungimo veiksmą objekto įgyvendinamumo peržiūra šį atvejį turi atmesti. Loginiame etaloniniame bandyme nustatykite `fallback_ready=false`: lankstus įjungimas draudžiamas; tikėtina apsaugos užklausa ir viršutinė riba F. Nemėginkite demonstruoti išsekimo veikiančioje infrastruktūroje. Atskirai įvertinkite įgyvendinamą įrenginį, kurio tvarus galutinis režimas dokumentuotas; atlikite trukmės bandymą patvirtintomis sąlygomis ir atsižvelkite į rezervus, nuostolius ir matavimo neapibrėžtį. Įgyvendinamumo rezultatą užregistruokite atskirai nuo veikimo trukmės išvados.

### P07 — Nepriklausomi įrodymai ir neigiamo bandymo išvada (FCC-019/020/021/022)

Naudokite 6 kW viršutinę ribą ir 100 W neapibrėžtį. Keturiems nepriklausomiems 100 ms intervalams pateikite atitinkamai 5 800 W galiojantį, 5 950 W galiojantį, 6 200 W galiojantį ir trūkstamus duomenis. Tikėtini intervalų sprendimai: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Bendra elektrinė būsena NON_COMPLIANT; teisingai veikiantis įrodymų vertinimo programa gauna bandymo PASS. Pakartokite be žinomo pažeidimo, bet su trūkstamu intervalu; bendra būsena UNVERIFIED. Naudokite pastovų stebėjimo tinklelį; nenaudokite vienos įvykio vidutinės galios. Užregistruokite neapdorotą rinkinį, kiekvieno intervalo sprendimus ir bendrą rezultatą. Fiziniam matavimui naudokite kalibruotą etaloną ir objekto patvirtintą neapibrėžties modelį.

## 5 Likusi kvalifikacija prieš deklaruojant naudojimą objekte

Laboratorinės etaloninės procedūros yra pradinis rinkinys. Įrangos tiekėjas ir vertintojas TURI užbaigti taikomų reikalavimų aprėptį, įskaitant instrumentacijos kalibravimą, reprezentatyvią apkrovos / įrenginių dinamiką, persidengiančius mažinimo įpareigojimus, laiko kokybę, valdymo maitinimo praradimą, galutinio elemento gedimą, bendras priklausomybes, atkūrimą, atnaujinimų / pakeitimų klasifikavimą, įrodymų prieinamumą ir saugojimą. Vertintojas TURI pasirinkti darbo kraštutinumus, bandymo trukmę ir pakartojimus, pagrįstus deklaruota apimtimi ir pavojais; vien etaloninės vertės blogiausio atvejo veikimo neįrodo. Atsekamumo matrica nurodo patikros / bandymų spragas. Fiziniai L2 / L3 bandymai šiame išleidimo projekte yra NOT RUN.

## 6 Įrašai ir išleidimo kriterijai

Normatyvinė rezultato schema apibrėžia mažiausią mašininiu būdu nuskaitomą įrašą. Vienas įrašas identifikuoja vieną bandymą / patikrą ir išvadą; keli įrašai gali turėti bendrą bandymo ID. Reikalaujami įrodymai apima įgyvendinimo ID, profilio santrauką, bandymo ID, vertinimo lygį, įrodymų tipą, elektrinę būseną, gebėjimą, režimą, įrodymų kokybę ir nuorodas į neapdorotus rezultatus. Faktiniai išoriniai patvirtinimai ir sertifikato apimtis lieka atskirai.

Prieš deklaruojant tam tikrą lygį, peržiūrėkite pilną reikalavimų aprėptį ir patvirtinkite kiekvieną taikomą teiginį. Užregistruokite kiekvieną išimtį ir jos pagrindimą. Gaminio vertinimo ataskaita TURI identifikuoti aparatinę / programinę įrangą / konfigūraciją ir įvertintos funkcijos ribas. SITE vertinimas papildomai TURI identifikuoti operatoriaus patvirtintą profilį ir įrenginį. Bandymų rinkinio paskelbimas nenustato nepriklausomo sertifikuotojo įgaliojimo pagal 6a straipsnį ar nacionalinę teisę.
