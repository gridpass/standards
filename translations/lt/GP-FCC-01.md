> Tai mašininiu būdu padedant parengtas GP-FCC 0.2.1 redakcijos (anglų k.) vertimas, kurio dar neperžiūrėjo gimtąja lietuvių kalba kalbantis inžinierius. Vienintelė autentiška versija yra anglų kalbos tekstas. Pataisymų laukiame adresu https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (lankstaus prijungimo valdymas)

**Funkcinė ir atitikties specifikacija | Viešas darbinis projektas 0.2 | 2026 m. gruodžio 9 d.**

Statusas: siūloma GridPass techninė specifikacija. Tai nėra EN, nacionalinis tinklo kodeksas, pripažinta sertifikavimo schema, įrengimo patvirtinimas ar atitikties deklaracija. Šis dokumentas jokios įrangos nesertifikuoja. Paskelbta viešai techninei peržiūrai. Išorinė peržiūra dar neužbaigta. Normatyvinis tekstas yra 1–11 punktuose ir 2 punkte nurodytose schemose; pagrindimas ir pavyzdžiai yra informaciniai, jei aiškiai nenurodyta kitaip.

## 1 Taikymo sritis

1.1 Ši specifikacija apibrėžia stebimą vartotojo pusės galios reguliavimo sistemos (PCS) elgseną, kai ji viename deklaruotame prijungimo taške (PoC) užtikrina lanksčias aktyviosios galios importo ribas. Ji apibrėžia bendrą valdymo sutartį, objekto profilio duomenų modelį ir atitikties įrodymų metodą. PCS gali naudoti skirtingus vietinius valdiklius, apkrovos valdymo įtaisus ar kaupiklius, jeigu įvertinta sistema užtikrina reikalaujamą elgseną.

1.2 Pirmasis profilis **S1** palaiko pastovią atsarginę importo viršutinę ribą ir vieną terminuotą operatoriaus įgaliotą importo leidimą. Pagal šį profilį valdomas tik teigiamas grynasis aktyviosios galios importas. Naujas priimtas leidimas pakeičia ankstesnį leidimą nedalomai (atomiškai). Sudėtingesnius tvarkaraščius galima įgyvendinti būsimame profilyje; ši versija nepretenduoja į sąveikumą su jokiu konkrečiu ryšio protokolu.

1.3 S1 NETURI būti naudojamas kaip vienintelė valdymo funkcija, kai prijungimui reikia eksporto ribojimo, fazės srovės ar pilnutinės galios ribojimo, įtampos ar reaktyviosios galios reguliavimo, kelių nepriklausomai apribotų maitinimo įvadų arba avarinių ribų, mažesnių už deklaruotą atsarginę ribą. Tokie apribojimai TURI būti padengti atskirai priimtomis funkcijomis, o jų sąveika TURI būti įvertinta įrengimo metu. Nepriklausomos elektros ir personalo apsaugos yra už protokolo ribų ir lieka veiksmingos. Šis dokumentas nepaskirsto pajėgumo, neapibrėžia rinkos atsiskaitymo ir neleidžia eksploatuoti veikiančio įrenginio.

## 2 Normatyviniai dokumentai ir kalba

2.1 Prie šios redakcijos priklauso šie failai: GP-FCC-01.md (funkcinė elgsena); GP-FCC-02.md (bandymo ir vertinimo metodas); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Etaloninis profilis, bandymų vektoriai ir autonominis orakulas yra aiškinamosios įgyvendinimo priemonės, o ne normatyvinis valdiklio įgyvendinimas. Jei priemonės prieštarauja normatyviniams punktams ar schemoms, apie neatitikimą reikia pranešti; kol jis neišspręstas, jokia atitikties deklaracija negali remtis prieštaraujančia dalimi. Jei tekstas prieštarauja normatyvinei schemai, paveiktas teiginys blokuojamas, kol bus atlikta redakcinė korekcija.

