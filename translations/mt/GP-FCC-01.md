> Din hija traduzzjoni assistita mill-magna tal-edizzjoni 0.2.1 (bl-Ingliż) ta' GP-FCC, li għadha ma ġietx riveduta minn inġinier li jitkellem il-Malti bħala l-ilsien nattiv. It-test bl-Ingliż biss huwa l-verżjoni awtorevoli. Il-korrezzjonijiet huma milqugħa fuq https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Speċifikazzjoni funzjonali u tal-konformità | Abbozz tax-xogħol pubbliku 0.2 | 9 ta' Diċembru 2026**

Status: speċifikazzjoni teknika proposta ta' GridPass. Mhijiex EN, kodiċi nazzjonali tal-grilja, skema ta' ċertifikazzjoni rikonoxxuta, approvazzjoni ta' installazzjoni jew dikjarazzjoni ta' konformità. L-ebda tagħmir ma huwa ċertifikat minn dan id-dokument. Ippubblikata għal reviżjoni teknika pubblika. Ir-reviżjoni esterna għadha miftuħa. It-test normattiv jinsab fil-klawżoli 1–11 u fl-iskemi elenkati fil-klawżola 2; l-isfond u l-eżempji huma informattivi sakemm ma jkunux indikati espressament mod ieħor.

## 1 Kamp ta' applikazzjoni

1.1 Din l-ispeċifikazzjoni tiddefinixxi l-imġiba osservabbli ta' sistema ta' kontroll tal-enerġija (PCS) min-naħa tal-klijent li tinforza limiti flessibbli tal-importazzjoni ta' qawwa attiva f'punt ta' konnessjoni (PoC) dikjarat wieħed. Tiddefinixxi kuntratt komuni tal-kontroll, mudell tad-data tal-profil tas-sit, u metodu tal-evidenza tal-konformità. PCS tista' tuża kontrolluri lokali, kontrolli tat-tagħbija jew ħżin differenti, sakemm is-sistema vvalutata tagħti l-imġiba meħtieġa.

1.2 L-ewwel profil, **S1**, jappoġġa limitu massimu fiss ta' importazzjoni ta' fallback u allowance waħda tal-importazzjoni, b'limitu ta' żmien, awtorizzata mill-operatur. Dan il-profil jikkontrolla biss l-importazzjoni netta pożittiva ta' qawwa attiva. Allowance ġdida aċċettata tieħu post l-allowance preċedenti b'mod atomiku. Skedi aktar kumplessi jistgħu jiġu implimentati minn profil futur; din il-verżjoni ma titlobx interoperabbiltà ma' ebda protokoll partikolari tal-wajer.

1.3 S1 M'GĦANDUX jintuża bħala l-funzjoni waħdanija tal-kontroll fejn konnessjoni teħtieġ limitazzjoni tal-esportazzjoni, limitazzjoni tal-kurrent tal-fażi jew tal-qawwa apparenti, regolazzjoni tal-vultaġġ jew tal-qawwa reattiva, diversi alimentazzjonijiet limitati b'mod indipendenti, jew limiti ta' emerġenza taħt il-fallback dikjarat. Dawn ir-restrizzjonijiet GĦANDHOM ikunu koperti minn funzjonijiet aċċettati separatament u l-interazzjoni tagħhom GĦANDHA tiġi vvalutata fl-installazzjoni. Il-protezzjonijiet elettriċi u tal-persunal indipendenti huma barra mill-protokoll u jibqgħu effettivi. Dan id-dokument ma jallokax kapaċità, ma jiddefinixxix is-saldu tas-suq, u ma jawtorizzax it-tħaddim attiv.

## 2 Dokumenti normattivi u lingwa

2.1 Il-fajls li ġejjin jagħmlu parti minn din l-edizzjoni: GP-FCC-01.md (imġiba funzjonali); GP-FCC-02.md (metodu tat-test u tal-valutazzjoni); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Il-profil ta' referenza, il-vettori tat-test u l-orakolu offline huma għajnuniet ta' implimentazzjoni spjegattivi, mhux implimentazzjoni normattiva ta' kontrollur. Jekk l-għajnuniet jikkonfliġġu mal-klawżoli normattivi jew mal-iskemi, irrappurtaw id-diskrepanza; l-ebda talba ta' konformità ma tista' tistrieħ fuq il-parti kunfliġġenti sakemm tissolva. Jekk it-test u skema normattiva jikkonfliġġu, l-asserzjoni milquta tiġi mblukkata sakemm issir korrezzjoni editorjali.

