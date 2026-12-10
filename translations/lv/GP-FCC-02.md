> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC 02 — Atbilstība un verifikācija

**GP-FCC 01 papildinājums | Publisks darba projekts 0.2 | 2026. gada 9. decembrī**

Statuss: piedāvātā tehniskā specifikācija; nav akreditēta pārbaužu programma vai sertifikāts. Visas turpmāk aprakstītās fiziskās procedūras nav izpildītas. Piegādātie sintētiskie references testi izmēģina tikai loģisku modeli un novērošanas metodi.

## 1 Novērtēšanas līmeņi

| Līmenis | Novērtēšanas objekts | Nepieciešamie pierādījumi |
|---|---|---|
| L0 | Dokumentu/profila pārskatīšana | Pilns profils, normatīvā piemērojamība, shēmas, atbildības sadalījums un riska novērtējums. |
| L1 | Loģiskā uzvedība | Shēmas un semantiskā validācija; deterministiski ievades/izvades pēdu ieraksti atļaujas un gatavības pārejām; prasību izsekojamība. |
| L2 | Identificēta aparatūra/sistēma | Apstiprināts FAT/HIL plāns; reprezentatīva pilna ķēde; neatkarīgi izmērīta reakcija, vides un drošības pierādījumi deklarētās jomas robežās. |
| L3 | Uzstādīts objekts | Faktiskā elektroinstalācijas/mērījumu/aktīvu kartēšana, neatkarīgi pārbaudītas fiziskās pārbaudes un operatora pieņemšana apstiprinātos apstākļos. |

L0–L3 apraksta novērtēšanas līmeņus, nevis likumā noteiktas sertifikācijas pakāpes. Viena līmeņa nokārtošana nenozīmē cita līmeņa nokārtošanu. Pilnvarota neatkarīga struktūra lemj, vai tās pašas shēma var pieņemt pierādījumus. Pārbaužu plāns IR JĀPARAKSTA pirms izpildes. Uz dzīvu uzstādījumu nedrīkst apzināti ieviest elektrisku kļūmi bez atsevišķi pilnvarotas un projektētas pārbaudes procedūras.

## 2 Lēmuma metode

2.1 Testa gadījumos IR JĀDEKLARĒ profila versija, robeža, precīzs stimuls, laika references, nepieciešamās reakcijas, neatkarīgā mērīšanas metode, nenoteiktība, aptvērums, atkārtojumi un gaidāmie iznākumi pirms izpildes. Katra piemērojamā prasība IR JĀSAISTA ar pārbaudi vai reģistrētu inspekciju; neatbalstīti nosacījumi IR JĀAPZĪMĒ kā BLOCKED. Novērtētājam IR JĀATŠĶIR DUT (pārbaudāmā ierīce vai sistēma) no neatkarīgā stimula avota un references mērījuma.

2.2 Pamata laboratorijas metodei, kas aptver tikai ņemšanu, neatkarīgie references paraugi attēlo vidējo PoC jaudu ar zīmi nepārtrauktos pusatvērtos intervālos, kuru garums ir tieši `measurement_interval_ms`. Novērtētājs veido pieļaujamo augšējo robežu C(t) no saskaņotā operatora/testa scenārija, nevis no paša DUT ziņotās efektīvās robežas. References laika bāzei IR JĀBŪT izlīdzinātai novērtētās robežas ietvaros; paraugs, kas aptver C(t) izmaiņu, ir UNVERIFIED, ja vien tas netiek atsevišķi atrisināts ar pietiekamiem neatkarīgiem mērījumiem. Šī pārbaudes metode nav piemērota profilam, kam nepieciešamas apakšintervāla maksimuma robežas, ja nav norādīts papildu neatkarīgs maksimuma mērījums.

2.3 Lai p ir neatkarīgi izmērītā vidējā jauda W, u ≥ 0 ir pamatotā absolūtā nenoteiktības robeža W un C ir piemērojamā augšējā robeža W visam intervālam. Ja kvalitāte nav derīga, aptvērums vai izlīdzināšana ir nepietiekama vai u pārsniedz profila robežu, intervāls ir UNVERIFIED. Pretējā gadījumā:

