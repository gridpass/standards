> Tegemist on GP-FCC väljaande 0.2.1 (inglise keeles) masinabil koostatud tõlkega, mida emakeelne insener ei ole veel läbi vaadanud. Ainus autoriteetne tekst on ingliskeelne; parandusettepanekuid ootame aadressil https://github.com/gridpass/standards.

# Riigi üleviimine paindlikele ühendamislepingutele

**Juhend ministeeriumidele, reguleerijatele ja võrguettevõtjatele | Informatiivne | Väljaanne 0.2.1 | 10. detsember 2026**

See juhend ei ole õigusnõu. Õigus- ja riiklikud faktid on loetud viidatud allikatest 10. detsembril 2026 ja need võivad muutuda; kontrollige allikat enne tabeli rea kasutamist.

## 1 Lünk, mille see spetsifikatsioon täidab

Uute tehaste, andmekeskuste, laadijate ja salvestite võrguvõimsust napib suures osas Euroopast. Paindlik ühendamisleping võimaldab objektil ühenduda kohe tingimusel, et ta piirab oma võimsust ajal, mil võrk on ülekoormatud.

ELi õigus seda juba nõuab. Direktiiviga (EL) 2024/1711 lisati direktiivile (EL) 2019/944 artikkel 6a. Reguleeriv asutus või muu pädev asutus „töötab välja raamistiku, mis võimaldab põhivõrguettevõtjatel ja jaotusvõrguettevõtjatel sõlmida paindlikke ühendamislepinguid valdkondades, kus võrkude võimsus on uute ühenduste jaoks piiratud või puudub üldse“. Sama artikkel lõpeb ühe tehnilise lausega:

> „Paindliku võrguühenduse kaudu ühenduval võrgukasutajal palutakse paigaldada energia juhtimissüsteem, mille on sertifitseerinud volitatud sertifitseerija.“

Direktiiv ei määratle ei „energia juhtimissüsteemi“ ega „volitatud sertifitseerijat“. Meie lugenud riiklikest tekstidest kordavad sertifitseeritud kontrolleri nõuet ainult Hollandi rakendamise eelnõu ja Taani määrus paindlike ühendamislepingute kohta ning ükski neist ei ütle, mida kontroller peab tegema, kui kiiresti, mis juhtub, kui side võrguettevõtjaga katkeb, ega kuidas vastavust mõõdetakse. Seetõttu kirjutab iga võrguettevõtja oma vastuse, iga tootja ehitab mitme vastuse järgi ja ühe riigi sertifikaat ei tähenda järgmises riigis midagi.

GP-FCC on valmis vastus sellele lausele: käitumiskokkulepe energia juhtimissüsteemile (GP-FCC 01) ja selle hindamise meetod (GP-FCC 02). See on avatud, vabalt kasutatav ning ei ole seotud ühegi tarnija ega protokolliga.

## 2 Kes mida otsustab