2.2 GĦANDU (SHALL) ifisser obbligatorju; M'GĦANDUX (SHALL NOT) ifisser projbit; JENĦTIEĠ (SHOULD) ifisser rakkomandat b'raġuni rreġistrata għal kull devjazzjoni; JISTA' (MAY) ifisser permess. Dawn il-kliem għandhom forza normattiva biss meta jinkitbu bl-ittri kapitali. L-ID numerati tar-rekwiżiti jidentifikaw asserzjonijiet li jistgħu jiġu ttestjati. Il-konformità tintalab kontra din l-edizzjoni eżatta u profil imsemmi, mhux kontra dokument mingħajr verżjoni jew marka kummerċjali.

2.3 Ir-referenzi esterni fil-bibliografija informattiva jiggwidaw l-adozzjoni. Il-liġi applikabbli, id-dokumenti tal-konnessjoni tal-operatur u r-rekwiżiti vinkolanti tas-sikurezza tagħhom jipprevalu. Inkompatibbiltà GĦANDHA timblokka talba ta' installazzjoni S1 sakemm tissolva; profil tal-operatur ma jistax jgħaddi fuq invarjant bil-kwiet.

## 3 Termini u kwantitajiet

| Terminu | Definizzjoni |
|---|---|
| PoC | Il-konfini elettriku wieħed identifikat fil-profil tas-sit, inkluż il-kejjel u l-konduttori kollha fil-kopertura tal-kejl ivvalutata tiegħu. |
| Qawwa tal-importazzjoni P | Qawwa attiva b'sinjal fil-PoC, pożittiva lejn is-sit tal-klijent; negattiva tindika esportazzjoni. Unità: W sħaħ għall-kmandi. |
| F | Il-limitu massimu superjuri miftiehem tal-importazzjoni ta' fallback f'W. Dan il-limitu mhuwiex wegħda ta' provvista jew permess biex jitħaddem tagħmir elettriku ieħor. |
| M | Il-limitu massimu superjuri kuntrattwali massimu tal-importazzjoni f'W fi ħdan S1; F ≤ M. |
| Allowance | Limitu massimu validat li joriġina mill-operatur u intervall ta' validità UTC nofsu miftuħ [from, until). |
| Limitu effettiv L | Limitu superjuri loġiku tal-importazzjoni kkalkulat mill-allowance aċċettata, mit-tħejjija u mill-modalità operattiva. |
| Mira tal-kontroll | Objettiv intern tal-kontroll tal-attwatur. Jista' jkun aktar restrittiv minn L biex iqis l-inċertezza u d-dinamika. |
| Tieqa tat-tranżizzjoni | Perjodu limitat aċċettat espliċitament biex jintlaħaq limitu massimu mnaqqas, li qatt ma jawtorizza devjazzjoni 'l fuq mil-limitu assolut li japplika separatament. |
| Talba protettiva | Talba lill-funzjoni protettiva vvalutata separatament. Mhijiex evidenza li seħħet iżolazzjoni elettrika jew stat limitat tal-importazzjoni. |
| Tħejjija | Konfigurazzjoni, kejl, kapaċità tal-assi, kapaċità ta' fallback, sjieda tal-kontroll, disponibbiltà tal-gard u input ta' awtorità meħtieġa vverifikati. |
| Verdett tat-test | PASS, FAIL, BLOCKED jew UNVERIFIED għal asserzjoni msemmija taħt kundizzjonijiet tat-test iddikjarati. |
| Status elettriku | COMPLIANT, NON_COMPLIANT jew UNVERIFIED kontra envelope elettriku definit b'mod indipendenti. Mhuwiex ekwivalenti għall-verdett tat-test. |

## 4 Konfini tas-sistema u profil tas-sit

**FCC-001 — Konfini.** Il-fornitur GĦANDU jidentifika l-PCS, il-gateway, il-PoC imkejjel, l-elementi finali tal-kontroll, l-interfaces tal-protezzjoni, il-firmware, il-konfigurazzjoni u d-dipendenzi esterni. Il-profil tas-sit GĦANDU jidentifika d-detentur tal-konnessjoni, l-operatur u d-dokument vinkolanti tal-konnessjoni. Il-fornitur GĦANDU jiddikjara separatament il-funzjonijiet ivvalutati meħtieġa mill-1.3.