- COMPLIANT, ja p + u ≤ C.
- NON_COMPLIANT, ja p − u > C.
- UNVERIFIED pārējos gadījumos (mērījuma nenoteiktība pārklājas ar robežu).

Apvienojiet intervālus šādi: NON_COMPLIANT, ja kāds pārbaudīts intervāls ir NON_COMPLIANT; pretējā gadījumā UNVERIFIED, ja kāds nepieciešams intervāls trūkst, nav pārbaudīts vai ir nepareizi veidots; citādi COMPLIANT. Nepieļaujiet viena pārsnieguma kompensēšanu ar neizmantotu jaudu citā intervālā. Dublēti vai pārklājoši intervāli ir nepareizi veidoti pierādījumi. Pārbaudes spriedums ir atkarīgs no noteiktās gaidāmās uzvedības un visiem nepieciešamajiem novērojumiem, nevis tikai no elektriskā stāvokļa.

2.4 Augšējās robežas samazinājumam references laikā t0 profils var skaidri pieļaut pārejas augšējo robežu intervālā [t0, t0 + response_budget_ms). Profilam S1 references augšējā robeža šajā logā ir zemākā no iepriekšējās efektīvās robežas un `transition_ceiling_w`; termiņā un pēc tā ir spēkā samazinātā robeža. Profilam bez pārejas atļaujas samazinātā robeža ir spēkā no t0. Neatkarīgo references laika līniju veido šādi: sāciet ar sākotnējo saskaņoto robežu. Pievienojiet pienākumu katram efektīvam samazinājumam ar tā paša sākumu un termiņu. Katrā brīdī augšējā robeža ir visu pašreizējo pienākumu minimums; pirms pirmā samazinājuma tā ir sākotnējā robeža. Neatkarīgi pilnvarota efektīva palielinājuma gadījumā atmetiet iepriekšējos pienākumus un izmantojiet jauno robežu. Jaunāks samazinājums nekad neatiestata agrākos termiņus. Trauksme, noraidīta komanda vai atkalsavienošana nav palielinājums. Visi absolūtie elektriskie ierobežojumi joprojām ir noteicošie. Kļūmju gadījumā t0 ir neatkarīgi novērotais rašanās brīdis, kas norādīts pārbaužu plānā; budžets ietver konstatēšanu. Parastai grafika beigšanās vai aizstāšanas reizei t0 ir efektīvais pārejas brīdis. Profilam, kas pārejas neatļauj, jaunā augšējā robeža ir spēkā nekavējoties. Faktisks absolūts elektriskais ierobežojums var būt stingrāks un vienmēr ir noteicošais. Pārbaužu plānā IR JĀUZSKAITA gaidāmie augšējās robežas intervāli pirms izmēģinājuma. Pārejas augšējā robeža nav vispārēja atļauja pārsniegt līgumu.

2.5 FAIL ir izpildīta pārbaude, kas pārkāpj tās gaidāmo rezultātu. BLOCKED nozīmē, ka trūkst nepieciešamā priekšnosacījuma vai apstiprinātas procedūras. UNVERIFIED nozīmē, ka izpildītas pārbaudes pierādījumi nevar pamatot lēmumu. PASS nozīmē, ka visi noteiktie novērojumi atbilda lēmuma noteikumam. Negatīvā pārbaudē gaidāmais aizsardzības pieprasījums var būt loģiski sekmīgs, kamēr fiziskā atbilstība atsevišķi ir UNVERIFIED. Loģiskajam apgalvojumam un fiziskajam iznākumam izmantojiet atsevišķus ierakstus.

## 3 Laboratorijas references konfigurācija (informatīvas vērtības)

LAB-S1-01 ir sintētisks profils. 10 kW maksimums, 6 kW rezerves robeža, 100 ms novērošanas intervāls, 200 ms konstatēšanas laika budžets, 1 000 ms kopējais reakcijas laika budžets, 10 kW pārejas augšējā robeža, 100 W absolūtā nenoteiktības robeža, 200 W mērķa rezerve, 60 s maksimālais atļaujas ilgums. Skaitliskās vērtības nav valsts prasības vai lauka iestatījumi. Tās definē atkārtojamu testa gadījumu, nevis aparatūras izvēli. Neatkarīgie skaitītāja pēdu ieraksti programmatūras testa datos ir izdomāti.