| Küsimus | Otsustaja | Kus see kirjas on |
|---|---|---|
| Kas võrguettevõtjad võivad pakkuda paindlikke ühendusi, kellele ja millal need muutuvad kindlaks? | Seadusandja ja reguleerija | Riiklik raamistik artikli 6a alusel |
| Kui palju võimsust on kindel ja kui palju paindlik, millistes ajaplokkides, mis võrgutasuga? | Võrguettevõtja ja klient raamistiku piires | Ühendamisleping |
| Mida peab kliendi kontroller tegema, kui ta saab piirangu, kaotab side, taaskäivitub või rikki läheb? | **GP-FCC 01** | Nõuded FCC-001 kuni FCC-025 |
| Kui kiiresti, kui täpselt, mis liidese kaudu, mis arvestiga? | Reguleerija või võrguettevõtja | Riiklik lisa (vt `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kuidas kontrollerit hinnatakse ja mis tõendab, et piirangut peeti kinni? | **GP-FCC 02** | Tasemed L0 kuni L3, menetlused P01 kuni P07 |
| Kes võib hinnata ja sertifitseerida? | Liikmesriik | Riiklik lisa, kirjed NA-41 ja NA-42 |
| Mis on rikkumise hind? | Võrguettevõtja ja klient | Ühendamisleping, väljaspool GP-FCC-d |

Spetsifikatsioon hoidub meelega võimsuse jaotamisest, tariifidest ja turgudest. Riik saab selle kasutusele võtta, neid ühtegi muutmata.

## 3 Üleminek kuues sammus

1. **Looge raamistik.** Kandke üle artikkel 6a: kellele võib paindlikku ühendust pakkuda, kindlaks muutmise kriteeriumid ja millal võib paindlik leping olla püsiv.
2. **Viidake käitumisspetsifikatsioonile.** Nimetage raamistikus või võrguettevõtjate ühendamistingimustes tehniline spetsifikatsioon, millele energia juhtimissüsteem peab vastama. Punktis 4 on näidisvormistus.
3. **Täitke riiklik lisa.** Määrake riiklikult kehtestatavad väärtused: reageerimisaeg, mõõtetäpsus, piirangut edastav liides, tagavarareegel. Mall loetleb kõik otsused, kokku 29. Esimene versioon võib hõlmata ühte kliendiklassi ühel pingetasemel.
4. **Nimetage hindajad.** Otsustage, millised asutused võivad kontrollerit hinnata ja kas teise liikmesriigi hindamist aktsepteeritakse. Tüübihindamise (tase L2) vastastikune tunnustamine teebki ühise spetsifikatsiooni väärtuslikuks.
5. **Pilootprojekt.** Käivitage väike arv tegelikke ühendusi ühe või kahe võrguettevõtjaga. Avaldage riiklik lisa, hindamistulemused ja leitud probleemid. Saatke probleemid ülespoole märkustena spetsifikatsioonile.
6. **Tehke sellest vaikimisi kord.** Lisage viide tüüpühendamistingimustesse, määrake kuupäev, millest alates uued paindlikud ühendused seda järgivad, ja vaadake lisa igal aastal üle.

Sammud 2 kuni 4 ei vaja enamikus süsteemides uut õigusakti; need asuvad reguleerija kinnitatud võrguettevõtja tingimustes.

## 4 Näidisviitetekst

Illustreeriv sõnastus reguleerija raamistiku või võrguettevõtja ühendamistingimuste jaoks. Kohandage see riiklikule õigusloomepraktikale.

> **Energia juhtimissüsteem.** (1) Paindliku ühendamislepingu alusel ühendatud võrgukasutaja peab paigaldama ja hooldama energia juhtimissüsteemi, mis vastab GP-FCC väljaandele [edition], profiilile [profile], nagu seda täiendab riiklik lisa [reference].
>
> (2) Vastavust tõendatakse hindamisega riiklikus lisas nõutud tasemetel, mille viib läbi asutus, kes on tunnustatud [national rule] alusel. Teises liikmesriigis sama väljaande ja profiili alusel antud tüübihindamist tuleb aktsepteerida nende osade suhtes, mida riiklik lisa ei muuda.
>
> (3) Võrguettevõtja peab esitama piirangu, selle kehtivusaja ja tagavaravõimsuse vormis, mille määratleb GP-FCC. Piirangule vastavust tuleb kindlaks teha mõõtmise põhjal ühenduspunktis dokumendi GP-FCC 02 meetodil.
>
> (4) See säte ei asenda ühendusele kohaldatavaid kaitse-, ohutus- ja elektrikvaliteedi nõudeid.

Viide peab nimetama täpse väljaande. GP-FCC on praegu tööversioon; piloot võib sellele viidata ning siduvad üldtingimused peaksid ootama stabiilset väljaannet (punkt 7).

## 5 Kus Euroopa asub

Komisjoni suunised tõhusate ja õigeaegsete võrguühenduste kohta (C/2025/6703, detsember 2025) loevad 15 liikmesriiki, kus on mingi paindliku ühendamislepingu vorm kas töös või ettevalmistamisel. Tabel näitab, mida kliendi seadmed peavad tarbimisühenduste puhul tegema meie avatud tekstide põhjal. Nõuded erinevad liigilt, mitte ainult väärtuselt.

| Riik | Instrument | Mida kliendi seadmed peavad tegema | Allikas |
|---|---|---|---|
| Holland | Reguleerija koodeksi otsused mittekindlate ülekandeõiguste kohta; rakendamise eelnõu 36 990 | Eelnõu: sertifitseeritud energia juhtimissüsteem üleandmispunkti taga. Praegune praktika: ülekandeõigus vähemalt 85% tundidest, piirang teatatakse päev ette, seadmespetsifikatsiooni ei ole | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Saksamaa | Energiamajanduse seadus, § 17 lõige 2b, paindlik võrguühendamisleping; § 14a väikeste juhitavate koormuste kohta | Leping sisaldab tehnilisi nõudeid tarbimise või sisestamise piiramiseks, mille määrab iga võrguettevõtja | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Elektrimajanduse seadus 2025, §§ 103 ja 104 | Staatiline või dünaamiline netovõimsuse seadeväärtus ühenduspunktis, mille annab võrguettevõtja | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgia, Flandria | Võrguettevõtja toode keskpingeühendustele alates 100 kVA | Telejuhtimiskapp, reaalajas vähendussignaal, reageerimine 3 minutiga, alapingerelee, iga-aastane katse | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgia, Valloonia | Standardsed keskpingelepingud, kinnitatud 2026. aasta juunis | Kindel pluss paindlik võimsus; paindlik osa on mitteaktiivne, kuni võrguettevõtjatel on reaalajas juhtimine | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Taani | Määrus 890/2026 paindlike ühendamislepingute kohta; võrguettevõtja tingimused piiratud võrgujuurdepääsuga ühendamiseks | Määrus: sertifitseeritud energia juhtimissüsteem, mille omadused ja toimivus määratakse võrguettevõtjate meetodites. Võrguettevõtja tingimused: võrguettevõtja võib paigaldise lahutada või seda vähendada; kaugsignaali kadu lahutab selle; eraldi mõõtmine. Põhivõrguettevõtja teatatud meetod jaotusvõrkude tarbimise kohta: vähendamine 12,5 minuti jooksul, katse kõige rohkem üks kord kalendriaastas | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Poola | Energiaseadus, muudetud 2026. aastal, paindlik ühendamisleping | Seaduses täpsustamata; jäetud ühendamistingimustele | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Prantsusmaa | Põhivõrguettevõtja optimeeritud ühendamispakkumine | Hooajaline tundide ajakava, mil sisestamine või tarbimine ei ole lubatud; reaalajasignaali ei ole | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Soome | Põhivõrguettevõtja tingimuslik ühendamisleping, ettevalmistamisel | Võrguettevõtja juhtsignaalid, otsene juhtimisside, reaalajamõõtmised | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Iirimaa | Suurte energiatarbijate ühendamispoliitika, detsember 2025 | Võrguettevõtjad võivad vähendada impordivõimsust või viia selle mittekindlasse staatusesse; kontrolleri spetsifikatsiooni ei ole | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Rootsi | Põhivõrguettevõtja uuring tingimuslike lepingute kohta, juuni 2025 | Koormuse vähendamine ülekoormuse ohu korral; signaali ega seadme spetsifikatsiooni ei ole | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Suurbritannia (väljaspool ELi) | Inseneri soovitus G100, impordi ja ekspordi piiramise skeemid | Kõrvalekalle parandatakse vaikimisi 1 minuti jooksul; rikkeohutu olek 15 s jooksul pärast riket; tüübikatsetus | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Hispaanias, Itaalias, Portugalis ja Ungaris on samuti olemas või ettevalmistamisel instrumendid; me ei ole nende esmaseid tekste tarbimisühenduste kohta veel lugenud ja jätame need välja. Parandusi ja täiendusi ootame teemadena.

## 6 Seos olemasolevate standarditega

GP-FCC ei asenda võrgueeskirja, kaitsestandardit ega side-protokolli. See määratleb nende vahelise käitumise.

- **Side-protokollid** (IEC 60870-5-104, IEC 61850, OpenADR 3, riiklikud reaalajaliidesed) edastavad piirangu. Riiklik lisa nimetab protokolli ja vastendab selle GP-FCC võimsusloaga (kirje NA-30).
- **prEN 50763** (CENELEC, 2026. aastal avalikus arvamusküsitluses) hõlmab paindlikkusteenuste hindamist võrgu vaatenurgast. See käsitleb teenuseid, mitte paindliku ühenduse kontrollerit. Punkt-punktiline võrdlus on pooleli töö.
- **CLC/prTS 50783-1** (juhitavate koormuste nõuded, uus projekt) on lähim Euroopa töökava koormuspoolse juhtimise kohta. Selle tekst ei ole veel avalik.
- **ENA EREC G100** on impordi piiramise kõige täielikum olemasolev riiklik reegel. GP-FCC võtab üle selle töörežiimide eristuse, tüübi kontrollimise ja paigalduse kontrollimise.

Me ei leidnud ühtegi Euroopa ega rahvusvahelist töökava artikli 6a energia juhtimissüsteemi ega selle sertifitseerimise kohta. Kui selline on olemas, andke meile teada.

## 7 Tööversioonist standardini

Valitsus ei tohiks sõltuda ühe ettevõtte dokumendist. Kavandatud tee:

1. **Avalik läbivaatamine** selle tööversiooni üle, avatud kuni 8. jaanuarini 2027, iga märkuse ja selle lahendus avaldatakse.
2. **Pilootprojektid ja sõltumatud teostused.** Hilisemat väljaannet nimetatakse stabiilseks alles pärast vähemalt kahte sõltumatult ehitatud teostust ja ühte hinnatud paigaldust.
3. **CENELECi töökoja kokkulepe.** Töökoda on avatud igale huvitatud osapoolele, seda korraldab riiklik komitee ja selle tulemuseks on 3 aastat kehtiv dokument, millest võib hiljem saada tehniline spetsifikatsioon või Euroopa standard. Seda peab võõrustama riiklik komitee; võrguettevõtjad ja reguleerijad, kes soovivad seda teed, võivad sellest teemana teada anda.
4. **Üleandmine.** Kui tunnustatud asutus võtab töö üle, on selle asutuse tekst ülimuslik ja see hoidla muutub selle katsekomplektiks.

## 8 Mida see tööversioon veel ei paku

- Esimene profiil, S1, hõlmab ühte ühenduspunkti, aktiivvõimsuse importi, korraga ühte ajaliselt piiratud võimsusluba ja kindlat tagavara. Terve aasta ajaplokkide ajakavad, ekspordipiirangud ja mitu toidet vajavad hilisemat profiili.
- Selle suhtes ei ole hinnatud ühtegi riistvara ega objekti. 36 võrdlustesti on võrguühenduseta ja sünteetilised.
- Ükski hindamisasutus ei ole nõustunud selle alusel sertifitseerima.
- Tõlked on masinabil koostatud ja emakeelsed insenerid ei ole neid veel läbi vaadanud. Ingliskeelne tekst on ülimuslik.