**FCC-002 — Validazzjoni tal-profil.** Profil GĦANDU jikkonforma mal-iskema tal-profil u mar-regoli semantiċi fl-4.1. Il-oqsma meħtieġa M'GĦANDHOMX jiġu dedotti minn data nieqsa. Profil tal-laboratorju GĦANDU jiġi ddesinjat LAB; M'GĦANDUX jintuża biex jawtorizza konnessjoni installata. Profil operattiv GĦANDU jiġi ddesinjat SITE u jinkludi rekords ta' approvazzjoni identifikati. Referenza bħala sekwenza ta' karattri weħedha ma turix approvazzjoni.

**FCC-003 — Unitajiet u konfini.** Il-PCS GĦANDHA tinterpreta l-limiti massimi bħala W sħaħ mhux negattivi fil-PoC imsemmi, b'sinjal pożittiv tal-importazzjoni. Gateway GĦANDU jikkonverti unitajiet oħra eżattament jew jirrifjuta valur li ma jistax jiġi rappreżentat jew li huwa ambigwu. MVA, kurrent u qawwa attiva M'GĦANDHOMX jiġu trattati bħala interkambjabbli. Il-oqsma kollha tal-ħin fil-kmandi GĦANDHOM ikunu millisekondi Unix UTC sħaħ; l-intervall jinkludi l-bidu tiegħu u jeskludi t-tmiem tiegħu. Il-timers tat-tul GĦANDHOM jużaw bażi tal-ħin monotonika.

4.1 Il-kontrolli semantiċi li ġejjin jikkomplementaw l-JSON Schema. `fallback_w` GĦANDU jkun ≤ `max_import_w`. `margin_w` GĦANDU jkun ≤ `fallback_w`. L-inċertezza massima dikjarata GĦANDHA tkun ≤ `margin_w`. L-intervall tal-kejl GĦANDU jkun ≤ il-budgets tad-detezzjoni u tar-rispons. Il-perjodu tal-evalwazzjoni u l-etajiet massimi tal-kejl u tas-saħħa tal-operatur GĦANDHOM ikunu ≤ il-budget tad-detezzjoni. L-iżball massimu tal-arloġġ u l-iżball tal-allinjament tal-ħin GĦANDHOM ikunu iżgħar mill-intervall tal-kejl; l-assessur GĦANDU jqisom meta jissolvew kampjuni fuq il-limitu. Il-budget tad-detezzjoni GĦANDU jkun ≤ il-budget totali tar-rispons. Il-limitu assolut tat-tranżizzjoni GĦANDU jkun ≤ `max_import_w` u ≥ `fallback_w`. L-identifikatur tal-awtorità u l-epoka GĦANDHOM jaqblu mal-profil mqiegħed in servizz. Profil SITE GĦANDU jispeċifika referenzi tad-dokumenti għat-tranżizzjoni permessa, il-metodu tal-kejl, il-fattibbiltà tal-fallback, il-koordinazzjoni tal-protezzjoni u l-kamp tal-valutazzjoni indipendenti. Jekk kwalunkwe minn dawn il-kundizzjonijiet tibqa' mhux solvuta, it-tħaddim flessibbli GĦANDU jibqa' inibit.

4.2 Il-profili jistabbilixxu valuri għal test jew sit partikolari. M'hemm l-ebda limiti universali ta' żmien ta' rispons jew ta' devjazzjoni għal S1. Il-valuri LAB-S1-01 mogħtija huma sintetiċi u M'GĦANDHOMX jiġu trattati bħala rekwiżiti tal-kodiċi tal-grilja.

## 5 Kuntratt tal-allowance tal-operatur

**FCC-004 — Awtorità.** PCS GĦANDHA taċċetta allowance biss permezz tal-awtorità u tal-mappjar tal-konnessjoni mqiegħda in servizz fil-profil tagħha. L-adapter tat-trasport GĦANDU jipprovdi riżultat tal-validazzjoni tal-oriġini ġustifikat b'mod indipendenti. Il-oqsma JSON huma identifikaturi, mhux awtentikazzjoni. Il-fornitur GĦANDU jiddokumenta l-istabbiliment tal-fiduċja, iċ-ċiklu tal-ħajja tas-sigurtà, il-kwalità tal-arloġġ u d-detezzjoni tat-telf għall-interface attwali.