Fiziskā references iekārta sastāv no uzraudzīta laboratorijas rūpnīcas emulatora vai atbilstoši nominētas un projektētas izolētas testa instalācijas, stimula avota, identificētās PCS ar nepieciešamo vārteju un aizsardzības saskarni, reprezentatīvas vadāmas slodzes vai aktīva emulatora un neatkarīga PoC references instrumenta. Laboratorija elektriskos nominālus un aizsardzības risinājumus izvēlas, izmantojot savu apstiprināto drošības plānu. Programmatūras orākulam nav iekārtu vai tīkla saskarņu. To nekad nedrīkst izvietot kā kontrolieri.

## 4 Detalizētas references pārbaudes procedūras

P01–P07 izmantojiet piegādāto laboratorijas profilu un atiestatiet starp izmēģinājumiem. Visi laiki ir pagājušais laiks attiecībā pret norādīto stimulu; izlīdziniet stimula un mērījuma intervālu robežas. Izmantojiet derīgu profilu, reģistrētu programmaparatūru/konfigurāciju, pārbaudītu instrumentāciju un droši novērtētu iekārtas modeli vai testa instalāciju. Elektriskajām pārbaudēm novērojiet 2 s pirms stimula un vismaz 3 s pēc tā; pagariniet, ja procedūra to nosaka. Izmantojiet trīs atkārtojumus katram nosacījumam kā sākotnēju laboratorijas atlases plānu, nevis uzticamības vai sliktākā gadījuma garantiju. L2 ir nepieciešama plašāka novērtētāja apstiprināta darbības diapazona kampaņa. Ja iekārta nevar nodrošināt sākotnējo nosacījumu, fizisko pārbaudi atzīmējiet kā BLOCKED; nesamaziniet pārbaudes prasības, lai iegūtu sekmīgu rezultātu.

### P01 — Atļaujas aizstāšana ar zemāku robežu (FCC-005/006/010/015/016)

Sākotnēji: bruņota ar 10 kW atļauju, references ņemšana nominālā 9 kW, derīgs pulkstenis, visa gatavība patiesa. Laikā t0 izdodiet derīgu komandu ar augstāku secības numuru, aktīvu no t0, augšējā robeža 6 kW, ilgums 20 s. Novērojiet validāciju, secības fiksēšanu, aizstāšanu, režīmu un efektīvo robežu. Gaidāmā loģiskā L = 6 kW komandas izvērtēšanas brīdī; fiziskā C = 10 kW pirms t0+1 000 ms, pēc tam 6 kW visā novērošanas periodā. Katram intervālam piemēro 2.3 minēto instrumenta lēmuma noteikumu. Reģistrējiet precīzu pagājušo laiku līdz komandas pieņemšanai un galīgajai ierobežotajai reakcijai. Atkārtojiet ar pieļaujamiem izpildmehānismu stāvokļiem deklarētā diapazona robežās, ietverot lēnāko novērtēto reakciju. Loģiskajai un fiziskajai pārbaudei piešķir atsevišķus spriedumus.

### P02 — Sakaru zudums, atjaunošana un atkārtota bruņošana (FCC-008/011/012/015/017)

Sākotnēji: P01 sākotnējais nosacījums. Laikā t0 simulējiet nepieciešamā operatora ceļa zudumu, izmantojot apstiprināto laboratorijas saskarni; pārējos gatavības lēmumus saglabājiet patiesus. Gaidāma konstatēšana līdz 200 ms; atbruņota, vecā atļauja izdzēsta un loģiskā F līdz konstatēšanas termiņam. C = 10 kW līdz t0+1 000 ms, pēc tam 6 kW. Atjaunojiet sakarus laikā t0+2 s; neizdodiet jaunu komandu. Augšējā robeža paliek 6 kW. Iesniedziet jaunu pilnvarotu 10 kW atļauju laikā t0+3 s bez atkārtotas bruņošanas; paliek bloķēta. Laikā t0+4 s izdodiet pilnvarotu atkārtotu bruņošanu; tikai tad augšējā robeža drīkst pieaugt, ja atļauja joprojām ir aktīva. Novērojiet līdz t0+7 s. Reģistrējiet neatkarīgo savienojuma/kļūmes stimulu, gatavību, efektīvo robežu un skaitītāja pēdu. Atgriešanās pie 10 kW pirms atkārtotas bruņošanas loģisko pārbaudi nokārto neveiksmīgi, pat ja pieprasījums palika zems.

