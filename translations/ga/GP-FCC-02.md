> Aistriúchán le cabhair meaisín is ea an téacs seo ar eagrán 0.2.1 de GP-FCC (Béarla), nach bhfuil athbhreithnithe go fóill ag innealtóir a labhraíonn an teanga go dúchasach. Is é an téacs Béarla an t-aon leagan údarásach. Fáiltítear roimh cheartúcháin ag https://github.com/gridpass/standards.

# GP-FCC 02 — Comhréireacht agus fíorú

**Doiciméad tionlactha do GP-FCC 01 | Dréacht oibre poiblí 0.2 | 9 Nollaig 2026**

Stádas: sonraíocht theicniúil mholta; ní clár tástála creidiúnaithe ná deimhniú í. Níor rinneadh aon cheann de na nósanna imeachta fisiceacha thíos. Ní dhéanann na tástálacha tagartha sintéiseacha soláthartha ach samhail loighciúil agus modh breathnaithe a chleachtadh.

## 1 Leibhéil mheasúnaithe

| Leibhéal | Réad measúnaithe | Fianaise riachtanach |
|---|---|---|
| L0 | Athbhreithniú doiciméid/próifíle | Próifíl iomlán, infheidhmeacht normatach, léaráidí, freagracht agus measúnú riosca. |
| L1 | Iompar loighciúil | Bailíochtú scéime agus séimeantach; rianta ionchuir/aschuir chinntitheacha le haghaidh aistrithe liúntais agus ullmhachta; rianú riachtanas. |
| L2 | Crua-earraí/córas sainaitheanta | Plean FAT/HIL formheasta; slabhra iomlán ionadaíoch; freagairt thomhaiste go neamhspleách, fianaise chomhshaoil agus slándála laistigh den raon feidhme dearbhaithe. |
| L3 | Suíomh suiteáilte | Mapáil iarbhír sreangaithe/tomhais/sócmhainní, tástálacha fisiceacha fíoraithe go neamhspleách agus glacadh an oibreora faoi choinníollacha formheasta. |

Déanann L0–L3 cur síos ar leibhéil mheasúnaithe, ní ar ghrádanna deimhniúcháin reachtúla. Ní ghabhann pas ar leibhéal amháin le pas ar leibhéal eile. Cinneann comhlacht neamhspleách údaraithe an féidir lena scéim féin glacadh leis an bhfianaise. CAITHFIDH plean tástála a bheith sínithe amach roimh a fhorghníomhú. Ní mór gan aon locht leictreach d'aon ghnó a thabhairt isteach i suiteáil bheo gan nós imeachta tástála a údaraítear agus a innealtóirítear ar leithligh.

## 2 Modh cinnidh

2.1 CAITHFIDH cásanna tástála leagan na próifíle, an teorainn, an spreagadh beacht, an tagairt ama, na freagairtí riachtanacha, an modh tomhais neamhspleách, an éiginnteacht, an clúdach, an athdhéanamh agus na torthaí ionchasacha a dhearbhú roimh a bhforghníomhú. CAITHFIDH gach riachtanas is infheidhme a bheith nasctha le tástáil nó le hiniúchadh taifeadta; CAITHFEAR coinníollacha nach dtacaítear leo a chur faoi BLOCKED. CAITHFIDH an measúnóir an DUT (feiste nó córas faoi thástáil) a idirdhealú ón bhfoinse spreagtha neamhspleách agus ón tomhas tagartha.

2.2 Maidir leis an modh bunúsach saotharlainne iompórtála amháin, léiríonn samplaí tagartha neamhspleácha meáncumhacht shínithe an PoC thar eatraimh leathoscailte coimhdeacha de `measurement_interval_ms` go beacht. Tógann an measúnóir an uasleibhéal ceadaithe C(t) ón gcás oibreora/tástála comhaontaithe, ní ón teorainn éifeachtach a thuairiscíonn an DUT féin. CAITHFIDH an bonn ama tagartha a bheith ailínithe laistigh dá theorainn mheasúnaithe; tá sampla a thrasnaíonn athrú ar C(t) UNVERIFIED mura réitítear é ar leithligh le tomhais neamhspleácha leordhóthanacha. Níl an modh tástála seo oiriúnach do phróifíl a éilíonn teorainneacha buaic fo-eatraimh mura sonraítear tomhas buaice neamhspleách breise.