**FCC-005 — Kmand validu.** Il-kmand kanoniku GĦANDU jissodisfa command.schema.json; jaqbel mal-konnessjoni, mal-awtorità u mal-epoka tal-profil; ikollu sekwenza akbar mill-marka massima aċċettata miżmuma; ikollu from < until; ikollu until > UTC kurrenti; ikollu tul ≤ `max_allowance_ms`; u jkollu F ≤ limitu massimu ≤ M. PCS GĦANDHA tirrifjuta kmand li jfalli kwalunkwe kontroll u tirreġistra r-raġuni. L-ebda kmand invalidu M'GĦANDU jirrilassa limitu eżistenti. Bidla tal-profil jew bidla tal-epoka tal-awtorità GĦANDHA tuża proċess tat-tqegħid in servizz awtorizzat separatament waqt li t-tħaddim flessibbli jkun inibit; kmand ma jistax jitlob reset tal-epoka.

**FCC-006 — Sostituzzjoni atomika.** L-aċċettazzjoni GĦANDHA tikkommetti b'mod durabbli l-marka massima tas-sekwenza qabel l-użu flessibbli tal-kmand. L-aċċettazzjoni GĦANDHA tieħu post l-allowance preċedenti kollha kemm hi; ma hemm l-ebda unjoni, ringiela jew kontinwazzjoni impliċita. Kmand li jibda fil-futur ineħħi l-permess flessibbli preċedenti immedjatament; is-sit juża F sakemm jibda l-intervall il-ġdid. Min joħroġ il-kmandi GĦANDU jqis din ir-regola tas-sostituzzjoni. Ir-rifjut GĦANDU jħalli l-allowance aċċettata preċedenti mhux mibdula, soġġetta għar-regoli tagħha stess ta' skadenza u ħsara.

**FCC-007 — Validità tal-ħin.** Fil-bidu eżatt ta' intervall validu l-allowance issir eliġibbli; fit-tmiem eżatt tieqaf tkun eliġibbli. Permess nieqes, invalidu, skadut jew li għadu ma ġiex attiv M'GĦANDUX jimplika aċċess għal M. Il-PCS GĦANDHA tinibixxi l-użu flessibbli meta l-kwalità tal-arloġġ tkun invalida, u M'GĦANDHIEX terġa' tirrestawra permess sostitwit wara korrezzjoni tal-ħin. Riavvjar GĦANDU jżomm il-livell minimu tas-sekwenza aċċettata iżda GĦANDU iħassar l-allowance l-qadima u jeħtieġ kmand frisk u riarmar. Jekk il-livell minimu tas-sekwenza ma jistax jiġi stabbilit, il-PCS GĦANDHA tinibixxi l-użu flessibbli sakemm jitlesta proċess ġdid awtorizzat tat-tqegħid in servizz.

## 6 Imġiba operattiva

**FCC-008 — Tħejjija.** Il-PCS GĦANDHA timmonitorja u tesponi d-deċiżjonijiet Booleani li ġejjin: profil imqiegħed in servizz u stat tas-sekwenza durabbli validi; passaġġ tal-operatur f'saħħtu; arloġġ f'saħħtu; kejl tal-PoC f'saħħtu; disponibbiltà tal-attwaturi biżżejjed; gard indipendenti lest meta meħtieġ; sjieda esklussiva tal-kontroll valida; fallback sostenibbli fattibbli. Kull deċiżjoni GĦANDHA jkollha sors dokumentat u perjodu ta' validità. Deċiżjoni meħtieġa nieqsa, skaduta jew inċerta GĦANDHA tiġi ttrattata bħala falza. L-aġġornamenti meħtieġa tas-saħħa tal-kejl u tal-passaġġ tal-operatur GĦANDHOM ikunu fil-limiti tal-età tal-profil. Il-PCS GĦANDHA tevalwa t-tħejjija meħtieġa u l-limitu effettiv mill-inqas darba f'kull perjodu ta' evalwazzjoni dikjarat, inkluż fil-konfini tal-iskeda dikjarat fi ħdan it-tolleranza tal-ħin tiegħu. Il-preċiżjoni tal-arloġġ u tal-ħin tal-kejl għandha tiġi vvalutata kontra l-limiti dikjarati. Gard meħtieġ ma jsirx indipendenti sempliċement billi jitħaddem proċess ieħor.

**FCC-009 — Avvjar u armar.** L-avvjar u r-riavvjar GĦANDHOM jibdew diżarmati, mingħajr allowance attiva. Riarmar lokali awtorizzat espliċitu GĦANDU jiġi aċċettat biss jekk id-deċiżjonijiet kollha meħtieġa tat-tħejjija jkunu veri u allowance valida u mhux skaduta tkun ġiet aċċettata mill-avvjar jew mill-aħħar ħsara. Ir-riarmar M'GĦANDUX waħdu jkabbar il-limitu massimu. Riarmar rifjutat M'GĦANDUX jibdel l-istat armat eżistenti. Il-PCS GĦANDHA timplimenta biss il-kombinazzjonijiet ta' modalità/limitu fit-Tabella 1.