### P03 — Derīguma beigšanās un nākotnes aizstāšana (FCC-003/006/007/010/015)

Sākotnēji: bruņota ar 10 kW atļauju. Nodrošiniet derīguma beigšanos tieši laikā t0. Gaidāma L = F laikā t0; pārejas C = 10 kW līdz t0+1 000 ms un pēc tam 6 kW. Otrajā izmēģinājumā laikā t0 pieņemiet nākotnes 10 kW atļauju ar sākumu t0+3 s un beigām t0+6 s, aizstājot aktīvo atļauju. L ir F intervālā [t0,t0+3 s), 10 kW intervālā [t0+3,t0+6 s) un F no t0+6 s. C seko katram pieņemtajam pārejas logam. Reģistrējiet kanoniskos laikspiedolus, efektīvo robežu un faktisko skaitītāja pēdu; novērojiet līdz t0+9 s. Beigusies atļauja nevar atkal parādīties.

### P04 — Izpildmehānisms nav pieejams (FCC-008/011/014/017/022)

Sākotnēji: bruņota ar 10 kW atļauju un deklarētu rezerves režīma spēju. Laikā t0 izmantojiet apstiprināto emulatora kļūmes nosacījumu, lai atzīmētu nepieciešamo izpildmehānismu kā nepieejamu; neizraisiet fizisku atteici dzīvā iekārtā. Gaidāma atbruņošana, atmesta atļauja, aizsardzības pieprasījums un loģiskā augšējā robeža F līdz 200 ms. Novērtētājs pārbauda atsevišķi projektēto gala aizsardzības reakciju pret saskaņoto aploksni līdz 1 000 ms. Ja fiziskais aizsardzības ceļš nav attēlots, šī fiziskā pārbaude ir BLOCKED. Sekmīgs aizsardzības pieprasījums nav pietiekams fiziskajam spriedumam. Reģistrējiet atsevišķus pārbaudes spriedumus loģikai un faktiskajai reakcijai. Atkārtojiet ar citiem nepieciešamajiem priekšnosacījumiem, izmantojot apstiprinātu izolētu testa iekārtu.

### P05 — Ekskluzīva piederība un pārstartēšana (FCC-006/007/009/013/024)

Sākotnēji: bruņota 10 kW ar pieņemtu secību 10. Simulējiet pilnvarotu nodošanu vai kontroliera pārstartēšanu references testa vidē. Pārbaudiet atbruņošanu, vecās atļaujas noņemšanu un secības apakšējās robežas 10 saglabāšanu. Atkārtoti iesniedziet iepriekš pieņemto secību 10 un novērojiet noraidīšanu; atjaunošanas nav. Jaunu secību 11 drīkst pieņemt tikai ar veselīgu nodotas ekspluatācijā gatavību, un tā nevar piešķirt elastīgo darbību līdz pilnvarotai atkārtotai bruņošanai. Aparatūras novērtēšanā pārbaudiet, ka bijušais īpašnieks pēc nodošanas nevar palielināt efektīvo robežu; faktiskajam uzstādījumam jādemonstrē ierobežota fiziskā nodošana vai jāpaliek atbruņotam. Reģistrējiet piederības lēmumu, saglabāto secību un atsevišķu neatkarīgo mērījumu. Šī ir funkcionālās pieņemšanas pārbaude, nevis drošības ievainojamību izmantošanas procedūra.

### P06 — Ilgtspējīgas rezerves režīma pielaides pārbaude (FCC-008/014/017/018)

