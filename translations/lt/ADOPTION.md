> Tai mašininiu būdu padedant parengtas GP-FCC 0.2.1 redakcijos (anglų k.) vertimas, kurio dar neperžiūrėjo gimtąja lietuvių kalba kalbantis inžinierius. Vienintelė autentiška versija yra anglų kalbos tekstas. Pataisymų laukiame adresu https://github.com/gridpass/standards.

# Šalies perėjimas prie lankstaus prijungimo susitarimų

**Vadovas ministerijoms, reguliavimo institucijoms ir sistemos operatoriams | Informacinis | 0.2.1 redakcija | 2026 m. gruodžio 10 d.**

Šis vadovas nėra teisinė konsultacija. Teisės aktų ir nacionaliniai faktai buvo perskaityti iš nurodytų šaltinių 2026 m. gruodžio 10 d. ir gali keistis; prieš remdamiesi eilute, patikrinkite šaltinį.

## 1 Spraga, kurią užpildo ši specifikacija

Naujų gamyklų, duomenų centrų, įkrovimo stotelių ir energijos kaupimo įrenginių tinklo pajėgumo daugelyje Europos vietų trūksta. Lankstaus prijungimo susitarimas leidžia objektą prijungti jau dabar, su sąlyga, kad tinklo apkrovos metu jis riboja savo galią.

ES teisė to jau reikalauja. Direktyva (ES) 2024/1711 į Direktyvą (ES) 2019/944 įterpė 6a straipsnį. Reguliavimo institucija arba kita kompetentinga institucija „parengia perdavimo sistemos operatoriams ir skirstymo sistemos operatoriams skirtą sistemą, kad jie galėtų suteikti galimybę sudaryti lankstaus prijungimo susitarimus teritorijose, kuriose naujoms jungtims turimas tinklo pajėgumas yra ribotas arba jo visai nėra“. Tas pats straipsnis baigiasi vienu techniniu sakiniu:

> „Reikalaujama, kad sistemos naudotojas, prisijungiantis per lanksčią tinklo jungtį, įdiegtų įgalioto sertifikuotojo sertifikuotą galios reguliavimo sistemą.“

Direktyva neapibrėžia nei „galios reguliavimo sistemos“, nei „įgalioto sertifikuotojo“. Mūsų perskaitytuose nacionaliniuose tekstuose tik Nyderlandų įgyvendinimo įstatymo projektas ir Danijos įsakymas dėl lankstaus prijungimo susitarimų kartoja sertifikuoto valdiklio reikalavimą, ir nė vienas nenurodo, ką valdiklis turi daryti, kaip greitai, kas vyksta nutrūkus ryšiui su operatoriumi ar kaip matuojama atitiktis. Todėl kiekvienas operatorius rašo savo atsakymą, kiekvienas gamintojas kuria pagal keletą skirtingų, o vienos šalies sertifikatas kitoje šalyje nieko nereiškia.

GP-FCC yra paruoštas atsakymas į tą sakinį: galios reguliavimo sistemos elgsenos sutartis (GP-FCC 01) ir jos vertinimo metodas (GP-FCC 02). Ji yra atvira, nemokama ir nesusieta su jokiu gamintoju ar protokolu.

## 2 Kas ką sprendžia