2.2 TURI (SHALL) reiškia privalomą reikalavimą; NETURI (SHALL NOT) reiškia draudimą; REKOMENDUOJAMA (SHOULD) reiškia rekomendaciją, o nukrypimo priežastis turi būti užregistruota; GALI (MAY) reiškia leidžiama. Šie žodžiai turi normatyvinę galią tik tada, kai rašomi didžiosiomis raidėmis. Sunumeruoti reikalavimų ID žymi patikrinamus teiginius. Atitiktis deklaruojama pagal šią tikslią redakciją ir įvardytą profilį, o ne pagal nenurodytos versijos dokumentą ar prekės ženklą.

2.3 Informacinėje bibliografijoje nurodyti išoriniai šaltiniai padeda taikyti specifikaciją. Viršenybę turi taikoma teisė, operatoriaus prijungimo dokumentai ir jų privalomi saugos reikalavimai. Nesuderinamumas TURI blokuoti S1 įrengimo atitikties deklaraciją, kol jis neišspręstas; operatoriaus profilis negali tyliai panaikinti nekintamosios taisyklės.

## 3 Terminai ir dydžiai

| Terminas | Apibrėžtis |
|---|---|
| PoC | Vienas profilyje nurodytas elektrinis ribinis taškas, apimantis skaitiklį ir visus laidininkus jo įvertintos matavimo aprėpties ribose. |
| Importo galia P | Pažymėta ženklu aktyvioji galia PoC, teigiama į vartotojo objektą; neigiama reiškia eksportą. Vienetas: sveikasis skaičius W komandose. |
| F | Sutarta atsarginė viršutinė importo riba W. Ši riba nėra pažadas tiekti ar leidimas eksploatuoti kitą elektros įrangą. |
| M | Didžiausia sutartinė viršutinė importo riba W pagal S1; F ≤ M. |
| Leidimas | Patikrintas operatoriaus suformuotas viršutinės ribos dydis ir pusiau atviras UTC galiojimo intervalas [from, until). |
| Galiojanti riba L | Loginė viršutinė importo riba, apskaičiuojama pagal priimtą leidimą, parengtį ir veikimo režimą. |
| Valdymo tikslas | Vidinis vykdymo įtaisų valdymo tikslas. Jis gali būti griežtesnis už L, kad būtų atsižvelgta į neapibrėžtį ir dinamiką. |
| Pereinamasis langas | Aiškiai priimtas ribotas laikotarpis sumažintai viršutinei ribai pasiekti, niekada neleidžiantis viršyti atskirai taikomos absoliučios ribos. |
| Apsaugos užklausa | Užklausa atskirai įvertintai apsaugos funkcijai. Ji nėra įrodymas, kad įvyko elektrinis atskyrimas ar ribota importo būsena. |
| Parengtis | Patikrinta konfigūracija, matavimai, įrenginių gebėjimas, atsarginio režimo gebėjimas, valdymo nuosavybė, apsauginio bloko prieinamumas ir būtini įgaliojimo įvesties duomenys. |
| Bandymo išvada | PASS, FAIL, BLOCKED arba UNVERIFIED įvardytam teiginiui nurodytomis bandymo sąlygomis. |
| Elektrinė būsena | COMPLIANT, NON_COMPLIANT arba UNVERIFIED palyginti su nepriklausomai apibrėžtu elektriniu gaubtu. Nėra lygiavertė bandymo išvadai. |

## 4 Sistemos riba ir objekto profilis

**FCC-001 — Riba.** Įrangos tiekėjas TURI nurodyti PCS, šliuzą, matuojamą PoC, galutinius valdymo elementus, apsaugos sąsajas, programinę aparatinę įrangą, konfigūraciją ir išorines priklausomybes. Objekto profilis TURI nurodyti prijungimo turėtoją, operatorių ir privalomąjį prijungimo dokumentą. Įrangos tiekėjas TURI atskirai deklaruoti pagal 1.3 reikalaujamas atskirai įvertintas funkcijas.