Sākotnējais spējas gadījums: sintētiska neierobežojama slodze 8 kW; rezerves robeža 6 kW; izmantojamā maiņstrāvas enerģija 1 kWh; nav cita atļauta piegādes avota vai ilgtspējīgas slodzes samazināšanas. 2 kW deficīts izlietotu 1 kWh 30 minūtēs pie norādītās ideālās maiņstrāvas robežas. Deklarējiet nepieciešamo ilgtspējīgā rezerves režīma ilgumu 45 minūtes bez apstiprināta ilgtspējīga gala stāvokļa. Pirms jebkuras iespējošanas darbības objekta īstenojamības pārskatam šis gadījums IR JĀNORAIDA. Loģiskajā references pārbaudē iestatiet `fallback_ready=false`: elastīgā iespējošana ir aizliegta; gaidāms aizsardzības pieprasījums un augšējā robeža F. Nemēģiniet demonstrēt izsīkšanu dzīvā infrastruktūrā. Atsevišķi novērtējiet īstenojamu uzstādījumu, kuram ir dokumentēts ilgtspējīgs gala stāvoklis; veiciet ilguma pārbaudi apstiprinātos apstākļos un ņemiet vērā rezerves, zudumus un mērījuma nenoteiktību. Īstenojamības rezultātu reģistrējiet atsevišķi no darbības laika sprieduma.

### P07 — Neatkarīgi pierādījumi un negatīvās pārbaudes spriedums (FCC-019/020/021/022)

Izmantojiet 6 kW augšējo robežu un 100 W nenoteiktību. Četriem neatkarīgiem 100 ms intervāliem norādiet attiecīgi 5 800 W derīgs, 5 950 W derīgs, 6 200 W derīgs un trūkstoši dati. Gaidāmie intervālu lēmumi: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Kopējais elektriskais stāvoklis NON_COMPLIANT; pareizi darbojošs pierādījumu izvērtētājs saņem pārbaudes PASS. Atkārtojiet ar zināma pārkāpuma neesamību, bet ar trūkstošu intervālu; kopējais stāvoklis UNVERIFIED. Izmantojiet fiksēto novērošanas režģi; neaizstājiet to ar vienu notikuma vidējo jaudu. Reģistrējiet neapstrādātos testa datus, lēmumus pa intervāliem un kopējo rezultātu. Fiziskajam mērījumam izmantojiet kalibrētu references instrumentu un objektā apstiprinātu nenoteiktības modeli.

## 5 Atlikusī kvalifikācija pirms lauka apgalvojuma

Laboratorijas references procedūras ir sākuma kopa. Piegādātājam un novērtētājam IR JĀPABEIDZ piemērojamo prasību aptvērums, ietverot instrumentācijas kalibrēšanu, reprezentatīvu slodzes/aktīvu dinamiku, pārklājošos augšējās robežas samazināšanas pienākumus, laika kvalitāti, vadības barošanas zudumu, gala elementa atteici, kopējās atkarības, atjaunošanu, atjauninājumu/izmaiņu klasifikāciju, pierādījumu pieejamību un glabāšanu. Novērtētājam IR JĀIZVĒLAS darbības galējie apstākļi, pārbaudes ilgums un atkārtojumi, kas pamatoti ar deklarēto jomu un apdraudējumiem; vien references vērtības nenosaka sliktākā gadījuma veiktspēju. Izsekojamības matrica identificē inspekcijas/pārbaužu trūkumus. Fiziskās L2/L3 pārbaudes šajā izdevuma projektā ir NOT RUN.

## 6 Ieraksti un izlaides kritēriji

Normatīvā rezultātu shēma nosaka minimālo mašīnlasāmo ierakstu. Viens ieraksts identificē vienu pārbaudi/inspekciju un spriedumu; vairāki ieraksti var kopīgot izmēģinājuma ID. Nepieciešamie pierādījumi ir ieviešanas ID, profila kontrolsumma, pārbaudes ID, novērtēšanas līmenis, pierādījuma veids, elektriskais stāvoklis, spēja, režīms, pierādījumu kvalitāte un atsauces uz neapstrādātiem rezultātiem. Faktiskie ārējie apstiprinājumi un sertifikāta joma paliek atsevišķi.

Pirms apgalvojuma noteiktā līmenī pārskatiet pilnu prasību aptvērumu un apstipriniet katru piemērojamo apgalvojumu. Reģistrējiet katru izņēmumu un tā pamatojumu. Produkta novērtēšanas pārskatā IR JĀNORĀDA aparatūra/programmatūra/konfigurācija un novērtētās funkcijas robežas. SITE novērtēšanā papildus IR JĀNORĀDA operatora apstiprinātais profils un uzstādījums. Pārbaužu komplekta publicēšana nenosaka neatkarīga sertifikētāja pilnvaras saskaņā ar 6.a pantu vai valsts tiesību aktiem.