| Klausimas | Sprendėjas | Kur užrašyta |
|---|---|---|
| Ar operatoriai gali siūlyti lanksčias jungtis, kam ir kada jos tampa garantuojamosiomis? | Įstatymų leidėjas ir reguliavimo institucija | Nacionalinė sistema pagal 6a straipsnį |
| Kokia pajėgumo dalis garantuojama, o kokia lanksti, per kokius laiko blokus ir kokiu tinklo mokesčiu? | Operatorius ir vartotojas, sistemos ribose | Prijungimo susitarimas |
| Ką vartotojo valdiklis turi daryti gavęs ribą, praradęs ryšį, paleistas iš naujo ar sugedęs? | **GP-FCC 01** | Reikalavimai FCC-001–FCC-025 |
| Kaip greitai, kokiu tikslumu, per kokią sąsają, su kokiu skaitikliu? | Reguliavimo institucija arba operatorius | Nacionalinis priedas (žr. `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kaip valdiklis vertinamas ir kokie įrodymai rodo, kad riba buvo laikomasi? | **GP-FCC 02** | Lygiai L0–L3, procedūros P01–P07 |
| Kas gali vertinti ir sertifikuoti? | Valstybė narė | Nacionalinis priedas, įrašai NA-41 ir NA-42 |
| Kiek kainuoja pažeidimas? | Operatorius ir vartotojas | Prijungimo susitarimas, už GP-FCC ribų |

Specifikacija sąmoningai nesikiša į pajėgumo paskirstymą, tarifus ir rinkas. Šalis ją gali taikyti nekeisdama nė vieno iš jų.

## 3 Perėjimas šešiais žingsniais

1. **Nustatykite sistemą.** Perkelkite 6a straipsnį: kam gali būti siūloma lanksti jungtis, kokie kriterijai taikomi perėjimui prie garantuojamos jungties ir kada lankstus susitarimas gali būti nuolatinis.
2. **Nurodykite elgsenos specifikaciją.** Sistemoje arba operatorių prijungimo sąlygose įvardykite techninę specifikaciją, kurią turi atitikti galios reguliavimo sistema. 4 skirsnyje pateiktas pavyzdinis formuluotės tekstas.
3. **Užpildykite nacionalinį priedą.** Nustatykite nacionaliniu lygiu nustatomas vertes: reakcijos laiką, matavimo tikslumą, ribą perduodančią sąsają ir atsarginio režimo taisyklę. Šablone išvardyti visi sprendimai, iš viso 29. Pirmoji versija gali apimti vieną vartotojų klasę vienu įtampos lygiu.
4. **Paskirkite vertintojus.** Nuspręskite, kurios įstaigos gali vertinti valdiklį ir ar pripažįstamas kitos valstybės narės atliktas vertinimas. Būtent abipusis tipo vertinimo (L2 lygis) pripažinimas daro bendrą specifikaciją prasmingą.
5. **Vykdykite bandomąjį projektą.** Su vienu ar dviem operatoriais įgyvendinkite nedidelį skaičių tikrų prijungimų. Paskelbkite nacionalinį priedą, vertinimo rezultatus ir nustatytas problemas. Problemas perduokite specifikacijos rengėjams kaip pastabas.
6. **Padarykite ją numatytąja.** Nuorodą įtraukite į standartines prijungimo sąlygas, nustatykite datą, nuo kurios nauji lankstūs prijungimai jos laikosi, ir kasmet peržiūrėkite priedą.

2–4 žingsniams daugumoje sistemų naujos teisės nereikia; jie įtraukiami į reguliavimo institucijos patvirtintas operatoriaus sąlygas.

## 4 Pavyzdinis nuorodos tekstas

Iliustracinė formuluotė reguliavimo institucijos sistemai arba operatoriaus prijungimo sąlygoms. Pritaikykite ją pagal nacionalinę teisėkūros praktiką.

> **Galios reguliavimo sistema.** (1) Pagal lankstaus prijungimo susitarimą prijungtas sistemos naudotojas įdiegia ir prižiūri galios reguliavimo sistemą, atitinkančią GP-FCC [redakcija] redakciją, profilį [profilis], papildytą nacionaliniu priedu [nuoroda].
>
> (2) Atitiktis įrodoma vertinimu nacionaliniame priede reikalaujamais lygiais, kurį atlieka pagal [nacionalinė taisyklė] pripažinta įstaiga. Kitoje valstybėje narėje pagal tą pačią redakciją ir profilį išduotas tipo vertinimas pripažįstamas toms dalims, kurių nacionalinis priedas nekeičia.
>
> (3) Sistemos operatorius ribą, jos galiojimo laikotarpį ir atsarginį pajėgumą nurodo GP-FCC apibrėžta forma. Atitiktis ribai nustatoma pagal matavimą prijungimo taške, taikant GP-FCC 02 metodą.
>
> (4) Ši nuostata nepakeičia prijungimui taikomų apsaugos, saugos ir elektros energijos kokybės reikalavimų.

Nuorodoje turi būti nurodyta tiksli redakcija. GP-FCC šiuo metu yra darbinis projektas; bandomasis projektas gali į jį daryti nuorodą, o privalomosios bendrosios sąlygos turėtų laukti stabilios redakcijos (7 skirsnis).

## 5 Europos padėtis

Komisijos gairės dėl efektyvių ir savalaikių tinklo prijungimų (C/2025/6703, 2025 m. gruodis) nurodo, kad 15 valstybių narių turi tam tikros formos lankstaus prijungimo susitarimus, veikiančius arba rengiamus. Lentelėje parodyta, ką vartotojo įranga privalo daryti prijungimams vartojimui, pagal tekstus, kuriuos pavyko atidaryti. Reikalavimai skiriasi ne tik reikšmėmis, bet ir pobūdžiu.

| Šalis | Priemonė | Ką turi daryti vartotojo įranga | Šaltinis |
|---|---|---|---|
| Nyderlandai | Reguliavimo institucijos kodekso sprendimai dėl negarantuojamų perdavimo teisių; įgyvendinimo įstatymo projektas 36 990 | Projektas: sertifikuota galios reguliavimo sistema už perdavimo taško. Dabartinė praktika: perdavimo teisė ne mažiau kaip 85 % valandų, apribojimas paskelbiamas prieš dieną, įrenginio specifikacijos nėra | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Vokietija | Energetikos įstatymas, 17 straipsnio 2b dalis, lankstaus tinklo prijungimo susitarimas; 14a straipsnis mažoms valdomoms apkrovoms | Susitarime nurodyti techniniai galios paėmimo iš tinklo ar atidavimo į jį ribojimo reikalavimai, nustatomi kiekvieno operatoriaus | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austrija | 2025 m. Elektros energetikos įstatymas, 103 ir 104 straipsniai | Statinė ar dinaminė grynosios galios nustatytoji vertė prijungimo taške, kurią signalu perduoda operatorius | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgija, Flandrija | Operatoriaus produktas vidutinės įtampos prijungimams nuo 100 kVA | Televaldymo spinta, realaus laiko mažinimo signalas, reakcija per 3 minutes, minimalios įtampos relė, kasmetinis bandymas | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgija, Valonija | 2026 m. birželį patvirtintos tipinės vidutinės įtampos sutartys | Garantuojamas ir lankstus pajėgumas; lanksti dalis neaktyvi, kol operatoriai neturi realaus laiko valdymo | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danija | Įsakymas 890/2026 dėl lankstaus prijungimo susitarimų; operatoriaus sąlygos prijungimui su ribota prieiga prie tinklo | Įsakymas: sertifikuota galios reguliavimo sistema, kurios savybės ir veikimo charakteristikos nustatomos operatorių metoduose. Operatoriaus sąlygos: operatorius gali atjungti arba sumažinti įrenginio galią; nutrūkus nuotoliniam signalui įrenginys atjungiamas; atskira apskaita. Perdavimo sistemos operatoriaus praneštas metodas vartojimui skirstomuosiuose tinkluose: sumažinimas per 12,5 minutės, bandymas ne dažniau kaip kartą per kalendorinius metus | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Lenkija | 2026 m. pakeistas Energetikos įstatymas, lankstaus prijungimo susitarimas | Įstatyme nenurodyta; paliekama prijungimo sąlygoms | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Prancūzija | Perdavimo operatoriaus optimizuotas prijungimo pasiūlymas | Sezoninis valandų tvarkaraštis, kai galios atidavimas į tinklą ar paėmimas iš jo draudžiamas; tiesioginio signalo nėra | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Suomija | Perdavimo operatoriaus sąlyginis prijungimo susitarimas, rengiamas | Operatoriaus valdymo signalai, tiesioginė valdymo jungtis, realaus laiko matavimai | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Airija | Didelių energijos vartotojų prijungimo politika, 2025 m. gruodis | Operatoriai gali sumažinti importo pajėgumą arba perkelti jį į negarantuojamą statusą; valdiklio specifikacijos nėra | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Švedija | Perdavimo operatoriaus sąlyginių susitarimų tyrimas, 2025 m. birželis | Apkrovos mažinimas, kai gresia perkrova; signalo ar įrenginio specifikacijos nėra | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Didžioji Britanija (ne ES) | Inžinerinė rekomendacija G100, importo ir eksporto ribojimo schemos | Nukrypimas pašalinamas per 1 minutę pagal numatytąją vertę; saugi būsena per 15 s nuo gedimo; tipo bandymai | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Ispanija, Italija, Portugalija ir Vengrija taip pat turi arba rengia teisės aktus, tačiau jų pirminių tekstų dėl prijungimų vartojimui dar neskaitėme, todėl jų neįtraukėme. Pataisymų ir papildymų laukiame kaip issues.

## 6 Ryšys su esamais standartais

GP-FCC nepakeičia nei tinklo kodekso, nei apsaugos standarto, nei ryšio protokolo. Ji apibrėžia elgseną tarp jų.

- **Ryšio protokolai** (IEC 60870-5-104, IEC 61850, OpenADR 3, nacionalinės realaus laiko sąsajos) perduoda ribą. Nacionaliniame priede nurodomas protokolas ir jo susiejimas su GP-FCC leidimu (įrašas NA-30).
- **prEN 50763** (CENELEC, 2026 m. apklausos etape) apima lankstumo paslaugų vertinimą tinklo požiūriu. Jis susijęs su paslaugomis, o ne su lankstaus prijungimo valdikliu. Palyginimas pagal straipsnius dar neatliktas.
- **CLC/prTS 50783-1** (reikalavimai dispečerizuojamoms apkrovoms, naujas projektas) yra artimiausias Europos darbo uždavinys dėl apkrovos pusės valdymo. Jo tekstas dar neviešas.
- **ENA EREC G100** yra išsamiausia esama nacionalinė importo ribojimo taisyklė. GP-FCC perima jos veikimo būsenų atskyrimą, tipo patikrą ir įrengimo patikrą.

Neradome jokio Europos ar tarptautinio darbo uždavinio dėl 6a straipsnyje nurodytos galios reguliavimo sistemos ar jos sertifikavimo. Jei toks yra, praneškite mums.

## 7 Nuo projekto iki standarto

Vyriausybei neturėtų tekti priklausyti nuo vienos bendrovės dokumento. Planuojamas kelias:

1. **Viešoji šio projekto peržiūra**, atvira iki 2027 m. sausio 8 d., skelbiant kiekvieną pastabą ir sprendimą dėl jos.
2. **Bandomieji projektai ir nepriklausomi įgyvendinimai.** Vėlesnė redakcija vadinama stabilia tik po to, kai nepriklausomai sukurti bent du įgyvendinimai ir įvertintas vienas įrengtas objektas.
3. **CENELEC darbinis susitarimas (CWA).** Seminaras atviras kiekvienai suinteresuotai šaliai, jį rengia nacionalinis komitetas, o rezultatas yra 3 metus galiojantis dokumentas, kuris vėliau gali tapti techninė specifikacija arba Europos standartu. Jį turi priimti nacionalinis komitetas; operatoriai ir reguliavimo institucijos, norintys šio kelio, gali tai nurodyti issue.
4. **Perdavimas.** Kai darbą perima pripažinta įstaiga, viršenybę įgyja tos įstaigos tekstas, o ši saugykla tampa jo bandymų rinkiniu.

## 8 Ko šis projektas dar nesuteikia

- Pirmasis profilis S1 apima vieną prijungimo tašką, aktyviosios galios importą, vienu metu galiojantį vieną terminuotą leidimą ir pastovią atsarginę ribą. Visų metų laiko blokų tvarkaraščiams, eksporto ribojimams ir keliems maitinimo įvadams reikia vėlesnio profilio.
- Pagal jį dar nebuvo vertinta nei įranga, nei objektas. 36 etaloniniai bandymai yra autonominiai ir sintetiniai.
- Nė viena vertinimo įstaiga nesutiko sertifikuoti pagal jį.
- Vertimai parengti mašininiu būdu padedant ir dar nėra peržiūrėti gimtąja kalba kalbančių inžinierių. Viršenybę turi anglų kalbos tekstas.
