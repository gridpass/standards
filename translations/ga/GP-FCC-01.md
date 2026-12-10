> Aistriúchán le cabhair meaisín is ea an téacs seo ar eagrán 0.2.1 de GP-FCC (Béarla), nach bhfuil athbhreithnithe go fóill ag innealtóir a labhraíonn an teanga go dúchasach. Is é an téacs Béarla an t-aon leagan údarásach. Fáiltítear roimh cheartúcháin ag https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (Rialú Nasctha Solúbtha)

**Sonraíocht fheidhmiúil agus chomhréireachta | Dréacht oibre poiblí 0.2 | 9 Nollaig 2026**

Stádas: sonraíocht theicniúil mholta de chuid GridPass. Ní EN, cód eangaí náisiúnta, scéim deimhniúcháin aitheanta, formheas suiteála ná dearbhú comhréireachta é. Ní dheimhnítear aon trealamh leis an doiciméad seo. Foilsithe le haghaidh athbhreithnithe theicniúil phoiblí. Tá athbhreithniú seachtrach fós ar oscailt. Tá an téacs normatach i gclásail 1–11 agus sna scéimeanna atá liostaithe i gclásal 2; is faisnéiseach iad an cúlra agus na samplaí mura sonraítear a mhalairt go sainráite.

## 1 Raon feidhme

1.1 Sainmhínítear leis an sonraíocht seo iompar breathnaithe córais rialaithe cumhachta (PCS) ar thaobh an chustaiméara a fhorfheidhmíonn teorainneacha solúbtha iompórtála cumhachta gníomhaí ag pointe nasctha dearbhaithe amháin (PoC). Sainmhínítear leis conradh rialaithe comhchoitianta, samhail sonraí do phróifíl suímh, agus modh fianaise comhréireachta. Féadfaidh PCS rialaitheoirí áitiúla, rialuithe ualaigh nó stóráil éagsúla a úsáid, ar choinníoll go seachadann an córas measúnaithe an t-iompar riachtanach.

1.2 Tacaíonn an chéad phróifíl, **S1**, le huasteorainn iompórtála chúltaca sheasta agus le liúntas iompórtála amháin, teoranta in am, a údaraíonn an t-oibreoir. Ní rialaítear leis an bpróifíl seo ach iompórtáil dhearfach glancumhachta gníomhaí. Cuireann liúntas nua glactha an liúntas roimhe in ionad go hadamach. Is féidir sceidil níos casta a chur chun feidhme i bpróifíl a thiocfaidh amach amach anseo; ní líomhnaítear leis an leagan seo idiroibritheacht le haon phrótacal sreang ar leith.

1.3 NÍ CHEADAÍTEAR S1 a úsáid mar an t-aon fheidhm rialaithe nuair a éilíonn nasc teorannú easpórtála, teorannú sruth fáise nó cumhachta dealraithí, rialáil voltais nó cumhachta imoibríche, il-bheathaí srianta go neamhspleách, nó teorainneacha práinne faoi bhun na cúltaca dearbhaithe. CAITHFIDH feidhmeanna ar leith, a nglactar leo ar leithligh, na srianta sin a chlúdach agus CAITHFEAR a n-idirghníomhú a mheasúnú ag an suiteáil. Fanann cosaintí leictreacha agus pearsanra neamhspleácha lasmuigh den phrótacal agus tá éifeacht leo i gcónaí. Ní leithdháiltear acmhainneacht, ní shainmhínítear socrú margaidh agus ní údaraítear oibriú beo leis an doiciméad seo.

## 2 Doiciméid normatacha agus teanga

2.1 Baineann na comhaid seo leis an eagrán seo: GP-FCC-01.md (iompar feidhmiúil); GP-FCC-02.md (modh tástála agus measúnaithe); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Is áiseanna míniúcháin cur chun feidhme iad an phróifíl tagartha, na veicteoirí tástála agus an t-oracal as líne, agus ní cur chun feidhme normatach rialaitheora iad. Má bhíonn easaontas idir na háiseanna agus na clásail normatacha nó na scéimeanna, tuairiscigh an neamhréir; ní féidir le héileamh comhréireachta brath ar an gcuid atá in easaontas go dtí go réitítear é. Má bhíonn easaontas idir an téacs agus scéim normatach, cuirtear an dearbhú lena mbaineann faoi bhloc go dtí go ndéantar ceartúchán eagarthóireachta.