**FCC-010 — Għażla tal-limitu.** Meta d-deċiżjonijiet kollha tat-tħejjija jkunu veri u l-PCS tkun armata, L GĦANDU jkun daqs il-limitu massimu kurrenti tal-allowance fl-intervall tal-validità tagħha; inkella L GĦANDU jkun daqs F. Jekk tkun meħtieġa talba protettiva, il-limitu massimu loġiku jibqa' F iżda l-istat elettriku ma jiġix stabbilit minn dak l-output. Il-PCS GĦANDHA tipprevjeni li talba ta' ottimizzazzjoni, superviżjoni jew assi żżid L. Il-mira interna GĦANDHA tqis il-marġni kkonfigurat u r-restrizzjonijiet operattivi dikjarati; il-mira mhijiex prova ta' konformità.

**FCC-011 — Trattament tal-ħsarat.** It-telf ta' kwalunkwe deċiżjoni meħtieġa tat-tħejjija GĦANDU jneħħi l-armar tal-PCS u iħassar l-allowance kurrenti qabel ma jkun jista' jagħti aktar drittijiet flessibbli. Il-PCS GĦANDHA titlob rispons protettiv ivvalutat separatament jekk il-validità tal-konfigurazzjoni/sekwenza, il-kejl, il-kapaċità tal-attwaturi, il-gard, is-sjieda tal-kontroll jew il-fallback sostenibbli ma jkunux disponibbli. Meta biss it-tħejjija tal-link jew tal-arloġġ tkun falza u l-prerekwiżiti kollha tal-fallback jiġu sodisfatti, il-PCS GĦANDHA titlob limitazzjoni ta' fallback. Id-detezzjoni tat-telf GĦANDHA tissodisfa l-budget tad-detezzjoni tal-profil. Ir-rispons fiżiku indipendenti GĦANDU jissodisfa l-budget sħiħ tar-rispons imkejjel mill-okkorrenza tal-ħsara definita mit-test, mhux sempliċement mill-allarm tal-kontrollur.

**FCC-012 — Irkupru.** L-irkupru tal-komunikazzjoni, tas-sinkronizzazzjoni tal-ħin jew ta' prerekwiżit ieħor M'GĦANDUX jirrestawra allowance mħassra jew jerġa' jarma s-sistema awtomatikament. Il-PCS GĦANDHA teħtieġ kmand validu frisk u riarmar awtorizzat espliċitu wara li t-tħejjija terġa' lura. Il-marka massima GĦANDHA tgħix wara l-ħsara. Il-PCS GĦANDHA tirrifjuta l-kmandi sakemm kwalunkwe deċiżjoni tat-tħejjija tkun falza. L-iskadenza normali tal-allowance mingħajr ħsara ma tneħħix l-armar tal-PCS; allowances validi aċċettati aktar tard jistgħu jsiru eliġibbli waqt li tibqa' armata.

**FCC-013 — Sjieda u trasferiment.** L-installazzjoni vvalutata GĦANDHA tiżgura li l-passaġġ awtorizzat biss tal-kontroll jista' jagħti jew iżomm tħaddim flessibbli. It-trasferiment tal-kontroll, il-manutenzjoni ppjanata u l-għeluq GĦANDHOM ineħħu l-armar jew jittrasferixxu għal passaġġ ivverifikat ta' infurzar limitat qabel ma jiġi rilaxxat l-awtorità; ir-riċevitur u l-limitu effettiv tiegħu GĦANDHOM jiġu vverifikati. Azzjonijiet bil-ħin maħruġa mis-sid preċedenti M'GĦANDHOMX iżidu l-limitu aċċettat. L-installazzjoni GĦANDHA tevalwa d-dipendenzi komuni u r-rispons attwali tal-element finali.

**Tabella 1 — Għażla ordnata tal-modalità f'kull evalwazzjoni.** Evalwaw minn fuq għal isfel. Funzjoni protettiva aktar restrittiva tibqa' awtorevoli irrispettivament minn dawn il-modalitajiet. F fiss huwa limitu massimu loġiku anki jekk l-infurzar fiżiku mhux disponibbli.

