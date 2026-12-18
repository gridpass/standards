> Din hija traduzzjoni assistita mill-magna tal-edizzjoni 0.2.1 (bl-Ingliż) ta' GP-FCC, li għadha ma ġietx riveduta minn inġinier li jitkellem il-Malti bħala l-ilsien nattiv. It-test bl-Ingliż biss huwa l-verżjoni awtorevoli. Il-korrezzjonijiet huma milqugħa fuq https://github.com/gridpass/standards.

# Il-ġbid ta' pajjiż lejn ftehimiet ta' konnessjoni flessibbli

**Gwida għall-ministeri, ir-regolaturi u l-operaturi tas-sistema | Informattiva | Edizzjoni 0.2.1 | 10 ta' Diċembru 2026**

Din il-gwida mhijiex parir legali. Il-fatti legali u nazzjonali nqraw mis-sorsi ċitati fl-10 ta' Diċembru 2026 u jistgħu jinbidlu; iċċekkjaw is-sors qabel ma tistrieħu fuq ringiela.

## 1 Il-lakuna li din l-ispeċifikazzjoni timla

Il-kapaċità tal-grilja għal fabbriki ġodda, ċentri tad-data, ċarġers u ħżin tal-enerġija hija skarsa f'ħafna mill-Ewropa. Ftehim ta' konnessjoni flessibbli jippermetti lil sit jinqabad issa, bil-kundizzjoni li jillimita l-qawwa tiegħu meta n-network ikun ristrett.

Id-dritt tal-UE diġà jitlob dan. Id-Direttiva (UE) 2024/1711 żiedet l-Artikolu 6a mad-Direttiva (UE) 2019/944. L-awtorità regolatorja, jew awtorità kompetenti oħra, "għandha tiżviluppa qafas għall-operaturi ta' sistema ta' trażmissjoni u għall-operaturi ta' sistema ta' distribuzzjoni biex toffri l-possibbiltà li jiġu stabbiliti ftehimiet ta' konnessjoni flessibbli f'żoni fejn il-kapaċità tan-network disponibbli għal konnessjonijiet ġodda tkun limitata jew ma teżistix". L-istess artikolu jagħlaq b'sentenza teknika waħda:

> "L-utent tas-sistema li jaqbad permezz ta' konnessjoni flessibbli tal-grilja għandu jintalab jinstalla sistema ta' kontroll tal-enerġija li tkun iċċertifikata minn ċertifikatur awtorizzat."

Id-Direttiva ma tiddefinix la "sistema ta' kontroll tal-enerġija" u lanqas "ċertifikatur awtorizzat". Fit-testi nazzjonali li qrajna, l-abbozz ta' liġi tal-implimentazzjoni Olandiż u l-ordni eżekuttiva Daniża dwar il-ftehimiet ta' konnessjoni flessibbli biss jirrepetu r-rekwiżit tal-kontrollur iċċertifikat, u l-ebda wieħed ma jgħid x'għandu jagħmel il-kontrollur, kemm malajr, x'jiġri meta jonqos il-link mal-operatur, jew kif titkejjel il-konformità. Għalhekk kull operatur jikteb it-tweġiba tiegħu, kull manifattur jibni skont diversi tweġibiet, u ċertifikat minn pajjiż wieħed ma jfissirx xejn fil-pajjiż ta' wara.

GP-FCC hija tweġiba lesta għal dik is-sentenza: kuntratt tal-imġiba għas-sistema ta' kontroll tal-enerġija (GP-FCC 01) u metodu biex tiġi vvalutata (GP-FCC 02). Hija miftuħa, ħielsa biex tintuża u mhijiex marbuta ma' ebda bejjiegħ jew protokoll.

## 2 Min jiddeċiedi x'inhu

| Mistoqsija | Min jiddeċiedi | Fejn hija miktuba |
|---|---|---|
| L-operaturi jistgħu joffru konnessjonijiet flessibbli, lil min, u meta jsiru rigorużi? | Il-leġiżlatur u r-regolatur | Qafas nazzjonali taħt l-Artikolu 6a |
| Kemm hi kapaċità rigoruża u kemm flessibbli, f'liema blokok ta' żmien, bi x'tariffa tan-network? | L-operatur u l-klijent, fi ħdan il-qafas | Ftehim ta' konnessjoni |
| X'għandu jagħmel il-kontrollur tal-klijent meta jirċievi limitu, jitlef il-link, jerġa' jibda jew jonqos? | **GP-FCC 01** | Rekwiżiti FCC-001 sa FCC-025 |
| Kemm malajr, kemm bi preċiżjoni, fuq liema interface, b'liema kejjel? | Ir-regolatur jew l-operatur | Anness nazzjonali (ara `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kif jiġi vvalutat kontrollur, u liema evidenza turi li limitu nżamm? | **GP-FCC 02** | Livelli L0 sa L3, proċeduri P01 sa P07 |
| Min jista' jivvaluta u jiċċertifika? | L-Istat Membru | Anness nazzjonali, entrati NA-41 u NA-42 |
| Kemm tiswa ksur? | L-operatur u l-klijent | Ftehim ta' konnessjoni, barra minn GP-FCC |