2.2 Ciallaíonn CAITHFIDH (SHALL) éigeantach; ciallaíonn NÍ CHEADAÍTEAR (SHALL NOT) toirmiscthe; ciallaíonn BA CHÓIR (SHOULD) molta agus údar taifeadta leis an imeacht uaidh; ciallaíonn FÉADFAIDH (MAY) ceadaithe. Níl fórsa normatach ag na focail seo ach amháin nuair a scríobhtar i gceannlitreacha iad. Sainaithnítear dearbhuithe intástála le haitheantóirí riachtanais uimhrithe. Éilítear comhréireacht i gcoinne an eagráin cheaptha seo agus próifíle ainmnithe, ní i gcoinne doiciméid gan leagan nó branda.

2.3 Is treoir iad na tagairtí seachtracha sa bhibleagrafaíocht fhaisnéiseach le haghaidh glactha. Tá tosaíocht ag an dlí is infheidhme, ag doiciméid nasctha an oibreora agus ag a riachtanais shábháilteachta cheangailteacha. CAITHFIDH neamh-chomhoiriúnacht suiteáil S1 a bhac maidir le héileamh go dtí go réitítear í; ní féidir le próifíl oibreora riail dhosháraithe a shárú go ciúin.

## 3 Téarmaí agus cainníochtaí

| Téarma | Sainmhíniú |
|---|---|
| PoC | An teorainn leictreach amháin a shainaithnítear sa phróifíl suímh, lena n-áirítear an méadar agus gach seoltóir laistigh dá chlúdach tomhais measúnaithe. |
| Cumhacht iompórtála P | Cumhacht ghníomhach shínithe ag an PoC, dearfach isteach i suíomh an chustaiméara; ciallaíonn diúltach easpórtáil. Aonad: W slánuimhir le haghaidh orduithe. |
| F | An uasteorainn iompórtála chúltaca chomhaontaithe i W. Ní gealltanas soláthair ná cead trealamh leictreach eile a oibriú í an uasteorainn seo. |
| M | An uasteorainn iompórtála chonartha uasta i W laistigh de S1; F ≤ M. |
| Liúntas | Uasteorainn bhailíochtaithe a eascraíonn ón oibreoir agus eatramh bailíochta UTC leathoscailte [from, until). |
| Teorainn éifeachtach L | Teorainn loighciúil uachtarach iompórtála a ríomhtar ón liúntas glactha, ón ullmhacht agus ón mód oibriúcháin. |
| Sprioc rialaithe | Cuspóir inmheánach rialaithe gníomhaitheora. Is féidir é a bheith níos déine ná L chun cuntas a thabhairt ar éiginnteacht agus ar dhinimic. |
| Fuinneog aistrithe | Tréimhse theoranta a nglactar léi go sainráite chun uasteorainn laghdaithe a bhaint amach, gan cead a thabhairt riamh sárú a dhéanamh ar an teorainn absalóideach a bhaineann ar leith. |
| Iarraidh chosanta | Iarraidh ar an bhfeidhm chosanta a mheastar ar leithligh. Ní fianaise í go ndearnadh aonrú leictreach nó staid iompórtála theoranta. |
| Ullmhacht | Cumraíocht fhíoraithe, tomhais, cumas sócmhainní, cumas cúltaca, úinéireacht rialaithe, infhaighteacht gharda agus ionchuir riachtanacha údaráis. |
| Breithiúnas tástála | PASS, FAIL, BLOCKED nó UNVERIFIED i gcomhair dearbhaithe ainmnithe faoi choinníollacha tástála sonraithe. |
| Stádas leictreach | COMPLIANT, NON_COMPLIANT nó UNVERIFIED i gcoinne imlíne leictrí a shainmhínítear go neamhspleách. Ní hionann é agus breithiúnas tástála. |

## 4 Teorainn an chórais agus próifíl an tsuímh

**FCC-001 — Teorainn.** CAITHFIDH an soláthraí an PCS, an geata, an PoC tomhaiste, na heilimintí rialaithe deiridh, na comhéadain chosanta, na bogearraí inleabaithe, an chumraíocht agus na spleáchais sheachtracha a shainaithint. CAITHFIDH próifíl an tsuímh sealbhóir an naisc, an t-oibreoir agus an doiciméad nasctha ceangailteach a shainaithint. CAITHFIDH an soláthraí na feidhmeanna a mheastar ar leithligh agus a éilítear le 1.3 a dhearbhú ar leithligh.

