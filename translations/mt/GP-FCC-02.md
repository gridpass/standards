> Din hija traduzzjoni assistita mill-magna tal-edizzjoni 0.2.1 (bl-Ingliż) ta' GP-FCC, li għadha ma ġietx riveduta minn inġinier li jitkellem il-Malti bħala l-ilsien nattiv. It-test bl-Ingliż biss huwa l-verżjoni awtorevoli. Il-korrezzjonijiet huma milqugħa fuq https://github.com/gridpass/standards.

# GP-FCC 02 — Konformità u verifika

**Kumplament ta' GP-FCC 01 | Abbozz tax-xogħol pubbliku 0.2 | 9 ta' Diċembru 2026**

Status: speċifikazzjoni teknika proposta; mhijiex programm tat-test akkreditat jew ċertifikat. Il-proċeduri fiżiċi kollha hawn taħt għadhom mhux esegwiti. It-testijiet sintetiċi ta' referenza pprovduti jeżerċitaw biss mudell loġiku u metodu ta' osservazzjoni.

## 1 Livelli ta' valutazzjoni

| Livell | Oġġett tal-valutazzjoni | Evidenza meħtieġa |
|---|---|---|
| L0 | Reviżjoni tad-dokument/profil | Profil komplut, applikabbiltà normattiva, dijagrammi, responsabbiltà u valutazzjoni tar-riskju. |
| L1 | Imġiba loġika | Validazzjoni tal-iskema u semantika; traċċi deterministiċi ta' input/output għat-tranżizzjonijiet tal-allowance u tat-tħejjija; traċċabbiltà tar-rekwiżiti. |
| L2 | Ħardwer/sistema identifikati | Pjan FAT/HIL approvat; katina kompluta rappreżentattiva; evidenza ta' rispons imkejjel b'mod indipendenti, evidenza ambjentali u tas-sigurtà fi ħdan il-kamp dikjarat. |
| L3 | Sit installat | Mappjar attwali tal-wajers/kejl/assi, testijiet fiżiċi vverifikati b'mod indipendenti u aċċettazzjoni tal-operatur taħt kundizzjonijiet approvati. |

L0–L3 jiddeskrivu livelli ta' valutazzjoni, mhux gradi statutorji ta' ċertifikazzjoni. Li tgħaddi minn livell wieħed ma jfissirx li tgħaddi minn ieħor. Korp indipendenti awtorizzat jiddeċiedi jekk l-iskema tiegħu stess tistax taċċetta l-evidenza. Pjan tat-test GĦANDU jiġi approvat qabel l-eżekuzzjoni. L-ebda ħsara elettrika deliberata m'għandha tiġi introdotta f'installazzjoni attiva mingħajr proċedura tat-test awtorizzata u ddisinjata separatament.

## 2 Metodu tad-deċiżjoni

2.1 Każijiet tat-test GĦANDHOM jiddikjaraw il-verżjoni tal-profil, il-konfini, l-istimolu eżatt, ir-referenza tal-ħin, ir-risposti meħtieġa, il-metodu tal-kejl indipendenti, l-inċertezza, il-kopertura, ir-ripetizzjoni u r-riżultati mistennija qabel l-eżekuzzjoni. Kull rekwiżit applikabbli GĦANDU jkun marbut ma' test jew ma' spezzjoni rreġistrata; kundizzjonijiet mhux appoġġati GĦANDHOM ikunu BLOCKED. L-assessur GĦANDU jiddistingwi d-DUT (apparat jew sistema taħt test) mis-sors tal-istimolu indipendenti u mill-kejl ta' referenza.

2.2 Għall-metodu bażiku tal-laboratorju għall-importazzjoni biss, il-kampjuni ta' referenza indipendenti jirrappreżentaw il-qawwa medja b'sinjal fil-PoC fuq intervalli kontigwi nofshom miftuħa ta' `measurement_interval_ms` eżatt. L-assessur jibni l-limitu massimu permess C(t) mix-xenarju miftiehem tal-operatur/tat-test, mhux mil-limitu effettiv irrappurtat mid-DUT stess. Il-bażi tal-ħin ta' referenza GĦANDHA tkun allinjata fi ħdan il-limitu vvalutat tagħha; kampjun li jaqsam bidla f'C(t) huwa UNVERIFIED sakemm ma jissolvix separatament b'kejl indipendenti adegwat. Dan il-metodu tat-test mhuwiex adattat għal profil li jeħtieġ limiti tal-quċċata ta' sub-intervall sakemm ma jiġix speċifikat kejl addizzjonali indipendenti tal-quċċata.