L-ispeċifikazzjoni testrad apposta mill-allokazzjoni tal-kapaċità, mit-tariffi u mis-swieq. Pajjiż jista' jadottaha mingħajr ma jbiddel xejn minn dawn.

## 3 It-tranżizzjoni f'sitt passi

1. **Stabbilixxu l-qafas.** Ittrasponu l-Artikolu 6a: lil min tista' tiġi offruta konnessjoni flessibbli, il-kriterji għall-konverżjoni f'rigoruża, u meta ftehim flessibbli jista' jkun permanenti.
2. **Irreferu għal speċifikazzjoni tal-imġiba.** Fil-qafas jew fit-termini tal-konnessjoni tal-operaturi, semmu l-ispeċifikazzjoni teknika li s-sistema ta' kontroll tal-enerġija trid tissodisfa. It-taqsima 4 tagħti test mudell.
3. **Imlew l-anness nazzjonali.** Stabbilixxu l-valuri determinati nazzjonalment: il-ħin tar-rispons, il-preċiżjoni tal-kejl, l-interface li ġġorr il-limitu, ir-regola tal-fallback. Il-mudell jelenka kull deċiżjoni, 29 b'kollox. L-ewwel verżjoni tista' tkopri klassi waħda ta' klijenti f'livell wieħed ta' vultaġġ.
4. **Semmu l-assessuri.** Iddeċiedu liema korpi jistgħu jivvalutaw kontrollur u jekk valutazzjoni minn Stat Membru ieħor tiġix aċċettata. L-aċċettazzjoni reċiproka tal-valutazzjoni tat-tip (livell L2) hija dak li jagħmel speċifikazzjoni komuni tiswa.
5. **Pilota.** Mexxu numru żgħir ta' konnessjonijiet reali ma' operatur wieħed jew tnejn. Ippubblikaw l-anness nazzjonali, ir-riżultati tal-valutazzjoni u l-problemi misjuba. Ibagħtu l-problemi lill-ispeċifikazzjoni bħala kummenti.
6. **Agħmluha r-regola normali.** Poġġu r-referenza fit-termini standard tal-konnessjoni, iffissaw data minn meta l-konnessjonijiet flessibbli l-ġodda jsegwuha, u rrevedu l-anness kull sena.

Il-passi 2 sa 4 ma jeħtieġu ebda liġi ġdida fil-biċċa l-kbira tas-sistemi; jinsabu fit-termini tal-operaturi approvati mir-regolatur.

## 4 Test ta' referenza mudell

Kliem illustrattiv għall-qafas ta' regolatur jew għat-termini ta' konnessjoni ta' operatur. Adattawh għall-prattika nazzjonali tat-tfassil.

> **Sistema ta' kontroll tal-enerġija.** (1) Utent tas-sistema konness taħt ftehim ta' konnessjoni flessibbli għandu jinstalla u jżomm sistema ta' kontroll tal-enerġija li tikkonforma ma' GP-FCC, edizzjoni [edizzjoni], profil [profil], kif imkomplut mill-anness nazzjonali [referenza].
>
> (2) Il-konformità għandha tintwera b'valutazzjoni fil-livelli meħtieġa mill-anness nazzjonali, imwettqa minn korp rikonoxxut taħt [regola nazzjonali]. Valutazzjoni tat-tip maħruġa fi Stat Membru ieħor taħt l-istess edizzjoni u profil għandha tiġi aċċettata għall-partijiet li l-anness nazzjonali ma jbiddilx.
>
> (3) L-operatur tas-sistema għandu jiddikjara l-limitu, il-perjodu tal-validità tiegħu u l-kapaċità ta' fallback fil-forma definita minn GP-FCC. Il-konformità ma' limitu għandha tiġi stabbilita mill-kejl fil-punt ta' konnessjoni, bil-metodu ta' GP-FCC 02.
>
> (4) Din il-klawżola ma tieħux post ir-rekwiżiti tal-protezzjoni, tas-sikurezza u tal-kwalità tal-enerġija li japplikaw għall-konnessjoni.

Referenza trid isemmi edizzjoni eżatta. GP-FCC illum hija abbozz tax-xogħol; pilota jista' jirreferi għaliha, u t-termini ġenerali vinkolanti għandhom jistennew edizzjoni stabbli (it-taqsima 7).