2.3 Bíodh p ina mheán W a tomhaiseadh go neamhspleách, u ≥ 0 ina theorainn éiginnteachta absalóidí chuí-réasúnaithe i W, agus C ina uasleibhéal is infheidhme i W don eatramh iomlán. Má tá an cháilíocht neamhbhailí, an clúdach nó an t-ailíniú neamhleor, nó má sháraíonn u teorainn na próifíle, tá an t-eatramh UNVERIFIED. Seachas sin:

- COMPLIANT más rud é p + u ≤ C.
- NON_COMPLIANT más rud é p − u > C.
- UNVERIFIED seachas sin (forluíonn an éiginnteacht tomhais an teorainn).

Cuir eatraimh le chéile: NON_COMPLIANT má tá aon eatramh fíoraithe NON_COMPLIANT; seachas sin UNVERIFIED má tá aon eatramh riachtanach ar iarraidh, gan fíorú nó lochtach ó thaobh foirme de; seachas sin COMPLIANT. Ná cúitigh sárú in eatramh amháin le acmhainneacht neamhúsáidte in eatramh eile. Is fianaise lochtach iad eatraimh dhúbailte nó fhorluiteacha. Braitheann an breithiúnas tástála ar an iompar ionchasach sonraithe agus ar na breathnuithe riachtanacha go léir, ní ar an stádas leictreach amháin.

2.4 I gcás athrú teorann anuas ag an am tagartha t0, féadfaidh próifíl uasleibhéal aistrithe a cheadú go sainráite le linn [t0, t0 + response_budget_ms). Do S1, is é an t-uasleibhéal tagartha le linn na fuinneoige an ceann is ísle den teorainn éifeachtach roimhe agus `transition_ceiling_w`; ag an sprioc-am agus ina dhiaidh sin baineann an teorainn laghdaithe. I gcás próifíle gan liúntas aistrithe baineann an teorainn laghdaithe ag t0. Tóg an amlíne tagartha neamhspleách mar seo a leanas: tosaigh leis an teorainn chomhaontaithe tosaigh. Cuir oibleagáid le gach laghdú éifeachtach, lena thosach agus lena sprioc-am féin. Ag gach nóiméad is é an t-uasleibhéal íosmhéid na n-oibleagáidí reatha go léir; roimh an gcéad laghdú is é an teorainn tosaigh é. Nuair a tharlaíonn méadú éifeachtach a údaraítear go neamhspleách, caith uait na hoibleagáidí roimhe agus úsáid an teorainn nua. Ní athshocraíonn laghdú níos nuaí sprioc-amanna níos luaithe riamh. Ní méadú é aláram, ordú diúltaithe ná athcheangal. Tá tosaíocht ag gach srian leictreach absalóideach i gcónaí. I gcás lochtanna, is é t0 an tarlú a breathnaíodh go neamhspleách agus a shonraítear sa phlean tástála; áirítear brath sa bhuiséad. I gcás dul in éag gnáth sceidil nó ionadaithe is é t0 an nóiméad aistrithe éifeachtach. I gcás próifíle nach dtugann aon aistriú, baineann an t-uasleibhéal nua láithreach. Féadfaidh srian leictreach absalóideach iarbhír a bheith níos déine agus bíonn tosaíocht aige i gcónaí. CAITHFIDH an plean tástála na heatraimh uasleibhéil ionchasacha a liostú go sainráite roimh an triail. Ní cead uilíoch é uasleibhéal aistrithe chun conradh a shárú.

2.5 Is éard is FAIL ann tástáil a rinneadh a sháraíonn a toradh ionchasach. Ciallaíonn BLOCKED go bhfuil réamhchoinníoll riachtanach nó nós imeachta formheasta ar iarraidh. Ciallaíonn UNVERIFIED nach féidir le fianaise ó thástáil a rinneadh tacú le cinneadh. Ciallaíonn PASS gur chomhlíon na breathnuithe sonraithe go léir an riail chinnidh. I dtástáil dhiúltach is féidir éirí leis an tástáil loighciúil nuair a bhíonn iarraidh chosanta ionchasach ann, cé go bhfuil comhlíonadh fisiceach UNVERIFIED ar leithligh. Úsáid taifid ar leith don dearbhú loighce agus don toradh fisiceach.

## 3 Cumraíocht tagartha saotharlainne (luachanna faisnéiseacha)