**FCC-002 — Profilio patikra.** Profilis TURI atitikti profilio schemą ir 4.1 nurodytas semantines taisykles. Būtinų laukų NETURI būti išvedama iš nesančių duomenų. Laboratorinis profilis TURI būti pažymėtas LAB; jo NETURI būti naudojama įrengtam prijungimui leisti. Eksploatacinis profilis TURI būti pažymėtas SITE ir apimti identifikuotus patvirtinimo įrašus. Vien patvirtinimo nuorodos eilutė nerodo, kad patvirtinimas gautas.

**FCC-003 — Vienetai ir riba.** PCS TURI aiškinti viršutines ribas kaip neneigiamus sveikuosius skaičius W nurodytame PoC, teigiamu importo ženklu. Šliuzas TURI tiksliai konvertuoti kitus vienetus arba atmesti neatvaizduojamą ar dviprasmę vertę. MVA, srovė ir aktyvioji galia NETURI būti laikomos tarpusavyje pakeičiamomis. Visi komandų laiko laukai TURI būti sveikieji skaičiai, išreikšti UTC Unix milisekundėmis; intervalas apima pradžią ir neapima pabaigos. Trukmės laikmačiai TURI naudoti monotoninę laiko skalę.

4.1 Šie semantiniai patikrinimai papildo JSON schemą. `fallback_w` TURI būti ≤ `max_import_w`. `margin_w` TURI būti ≤ `fallback_w`. Deklaruota didžiausia neapibrėžtis TURI būti ≤ `margin_w`. Matavimo intervalas TURI būti ne ilgesnis už aptikimo ir reakcijos biudžetus. Vertinimo periodas ir didžiausias matavimo bei operatoriaus ryšio būklės duomenų amžius TURI būti ne didesni už aptikimo biudžetą. Didžiausia laikrodžio paklaida ir laiko suderinimo paklaida TURI būti mažesnės už matavimo intervalą; vertintojas TURI jas įvertinti, spręsdamas dėl ribinių mėginių. Aptikimo biudžetas TURI būti ne didesnis už bendrą reakcijos biudžetą. Pereinamojo režimo absoliuti viršutinė riba TURI būti ≤ `max_import_w` ir ≥ `fallback_w`. Įgaliojimo suteikėjo identifikatorius ir epocha TURI atitikti paleistą eksploatuoti profilį. SITE profilis TURI nurodyti dokumentų nuorodas dėl leidžiamo pereinamojo režimo, matavimo metodo, atsarginio režimo įgyvendinamumo, apsaugos koordinavimo ir nepriklausomo vertinimo apimties. Jei bet kuri iš šių sąlygų neišspręsta, lankstus veikimas TURI likti užblokuotas.

4.2 Profiliai nustato konkretaus bandymo ar objekto vertes. Visuotinių S1 reakcijos laiko ar nukrypimo ribų nėra. Pateiktos LAB-S1-01 vertės yra sintetinės ir NETURI būti laikomos tinklo kodekso reikalavimais.

## 5 Operatoriaus leidimo sutartis

**FCC-004 — Įgaliojimas.** PCS TURI priimti leidimą tik per įgaliojimo ir prijungimo susiejimą, paleistą eksploatuoti jos profilyje. Perdavimo adapteris TURI pateikti nepriklausomai pagrįstą kilmės patikros rezultatą. JSON laukai yra identifikatoriai, o ne autentifikavimas. Įrangos tiekėjas TURI dokumentuoti pasitikėjimo užmezgimą, saugumo gyvavimo ciklą, laikrodžio kokybę ir praradimo aptikimą faktinei sąsajai.