**FCC-002 — Bailíochtú próifíle.** CAITHFIDH próifíl a bheith i gcomhréir le scéim na próifíle agus leis na rialacha séimeantacha i 4.1. NÍ CHEADAÍTEAR réimsí riachtanacha a thuiscint ó shonraí atá as láthair. CAITHFIDH próifíl saotharlainne a bheith ainmnithe LAB; NÍ CHEADAÍTEAR í a úsáid chun nasc suiteáilte a údarú. CAITHFIDH próifíl oibríochtúil a bheith ainmnithe SITE agus taifid fhormheasa shainaitheanta a áireamh. Ní léiríonn teaghrán tagartha formheasa amháin go bhfuil formheas ann.

**FCC-003 — Aonaid agus teorainn.** CAITHFIDH an PCS uasteorainneacha a léirmhíniú mar W slánuimhreacha neamhdhiúltacha ag an PoC ainmnithe, agus an comhartha dearfach don iompórtáil. CAITHFIDH geata aonaid eile a thiontú go beacht nó luach nach féidir a léiriú nó atá débhríoch a dhiúltú. NÍ CHEADAÍTEAR MVA, sruth agus cumhacht ghníomhach a láimhseáil mar rudaí idirmhalartaithe. CAITHFIDH gach réimse ama in orduithe a bheith ina milleasoicindí Unix UTC slánuimhreacha; san eatramh áirítear a thosach agus fágtar a dheireadh as. CAITHFIDH amadóirí fad bonn ama monatonach a úsáid.

4.1 Cuireann na seiceálacha séimeantacha seo le Scéim JSON. CAITHFIDH `fallback_w` a bheith ≤ `max_import_w`. CAITHFIDH `margin_w` a bheith ≤ `fallback_w`. CAITHFIDH an éiginnteacht uasta dearbhaithe a bheith ≤ `margin_w`. CAITHFIDH an t-eatramh tomhais a bheith ≤ na buiséid bhrathta agus freagartha. CAITHFIDH an tréimhse meastóireachta agus aoiseanna uasta an tomhais agus sláinte an oibreora a bheith ≤ an buiséad brathta. CAITHFIDH an earráid chloig uasta agus an earráid ailínithe ama a bheith níos lú ná an t-eatramh tomhais; CAITHFIDH an measúnóir cuntas a thabhairt orthu agus samplaí teorann á réiteach. CAITHFIDH an buiséad brathta a bheith ≤ an buiséad freagartha iomlán. CAITHFIDH uasleibhéal absalóideach an aistrithe a bheith ≤ `max_import_w` agus ≥ `fallback_w`. CAITHFIDH an t-aitheantóir údaráis agus an ré a bheith ag teacht leis an bpróifíl choimisiúnaithe. CAITHFIDH próifíl SITE tagairtí doiciméad a shonrú don aistriú ceadaithe, don mhodh tomhais, d'indéantacht na cúltaca, do chomhordú cosanta agus do raon feidhme an mheasúnaithe neamhspleách. Má tá aon cheann de na coinníollacha seo gan réiteach, CAITHFIDH oibriú solúbtha fanacht coiscthe.

4.2 Socraíonn próifílí luachanna do thástáil nó do shuíomh ar leith. Níl aon teorainneacha uilíocha S1 ann maidir le haga freagartha nó le seachránú. Is luachanna sintéiseacha iad luachanna soláthartha LAB-S1-01 agus NÍ CHEADAÍTEAR iad a láimhseáil mar riachtanais chóid eangaí.

## 5 Conradh liúntais an oibreora

**FCC-004 — Údarás.** CAITHFIDH PCS liúntas a ghlacadh tríd an údarás agus an mapáil nasctha a coimisiúnaíodh ina phróifíl amháin. CAITHFIDH an t-oiriúntóir iompair toradh bailíochtaithe tionscnaimh a sholáthar a bhfuil bonn neamhspleách leis. Is aitheantóirí iad réimsí JSON, ní fíordheimhniú. CAITHFIDH an soláthraí bunú muiníne, saolré slándála, cáilíocht chloig agus brath caillteanais a dhoiciméadú don chomhéadan iarbhír.

