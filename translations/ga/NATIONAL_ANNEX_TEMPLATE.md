> Aistriúchán le cabhair meaisín is ea an téacs seo ar eagrán 0.2.1 de GP-FCC (Béarla), nach bhfuil athbhreithnithe go fóill ag innealtóir a labhraíonn an teanga go dúchasach. Is é an téacs Béarla an t-aon leagan údarásach. Fáiltítear roimh cheartúcháin ag https://github.com/gridpass/standards.

# Teimpléad d'iarscríbhinn náisiúnta GP-FCC

**Faisnéiseach | Eagrán 0.2.1 | 10 Nollaig 2026**

Socraíonn GP-FCC 01 iompar rialaitheora nasctha solúbtha agus fágann sé na huimhreacha do phróifíl (GP-FCC 01, 4.2: "Níl aon teorainneacha uilíocha S1 ann maidir le haga freagartha nó le seachránú"). Is san iarscríbhinn náisiúnta a shocraíonn rialálaí, oibreoir córais nó coiste caighdeán náisiúnta na huimhreacha sin agus a ainmníonn sé na rialacha náisiúnta is infheidhme. Iarscríbhinn amháin in aghaidh na tíre, nó in aghaidh an oibreora nuair a fhágann rialacha náisiúnta an rogha ag na hoibreoirí.

Cóipeáil an comhad seo chuig `national/<country code>/ANNEX.md`, comhlánaigh gach sraith, agus seol é mar iarraidh tarraingthe nó foilsigh féin é. Ciallaíonn sraith folamh "gan cinneadh"; ní féidir le próifíl suímh brath ar pharaiméadar nach bhfuil cinneadh déanta ina leith.

## A. Céannacht

| Mír | Iontráil |
|---|---|
| An tír agus, i gcás inarb infheidhme, an t-oibreoir nó an réigiún | |
| An comhlacht eisiúna agus a údarás chun an iarscríbhinn seo a eisiúint | |
| An t-eagrán GP-FCC agus an phróifíl dá dtagraítear (mar shampla 0.2, S1) | |
| Leagan, dáta agus stádas na hiarscríbhinne (dréacht, comhairliúchán, i bhfeidhm) | |
| Teagmháil le haghaidh tuairimí | |
| Teanga an téacs cheangailteach | |

## B. Bunús dlí agus raon feidhme

| ID | Cinneadh | Iontráil |
|---|---|---|
| NA-01 | An ionstraim náisiúnta lena gceadaítear comhaontuithe nasctha solúbtha (dlí, cód eangaí, cinneadh taraife, riail oibreora), le tagairt | |
| NA-02 | Na haicmí custaiméirí, na leibhéil voltais agus na hacmhainneachtaí nasctha a mbaineann an iarscríbhinn leo | |
| NA-03 | Cé hé an "t-oibreoir" agus an "t-údarás" de chuid GP-FCC 01 FCC-004 (oibreoir dáileacháin, oibreoir tarchurtha, ardán tarmligthe) | |
| NA-04 | Na rialacha náisiúnta a bhfuil tosaíocht acu ar GP-FCC (GP-FCC 01, 2.3), liostaithe le tagairt | |
| NA-05 | Feidhmeanna lasmuigh de S1 a éilíonn na rialacha náisiúnta sa bhreis (teorannú easpórtála, cumhacht imoibríoch, sruth fáise; GP-FCC 01, 1.3) agus na doiciméid a rialaíonn iad | |

## C. Paraiméadair a chinntear go náisiúnta

Is réimse de phróifíl an tsuímh gach paraiméadar (`schemas/profile.schema.json`). Tabhair luach seasta, raon ceadaithe, nó an riail lena socraíonn an t-oibreoir é do shuíomh. Luaigh foinse na rialach.

| ID | Réimse próifíle | Brí | Luach, raon nó riail náisiúnta |
|---|---|---|---|
| NA-10 | `fallback_w` | Conas a díorthaítear an uasteorainn chúltaca F (mar shampla an acmhainneacht dhaingean sa chomhaontú nasctha) | |
| NA-11 | `max_import_w` | Conas a díorthaítear an uasteorainn M | |
| NA-12 | `max_allowance_ms` | An tréimhse bhailíochta is faide de liúntas amháin | |
| NA-13 | `detection_budget_ms` | An t-am is faide chun caillteanas coinníll ullmhachta a bhrath | |
| NA-14 | `response_budget_ms` | An t-am is faide ón imeacht go dtí iompórtáil ag an teorainn laghdaithe nó faoina bun, brath san áireamh | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | An bhféadfaidh iompórtáil fanacht os cionn na teorann laghdaithe le linn an bhuiséid freagartha, agus an t-uasleibhéal a bhaineann ansin | |
| NA-16 | `measurement_interval_ms` | Eatramh meánaithe an tomhais tagartha | |
| NA-17 | `max_uncertainty_w`, `margin_w` | An éiginnteacht tomhais cheadaithe agus an t-imeall rialaithe íosta | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | An tréimhse meastóireachta agus aoiseanna uasta an tomhais agus shláinte chosán an oibreora | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Cáilíocht ama | |
| NA-20 | `max_recovery_ramp_w_per_s` | An méadú is tapúla ceadaithe ar iompórtáil tar éis srian a bheith istigh | |