**FCC-005 — Galiojanti komanda.** Kanoninė komanda TURI atitikti command.schema.json; atitikti profilio prijungimą, įgaliojimo suteikėją ir epochą; turėti seką, didesnę už išsaugotą priimtą aukščiausiąją ribą; turėti from < until; turėti until, didesnį už esamą UTC laiką; turėti trukmę ≤ `max_allowance_ms`; ir turėti F ≤ viršutinė riba ≤ M. PCS TURI atmesti komandą, neatitinkančią bet kurio patikrinimo, ir užregistruoti priežastį. Jokia negaliojanti komanda NETURI sušvelninti esamos ribos. Profilio ar įgaliojimo epochos pakeitimui TURI būti taikomas atskirai įgaliotas paleidimo eksploatuoti procesas, kol lankstus veikimas užblokuotas; komanda negali prašyti epochos atstatymo.

**FCC-006 — Atominis pakeitimas.** Priėmimo metu TURI būti patvariai užfiksuota sekos aukščiausioji riba prieš lanksčiai naudojant komandą. Priėmimas TURI pakeisti visą ankstesnį leidimą; jokio sujungimo, eilės ar numanomo tęsimo nėra. Ateityje prasidedanti komanda iš karto panaikina ankstesnį lankstų leidimą; objektas naudoja F, kol prasidės naujas intervalas. Išdavėjai TURI atsižvelgti į šią pakeitimo taisyklę. Atmetimas TURI palikti ankstesnį priimtą leidimą nepakeistą, laikantis jo paties galiojimo pabaigos ir gedimo taisyklių.

**FCC-007 — Laiko galiojimas.** Tiksliai galiojančio intervalo pradžioje leidimas tampa tinkamu naudoti; tiksliai pabaigoje nustoja būti tinkamas. Trūkstamas, negaliojantis, pasibaigęs ar dar neįsigaliojęs leidimas NETURI reikšti prieigos prie M. PCS TURI užblokuoti lankstų naudojimą, kai laikrodžio kokybė negaliojanti, ir NETURI atkurti pakeisto leidimo po laiko pataisos. Paleidimas iš naujo TURI išsaugoti priimtą sekos apatinę ribą, bet TURI atmesti senąjį leidimą ir reikalauti naujos komandos bei pakartotinio aktyvavimo. Jei sekos apatinės ribos nustatyti negalima, PCS TURI blokuoti lankstų naudojimą, kol bus užbaigtas naujas įgaliotas paleidimo eksploatuoti procesas.

## 6 Veikimo elgsena

**FCC-008 — Parengtis.** PCS TURI stebėti ir pateikti šiuos loginius sprendimus: paleistas eksploatuoti profilis ir patvari sekos būsena galioja; operatoriaus ryšio kelias veikia; laikrodis veikia; PoC matavimas veikia; vykdymo įtaisų prieinamumas pakankamas; nepriklausomas apsauginis blokas parengtas, kai reikalaujama; išskirtinė valdymo nuosavybė galioja; tvarus atsarginis režimas įgyvendinamas. Kiekvienas sprendimas TURI turėti dokumentuotą šaltinį ir galiojimo laikotarpį. Trūkstamas, pasenęs ar neapibrėžtas būtinas sprendimas TURI būti laikomas klaidingu. Būtini matavimo ir operatoriaus ryšio būklės atnaujinimai TURI atitikti profilio amžiaus ribas. PCS TURI įvertinti būtiną parengtį ir galiojančią ribą bent kartą per kiekvieną deklaruotą vertinimo periodą, įskaitant deklaruotą tvarkaraščio ribą, laikantis jos laiko tolerancijos. Laikrodžio ir matavimo laiko tikslumas turi būti vertinamas pagal deklaruotas ribas. Reikalaujamas apsauginis blokas netampa nepriklausomu vien dėl to, kad veikia antras procesas.