**FCC-005 — Ordú bailí.** CAITHFIDH an t-ordú canónach command.schema.json a shásamh; a bheith ag teacht le nasc, údarás agus ré na próifíle; seicheamh a bheith aige níos mó ná an t-uasmharc glactha coinnithe; from < until a bheith aige; until > UTC reatha a bheith aige; fad ≤ `max_allowance_ms` a bheith aige; agus F ≤ uasteorainn ≤ M a bheith aige. CAITHFIDH PCS ordú a dhiúltú a theipeann air aon seiceáil agus an chúis a thaifeadadh. NÍ CHEADAÍTEAR d'aon ordú neamhbhailí teorainn atá ann cheana a mhaolú. CAITHFIDH próiséas coimisiúnaithe a údaraítear ar leithligh athrú próifíle nó athrú ré údaráis a láimhseáil agus oibriú solúbtha coiscthe; ní féidir le hordú athshocrú ré a iarraidh.

**FCC-006 — Ionadú adamach.** CAITHFIDH glacadh uasmharc an tseicheamh a thiomnú go marthanach sula n-úsáidtear an t-ordú go solúbtha. CAITHFIDH glacadh an liúntas roimhe iomlán a chur ina ionad; níl cumasc, scuaine ná leanúint intuigthe ann. Baineann ordú a thosaíonn amach anseo an cead solúbtha roimhe láithreach; úsáideann an suíomh F go dtí go dtosaíonn an t-eatramh nua. CAITHFIDH eisitheoirí cuntas a thabhairt ar an riail ionadaithe seo. CAITHFIDH diúltú an liúntas glactha roimhe a fhágáil gan athrú, faoi réir a rialacha féin maidir le dul in éag agus lochtanna.

**FCC-007 — Bailíocht ama.** Ag tús beacht eatraimh bhailí éiríonn an liúntas incháilithe; ag a dheireadh beacht scoirfidh sé de bheith incháilithe. NÍ CHEADAÍTEAR cead atá as láthair, neamhbhailí, imithe in éag nó nach bhfuil gníomhach go fóill rochtain ar M a thabhairt le tuiscint. CAITHFIDH an PCS úsáid sholúbtha a choisc nuair atá cáilíocht an chloig neamhbhailí, agus NÍ CHEADAÍTEAR cead a cuireadh ar ceal a athbhunú tar éis ceartú ama. CAITHFIDH atosú íosteorainn an tseicheamh ghlactha a choinneáil ach an seanliúntas a chaitheamh amach agus ordú úr agus athairmáil a éileamh. Mura féidir íosteorainn an tseicheamh a bhunú, CAITHFIDH an PCS úsáid sholúbtha a choisc go dtí go gcríochnaítear próiséas nua coimisiúnaithe údaraithe.

## 6 Iompar oibriúcháin

**FCC-008 — Ullmhacht.** CAITHFIDH an PCS na cinntí Boole seo a leanas a mhonatóiriú agus a nochtadh: próifíl choimisiúnaithe agus staid seicheamh marthanach bailí; cosán an oibreora i ndea-riocht; clog i ndea-riocht; tomhas PoC i ndea-riocht; infhaighteacht gníomhaitheora leordhóthanach; garda neamhspleách réidh nuair is gá; úinéireacht rialaithe eisiach bailí; cúltaca inbhuanaithe indéanta. CAITHFIDH foinse dhoiciméadaithe agus tréimhse bhailíochta a bheith ag gach cinneadh. CAITHFIDH cinneadh riachtanach atá as láthair, as dáta nó éiginnte a láimhseáil mar bhréagach. CAITHFIDH nuashonruithe riachtanacha ar shláinte tomhais agus ar shláinte cosáin an oibreora a bheith laistigh de theorainneacha aoise na próifíle. CAITHFIDH an PCS an ullmhacht riachtanach agus an teorainn éifeachtach a mheas uair amháin ar a laghad laistigh de gach tréimhse meastóireachta dearbhaithe, lena n-áirítear ag teorainn sceidil dearbhaithe laistigh dá lamháltas ama. Caithfear cruinneas cloig agus cruinneas ama tomhais a mheasúnú i gcoinne na dteorainneacha dearbhaithe. Ní dhéantar garda riachtanach neamhspleách trí dhara próiseas a rith amháin.

**FCC-009 — Tosú agus armáil.** CAITHFIDH tosú agus atosú tosú dí-armtha, gan aon liúntas gníomhach. NÍ CHEADAÍTEAR athairmáil áitiúil shainráite údaraithe a ghlacadh ach amháin má tá na cinntí ullmhachta riachtanacha go léir fíor agus gur glacadh liúntas bailí neamhéagtha ó thosú nó ón locht deireanach. NÍ CHEADAÍTEAR don athairmáil í féin an uasteorainn a mhéadú. NÍ CHEADAÍTEAR d'athairmáil dhiúltaithe an staid armtha atá ann a athrú. CAITHFIDH an PCS na teaglaim mód/teorann i dTábla 1 amháin a chur chun feidhme.