| Kundizzjoni | Modalità | L | Armat / allowance |
|---|---|---|---|
| Tħejjija falza tal-konfigurazzjoni/sekwenza, tal-kejl, tal-attwatur, tal-gard, tas-sjieda jew tal-fallback | PROTECTIVE_REQUESTED | F | Falz / imħassra |
| Inkella link jew arloġġ falz | FALLBACK | F | Falz / imħassra |
| Kollox lest; mhux armat | INHIBITED | F | Falz / miżmuma biss jekk għadha kif ġiet aċċettata |
| Kollox lest; armat; allowance attiva | ENFORCING | Limitu massimu tal-allowance | Veru / miżmuma |
| Kollox lest; armat; l-ebda allowance attiva | FALLBACK | F | Veru / miżmuma sal-iskadenza |

6.1 F'instant wieħed ta' evalwazzjoni, applikaw l-ewwel ir-riavvjar; imbagħad it-tħejjija u l-iskadenza; imbagħad il-validazzjoni tal-kmand u s-sostituzzjoni atomika; imbagħad ir-riarmar awtorizzat; imbagħad l-għażla tal-modalità u ta' L. Ħsara f'dak l-instant tieħu preċedenza fuq kmand jew riarmar. It-tħejjija tiġi evalwata qabel ma jiġi attivat kwalunkwe tagħbija fiżika flessibbli. Il-mudell loġiku ta' referenza jikkonsma deċiżjonijiet ta' tħejjija vvalidati u timestamps sintetiċi; ma jimplimentax gateway reali, watchdog jew attwatur protettiv.

## 7 Prestazzjoni fiżika u ammissjoni sostenibbli

**FCC-014 — Każ tal-ammissjoni.** Qabel ma jiġi attivat it-tħaddim flessibbli, l-installazzjoni GĦANDHA turi rispons limitat fattibbli għat-tul miftiehem u għall-agħar kundizzjonijiet ivvalutati, bl-użu tal-assi kontrollabbli attwali, tal-enerġija li tista' tintuża, tal-qawwa, tar-rispons u tar-riżervi. Il-każ tal-fallback GĦANDU jidentifika l-istat finali sostenibbli wara li l-ħżin finit jiġi eżawrit. Kapaċità mhux magħrufa jew insuffiċjenti GĦANDHA tinibixxi t-tħaddim flessibbli. Il-qawwa nominali jew tbassir tal-ottimizzazzjoni weħedhom M'GĦANDHOMX jgħoddu bħala evidenza tal-kapaċità.

**FCC-015 — Rispons imkejjel.** Il-PCS u l-funzjonijiet esterni vvalutati tagħha GĦANDHOM jilħqu l-envelope elettriku stabbilit b'mod indipendenti f'GP-FCC-02. Il-ħin sħiħ tar-rispons jinkludi d-detezzjoni tal-ħsara, il-komunikazzjoni, il-kontroll, il-moviment tal-attwatur u l-istabbilizzazzjoni. Il-profil GĦANDU jiddefinixxi l-event ta' referenza, il-budget tad-detezzjoni, il-budget sħiħ tar-rispons u l-envelope permess tat-tranżizzjoni. Kull bidla 'l isfel tal-limitu GĦANDHA tiġi ttrattata b'mod indipendenti; bidla 'l isfel aktar tard M'GĦANDHIEX testendi skadenza tar-rispons preċedenti. Żieda awtorizzata tista' tieħu post biss l-obbligu preċedenti applikabbli meta l-permess il-ġdid ikun attwalment validu. Jekk l-ebda allowance tat-tranżizzjoni ma tiġi aċċettata espliċitament (`transition_allowed=false`), l-ebda waħda ma tiġi dedotta.

**FCC-016 — Assigurazzjoni tal-kejl.** Is-sit GĦANDU jipprovdi kejl ta' referenza indipendenti għall-verifika fil-PoC. Il-kopertura tal-kejl, is-sinjal, il-proporzjonijiet CT/VT, l-inċertezza, l-allinjament tal-ħin, l-intervall, il-kwalità u t-trattament tad-data nieqsa GĦANDHOM jiġu vverifikati. Il-konferma tal-wasla, il-qawwa mitluba tal-assi u l-qawwa kkalkulata tal-batterija M'GĦANDHOMX jissostitwixxu l-importazzjoni mkejla tal-PoC. L-istrument m'għandux jiġi preżunt preċiż sempliċement għax żewġ proċessi tas-software jaqblu.