## 5 Fejn tinsab l-Ewropa

Il-gwida tal-Kummissjoni dwar konnessjonijiet effiċjenti u f'waqthom mal-grilja (C/2025/6703, Diċembru 2025) tgħodd 15-il Stat Membru b'xi forma ta' ftehim ta' konnessjoni flessibbli, fl-operat jew fit-tħejjija. It-tabella turi x'inhu meħtieġ li jagħmel it-tagħmir tal-klijent, għall-konnessjonijiet tad-domanda, fit-testi li stajna niftħu. Ir-rekwiżiti jvarjaw fit-tip, mhux biss fil-valur.

| Pajjiż | Strument | X'għandu jagħmel it-tagħmir tal-klijent | Sors |
|---|---|---|---|
| L-Olanda | Deċiżjonijiet tal-kodiċi tar-regolatur dwar drittijiet ta' trasport mhux rigorużi; abbozz ta' liġi tal-implimentazzjoni 36 990 | Abbozz: sistema ta' kontroll tal-enerġija ċertifikata wara l-punt ta' trasferiment. Prattika kurrenti: dritt ta' trasport għal tal-inqas 85% tas-sigħat, restrizzjoni mħabbra jum qabel, l-ebda speċifikazzjoni tal-apparat | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Il-Ġermanja | Att dwar l-Industrija tal-Enerġija, it-taqsima 17(2b), ftehim ta' konnessjoni flessibbli mal-grilja; it-taqsima 14a għal tagħbijiet żgħar ikkontrollabbli | Il-ftehim fih rekwiżiti tekniċi għall-limitazzjoni tal-irtirar jew tal-injezzjoni, stabbiliti għal kull operatur | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| L-Awstrija | Att dwar l-Industrija tal-Elettriku 2025, it-taqsimiet 103 u 104 | Valur ta' setpoint statiku jew dinamiku għall-qawwa netta fil-punt ta' konnessjoni, issinjalat mill-operatur | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Il-Belġju, il-Fjandri | Prodott tal-operatur għal konnessjonijiet ta' vultaġġ medju minn 100 kVA | Kabinett tat-telekontroll, sinjal ta' tnaqqis f'ħin reali, rispons fi żmien 3 minuti, relé ta' vultaġġ baxx, test annwali | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Il-Belġju, il-Valonja | Kuntratti standard ta' vultaġġ medju approvati f'Ġunju 2026 | Kapaċità rigoruża flimkien ma' waħda flessibbli; il-parti flessibbli inattiva sakemm l-operaturi jkollhom kontroll f'ħin reali | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Id-Danimarka | Ordni Eżekuttiva 890/2026 dwar il-ftehimiet ta' konnessjoni flessibbli; termini tal-operatur għal konnessjoni b'aċċess limitat għan-network | Ordni: sistema ta' kontroll tal-enerġija ċertifikata, li l-proprjetajiet u l-prestazzjoni tagħha jiġu stabbiliti fil-metodi tal-operaturi. Termini tal-operatur: l-operatur jista' jiskonnettja jew inaqqas l-installazzjoni; it-telf tas-sinjal mill-bogħod jiskonnettjaha; kejl separat. Metodu notifikat tal-operatur tas-sistema tat-trażmissjoni għall-konsum fin-networks tad-distribuzzjoni: tnaqqis fi żmien 12.5 minuti, test mhux aktar minn darba kull sena kalendarja | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Il-Polonja | Il-Liġi dwar l-Enerġija kif emendata fl-2026, ftehim ta' konnessjoni flessibbli | Mhux speċifikat fl-istatut; jitħalla għall-kundizzjonijiet tal-konnessjoni | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Franza | Offerta ta' konnessjoni ottimizzata tal-operatur tat-trażmissjoni | Skeda staġjonali tas-sigħat li fihom l-injezzjoni jew l-irtirar mhumiex permessi; l-ebda sinjal dirett | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Il-Finlandja | Ftehim ta' konnessjoni kundizzjonali tal-operatur tat-trażmissjoni, fit-tħejjija | Sinjali ta' kontroll tal-operatur, link dirett ta' kontroll, kejl f'ħin reali | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| L-Irlanda | Politika tal-konnessjoni ta' utenti kbar tal-enerġija, Diċembru 2025 | L-operaturi jistgħu jnaqqsu l-kapaċità tal-importazzjoni jew iqegħduha fi status mhux rigoruż; l-ebda speċifikazzjoni tal-kontrollur | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| L-Iżvezja | Studju tal-operatur tat-trażmissjoni dwar ftehimiet kundizzjonali, Ġunju 2025 | Tnaqqis tat-tagħbija meta jhedded sovrakarigu; l-ebda speċifikazzjoni tas-sinjal jew tal-apparat | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Il-Gran Brittanja (barra mill-UE) | Rakkomandazzjoni tal-Inġinerija G100, skemi ta' limitazzjoni tal-importazzjoni u tal-esportazzjoni | Deviazzjoni kkorreġuta fi żmien 1 minuta b'mod predefinit; stat sikur fi żmien 15 s minn ħsara; ittestjar tat-tip | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanja, l-Italja, il-Portugall u l-Ungerija għandhom ukoll strumenti jew qed iħejju xi wħud; għadna ma qrajniex it-testi primarji tagħhom għall-konnessjonijiet tad-domanda u nħalluhom barra. Il-korrezzjonijiet u t-tiżjidiet huma milqugħa bħala issues.