**FCC-010 — Roghnú teorann.** Nuair atá na cinntí ullmhachta go léir fíor agus an PCS armtha, CAITHFIDH L a bheith cothrom le huasteorainn an liúntais reatha laistigh dá eatramh bailíochta; seachas sin CAITHFIDH L a bheith cothrom le F. Má éilítear iarraidh chosanta, fanann an uasleibhéal loighciúil ag F ach ní bhunaítear an staid leictreach leis an aschur sin. CAITHFIDH an PCS cosc a chur ar iarraidh optamaithe, maoirseachta nó sócmhainne L a mhéadú. CAITHFIDH an sprioc inmheánach cuntas a thabhairt ar an imeall cumraithe agus ar na srianta oibriúcháin dearbhaithe; ní cruthúnas comhlíonta é an sprioc.

**FCC-011 — Láimhseáil lochtanna.** CAITHFIDH caillteanas aon chinnidh ullmhachta riachtanaigh an PCS a dhí-armáil agus an liúntas reatha a chaitheamh uaidh sula bhféadfaidh sé tuilleadh ceart solúbtha a dheonú. CAITHFIDH an PCS freagairt chosanta a mheastar ar leithligh a iarraidh má tá bailíocht cumraíochta/seicheamh, tomhas, cumas gníomhaitheora, garda, úinéireacht rialaithe nó cúltaca inbhuanaithe ar fáil. Nuair nach bhfuil ach ullmhacht an naisc nó an chloig bréagach agus go bhfuil réamhriachtanais na cúltaca go léir i bhfeidhm, CAITHFIDH an PCS teorannú cúltaca a iarraidh. CAITHFIDH brath caillteanais buiséad brathta na próifíle a shásamh. CAITHFIDH an fhreagairt fhisiceach neamhspleách an buiséad freagartha iomlán a shásamh, arna thomhas ón tarlú locht a shainmhínítear sa tástáil, ní ón aláram rialaitheora amháin.

**FCC-012 — Téarnamh.** NÍ CHEADAÍTEAR do théarnamh cumarsáide, sioncrónaithe ama nó réamhriachtanais eile liúntas caite uaidh a athbhunú ná an córas a athairmáil go huathoibríoch. CAITHFIDH an PCS ordú úr bailí agus athairmáil shainráite údaraithe a éileamh tar éis d'ullmhacht filleadh. CAITHFIDH an t-uasmharc maireachtáil tríd an locht. CAITHFIDH an PCS orduithe a dhiúltú fad is atá aon chinneadh ullmhachta bréagach. Ní dhí-armaíonn dul in éag gnáth an liúntais gan locht an PCS; féadfaidh liúntais bhailí ghlactha ina dhiaidh sin a bheith incháilithe cé go bhfanann sé armtha.

**FCC-013 — Úinéireacht agus tarchur.** CAITHFIDH an tsuiteáil mheasúnaithe a áirithiú nach bhfuil de chosán údaraithe rialaithe ach an ceann amháin ar féidir leis oibriú solúbtha a dheonú nó a choinneáil. CAITHFIDH aistriú rialaithe, cothabháil phleanáilte agus múchadh dí-armáil nó aistriú chuig cosán forfheidhmithe teoranta fíoraithe sula scaoilfear an t-údarás; CAITHFEAR an faighteoir agus a theorainn éifeachtach a fhíorú. NÍ CHEADAÍTEAR do ghníomhartha moillithe ón seanúinéir an teorainn ghlactha a mhéadú. CAITHFIDH an tsuiteáil spleáchais chomónta agus freagairt iarbhír na heilimintí deiridh a mheasúnú.

**Tábla 1 — Roghnú móid in ord ag gach meastóireacht.** Meas ón mbarr anuas. Fanann feidhm chosanta níos déine údarásach beag beann ar na móid seo. Is uasleibhéal loighciúil é F seasta fiú mura bhfuil forfheidhmiú fisiceach ar fáil.