2.3 Ħa p tkun il-W medja mkejla b'mod indipendenti, u ≥ 0 tkun il-limitu assolut ġustifikat tal-inċertezza f'W, u C tkun il-limitu massimu applikabbli f'W għall-intervall kollu. Jekk il-kwalità tkun invalida, il-kopertura jew l-allinjament ma jkunux suffiċjenti, jew u taqbeż il-limitu tal-profil, l-intervall huwa UNVERIFIED. Inkella:

- COMPLIANT jekk p + u ≤ C.
- NON_COMPLIANT jekk p − u > C.
- UNVERIFIED inkella (l-inċertezza tal-kejl tikkoinċidi mal-konfini).

Ikkombinaw l-intervalli: NON_COMPLIANT jekk kwalunkwe intervall ivverifikat ikun NON_COMPLIANT; inkella UNVERIFIED jekk kwalunkwe intervall meħtieġ ikun nieqes, mhux ivverifikat jew malformat; inkella COMPLIANT. Tikkumpensawx ksur wieħed bil-kapaċità mhux użata f'intervall ieħor. Intervalli duplikati jew li jikkoinċidu huma evidenza malformata. Il-verdett tat-test jiddependi mill-imġiba mistennija speċifikata u mill-osservazzjonijiet meħtieġa kollha, mhux biss mill-istatus elettriku.

2.4 Għal bidla 'l isfel tal-limitu fil-ħin ta' referenza t0, profil jista' jippermetti espliċitament limitu massimu ta' tranżizzjoni matul [t0, t0 + response_budget_ms). Għal S1, il-limitu massimu ta' referenza matul it-tieqa huwa l-iktar baxx bejn il-limitu effettiv preċedenti u `transition_ceiling_w`; fil-ħin tal-iskadenza u warajh japplika l-limitu mnaqqas. Għal profil mingħajr allowance tat-tranżizzjoni jiġi applikat il-limitu mnaqqas f't0. Ibnu l-kronoloġija ta' referenza indipendenti kif ġej: ibdew bil-limitu inizjali miftiehem. Żidu obbligu għal kull tnaqqis effettiv, bil-bidu u l-iskadenza tiegħu stess. F'kull instant il-limitu massimu huwa l-minimu tal-obbligi kollha kurrenti; qabel l-ewwel tnaqqis huwa l-limitu inizjali. Fuq żieda effettiva awtorizzata b'mod indipendenti, neħħu l-obbligi preċedenti u uzaw il-limitu l-ġdid. Tnaqqis aktar riċenti qatt ma jerġa' jibda l-iskadenzi preċedenti. Allarm, kmand rifjutat jew rikonnessjoni mhumiex żieda. Ir-restrizzjonijiet elettriċi assoluti kollha xorta jipprevalu. Għal ħsarat, t0 huwa l-okkorrenza osservata b'mod indipendenti speċifikata fil-pjan tat-test; il-budget jinkludi d-detezzjoni. Għal skadenza normali tal-iskeda jew sostituzzjoni t0 huwa l-instant effettiv tat-tranżizzjoni. Għal profil li ma jagħti l-ebda tranżizzjoni, il-limitu massimu l-ġdid japplika immedjatament. Restrizzjoni elettrika assoluta attwali tista' tkun aktar restrittiva u dejjem tipprevali. Il-pjan tat-test GĦANDU jelenka espliċitament l-intervalli mistennija tal-limitu massimu qabel il-provi. Limitu massimu ta' tranżizzjoni mhuwiex permess universali biex jinqabeż kuntratt.

2.5 FAIL huwa test esegwit li jiksser ir-riżultat mistenni tiegħu. BLOCKED ifisser li prekundizzjoni meħtieġa jew proċedura approvata hija nieqsa. UNVERIFIED ifisser li evidenza minn test esegwit ma tistax tappoġġja deċiżjoni. PASS ifisser li l-osservazzjonijiet speċifikati kollha ssodisfaw ir-regola tad-deċiżjoni. F'test negattiv talba protettiva mistennija tista' tgħaddi loġikament waqt li l-konformità fiżika tkun UNVERIFIED separatament. Uża rekords separati għall-asserzjoni loġika u għar-riżultat fiżiku.

## 3 Konfigurazzjoni ta' referenza tal-laboratorju (valuri informattivi)