**FCC-009 — Paleidimas ir aktyvavimas.** Paleidimas ir paleidimas iš naujo TURI prasidėti deaktyvuotu režimu, be aktyvaus leidimo. Aiškus vietinis įgaliotas pakartotinis aktyvavimas TURI būti priimamas tik jei visi būtini parengties sprendimai teigiami ir nuo paleidimo ar paskutinio gedimo buvo priimtas galiojantis, nepasibaigęs leidimas. Pakartotinis aktyvavimas pats savaime NETURI padidinti viršutinės ribos. Atmestas pakartotinis aktyvavimas NETURI keisti esamos aktyvavimo būsenos. PCS TURI įgyvendinti tik 1 lentelės režimo ir ribos derinius.

**FCC-010 — Ribos parinkimas.** Kai visi parengties sprendimai teigiami ir PCS aktyvuota, L TURI būti lygi dabartinio leidimo viršutinei ribai jo galiojimo intervale; kitu atveju L TURI būti lygi F. Jei reikalinga apsaugos užklausa, loginė viršutinė riba lieka F, bet elektrinės būsenos ta išvestis nenustato. PCS TURI neleisti optimizavimo, priežiūros ar įrenginio užklausai padidinti L. Vidinis tikslas TURI atsižvelgti į sukonfigūruotą atsargą ir deklaruotus veikimo apribojimus; tikslas nėra atitikties įrodymas.

**FCC-011 — Gedimų valdymas.** Praradus bet kurį būtiną parengties sprendimą, PCS TURI būti deaktyvuota, o dabartinis leidimas panaikintas, kad jis nebegalėtų suteikti tolesnių lankstumo teisių. PCS TURI prašyti atskirai įvertinto apsauginio atsako, jei konfigūracijos / sekos galiojimas, matavimas, vykdymo įtaisų gebėjimas, apsauginis blokas, valdymo nuosavybė ar tvarus atsarginis režimas neprieinami. Kai klaidinga tik ryšio ar laikrodžio parengtis ir tenkinamos visos atsarginio režimo sąlygos, PCS TURI prašyti atsarginio ribojimo. Praradimo aptikimas TURI tenkinti profilio aptikimo biudžetą. Nepriklausomas fizinis atsakas TURI tenkinti visą reakcijos biudžetą, matuojamą nuo bandymo apibrėžto gedimo atsiradimo, o ne vien nuo valdiklio aliarmo.

**FCC-012 — Atkūrimas.** Ryšio, laiko sinchronizavimo ar kitos išankstinės sąlygos atkūrimas NETURI atkurti panaikinto leidimo ar automatiškai pakartotinai aktyvuoti sistemos. Grįžus parengčiai, PCS TURI reikalauti naujos galiojančios komandos ir aiškaus įgalioto pakartotinio aktyvavimo. Aukščiausioji riba TURI išlikti po gedimo. PCS TURI atmesti komandas, kol bent vienas parengties sprendimas klaidingas. Įprastas leidimo galiojimo pasibaigimas be gedimo PCS nedeaktyvuoja; vėlesni priimti galiojantys leidimai gali tapti tinkami naudoti, kol ji lieka aktyvuota.

**FCC-013 — Nuosavybė ir perdavimas.** Įvertintas įrenginys TURI užtikrinti, kad tik įgaliotas valdymo kelias gali suteikti ar išlaikyti lankstų veikimą. Valdymo perdavimas, planinė priežiūra ir išjungimas TURI deaktyvuoti arba perduoti patikrintam ribotam vykdymo keliui prieš atsisakant įgaliojimo; gavėjas ir jo galiojanti riba TURI būti patikrinti. Ankstesnio savininko uždelsti veiksmai NETURI padidinti priimtos ribos. Įrenginys TURI įvertinti bendras priklausomybes ir faktinį galutinių elementų atsaką.

**1 lentelė — Eilės tvarka pagal vertinimą parenkamas režimas.** Vertinkite iš viršaus į apačią. Griežtesnė apsaugos funkcija lieka lemiama nepriklausomai nuo šių režimų. Pastovi F yra loginė viršutinė riba, net jei fizinis užtikrinimas neprieinamas.