| Coinníoll | Mód | L | Armtha / liúntas |
|---|---|---|---|
| Ullmhacht cumraíochta/seicheamh, tomhais, gníomhaitheora, garda, úinéireachta nó cúltaca bréagach | PROTECTIVE_REQUESTED | F | Bréagach / glanta |
| Seachas sin nasc nó clog bréagach | FALLBACK | F | Bréagach / glanta |
| Gach rud réidh; gan a bheith armtha | INHIBITED | F | Bréagach / coinnithe ach amháin má glacadh leis go nua |
| Gach rud réidh; armtha; liúntas gníomhach | ENFORCING | Uasteorainn an liúntais | Fíor / coinnithe |
| Gach rud réidh; armtha; gan liúntas gníomhach | FALLBACK | F | Fíor / coinnithe go dtí go n-éagann sé |

6.1 Ag meastóireacht aonair, cuir atosú i bhfeidhm ar dtús; ansin ullmhacht agus dul in éag; ansin bailíochtú orduithe agus ionadú adamach; ansin athairmáil údaraithe; ansin roghnú móid agus L. Tá tosaíocht ag locht ag an nóiméad sin ar ordú nó ar athairmáil. Meastar ullmhacht sula gcumasaítear aon ualach solúbtha fisiceach. Úsáideann an tsamhail thagartha loighciúil cinntí ullmhachta bailíochtaithe agus stampaí ama sintéiseacha; ní chuireann sí geata, madra faire ná gníomhaitheoir cosanta fíor chun feidhme.

## 7 Feidhmíocht fhisiceach agus ligean isteach inbhuanaithe

**FCC-014 — Cás ligin isteach.** Sula gcumasaítear oibriú solúbtha, CAITHFIDH an tsuiteáil freagairt indéanta theoranta a léiriú don fhad comhaontaithe agus do na droch-choinníollacha measúnaithe, agus sócmhainní rialaithe iarbhír, fuinneamh in-úsáidte, cumhacht, freagairt agus cúlchistí á n-úsáid. CAITHFIDH an cás cúltaca an chríochstaid inbhuanaithe a shainaithint tar éis stóráil theoranta a ídiú. CAITHFIDH cumas anaithnid nó neamhleor oibriú solúbtha a choisc. NÍ CHEADAÍTEAR rátáil cumhachta ainmchláir nó tuar optamaithe amháin a chomhaireamh mar fhianaise cumais.

**FCC-015 — Freagairt thomhaiste.** CAITHFIDH an PCS agus a fheidhmeanna seachtracha measúnaithe an imlíne leictreach a bhunaítear go neamhspleách i GP-FCC-02 a bhaint amach. San am freagartha iomlán áirítear brath locht, cumarsáid, rialú, gluaiseacht gníomhaitheora agus socrú. CAITHFIDH an phróifíl tagairt imeachta, buiséad brathta, buiséad freagartha iomlán agus imlíne aistrithe cheadaithe a shainmhíniú. CAITHFIDH gach athrú teorann anuas a láimhseáil ar leithligh; NÍ CHEADAÍTEAR d'athrú anuas níos déanaí sprioc-am freagartha níos luaithe a shíneadh. Ní fhéadfaidh méadú údaraithe ach an oibleagáid níos luaithe is infheidhme a chur ina ionad nuair a thagann an cead nua i bhfeidhm go hiarbhír. Mura nglactar go sainráite le liúntas aistrithe (`transition_allowed=false`), ní thuigtear ceann.

**FCC-016 — Dearbhú tomhais.** CAITHFIDH an suíomh tomhas tagartha neamhspleách a sholáthar lena fhíorú ag an PoC. CAITHFIDH clúdach tomhais, comhartha, cóimheasa CT/VT, éiginnteacht, ailíniú ama, eatramh, cáilíocht agus láimhseáil sonraí atá as láthair a bheith fíoraithe. NÍ CHEADAÍTEAR admháil, cumhacht sócmhainne iarrtha agus cumhacht ceallraí ríofa a chur in ionad iompórtála PoC tomhaiste. Ní mór gan glacadh leis go bhfuil an ionstraim cruinn toisc amháin go n-aontaíonn dhá phróiseas bogearraí.

**FCC-017 — Gníomh deiridh.** CAITHFIDH an tsuiteáil an fhreagairt theoranta iomlán a fhíorú, lena n-áirítear gníomhachtú páirteach nó teipthe, caillteanas feidhmithe rialaitheora nó soláthair rialaithe, caillteanas tomhais riachtanaigh, agus spleáchais chomónta ábhartha. NÍ CHEADAÍTEAR iarraidh chosanta nó aláram a láimhseáil mar chomhlíonadh leictreach a baineadh amach. CAITHFIDH an dearadh cosanta cloí leis na riachtanais is infheidhme maidir le sábháilteacht pearsanra, cosaint leictreach agus ualaí criticiúla. Mura féidir iad a réiteach, níl an tsuiteáil incháilithe don phróifíl seo.