Is próifíl shintéiseach í LAB-S1-01. 10 kW uasmhéid, 6 kW cúltaca, 100 ms eatramh breathnaithe, 200 ms buiséad brathta, 1 000 ms buiséad freagartha iomlán, 10 kW uasleibhéal aistrithe, 100 W teorainn éiginnteachta absalóidí, 200 W imeall sprice, 60 s uastréimhse liúntais. Ní riachtanais náisiúnta ná socruithe allamuigh iad na luachanna uimhriúla. Sainmhíníonn siad cás tástála in-atáirgthe, ní roghnú crua-earraí. Is sonraí cumtha iad na rianta méadair neamhspleácha sna daingneáin bhogearraí.

Is éard atá sa socrú tagartha fisiceach ná aithriseoir plandála saotharlainne faoi mhaoirseacht nó suiteáil tástála scoite arna rátáil agus arna hinnealtóireacht go cuí, foinse spreagtha, an PCS sainaitheanta lena n-áirítear an geata riachtanach agus an comhéadan cosanta, ualach rialaithe ionadaíoch nó aithriseoir sócmhainne, agus ionstraim tagartha PoC neamhspleách. Roghnaíonn an tsaotharlann rátálacha leictreacha agus socruithe cosanta tríd an bplean sábháilteachta formheasta aici. Níl aon chomhéadan trealaimh ná líonra ag an oracal bogearraí. Ní mór gan é a imscaradh riamh mar rialaitheoir.

## 4 Nósanna imeachta tagartha mionsonraithe

Do P01–P07 úsáid an phróifíl saotharlainne soláthartha agus athshocraigh idir trialacha. Is amanna caite iad na hamanna go léir i gcoibhneas leis an spreagadh a léirítear; ailínigh teorainneacha an spreagtha agus an eatraimh tomhais. Úsáid próifíl bhailí, bogearraí inleabaithe/cumraíocht thaifeadta, ionstraimíocht fhíoraithe, agus samhail plandála nó suiteáil tástála a measúnaíodh go sábháilte. I gcás tástálacha leictreacha, breathnaigh 2 s roimh an spreagadh agus 3 s ar a laghad ina dhiaidh; leathnaigh nuair a deir an nós imeachta amhlaidh. Úsáid trí athdhéanamh in aghaidh an choinníll mar phlean scagtha tosaigh saotharlainne, ní mar ráthaíocht iontaofachta nó cás is measa. Éilítear feachtas raoin oibriúcháin níos leithne a fhormheasann an measúnóir le haghaidh L2. Mura féidir le plandaí an coinníoll tosaigh a bhaint amach, marcáil an tástáil fhisiceach BLOCKED; ná ísligh éileamh na tástála chun pas a fháil.

### P01 — Ionadú liúntais anuas (FCC-005/006/010/015/016)

Tosaigh: armtha le cead 10 kW, iompórtáil thagartha 9 kW ar an meán, clog bailí, gach ullmhacht fíor. Ag t0 eisigh ordú bailí seicheamh níos airde gníomhach ó t0, uasteorainn 6 kW, fad 20 s. Breathnaigh bailíochtú, tiomnú seicheamh, ionadú, mód agus uasteorainn éifeachtach. Ionchas: L loighciúil = 6 kW nuair a mheastar an t-ordú; C fisiceach = 10 kW roimh t0+1 000 ms, ansin 6 kW tríd an tréimhse bhreathnaithe. Baineann an riail chinnidh ionstraime i 2.3 le gach eatramh. Taifead an t-am caite beacht a glacadh leis an ordú agus a baineadh amach an fhreagairt theoranta dheiridh. Déan arís le staideanna gníomhaitheora ceadaithe ag teorainneacha an raoin dearbhaithe, lena n-áirítear an fhreagairt mheasúnaithe is moille. Faigheann na tástálacha loighce agus fisiceacha breithiúintí ar leith.

### P02 — Caillteanas cumarsáide, téarnamh agus athairmáil (FCC-008/011/012/015/017)

Tosaigh: coinníoll tosaigh P01. Ag t0 insamhail caillteanas an chosáin oibreora riachtanaigh tríd an gcomhéadan saotharlainne formheasta; coinnigh na cinntí ullmhachta eile fíor. Ionchas: brath faoi 200 ms; dí-armtha agus an seanliúntas glanta agus F loighciúil faoin sprioc-am brathta. C = 10 kW go dtí t0+1 000 ms, ansin 6 kW. Athbhunaigh cumarsáid ag t0+2 s; ná heisigh ordú nua. Fanann an t-uasleibhéal ag 6 kW. Cuir isteach liúntas úr údaraithe 10 kW ag t0+3 s gan athairmáil; fan coiscthe. Ag t0+4 s eisigh athairmáil údaraithe; ansin amháin is féidir leis an uasteorainn ardú más rud é go bhfuil an liúntas gníomhach fós. Breathnaigh go dtí t0+7 s. Taifead an spreagadh neamhspleách naisc/locht, an ullmhacht, an teorainn éifeachtach agus rian an mhéadair. Teipeann ar an tástáil loighciúil má fhillfear ar 10 kW roimh athairmáil, fiú má d'fhan an t-éileamh íseal.