| Sąlyga | Režimas | L | Aktyvuota / leidimas |
|---|---|---|---|
| Konfigūracijos / sekos, matavimo, vykdymo įtaisų, apsauginio bloko, nuosavybės ar atsarginio režimo parengtis klaidinga | PROTECTIVE_REQUESTED | F | Klaidinga / panaikinta |
| Kitu atveju ryšys ar laikrodis klaidingas | FALLBACK | F | Klaidinga / panaikinta |
| Viskas parengta; neaktyvuota | INHIBITED | F | Klaidinga / išsaugoma tik jei ką tik priimta |
| Viskas parengta; aktyvuota; leidimas galioja | ENFORCING | Leidimo viršutinė riba | Teisinga / išsaugoma |
| Viskas parengta; aktyvuota; galiojančio leidimo nėra | FALLBACK | F | Teisinga / išsaugoma iki galiojimo pabaigos |

6.1 Vienu vertinimo momentu pirmiausia taikykite paleidimą iš naujo; tada parengtį ir galiojimo pabaigą; tada komandos patikrą ir atominį pakeitimą; tada įgaliotą pakartotinį aktyvavimą; tada režimo ir L parinkimą. Tuo momentu įvykęs gedimas turi pirmenybę prieš komandą ar pakartotinį aktyvavimą. Parengtis vertinama prieš įjungiant bet kokią fizinę lanksčią apkrovą. Loginis etaloninis modelis naudoja patikrintus parengties sprendimus ir sintetines laiko žymas; jis neįgyvendina tikro šliuzo, kontrolinio laikmačio ar apsauginio vykdymo įtaiso.

## 7 Fizinis veikimas ir tvarus įjungimas

**FCC-014 — Įjungimo pagrindimas.** Prieš įjungiant lankstų veikimą, įrenginys TURI įrodyti įgyvendinamą ribotą atsaką sutartai trukmei ir blogiausioms įvertintoms sąlygoms, naudojant faktinius valdomus įrenginius, naudotiną energiją, galią, reakciją ir rezervus. Atsarginio režimo atveju TURI būti nurodyta tvari galutinė būsena, kai baigtinis kaupiklis ištuštėja. Nežinomas ar nepakankamas gebėjimas TURI užblokuoti lankstų veikimą. Vien vardinė galia ar optimizavimo prognozė NETURI būti laikoma gebėjimo įrodymu.

**FCC-015 — Išmatuotas atsakas.** PCS ir jos įvertintos išorinės funkcijos TURI pasiekti GP-FCC-02 nepriklausomai nustatytą elektrinį gaubtą. Visas reakcijos laikas apima gedimo aptikimą, ryšį, valdymą, vykdymo įtaiso judėjimą ir nusistovėjimą. Profilis TURI apibrėžti įvykio atskaitą, aptikimo biudžetą, visą reakcijos biudžetą ir leidžiamą pereinamąjį gaubtą. Kiekvienas ribos mažinimas TURI būti vertinamas nepriklausomai; vėlesnis mažinimas NETURI pratęsti ankstesnio atsako termino. Įgaliotas padidinimas gali pakeisti tik taikomą ankstesnį įpareigojimą, kai naujas leidimas faktiškai pradeda galioti. Jei joks pereinamasis leidimas aiškiai nepriimtas (`transition_allowed=false`), jo nenumanoma.

**FCC-016 — Matavimo užtikrinimas.** Objektas TURI numatyti nepriklausomą etaloninį matavimą patikrai PoC. Matavimo aprėptis, ženklas, srovės ir įtampos transformatorių (CT/VT) transformavimo koeficientai, neapibrėžtis, laiko suderinimas, intervalas, kokybė ir trūkstamų duomenų tvarkymas TURI būti patikrinti. Patvirtinimas, užklausta įrenginio galia ir apskaičiuota akumuliatoriaus galia NETURI pakeisti išmatuoto PoC importo. Neturi būti laikoma, kad prietaisas tikslus vien dėl to, kad du programiniai procesai sutinka.