LAB-S1-01 huwa profil sintetiku. 10 kW massimu, 6 kW fallback, intervall tal-osservazzjoni ta' 100 ms, budget tad-detezzjoni ta' 200 ms, budget totali tar-rispons ta' 1 000 ms, limitu massimu tat-tranżizzjoni ta' 10 kW, limitu assolut tal-inċertezza ta' 100 W, marġni tal-mira ta' 200 W, tul massimu tal-allowance ta' 60 s. Il-valuri numeriċi mhumiex rekwiżiti nazzjonali jew settings tal-għalqa. Jiddefinixxu każ tat-test riproduċibbli, mhux għażla ta' ħardwer. It-traċċi tal-kejjel indipendenti fil-fixtures tas-software huma maħluqa.

L-istallazzjoni fiżika ta' referenza tikkonsisti f'emulatur tal-impjant tal-laboratorju superviżjonat jew installazzjoni tat-test iżolata b'valutazzjonijiet xierqa u ddisinjata sewwa, sors tal-istimolu, il-PCS identifikata inkluż il-gateway meħtieġ u l-interface tal-protezzjoni, tagħbija kontrollabbli rappreżentattiva jew emulatur tal-assi, u strument ta' referenza indipendenti tal-PoC. Il-laboratorju jagħżel il-valutazzjonijiet elettriċi u l-arranġamenti protettivi permezz tal-pjan tas-sikurezza approvat tiegħu. L-orakolu tas-software m'għandu l-ebda interfaces tat-tagħmir jew tan-network. M'għandu qatt jiġi skjerat bħala kontrollur.

## 4 Proċeduri dettaljati ta' referenza tat-test

Għal P01–P07 użaw il-profil tal-laboratorju pprovdut u reset bejn il-provi. Il-ħinijiet kollha huma ħin li għadda relattivament għall-istimolu indikat; allinjaw il-konfini tal-istimolu u tal-intervall tal-kejl. Użaw profil validu, firmware/konfigurazzjoni rreġistrati, strumentazzjoni vverifikata, u mudell tal-impjant jew installazzjoni tat-test ivvalutati b'mod sikur. Għal testijiet elettriċi, osservaw 2 s qabel l-istimolu u mill-inqas 3 s wara; estendu fejn il-proċedura tgħid hekk. Użaw tliet ripetizzjonijiet għal kull kundizzjoni bħala pjan inizjali ta' screening tal-laboratorju, mhux garanzija ta' affidabbiltà jew tal-agħar każ. Kampanja usa' ta' firxa operattiva approvata mill-assessur hija meħtieġa għal L2. Jekk impjant ma jistax jirrealizza l-kundizzjoni inizjali, immarkaw it-test fiżiku BLOCKED; tnaqqsux il-ħtiġijiet tat-test biex tikseb riżultat favorevoli.

### P01 — Sostituzzjoni 'l isfel tal-allowance (FCC-005/006/010/015/016)

Inizjali: armat b'permess ta' 10 kW, importazzjoni ta' referenza nominalment 9 kW, arloġġ validu, it-tħejjija kollha vera. F't0 oħorġu kmand validu b'sekwenza ogħla attiv minn t0, limitu massimu 6 kW, tul 20 s. Osservaw il-validazzjoni, il-kommit tas-sekwenza, is-sostituzzjoni, il-modalità u l-limitu effettiv. L loġika mistennija = 6 kW fuq l-evalwazzjoni tal-kmand; C fiżika = 10 kW qabel t0+1 000 ms, imbagħad 6 kW matul il-perjodu tal-osservazzjoni. Ir-regola tad-deċiżjoni tal-istrument fil-2.3 tapplika għal kull intervall. Irreġistraw il-ħin eżatt li għadda sal-aċċettazzjoni tal-kmand u tar-rispons limitat finali. Irrepetu bi stati permessi tal-attwatur fil-konfini tal-firxa dikjarata, inkluż l-iktar rispons bil-mod ivvalutat. It-testijiet loġiku u fiżiku jirċievu verdetti separati.

### P02 — Telf tal-komunikazzjoni, irkupru u riarmar (FCC-008/011/012/015/017)

Inizjali: il-kundizzjoni inizjali ta' P01. F't0 issimulaw telf tal-passaġġ meħtieġ tal-operatur permezz tal-interface approvata tal-laboratorju; żommu d-deċiżjonijiet l-oħra tat-tħejjija veri. Detezzjoni mistennija sa 200 ms; diżarmat b'allowance l-qadima mħassra u F loġika sal-iskadenza tad-detezzjoni. C = 10 kW sa t0+1 000 ms, imbagħad 6 kW. Irrestawraw il-komunikazzjoni f't0+2 s; toħorġux kmand ġdid. Il-limitu massimu jibqa' 6 kW. Ibagħtu allowance ġdida awtorizzata ta' 10 kW f't0+3 s mingħajr riarmar; jibqa' inibit. F't0+4 s oħorġu riarmar awtorizzat; biss imbagħad il-limitu massimu jista' jitla' jekk l-allowance tkun għadha attiva. Osservaw sa t0+7 s. Irreġistraw l-istimolu indipendenti tal-link/tal-ħsara, it-tħejjija, il-limitu effettiv u t-traċċa tal-kejjel. Ritorn għal 10 kW qabel ir-riarmar jfalli t-test loġiku, anki jekk it-tagħbija baqgħet baxxa.