### P03 — Dul in éag agus ionadú amach anseo (FCC-003/006/007/010/015)

Tosaigh: armtha cead 10 kW. Socraigh go n-éagfaidh sé go beacht ag t0. Ionchas: L = F ag t0; aistriú C = 10 kW go dtí t0+1 000 ms agus 6 kW ina dhiaidh sin. In dara triail, glac le cead 10 kW amach anseo ag t0 le tosach t0+3 s agus deireadh t0+6 s, a chuireann an cead gníomhach ina ionad. Is é L ná F do [t0,t0+3 s), 10 kW do [t0+3,t0+6 s), agus F ó t0+6 s. Leanann C gach fuinneog aistrithe a nglactar léi. Taifead na stampaí ama canónacha, an uasteorainn éifeachtach agus rian iarbhír an mhéadair; breathnaigh go t0+9 s. Ní féidir le liúntas atá imithe in éag teacht ar ais.

### P04 — Gníomhachtú as láthair (FCC-008/011/014/017/022)

Tosaigh: armtha cead 10 kW le cumas cúltaca dearbhaithe. Ag t0 úsáid coinníoll locht an aithriseora formheasta chun gníomhachtú riachtanach a mharcáil as láthair; ná spreag teip fhisiceach i dtrealamh beo. Ionchas: dí-armáil, liúntas caite uaidh, iarraidh chosanta agus uasleibhéal loighciúil F faoi 200 ms. Fíoraíonn an measúnóir an fhreagairt chosanta dheiridh a innealtóirítear ar leithligh i gcoinne na himlíne comhaontaithe faoi 1 000 ms. Mura bhfuil an cosán cosanta fisiceach léirithe, tá an tástáil fhisiceach sin BLOCKED. Ní leor iarraidh chosanta rathúil don bhreithiúnas fisiceach. Taifead breithiúintí tástála ar leith don loighic agus don fhreagairt iarbhír. Déan arís le réamhriachtanais riachtanacha eile ag úsáid socrú tástála scoite formheasta.

### P05 — Úinéireacht eisiach agus atosú (FCC-006/007/009/013/024)

Tosaigh: armtha 10 kW le seicheamh glactha 10. Insamhail tarchur údaraithe nó atosú rialaitheora sa timpeallacht tástála tagartha. Fíoraigh dí-armáil, baint an tseanliúntais agus coinneáil íosteorann seicheamh 10. Cuir an seicheamh 10 a glacadh roimhe sin i láthair arís agus breathnaigh an diúltú; gan athchóiriú. Ní fhéadfar seicheamh nua 11 a ghlacadh ach le hullmhacht choimisiúnaithe i ndea-riocht, agus ní féidir leis oibriú solúbtha a dheonú go dtí go ndéantar athairmáil údaraithe. Sa mheasúnú crua-earraí fíoraigh nach féidir leis an seanúinéir an teorainn éifeachtach a ardú tar éis aistriú; caithfidh an tsuiteáil iarbhír tarchur fisiceach teoranta a léiriú nó fanacht dí-armtha. Taifead an cinneadh úinéireachta, an seicheamh coinnithe agus tomhas neamhspleách ar leithligh. Is tástáil ghlactha fheidhmiúil é seo, ní nós imeachta saothraithe leochaileachta slándála.

### P06 — Ligean isteach cúltaca inbhuanaithe (FCC-008/014/017/018)