**FCC-018 — Athchóiriú agus cáilíocht seirbhíse.** CAITHFIDH an PCS an teorainn éifeachtach reatha a urramú le linn athchóirithe agus athluchtaithe. CAITHFIDH an phróifíl an ráta athchóirithe ceadaithe agus polasaí athchóirithe a mheastar ar leithligh a lua. NÍ CHEADAÍTEAR do mhéadú ordaithe ar an sprioc cumhachta inmheánach ramp téarnaimh uasta na próifíle a shárú; caithfidh suíomh a bhfuil modh téarnaimh éagsúil riachtanach dó an t-idirghníomhú formheasta a dhoiciméadú agus fanacht laistigh den teorainn seo. CAITHFIDH an tsuiteáil an acmhainneacht bhreise in-úsáidte, fad na srianta, infhaighteacht, cúlchiste fuinnimh agus cur isteach ar chustaiméirí a thaifeadadh ar leithligh ó chomhlíonadh teorann leictrí; ní thuigtear íosacmhainneacht úsáideach ó éileamh comhréireachta S1.

## 8 Fianaise agus cinntí

**FCC-019 — Taifid imeachtaí.** CAITHFIDH an PCS taifead ailínithe ama a choinneáil nó a onnmhairiú ar aitheantas próifíle agus cumraíochta, ar an liúntas a fuarthas agus ar thoradh an bhailíochtaithe, ar aistrithe ullmhachta, ar an teorainn éifeachtach, ar an mód oibriúcháin, ar ghníomhartha ordaithe, ar aiseolas deiridh, ar shamplaí méadair agus ar cháilíocht sonraí. CAITHFIDH sonraí foinse agus sonraí díorthaithe a bheith inidirdhealaithe. CAITHFEAR tomhais tástála neamhspleácha a choinneáil ar leithligh ó thomhais a thuairiscíonn an rialaitheoir.

**FCC-020 — Clúdach agus éiginnteacht.** CAITHFIDH an measúnóir na rialacha breathnaithe i GP-FCC-02 a chur i bhfeidhm. NÍ CHEADAÍTEAR comhlíonadh a bhunú le sonraí atá as láthair, as dáta, neamhailínithe nó éiginnte. CAITHFIDH sárú breathnaithe fanacht infheicthe fiú má tá eatraimh eile gan fíorú. NÍ CHEADAÍTEAR meánú tomhais sáruithe a cheilt laistigh den fhuinneog bhreathnaithe a shainmhínítear sa phróifíl.

**FCC-021 — Sláine agus infhaighteacht fianaise.** CAITHFIDH fianaise a bheith nasctha leis an gcur chun feidhme, an chumraíocht, an spreagadh, an ionstraim agus an bonn ama a tástáladh go beacht. CAITHFIDH an measúnóir suimeanna seiceála agus coimeád taifead onnmhairithe a thaifeadadh. CAITHFIDH teip logála a bheith dearbhaithe agus NÍ CHEADAÍTEAR í forfheidhmiú riachtanach a mhúchadh. CAITHFIDH an polasaí oibriúcháin comhaontaithe caillteanas fianaise riachtanaí a láimhseáil; ní bhunaíonn suim sheiceála fírinne fhisiceach.

**FCC-022 — Breithiúintí ar leith.** CAITHFIDH an taifead torthaí a bheith i gcomhréir le result.schema.json agus breithiúnas tástála, stádas leictreach breathnaithe, cumas, mód oibriúcháin agus cáilíocht fianaise a idirdhealú. Is féidir éirí le tástáil dhiúltach toisc gur diúltaíodh nó gur láimhseáladh locht i gceart fiú nuair is NON_COMPLIANT an stádas leictreach breathnaithe. NÍ CHEADAÍTEAR aon éileamh tástála a bhunú ar thástáil nár rinneadh nó a cuireadh faoi bhac.

## 9 Measúnú agus saolré