### P03 — Skadenza u sostituzzjoni futura (FCC-003/006/007/010/015)

Inizjali: permess armat ta' 10 kW. Irranġaw skadenza eżattament f't0. L mistennija = F f't0; tranżizzjoni C = 10 kW sa t0+1 000 ms u 6 kW wara. Fit-tieni prova, aċċettaw permess futur ta' 10 kW f't0 b'bidu t0+3 s u tmiem t0+6 s, li jieħu post il-permess attiv. L hija F għal [t0,t0+3 s), 10 kW għal [t0+3,t0+6 s), u F minn t0+6 s. C isegwi kull tieqa tat-tranżizzjoni aċċettata. Irreġistraw it-timestamps kanoniċi, il-limitu effettiv u t-traċċa attwali tal-kejjel; osservaw sa t0+9 s. Allowance skaduta ma tistax terġa' tidher.

### P04 — Attwazzjoni mhux disponibbli (FCC-008/011/014/017/022)

Inizjali: permess armat ta' 10 kW b'kapaċità ta' fallback dikjarata. F't0 użaw il-kundizzjoni approvata ta' ħsara tal-emulatur biex timmarkaw l-attwazzjoni meħtieġa bħala mhux disponibbli; tinduċux ħsara fiżika f'tagħmir attiv. Mistennija: diżarmar, allowance mħassra, talba protettiva u limitu massimu loġiku F sa 200 ms. L-assessur jivverifika r-rispons protettiv finali ddisinjat separatament kontra l-envelope miftiehem sa 1 000 ms. Jekk il-passaġġ protettiv fiżiku ma jkunx rappreżentat, dak it-test fiżiku huwa BLOCKED. Talba protettiva rnexxielha mhijiex biżżejjed għall-verdett fiżiku. Irreġistraw verdetti separati tat-test għal-loġika u għar-rispons attwali. Irrepetu b'prerekwiżiti meħtieġa oħra bl-użu ta' installazzjoni tat-test iżolata approvata.

### P05 — Sjieda esklużiva u riavvjar (FCC-006/007/009/013/024)

Inizjali: armat 10 kW b'sekwenza aċċettata 10. Issimulaw trasferiment awtorizzat jew riavvjar tal-kontrollur fl-ambjent tat-test ta' referenza. Ivverifikaw id-diżarmar, it-tneħħija tal-allowance l-qadima u ż-żamma tal-livell minimu tas-sekwenza 10. Ippreżentaw mill-ġdid is-sekwenza 10 aċċettata qabel u osservaw ir-rifjut; l-ebda restawr. Sekwenza ġdida 11 tista' tiġi aċċettata biss b'tħejjija f'saħħitha mqiegħda in servizz, u ma tistax tagħti tħaddim flessibbli sakemm isir riarmar awtorizzat. Fil-valutazzjoni tal-ħardwer ivverifikaw li s-sid preċedenti ma jistax iżid il-limitu effettiv wara t-trasferiment; l-installazzjoni attwali trid turi trasferiment fiżiku limitat jew tibqa' diżarmata. Irreġistraw id-deċiżjoni tas-sjieda, is-sekwenza miżmuma u kejl indipendenti separat. Dan huwa test ta' aċċettazzjoni funzjonali, mhux proċedura ta' exploit tas-sigurtà.

### P06 — Ammissjoni ta' fallback sostenibbli (FCC-008/014/017/018)

