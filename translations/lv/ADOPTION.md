> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# Valsts pāreja uz elastīga pieslēguma līgumiem

**Ceļvedis ministrijām, regulatoriem un sistēmu operatoriem | Informatīvs | Izdevums 0.2.1 | 2026. gada 10. decembrī**

Šis ceļvedis nav juridisks padoms. Juridiskie un valstu fakti tika nolasīti no norādītajiem avotiem 2026. gada 10. decembrī, un tie var mainīties; pirms paļaušanās uz kādu rindu pārbaudiet avotu.

## 1 Robs, ko šī specifikācija aizpilda

Tīkla jaudas trūkst jauniem uzņēmumiem, datu centriem, uzlādes stacijām un enerģijas uzkrājējiem lielā daļā Eiropas. Elastīga pieslēguma līgums ļauj objektam pieslēgties jau tagad ar nosacījumu, ka tas ierobežo savu jaudu brīžos, kad tīkls ir noslogots.

ES tiesību akti to jau prasa. Direktīva (ES) 2024/1711 pievienoja 6.a pantu Direktīvai (ES) 2019/944. Regulatīvā iestāde vai cita kompetenta iestāde "izstrādā satvaru, saskaņā ar kuru pārvades sistēmu operatori un sadales sistēmu operatori piedāvā iespēju slēgt elastīga pieslēguma līgumus teritorijās, kurās jauniem pieslēgumiem tīkla jaudas pieejamība ir ierobežota vai tādas nav vispār". Tā paša panta beigās ir viens tehnisks teikums:

> "Sistēmas izmantotājam, kas pieslēdzas, izmantojot elastīgu pieslēgumu tīklam, ir jāuzstāda elektroenerģijas kontroles sistēma, kuru sertificējusi pilnvarota sertifikācijas struktūra."

Direktīva nedefinē ne "elektroenerģijas kontroles sistēmu", ne "pilnvarotu sertifikācijas struktūru". Valstu tekstos, ko izlasījām, tikai Nīderlandes īstenošanas likumprojekts un Dānijas rīkojums par elastīga pieslēguma līgumiem atkārto prasību par sertificētu kontrolieri, un neviens nenosaka, kas kontrolierim jādara, cik ātri, kas notiek, ja pazūd savienojums ar operatoru, vai kā tiek mērīta atbilstība. Tāpēc katrs operators raksta savu atbildi, katrs ražotājs būvē pēc vairākām, un vienas valsts sertifikāts nākamajā valstī neko nenozīmē.

GP-FCC ir gatava atbilde uz šo teikumu: uzvedības līgums elektroenerģijas kontroles sistēmai (GP-FCC 01) un metode tās novērtēšanai (GP-FCC 02). Tā ir atvērta, brīvi izmantojama un nav saistīta ne ar kādu piegādātāju vai protokolu.

## 2 Kas ko lemj