## D. Comhéadan, tomhas agus cosaint

| ID | Cinneadh | Iontráil |
|---|---|---|
| NA-30 | An comhéadan cianrialaithe a iompraíonn an liúntas (prótacal, eagrán, próifíl oibreora) agus a mhapáil leis an ordú canónach (`schemas/command.schema.json`) | |
| NA-31 | Conas a bhailíochtaítear tionscnamh ordaithe agus cé na riachtanais slándála a bhaineann leis (FCC-004) | |
| NA-32 | Na foinsí ama a nglactar leo agus polasaí caillteanais cloig (FCC-007) | |
| NA-33 | An ionstraim tagartha: aicme cruinnis riachtanach, úinéireacht, agus an bhféadfaidh an méadar billeála freastal (FCC-016) | |
| NA-34 | Cathain a éilítear feidhm chosanta neamhspleách, agus cé na gníomhartha deiridh a cheadaítear (FCC-011, FCC-017) | |
| NA-35 | Athairmáil: cé a fhéadfaidh í a údarú agus cén modh (FCC-009, FCC-012) | |

## E. Measúnú agus saolré

| ID | Cinneadh | Iontráil |
|---|---|---|
| NA-40 | Leibhéil mheasúnaithe GP-FCC 02 (L0 go L3) a éilítear roimh oibriú, in aghaidh an aicme custaiméirí | |
| NA-41 | Na comhlachtaí a aithnítear chun measúnú a dhéanamh, agus bunús an aitheantais sin | |
| NA-42 | An nglactar le measúnú cineáil (L2) ag comhlacht aitheanta i dtír eile | |
| NA-43 | Eatramh an fhíoraithe thréimhsiúil agus cad a spreagann athmheasúnú (FCC-024) | |
| NA-44 | Tréimhse coinneála fianaise, cé a fhéadfaidh rochtain a fháil ar thaifid, agus bunús na cosanta sonraí (FCC-019, FCC-021) | |
| NA-45 | Tuairisciú teagmhas agus eatraimh neamh-chomhlíontacha: cé dó, cé chomh tapa (FCC-025) | |
| NA-46 | Iarmhairt eatraimh neamh-chomhlíontaigh faoin gcomhaontú nasctha (tagairt amháin; fanann téarmaí tráchtála lasmuigh de GP-FCC) | |

## F. Cad nach féidir le hiarscríbhinn a athrú

Socraíonn iarscríbhinn luachanna agus ainmníonn sí údaráis. Ní athraíonn sí an t-iompar lena ndéantar dhá chur chun feidhme idirmhalartaithe. Tá na nithe seo a leanas i bhfeidhm i ngach tír (GP-FCC 01, 2.3):

1. Ní mhaolaíonn ordú neamhbhailí, déanach, athsheinnte nó neamhfhíordheimhnithe teorainn riamh (FCC-005).
2. Cuireann liúntas nua glactha an liúntas roimhe ina ionad go hiomlán (FCC-006).
3. Gan liúntas bailí, gníomhach agus ullmhacht iomlán, is í an uasteorainn chúltaca F an teorainn (FCC-007, FCC-010).
4. Dí-armaíonn caillteanas coinníll ullmhachta an rialaitheoir agus caitheann sé an liúntas amach (FCC-011).
5. Ní athchóirítear aon rud go huathoibríoch: tá ordú úr agus athairmáil údaraithe de dhíth (FCC-012).
6. Déantar comhlíonadh a mheas ó thomhas neamhspleách ag an bpointe nasctha, agus cuirtear éiginnteacht i gcoinne an tsuímh (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Taifeadtar breithiúnas tástála, stádas leictreach agus cáilíocht fianaise ar leithligh (FCC-022).

Is tuairim ar an sonraíocht, ní iontráil iarscríbhinne, riachtanas náisiúnta atá ag teacht salach ar cheann de seo. Tabhair chun solais é mar shaincheist ionas gur féidir leis an gcéad eagrán eile é a réiteach do gach duine.

## G. Seachráin agus pointí oscailte

| Clásal nó réimse | Seachrán náisiúnta nó ceist oscailte | Cúis | Tarraingthe suas an sruth (nasc saincheiste) |
|---|---|---|---|
| | | | |