Każ inizjali tal-kapaċità: tagħbija sintetika li ma tistax titnaqqas 8 kW; limitu ta' fallback 6 kW; enerġija AC li tista' tintuża 1 kWh; l-ebda provvista oħra permessa jew tnaqqis sostenibbli. In-nuqqas ta' 2 kW jikkonsma 1 kWh f'30 minuta fil-konfini AC ideali ddikjarat. Iddikjaraw tul meħtieġ sostnut tal-fallback ta' 45 minuta mingħajr destinazzjoni sostenibbli approvata. Qabel kwalunkwe azzjoni ta' attivazzjoni, ir-reviżjoni tal-fattibbiltà tas-sit GĦANDHA tirrifjuta dan il-każ. Issettjaw `fallback_ready=false` fit-test loġiku ta' referenza: it-tħaddim flessibbli huwa pprojbit; huma mistennija talba protettiva u limitu massimu F. Tippruvawx turu l-eżawriment fuq infrastruttura attiva. Ivvalutaw separatament installazzjoni fattibbli li d-destinazzjoni sostenibbli tagħha hija dokumentata; mexxu test tat-tul taħt kundizzjonijiet approvati u qisu r-riżervi, it-telf u l-inċertezza tal-kejl. Irreġistraw ir-riżultat tal-fattibbiltà separatament mill-verdett tal-ħin tat-tħaddim.

### P07 — Evidenza indipendenti u verdett tat-test negattiv (FCC-019/020/021/022)

Użaw limitu massimu ta' 6 kW u inċertezza ta' 100 W. Għal erba' intervalli indipendenti ta' 100 ms ipprovdu rispettivament 5 800 W validu, 5 950 W validu, 6 200 W validu, u data nieqsa. Deċiżjonijiet mistennija tal-intervalli: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. L-istatus elettriku ġenerali NON_COMPLIANT; valutatur tal-evidenza li jaħdem sew jirċievi test PASS. Irrepetu mingħajr ksur magħruf iżda b'intervall nieqes; ġenerali UNVERIFIED. Użaw il-griglia fissa tal-osservazzjoni; issostitwixxu l-ebda qawwa medja ta' event wieħed. Irreġistraw id-data mhux ipproċessata tal-fixture, id-deċiżjonijiet għal kull intervall u r-riżultat ġenerali. Għal kejl fiżiku, użaw referenza kalibrata u mudell tal-inċertezza approvat mis-sit.

## 5 Kwalifika li fadal qabel talba fuq il-post

Il-proċeduri ta' referenza tal-laboratorju huma sett tal-bidu. Il-fornitur u l-assessur GĦANDHOM jikkompletaw il-kopertura għar-rekwiżiti applikabbli, inkluża l-kalibrazzjoni tal-istrumentazzjoni, id-dinamika rappreżentattiva tat-tagħbija/assi, l-obbligi li jikkoinċidu 'l isfel, il-kwalità tal-ħin, it-telf tal-enerġija tal-kontroll, il-falliment tal-element finali, id-dipendenzi komuni, ir-restawr, il-klassifikazzjoni tal-aġġornamenti/bidliet, id-disponibbiltà u ż-żamma tal-evidenza. L-assessur GĦANDU jagħżel l-estremi operattivi, it-tul tat-test u r-ripetizzjonijiet iġġustifikati mill-kamp dikjarat u mill-perikli; il-valuri ta' referenza weħedhom ma jistabbilixxux prestazzjoni fl-agħar każ. Il-matriċi tat-traċċabbiltà tidentifika l-lakuni tal-ispezzjoni/tat-test. Testijiet fiżiċi L2/L3 huma NOT RUN f'dan l-abbozz tal-ħruġ.

## 6 Rekords u kriterji tal-ħruġ

L-iskema normattiva tar-riżultat tiddefinixxi r-rekord minimu li jinqara mill-magna. Rekord wieħed jidentifika test/spezzjoni u verdett wieħed; rekords multipli jistgħu jaqsmu ID tal-prova. L-evidenza meħtieġa tinkludi l-ID tal-implimentazzjoni, id-digest tal-profil, l-ID tat-test, il-livell ta' valutazzjoni, it-tip ta' evidenza, l-istatus elettriku, il-kapaċità, il-modalità, il-kwalità tal-evidenza u referenzi għar-riżultati mhux ipproċessati. L-approvazzjonijiet esterni attwali u l-kamp taċ-ċertifikat jibqgħu separati.

Qabel talba f'livell partikolari, irrevedu l-kopertura sħiħa tar-rekwiżiti u approvaw kull asserzjoni applikabbli. Irreġistraw kull esklużjoni u l-ġustifikazzjoni tagħha. Rapport tal-valutazzjoni ta' prodott GĦANDU jidentifika l-ħardwer/software/konfigurazzjoni u l-limiti tal-funzjoni vvalutata. Valutazzjoni SITE GĦANDHA tidentifika wkoll il-profil u l-installazzjoni approvati mill-operatur. Il-pubblikazzjoni ta' suite tat-testijiet ma tistabbilixxix l-awtorità ta' ċertifikatur indipendenti taħt l-Artikolu 6a jew il-liġi nazzjonali.