## 6 Relazzjoni ma' standards eżistenti

GP-FCC ma tieħux post kodiċi tal-grilja, standard tal-protezzjoni jew protokoll tal-komunikazzjoni. Hija tiddefinixxi l-imġiba bejniethom.

- **Il-protokolli tal-komunikazzjoni** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfaces nazzjonali f'ħin reali) iġorru l-limitu. L-anness nazzjonali jisimmi l-protokoll u jimmappjah mal-allowance ta' GP-FCC (entrata NA-30).
- **prEN 50763** (CENELEC, f'inkjesta fl-2026) jkopri l-valutazzjoni tas-servizzi ta' flessibilità mill-perspettiva tan-network. Jikkonċerna s-servizzi, mhux il-kontrollur ta' konnessjoni flessibbli. Tqabbil klawżola b'klawżola huwa xogħol miftuħ.
- **CLC/prTS 50783-1** (rekwiżiti għal tagħbijiet li jistgħu jiġu mqassma, proġett ġdid) huwa l-eqreb punt ta' xogħol Ewropew dwar il-kontroll min-naħa tat-tagħbija. It-test tiegħu għadu mhux pubbliku.
- **ENA EREC G100** hija l-aktar regola nazzjonali eżistenti kompluta għall-limitazzjoni tal-importazzjoni. GP-FCC tadotta s-separazzjoni tagħha tal-istati operattivi, il-verifika tat-tip u l-verifika tal-installazzjoni.

Ma sibna ebda punt ta' xogħol Ewropew jew internazzjonali dwar is-sistema ta' kontroll tal-enerġija tal-Artikolu 6a jew dwar iċ-ċertifikazzjoni tagħha. Jekk teżisti waħda, għidulna.

## 7 Minn abbozz għal standard

Gvern m'għandux ikollu jiddependi fuq dokument ta' kumpanija waħda. Ir-rotta ppjanata:

1. **Reviżjoni pubblika** ta' dan l-abbozz, miftuħa sat-8 ta' Jannar 2027, b'kull kumment u d-dispożizzjoni tiegħu ppubblikati.
2. **Pilota u implimentazzjonijiet indipendenti.** Edizzjoni aktar tard tissejjaħ stabbli biss wara tal-inqas żewġ implimentazzjonijiet mibnija b'mod indipendenti u installazzjoni waħda vvalutata.
3. **Ftehim ta' Workshop tas-CENELEC.** Workshop huwa miftuħ għal kull parti interessata, jitmexxa minn kumitat nazzjonali, u jagħti dokument validu għal 3 snin li aktar tard jista' jsir Speċifikazzjoni Teknika jew Standard Ewropew. Kumitat nazzjonali jrid jospitah; operaturi u regolaturi li jridu din ir-rotta jistgħu jgħidu hekk f'issue.
4. **Trasferiment.** Hekk kif korp rikonoxxut jieħu f'idejh ix-xogħol, it-test ta' dak il-korp jipprevali u dan ir-repożitorju jsir is-suite tat-testijiet tiegħu.

## 8 Dak li dan l-abbozz għadu ma jagħtikx

- L-ewwel profil, S1, jkopri punt ta' konnessjoni wieħed, importazzjoni ta' qawwa attiva, allowance waħda b'limitu ta' żmien kull darba u fallback fiss. L-iskedi ta' blokok ta' żmien għal sena sħiħa, il-limiti tal-esportazzjoni u diversi feeders jeħtieġu profil aktar tard.
- L-ebda ħardwer jew sit ma ġie vvalutat kontrih. Is-36 test ta' referenza huma offline u sintetiċi.
- L-ebda korp ta' valutazzjoni ma qabel li jiċċertifika kontrih.
- It-traduzzjonijiet huma assistiti mill-magna u għadhom ma ġewx riveduti minn inġiniera li jitkellmu l-lingwa nattivament. It-test bl-Ingliż jipprevali.