| Jautājums | Lemj | Kur tas ir rakstīts |
|---|---|---|
| Vai operatori drīkst piedāvāt elastīgus pieslēgumus, kam un kad tie kļūst konstanti? | Likumdevējs un regulators | Valsts satvars saskaņā ar 6.a pantu |
| Cik daudz jaudas ir konstanta un cik elastīga, kādos laika blokos, par kādu tīkla maksu? | Operators un klients satvara ietvaros | Pieslēguma līgums |
| Kas klienta kontrolierim ir jādara, kad tas saņem robežu, zaudē savienojumu, pārstartējas vai tam rodas atteice? | **GP-FCC 01** | Prasības no FCC-001 līdz FCC-025 |
| Cik ātri, cik precīzi, pa kuru saskarni, ar kuru skaitītāju? | Regulators vai operators | Valsts pielikums (skatiet `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kā kontrolieris tiek novērtēts un kādi pierādījumi rāda, ka robeža tika ievērota? | **GP-FCC 02** | Līmeņi no L0 līdz L3, procedūras no P01 līdz P07 |
| Kas drīkst novērtēt un sertificēt? | Dalībvalsts | Valsts pielikums, ieraksti NA-41 un NA-42 |
| Cik izmaksā pārkāpums? | Operators un klients | Pieslēguma līgums, ārpus GP-FCC |

Specifikācija ar nolūku neiejaucas jaudas sadalē, tarifos un tirgos. Valsts to var pieņemt, nemainot nevienu no tiem.

## 3 Pāreja sešos soļos

1. **Izveidojiet satvaru.** Transponējiet 6.a pantu: kam var piedāvāt elastīgu pieslēgumu, kritērijus pārejai uz konstantu pieslēgumu un to, kad elastīgs līgums var būt pastāvīgs.
2. **Norādiet uzvedības specifikāciju.** Satvarā vai operatoru pieslēguma noteikumos nosauciet tehnisko specifikāciju, kurai elektroenerģijas kontroles sistēmai jāatbilst. 4. sadaļā ir parauga formulējums.
3. **Aizpildiet valsts pielikumu.** Nosakiet valsts līmenī noteiktās vērtības: reakcijas laiku, mērījumu precizitāti, saskarni, kas pārraida robežu, rezerves režīma noteikumu. Veidnē ir uzskaitīts katrs lēmums, kopā 29. Pirmā versija var aptvert vienu klientu klasi vienā sprieguma līmenī.
4. **Nosauciet novērtētājus.** Izlemiet, kuras struktūras drīkst novērtēt kontrolieri un vai tiek pieņemta citas dalībvalsts veikta novērtēšana. Tipa novērtēšanas (L2 līmenis) savstarpēja atzīšana ir tas, kas padara kopēju specifikāciju vērtīgu.
5. **Veiciet izmēģinājumu.** Palaidiet nelielu skaitu reālu pieslēgumu ar vienu vai diviem operatoriem. Publicējiet valsts pielikumu, novērtēšanas rezultātus un atklātās problēmas. Nosūtiet problēmas augšup kā komentārus par specifikāciju.
6. **Padariet to par noklusējumu.** Iekļaujiet atsauci standarta pieslēguma noteikumos, nosakiet datumu, no kura jaunie elastīgie pieslēgumi to ievēro, un katru gadu pārskatiet pielikumu.

Lielākajā daļā sistēmu 2. līdz 4. solim nav vajadzīgs jauns likums; tie ietilpst operatoru noteikumos, ko apstiprina regulators.

## 4 Parauga atsauces teksts

Ilustratīvs formulējums regulatora satvaram vai operatora pieslēguma noteikumiem. Pielāgojiet to valsts izstrādes praksei.

> **Elektroenerģijas kontroles sistēma.** (1) Sistēmas izmantotājam, kas pieslēgts saskaņā ar elastīga pieslēguma līgumu, ir jāuzstāda un jāuztur elektroenerģijas kontroles sistēma, kas atbilst GP-FCC izdevumam [edition], profilam [profile], kā to papildina valsts pielikums [reference].
>
> (2) Atbilstība ir jāpierāda ar novērtēšanu valsts pielikumā noteiktajos līmeņos, ko veic struktūra, kura atzīta saskaņā ar [national rule]. Tipa novērtēšana, kas izdota citā dalībvalstī saskaņā ar to pašu izdevumu un profilu, ir jāpieņem tajās daļās, ko valsts pielikums nemaina.
>
> (3) Sistēmas operatoram ir jānorāda robeža, tās derīguma periods un rezerves jauda GP-FCC noteiktajā veidā. Atbilstība robežai ir jānosaka pēc mērījuma pieslēgumpunktā, izmantojot GP-FCC 02 metodi.
>
> (4) Šī klauzula neaizstāj aizsardzības, drošības un elektroenerģijas kvalitātes prasības, kas attiecas uz pieslēgumu.

Atsaucē ir jānorāda precīzs izdevums. GP-FCC šobrīd ir darba projekts; izmēģinājums to var norādīt, bet saistošiem vispārīgajiem noteikumiem ir jāgaida stabils izdevums (7. sadaļa).

## 5 Kur atrodas Eiropa

Komisijas norādījumi par efektīviem un savlaicīgiem tīkla pieslēgumiem (C/2025/6703, 2025. gada decembris) uzskaita 15 dalībvalstis ar kādu elastīga pieslēguma līgumu veidu, darbībā vai sagatavošanā. Tabulā parādīts, kas klienta iekārtai ir jādara pieprasījuma pieslēgumiem tekstos, kurus mēs varējām atvērt. Prasības atšķiras pēc veida, ne tikai pēc vērtības.

| Valsts | Instruments | Kas klienta iekārtai ir jādara | Avots |
|---|---|---|---|
| Nīderlande | Regulatora kodeksa lēmumi par nekonstantām pārvades tiesībām; īstenošanas likumprojekts 36 990 | Likumprojekts: sertificēta elektroenerģijas kontroles sistēma aiz nodošanas punkta. Pašreizējā prakse: pārvades tiesības vismaz 85 % stundu, ierobežojums paziņots dienu iepriekš, nav ierīces specifikācijas | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Vācija | Enerģētikas likums, 17. paragrāfs (2b), elastīga tīkla pieslēguma līgums; 14a paragrāfs mazām vadāmām slodzēm | Līgums satur tehniskās prasības ņemšanas vai ievadīšanas ierobežošanai, ko nosaka katrs operators | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austrija | Elektroenerģijas nozares likums 2025, 103. un 104. paragrāfs | Statiska vai dinamiska uzdotā vērtība neto jaudai pieslēgumpunktā, ko signalizē operators | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Beļģija, Flandrija | Operatora produkts vidsprieguma pieslēgumiem no 100 kVA | Televadības skapis, reāllaika samazināšanas signāls, reakcija 3 minūšu laikā, minimālsprieguma relejs, ikgadēja pārbaude | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Beļģija, Valonija | Standarta vidsprieguma līgumi, apstiprināti 2026. gada jūnijā | Konstanta plus elastīga jauda; elastīgā daļa neaktīva, līdz operatoriem ir reāllaika vadība | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dānija | Rīkojums 890/2026 par elastīga pieslēguma līgumiem; operatora noteikumi pieslēgumam ar ierobežotu tīkla piekļuvi | Rīkojums: sertificēta elektroenerģijas kontroles sistēma, kuras īpašības un veiktspēju nosaka operatoru metodes. Operatora noteikumi: operators var atvienot vai samazināt uzstādījumu; attālinātā signāla zudums to atvieno; atsevišķa mērīšana. Pārvades sistēmas operatora paziņotā metode patēriņam sadales tīklos: samazināšana 12,5 minūšu laikā, pārbaude ne biežāk kā reizi kalendārajā gadā | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polija | Enerģētikas likums ar 2026. gada grozījumiem, elastīga pieslēguma līgums | Likumā nav precizēts; atstāts pieslēguma nosacījumiem | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francija | Pārvades operatora optimizētais pieslēguma piedāvājums | Sezonāls stundu grafiks, kurā ievadīšana vai ņemšana nav atļauta; nav tiešraides signāla | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Somija | Pārvades operatora nosacītais pieslēguma līgums, sagatavošanā | Operatora vadības signāli, tiešs vadības savienojums, reāllaika mērījumi | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Īrija | Lielo enerģijas lietotāju pieslēguma politika, 2025. gada decembris | Operatori var samazināt ņemšanas jaudu vai pārvietot to uz nekonstantu statusu; nav kontroliera specifikācijas | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Zviedrija | Pārvades operatora pētījums par nosacītiem līgumiem, 2025. gada jūnijs | Slodzes samazināšana, kad draud pārslodze; nav signāla vai ierīces specifikācijas | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Lielbritānija (ārpus ES) | Inženiertehniskais ieteikums G100, ņemšanas un ievadīšanas ierobežošanas shēmas | Pārsniegums novērsts 1 minūtes laikā pēc noklusējuma; drošs stāvoklis 15 s laikā pēc kļūmes; tipa pārbaude | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spānijai, Itālijai, Portugālei un Ungārijai arī ir vai tiek gatavoti instrumenti; mēs vēl neesam lasījuši to primāros tekstus pieprasījuma pieslēgumiem un tos izlaižam. Labojumi un papildinājumi ir laipni gaidīti kā issue.

## 6 Saistība ar esošajiem standartiem

GP-FCC neaizstāj tīkla kodeksu, aizsardzības standartu vai sakaru protokolu. Tā nosaka uzvedību starp tiem.

- **Sakaru protokoli** (IEC 60870-5-104, IEC 61850, OpenADR 3, valstu reāllaika saskarnes) pārraida robežu. Valsts pielikums nosauc protokolu un kartē to uz GP-FCC atļauju (ieraksts NA-30).
- **prEN 50763** (CENELEC, 2026. gadā aptaujas stadijā) aptver elastības pakalpojumu novērtēšanu no tīkla viedokļa. Tas attiecas uz pakalpojumiem, nevis uz elastīga pieslēguma kontrolieri. Salīdzinājums pa klauzulām ir atvērts darbs.
- **CLC/prTS 50783-1** (prasības vadāmām slodzēm, jauns projekts) ir tuvākais Eiropas darba uzdevums par slodzes puses vadību. Tā teksts vēl nav publisks.
- **ENA EREC G100** ir pilnīgākais esošais valsts noteikums ņemšanas ierobežošanai. GP-FCC pārņem tā darbības stāvokļu, tipa verifikācijas un uzstādījuma verifikācijas nodalījumu.

Mēs neatradām nevienu Eiropas vai starptautisku darba uzdevumu par 6.a pantā minēto elektroenerģijas kontroles sistēmu vai tās sertifikāciju. Ja tāds pastāv, pastāstiet mums.

## 7 No projekta līdz standartam

Valdībai nevajadzētu būt atkarīgai no viena uzņēmuma dokumenta. Plānotais ceļš:

1. **Publiska izskatīšana** šim projektam, atvērta līdz 2027. gada 8. janvārim, publicējot katru atsauksmi un tās izskatīšanas rezultātu.
2. **Izmēģinājumi un neatkarīgas ieviešanas.** Vēlāks izdevums tiek saukts par stabilu tikai pēc vismaz divām neatkarīgi izstrādātām ieviešanām un viena novērtēta uzstādījuma.
3. **CENELEC darbnīcas vienošanās.** Darbnīca ir atvērta jebkurai ieinteresētajai pusei, to vada valsts komiteja, un tās rezultāts ir dokuments, kas ir derīgs 3 gadus un vēlāk var kļūt par tehnisko specifikāciju vai Eiropas standartu. Tā ir jārīko valsts komitejai; operatori un regulatori, kas vēlas šo ceļu, to var pateikt issue.
4. **Nodošana.** Kad darbu pārņem atzīta struktūra, noteicošais ir tās teksts, un šis repozitorijs kļūst par tās testu komplektu.

## 8 Ko šis projekts jums vēl nedod

- Pirmais profils S1 aptver vienu pieslēgumpunktu, aktīvās jaudas ņemšanu, vienu laikā ierobežotu atļauju vienlaikus un fiksētu rezerves robežu. Laika bloku grafikiem visam gadam, ievadīšanas ierobežojumiem un vairākām barošanas līnijām ir nepieciešams nākamais profils.
- Pret to nav novērtēta neviena aparatūra vai objekts. 36 references testi ir bezsaistes un sintētiski.
- Neviena novērtēšanas struktūra nav piekritusi sertificēt pēc tā.
- Tulkojumi ir mašīnpalīdzībā veikti, un dzimtā valoda runājoši inženieri tos vēl nav pārskatījuši. Noteicošais ir angļu valodas teksts.