**FCC-017 — Galutinis veiksmas.** Įrenginys TURI patikrinti visą ribotą atsaką, įskaitant dalinį ar nepavykusį vykdymą, valdiklio vykdymo ar valdymo maitinimo praradimą, būtino matavimo praradimą ir svarbias bendras priklausomybes. Apsaugos užklausa ar aliarmas NETURI būti laikomi pasiektu elektriniu atitikimu. Apsauginė koncepcija TURI atitikti taikomus personalo saugos, elektros apsaugos ir svarbiausių apkrovų reikalavimus. Jei jų suderinti neįmanoma, įrenginys netinka šiam profiliui.

**FCC-018 — Atkūrimas ir paslaugos kokybė.** PCS TURI laikytis dabartinės galiojančios ribos atkūrimo ir pakartotinio įkrovimo metu. Profilis TURI nurodyti leidžiamą atkūrimo spartą ir atskirai įvertintą atkūrimo politiką. Įsakytas vidinio galios tikslo padidinimas NETURI viršyti profilio didžiausios atkūrimo spartos; objektas, kuriam reikalingas kitas atkūrimo metodas, turi dokumentuoti patvirtintą sąveiką ir išlikti šios ribos ribose. Įrenginys TURI užregistruoti naudotiną papildomą pajėgumą, apribojimo trukmę, prieinamumą, energijos rezervą ir vartotojo nutraukimus atskirai nuo elektrinės ribos laikymosi; S1 atitikties deklaracija nenumato jokio mažiausio naudingo pajėgumo.

## 8 Įrodymai ir sprendimai

**FCC-019 — Įvykių įrašai.** PCS TURI saugoti arba eksportuoti laiko atžvilgiu suderintą įrašą apie profilio ir konfigūracijos tapatybę, gautą leidimą ir patikros rezultatą, parengties perėjimus, galiojančią ribą, veikimo režimą, komandų veiksmus, galutinį grįžtamąjį ryšį, skaitiklio mėginius ir duomenų kokybę. Pirminiai ir išvestiniai duomenys TURI būti atskiriami. Nepriklausomi bandymo matavimai TURI būti saugomi atskirai nuo valdiklio pateiktų matavimų.

**FCC-020 — Aprėptis ir neapibrėžtis.** Vertintojas TURI taikyti GP-FCC-02 stebėjimo taisykles. Trūkstami, pasenę, nesuderinti ar neapibrėžti duomenys NETURI įrodyti atitikties. Pastebėtas pažeidimas TURI likti matomas, net jei kiti intervalai nepatikrinti. Matavimų vidurkinimas NETURI slėpti pažeidimų profilyje apibrėžtame stebėjimo lange.

**FCC-021 — Įrodymų vientisumas ir prieinamumas.** Įrodymai TURI būti susieti su tiksliai išbandytu įgyvendinimu, konfigūracija, dirgikliu, prietaisu ir laiko skale. Vertintojas TURI užregistruoti eksportuotų įrašų kontrolines sumas ir saugojimo grandinę. Registravimo gedimas TURI būti deklaruojamas ir NETURI išjungti būtino užtikrinimo. Būtinų įrodymų praradimas TURI būti tvarkomas pagal sutartą veikimo politiką; kontrolinė suma fizinės tiesos nenustato.

**FCC-022 — Atskiros išvados.** Rezultato įrašas TURI atitikti result.schema.json ir atskirti bandymo išvadą, stebimą elektrinę būseną, gebėjimą, veikimo režimą ir įrodymų kokybę. Neigiamas bandymas gali būti įvykdytas sėkmingai, nes gedimas buvo teisingai atmestas ar apdorotas, net kai stebima elektrinė būsena yra NON_COMPLIANT. Jokia bandymo deklaracija NETURI remtis nepaleistu ar užblokuotu bandymu.

## 9 Vertinimas ir gyvavimo ciklas