**FCC-017 — Azzjoni finali.** L-installazzjoni GĦANDHA tivverifika r-rispons limitat sħiħ, inkluża attwazzjoni parzjali jew falluta, telf tat-tħaddim tal-kontrollur jew tal-provvista tal-kontroll, telf tal-kejl meħtieġ, u d-dipendenzi komuni rilevanti. Talba protettiva jew allarm M'GĦANDHOMX jiġu ttrattati bħala konformità elettrika milħuqa. It-tfassil protettiv GĦANDU jirrispetta r-rekwiżiti applikabbli tas-sikurezza tal-persunal, tal-protezzjoni elettrika u tat-tagħbijiet kritiċi. Jekk ma jistgħux jiġu rrikonċiljati, l-installazzjoni mhix eliġibbli għal dan il-profil.

**FCC-018 — Restawr u kwalità tas-servizz.** Il-PCS GĦANDHA tosserva l-limitu effettiv kurrenti waqt ir-restawr u r-it-tiċċarġjar mill-ġdid. Il-profil GĦANDU jiddikjara r-rata permessa tar-restawr u l-politika tar-restawr ivvalutata separatament. Żieda kmandata fil-mira interna tal-qawwa M'GĦANDHIEX taqbeż ir-rampa massima tal-irkupru tal-profil; sit b'metodu differenti meħtieġ tal-irkupru għandu jiddokumenta l-interazzjoni approvata u jibqa' fi ħdan dan il-limitu. L-installazzjoni GĦANDHA tirreġistra separatament mill-konformità mal-limitu elettriku l-kapaċità addizzjonali li tista' tintuża, it-tul tar-restrizzjoni, id-disponibbiltà, ir-riżerva tal-enerġija u l-interruzzjonijiet tal-klijenti; ebda kapaċità minima utli ma hija implikata minn talba ta' konformità S1.

## 8 Evidenza u deċiżjonijiet

**FCC-019 — Rekords tal-events.** Il-PCS GĦANDHA żżomm jew tesporta rekord allinjat fil-ħin tal-identità tal-profil u tal-konfigurazzjoni, tal-allowance riċevuta u r-riżultat tal-validazzjoni, tat-tranżizzjonijiet tat-tħejjija, tal-limitu effettiv, tal-modalità operattiva, tal-azzjonijiet tal-kmand, tal-feedback finali, tal-kampjuni tal-kejjel u tal-kwalità tad-data. Id-data tas-sors u d-data derivata GĦANDHOM ikunu distinguibbli. Il-kejl indipendenti tat-test GĦANDU jinżamm separatament mill-kejl irrappurtat mill-kontrollur.

**FCC-020 — Kopertura u inċertezza.** L-assessur GĦANDU japplika r-regoli tal-osservazzjoni f'GP-FCC-02. Data nieqsa, skaduta, mhux allinjata jew inċerta M'GĦANDHOMX jistabbilixxu l-konformità. Ksur osservat GĦANDU jibqa' viżibbli anki jekk intervalli oħra ma jkunux ivverifikati. Il-medja tal-kejl M'GĦANDHIEX taħbi ksur fit-tieqa tal-osservazzjoni definita fil-profil.

**FCC-021 — Integrità u disponibbiltà tal-evidenza.** L-evidenza GĦANDHA tkun marbuta mal-implimentazzjoni eżatta ttestjata, mal-konfigurazzjoni, mal-istimolu, mal-istrument u mal-bażi tal-ħin. L-assessur GĦANDU jirreġistra checksums u l-kustodja tar-rekords esportati. Falliment tal-ilogging GĦANDU jiġi dikjarat u M'GĦANDUX iwaqqaf l-infurzar meħtieġ. It-telf tal-evidenza meħtieġa GĦANDU jiġi ttrattat mill-politika operattiva miftiehma; checksum ma jistabbilixxix il-verità fiżika.

**FCC-022 — Verdetti separati.** Ir-rekord tar-riżultat GĦANDU jikkonforma ma' result.schema.json u jiddistingwi l-verdett tat-test, l-istatus elettriku osservat, il-kapaċità, il-modalità operattiva u l-kwalità tal-evidenza. Test negattiv jista' jgħaddi għax ħsara ġiet rifjutata jew ittrattata sewwa anki meta l-istatus elettriku osservat ikun NON_COMPLIANT. L-ebda talba tat-test M'GĦANDHA tkun ibbażata fuq test mhux esegwit jew imblukkat.

## 9 Valutazzjoni u ċiklu tal-ħajja