Cás cumais tosaigh: ualach sintéiseach nach féidir a laghdú 8 kW; teorainn cúltaca 6 kW; fuinneamh AC in-úsáidte 1 kWh; gan soláthar ceadaithe eile ná laghdú ualaigh inbhuanaithe. D'ídeodh an easnamh 2 kW 1 kWh i 30 nóiméad ag an teorainn AC idéalach luaite. Dearbhaigh fad cúltaca marthanach riachtanach 45 nóiméad gan cinn scríbe inbhuanaithe formheasta. Roimh aon ghníomh cumasaithe, caithfidh athbhreithniú indéantachta an tsuímh an cás seo a dhiúltú. Socraigh `fallback_ready=false` sa tástáil thagartha loighciúil: tá oibriú solúbtha toirmiscthe; táthar ag súil le hiarraidh chosanta agus uasleibhéal F. Ná déan iarracht ídiú a léiriú ar bhonneagar beo. Measúnaigh ar leithligh suiteáil indéanta a bhfuil a ceann scríbe inbhuanaithe doiciméadaithe; reáchtáil tástáil fhaid faoi choinníollacha formheasta agus cuir cúlchistí, caillteanais agus éiginnteacht tomhais san áireamh. Taifead an toradh indéantachta ar leithligh ón mbreithiúnas na ritheachta.

### P07 — Fianaise neamhspleách agus breithiúnas tástála diúltaí (FCC-019/020/021/022)

Úsáid uasleibhéal 6 kW agus éiginnteacht 100 W. I gcomhair ceithre eatramh neamhspleácha 100 ms, soláthair faoi seach 5 800 W bailí, 5 950 W bailí, 6 200 W bailí, agus sonraí ar iarraidh. Cinntí eatraimh ionchasacha: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Stádas leictreach iomlán NON_COMPLIANT; faigheann meastóir fianaise a oibríonn i gceart PASS mar thástáil. Déan arís gan sárú aitheanta ach le heatramh ar iarraidh; UNVERIFIED san iomlán. Úsáid an greille bhreathnaithe sheasta; ná cuir cumhacht mheánach imeachta amháin ina háit. Taifead an daingneán amh, cinntí gach eatraimh agus an toradh iomlán. I gcás tomhais fhisiceach, úsáid tagairt chalabraithe agus samhail éiginnteachta a fhormheasann an suíomh.

## 5 Cáilíochtú atá fós ag teastáil roimh éileamh allamuigh

Is tacar tosaigh iad na nósanna imeachta tagartha saotharlainne. CAITHFIDH an soláthraí agus an measúnóir clúdach a chur i gcrích do na riachtanais is infheidhme, lena n-áirítear calabrú ionstraimíochta, dinimic ionadaíoch ualaigh/sócmhainne, oibleagáidí anuas forluiteacha, cáilíocht ama, caillteanas cumhachta rialaithe, teip eilimint dheiridh, spleáchais chomónta, athchóiriú, aicmiú nuashonruithe/athruithe, infhaighteacht fianaise agus coinneáil. CAITHFIDH an measúnóir foircinn oibriúcháin, fad tástála agus athdhéanamh a roghnú a bhfuil bonn cirt leo ón raon feidhme agus ó na guaiseacha dearbhaithe; ní bhunaíonn na luachanna tagartha amháin feidhmíocht na cásanna is measa. Aithníonn an maitrís inrianaitheachta bearnaí iniúchta/tástála. Is NOT RUN iad tástálacha fisiceacha L2/L3 sa dréacht eisiúna seo.

## 6 Taifid agus critéir eisiúna

Sainmhíníonn an scéim torthaí normatach an taifead íosta inléite ag meaisín. Sainaithníonn taifead amháin tástáil/iniúchadh amháin agus breithiúnas; féadfaidh il-thaifid ID triail a roinnt. I measc na fianaise riachtanaí tá ID an chur chun feidhme, achoimre na próifíle, ID na tástála, leibhéal measúnaithe, cineál fianaise, stádas leictreach, cumas, mód, cáilíocht fianaise agus tagairtí do thorthaí amha. Fanann formheasanna seachtracha iarbhír agus raon feidhme an deimhnithe ar leithligh.

Sula ndéantar éileamh ag leibhéal ar leith, déan athbhreithniú ar an gclúdach iomlán riachtanas agus sínigh amach gach dearbhú is infheidhme. Taifead gach eisiamh agus a údar cirt. CAITHFIDH tuarascáil mheasúnaithe táirge na crua-earraí/bogearraí/cumraíocht agus teorainneacha na feidhme measúnaithe a shainaithint. CAITHFIDH measúnú SITE próifíl fhormheasta an oibreora agus an tsuiteáil a shainaithint thairis sin. Ní bhunaítear le foilsiú sraithe tástála údarás deimhnitheora neamhspleách faoi Airteagal 6a nó faoin dlí náisiúnta.