**FCC-023 — Deklaracijos apimtis.** Įrangos tiekėjas TURI deklaruoti palaikomą redakciją ir profilį, išbandytą aparatinę / programinę įrangą / konfigūraciją, sąsają, įrengimo ribą, išimtis ir įrodymus. Loginio atitikties bandymo rezultatas nėra fizinis tipo vertinimas, objekto priėmimas ar įstatyminis sertifikatas. Deklaracija TURI nurodyti, kuris GP-FCC-02 vertinimo lygis užbaigtas.

**FCC-024 — Pakeitimai.** Įrangos tiekėjas ir objekto savininkas TURI palaikyti pakeitimų klasifikaciją: A – parametras jau įvertinto intervalo ribose su dokumentuota patikra; B – elgsenos / programinės įrangos pakeitimas, kuriam reikalingi pakartotiniai ir paveikti fiziniai bandymai; C – objekto ar įrenginio / topologijos pakeitimas, kuriam reikalinga įrengimo peržiūra ir paveikti paleidimo eksploatuoti bandymai; D – vertinimo apimties pakeitimas, dėl kurio sprendžia nepriklausoma įstaiga. Neklasifikuoti pakeitimai TURI sustabdyti lankstų įjungimą arba paveiktą deklaraciją, kol bus peržiūrėti. Operatorius ir bet kuris sertifikuotojas pasilieka savo pakeitimų tvirtinimo įgaliojimus.

**FCC-025 — Eksploatavimo atsakomybė.** Prijungimo turėtojas TURI išlaikyti atsakomybę už prijungimą ir priimtą objekto eksploatavimo planą. Įrangos tiekėjas TURI užtikrinti dokumentuotas paleidimo eksploatuoti, periodinės patikros, incidentų pranešimo, palaikymo ir konfigūracijos atkūrimo procedūras. Taikomas operatorius ir nepriklausoma vertinimo įstaiga TURI patys nustatyti savo priėmimą ir pripažinimą. Objekto patvirtinimas nepriklauso autoriaus kompetencijai.

## 10 Taikymas ir plėtinys

10.1 Įgyvendinimai GALI naudoti kitus vidinius vaizdavimus ir sąsajas, jei atkuria S1 semantiką ir pateikia reikalaujamus įrodymus. S1 nenurodo ryšio protokolo, saugos vientisumo lygio, įrangos vardinių verčių ar sertifikavimo ženklo. Faktinis televaldymo profilis ir jo saugumo vertinimas priklauso objekto patvirtinimo procesui. Kanoniniams įrašams įgyvendinti nereikia jokios patentuotos GridPass paslaugos.

10.2 Būsimas profilis, skirtas planuojamoms kelių intervalų teisėms, dvikrypčiai galiai, kelių PoC apribojimams ar dinaminiam atsarginiam režimui, turi apibrėžti savo schemą, semantiką ir bandymus. Jis neturi būti pateikiamas kaip S1 nepakeitus versijos.

## 11 Atitikties pareiškimas

Įgyvendinimas TURI nurodyti, kurie taikomi FCC reikalavimai buvo įvertinti. Atitikties pareiškime TURI būti išvardytas kiekvienas reikalavimas ir jo bandymo ar patikros rezultatas, įskaitant išimtis ir blokatorius, ir nurodytas tikslus profilis bei vertinimo riba. Tik pilnas taikomas vertinimas gali pagrįsti atitikties tai apimčiai deklaraciją. Viešas projektas, schemos patikra ar sėkmingai įvykdytas etaloninio orakulo rinkinys NETURI būti vadinami gaminio sertifikatu ar leidimu prisijungti.

## Informacinė bibliografija

Šie šaltiniai padėjo atskirti reikalavimus, duomenų modelius ir tikrinimą. Jie nėra perimti visiškai, ir jų autorių teisės lieka atitinkamiems savininkams. Atitiktis EN straipsnis po straipsnio nedeklaruojama.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