**FCC-023 — Kamp tat-talba.** Il-fornitur GĦANDU jiddikjara l-edizzjoni u l-profil appoġġati, il-ħardwer/software/konfigurazzjoni ttestjati, l-interface, il-konfini tal-installazzjoni, l-esklużjonijiet u l-evidenza. Riżultat loġiku tat-test tal-konformità mhuwiex valutazzjoni fiżika tat-tip, aċċettazzjoni tas-sit jew ċertifikat statutorju. Talba GĦANDHA tidentifika liema livell ta' valutazzjoni f'GP-FCC-02 tlesta.

**FCC-024 — Bidliet.** Il-fornitur u s-sid tas-sit GĦANDHOM iżommu klassifikazzjoni tal-bidliet: A, parametru fi ħdan firxa diġà vvalutata b'validazzjoni dokumentata; B, bidla fl-imġiba/software li teħtieġ regressjoni u testijiet fiżiċi milquta; C, bidla fis-sit jew fl-assi/topoloġija li teħtieġ reviżjoni tal-installazzjoni u testijiet tat-tqegħid in servizz milquta; D, bidla fil-kamp tal-valutazzjoni li teħtieġ deċiżjoni tal-korp indipendenti. Bidliet mhux ikklassifikati GĦANDHOM jissospendu l-attivazzjoni flessibbli jew it-talba milquta sakemm jiġu riveduti. L-operatur u kwalunkwe ċertifikatur iżommu s-setgħa tagħhom stess ta' approvazzjoni tal-bidliet.

**FCC-025 — Responsabbiltà operattiva.** Id-detentur tal-konnessjoni GĦANDU jżomm ir-responsabbiltà għall-konnessjoni u għall-pjan operattiv aċċettat tas-sit. Il-fornitur GĦANDU jipprovdi proċeduri dokumentati ta' tqegħid in servizz, verifika perjodika, rappurtar ta' inċidenti, appoġġ u rkupru tal-konfigurazzjoni. L-operatur applikabbli u l-korp indipendenti ta' valutazzjoni GĦANDHOM jiddeterminaw l-aċċettazzjoni u r-rikonoxximent tagħhom stess. L-approvazzjoni tas-sit hija barra mis-setgħa tal-awtur.

## 10 Adozzjoni u estensjoni

10.1 L-implimentazzjonijiet jistgħu jużaw rappreżentazzjonijiet u interfaces interni oħra jekk jirriproduċu s-semantika S1 u jipprovdu l-evidenza meħtieġa. S1 ma jispeċifikax protokoll tal-wajer, livell ta' integrità tas-sikurezza, valutazzjonijiet tat-tagħmir jew marka ta' ċertifikazzjoni. Il-profil attwali tat-telekontroll u l-valutazzjoni tas-sigurtà tiegħu jaqgħu fil-proċess tal-approvazzjoni tas-sit. L-ebda servizz proprjetarju ta' GridPass mhu meħtieġ biex jiġu implimentati r-rekords kanoniċi.

10.2 Profil futur għal għoti skedat ta' diversi intervalli, qawwa bidirezzjonali, restrizzjonijiet ta' PoC multipli jew fallback dinamiku jrid jiddefinixxi l-iskema, is-semantika u t-testijiet tiegħu stess. M'għandux jiġi ppreżentat bħala S1 taħt verżjoni mhux mibdula.

## 11 Dikjarazzjoni ta' konformità

Implimentazzjoni GĦANDHA tiddikjara liema rekwiżiti FCC applikabbli ġew ivvalutati. Id-dikjarazzjoni ta' konformità GĦANDHA telenka kull rekwiżit u r-riżultat tat-test jew tal-ispezzjoni tiegħu, inklużi l-esklużjonijiet u l-ostakli, u tidentifika l-profil eżatt u l-konfini tal-valutazzjoni. Valutazzjoni sħiħa applikabbli biss tista' tappoġġja talba ta' konformità ma' dak il-kamp. Abbozz pubbliku, validazzjoni tal-iskema jew suite tal-orakolu ta' referenza li tgħaddi M'GĦANDHOMX jiġu deskritti bħala ċertifikat tal-prodott jew permess biex isir konnessjoni.

## Bibliografija informattiva

Dawn is-sorsi infurmaw is-separazzjoni tar-rekwiżiti, tal-mudelli tad-data u tal-verifika. Ma ġewx adottati kollha kemm huma, u d-drittijiet tal-awtur tagħhom jibqgħu mas-sidien rispettivi tagħhom. Ma titlobx konformità EN klawżola b'klawżola.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification u https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 ta' Novembru 2026), official public scope (referenza tal-Amerika ta' Fuq biss): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 u RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ u https://www.rfc-editor.org/info/rfc8174/