**FCC-023 — Raon feidhme an éilimh.** CAITHFIDH an soláthraí an t-eagrán agus an phróifíl a thacaítear leo, na crua-earraí/bogearraí/cumraíocht tástáilte, an comhéadan, teorainn na suiteála, na heisiaimh agus an fhianaise a dhearbhú. Ní measúnú cineáil fisiceach, glacadh suímh ná deimhniú reachtúil é toradh tástála comhréireachta loighciúla. CAITHFIDH éileamh a shainaithint cén leibhéal measúnaithe i GP-FCC-02 a críochnaíodh.

**FCC-024 — Athruithe.** CAITHFIDH an soláthraí agus úinéir an tsuímh aicmiú athruithe a chothabháil: A, paraiméadar laistigh de raon a measúnaíodh cheana le bailíochtú doiciméadaithe; B, athrú iompair/bogearraí a n-éilíonn aischéimniú agus tástálacha fisiceacha lena mbaineann; C, athrú suímh nó sócmhainne/topeolaíochta a n-éilíonn athbhreithniú suiteála agus tástálacha coimisiúnaithe lena mbaineann; D, athrú raon feidhme measúnaithe a n-éilíonn cinneadh an chomhlachta neamhspleách. CAITHFIDH athruithe gan aicmiú oibriú solúbtha nó an t-éileamh lena mbaineann a chur ar fionraí go dtí go n-athbhreithnítear iad. Coinníonn an t-oibreoir agus aon deimhnitheoir a n-údarás féin chun athruithe a fhormheas.

**FCC-025 — Freagracht oibriúcháin.** CAITHFIDH sealbhóir an naisc freagracht as an nasc agus as an bplean oibriúcháin glactha an tsuímh a choinneáil. CAITHFIDH an soláthraí nósanna imeachta doiciméadaithe a sholáthar le haghaidh coimisiúnaithe, fíorú tréimhsiúil, tuairisciú teagmhas, tacaíochta agus aisghabhála cumraíochta. CAITHFIDH an t-oibreoir is infheidhme agus an comhlacht measúnaithe neamhspleách a nglacadh agus a n-aitheantas féin a chinneadh. Tá formheas suímh lasmuigh d'údarás an údair.

## 10 Glacadh agus síneadh

10.1 Féadfaidh cur chun feidhme léirithe agus comhéadain inmheánacha eile a úsáid má atáirgeann siad séimeantaic S1 agus má sholáthraíonn siad an fhianaise riachtanach. Ní shonraítear le S1 prótacal sreang, leibhéal sláine sábháilteachta, rátálacha trealaimh ná marc deimhniúcháin. Baineann an próifíl iarbhír cianrialaithe agus a measúnú slándála leis an bpróiseas formheasa suímh. Ní gá aon seirbhís dílseánaigh de chuid GridPass chun na taifid chanónacha a chur chun feidhme.

10.2 Ní mór do phróifíl a thiocfaidh amach amach anseo le haghaidh deontas ilreatha sceidealaithe, cumhacht dhéthreorach, srianta il-PoC nó cúltaca dinimiciúil a scéim, a séimeantaic agus a tástálacha féin a shainmhíniú. Ní mór gan é a chur i láthair mar S1 faoi leagan gan athrú.

## 11 Ráiteas comhréireachta

CAITHFIDH cur chun feidhme a lua cé acu riachtanais FCC is infheidhme a measúnaíodh. CAITHFIDH an ráiteas comhréireachta gach riachtanas agus a thoradh tástála nó iniúchta a liostú, lena n-áirítear heisiaimh agus bacainní, agus an phróifíl bheacht agus teorainn an mheasúnaithe a shainaithint. Ní féidir ach le measúnú iomlán is infheidhme tacú le héileamh comhréireachta leis an raon feidhme sin. NÍ CHEADAÍTEAR dréacht poiblí, bailíochtú scéime nó sraith tástála oracail tagartha a ritheann a chur síos mar dheimhniú táirge nó mar chead nasctha.

## Bibleagrafaíocht fhaisnéiseach

Chuir na foinsí seo le scaradh na riachtanas, na samhlacha sonraí agus an fhíoraithe. Ní ghlactar leo ina n-iomláine, agus fanann a gcóipcheart ag a n-úinéirí faoi seach. Ní líomhnaítear comhréireacht EN clásal ar chlásal.

- ENA EREC G100 Issue 2 Amendment 2 (Aibreán 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification agus https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Treoir (AE) 2024/1711, an leasú lena gcuirtear Airteagal 6a isteach: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 Samhain 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 agus RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ agus https://www.rfc-editor.org/info/rfc8174/
