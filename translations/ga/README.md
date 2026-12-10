> Aistriúchán le cabhair meaisín is ea an téacs seo ar eagrán 0.2.1 de GP-FCC (Béarla), nach bhfuil athbhreithnithe go fóill ag innealtóir a labhraíonn an teanga go dúchasach. Is é an téacs Béarla an t-aon leagan údarásach. Fáiltítear roimh cheartúcháin ag https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Rialú Nasctha Solúbtha)

**Sonraíocht oscailte lena bhféadfaidh tír aistriú ó naisc eangaí daingne amháin go comhaontuithe nasctha solúbtha.**

Eagrán 0.2.1 · Dréacht oibre poiblí, iarraidh ar thuairimí · 10 Nollaig 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Cén fáth a bhfuil sé ann

Bíonn monarchana, ionaid sonraí, luchtairí agus stóráil ag fanacht blianta ar acmhainneacht eangaí. Cuireann comhaontú nasctha solúbtha ar chumas suímh nasc a dhéanamh anois, má theorannaíonn sé a chumhacht nuair a bhíonn an gréasán srianta. Éilíonn dlí an Aontais ar gach Ballstát creat do chomhaontuithe den sórt sin a bheith aige, agus éilíonn sé ar an suíomh nasctha "córas rialaithe cumhachta arna dheimhniú ag deimhnitheoir údaraithe" a shuiteáil (Treoir (AE) 2019/944, Airteagal 6a).

Níl aon dlí ann a shonraíonn cad a chaithfidh an córas rialaithe sin a dhéanamh. Déanann GP-FCC é sin. Tugann sé do rialálaithe agus d'oibreoirí córais téacs amháin lena n-éascaítear tagairt, do mhonaróirí iompar amháin le tógáil, agus do mheasúnóirí modh amháin le tástáil.

## Cad atá sa phacáiste

| Doiciméad | Do cé | Ábhar |
|---|---|---|
| [Treoir aistrithe](ADOPTION.md) | Airí, rialálaithe, oibreoirí córais | Na céimeanna ó naisc dhaingne amháin go comhaontuithe solúbtha, téacs tagartha samplach, agus cá seasann 12 chóras Eorpacha |
| [Teimpléad d'iarscríbhinn náisiúnta](NATIONAL_ANNEX_TEMPLATE.md) | Rialálaithe, oibreoirí córais | Na 29 gcinneadh a dhéanann tír nó oibreoir: luachanna, comhéadan, measúnóirí |
| [GP-FCC 01](GP-FCC-01.md) | Monaróirí, innealtóirí suímh | Sonraíocht fheidhmiúil: 25 riachtanas maidir le teorainneacha, cúltaca, lochtanna, atosú agus fianaise |
| [GP-FCC 02](GP-FCC-02.md) | Comhlachtaí measúnaithe, saotharlanna | Leibhéil mheasúnaithe L0 go L3, riail chinnidh an tomhais agus 7 nós imeachta tagartha |
| [Seicliosta próifíle suímh](SITE_PROFILE_CHECKLIST.md) | Oibreoirí, úinéirí suímh | An méid is gá a bheith ar eolas agus formheasta sula gcumasaítear suíomh |
| [Scéimeanna](https://github.com/gridpass/standards/tree/main/schemas), [tástálacha](https://github.com/gridpass/standards/tree/main/tests), [próifílí](https://github.com/gridpass/standards/tree/main/profiles) | Cur chun feidhme | 3 Scéimeanna JSON, samhail thagartha as líne agus 36 cás tástála |

## Conas a oibríonn sé, i gcúig riail

1. Tá uasteorainn chúltaca ag an suíomh a bhfuil cead aige í a iompórtáil i gcónaí, agus uasmhéid nach bhfuil cead aige a iompórtáil ach le cead.
2. Is liúntas ón oibreoir an cead: uasteorainn, tús agus deireadh. Cuireann liúntas nua an seanliúntas ina ionad.
3. Gan liúntas bailí, nó nuair nach bhfuil an nasc, an clog, an méadar nó na gníomhaitheoirí i ndea-riocht, is í an uasteorainn chúltaca an teorainn.
4. Tar éis locht, ní fhilleann aon rud as féin. Tá liúntas úr agus athairmáil údaraithe de dhíth.
5. Déantar comhlíonadh a mheas ó mhéadar neamhspleách ag an bpointe nasctha, agus cuirtear éiginnteacht tomhais i gcoinne an tsuímh.

Socraíonn tír na huimhreacha (cé chomh tapa, cé chomh cruinn, cén comhéadan) ina hiarscríbhinn náisiúnta. Fanann na rialacha mar a chéile i ngach áit, agus mar sin is féidir rialaitheoir a measúnaíodh in aon tír amháin a ghlacadh i dtír eile.

## Stádas

Dréacht oibre é seo a foilsíodh lena athbhreithniú. Ní caighdeán Eorpach, deimhniú, cód eangaí ná cead oibriúcháin é.

- Tréimhse tráchta: 9 Nollaig 2026 go 8 Eanáir 2027. Cuir do thuairimí isteach trí [saincheisteanna GitHub](https://github.com/gridpass/standards/issues).
- Éiríonn leis na 36 cás tagartha. Tá siad as líne agus sintéiseach.
- Níor measúnaíodh aon chrua-earraí ná suíomh suiteáilte. Níl aon chur chun feidhme neamhspleách ann go fóill.
- Cuireann eagrán 0.2.1 an treoir aistrithe, an teimpléad d'iarscríbhinn náisiúnta, doiciméid rialachais agus aistriúcháin leis. Tá an téacs normatach, na scéimeanna agus na tástálacha gan athrú ó 0.2.
- Clúdaíonn an chéad phróifíl, S1, pointe nasctha amháin, iompórtáil cumhachta gníomhaí, liúntas amháin ag an am agus cúltaca seasta.

## Úsáid é

Léigh an [treoir aistrithe](ADOPTION.md) ar dtús más tú a scríobhann na rialacha, agus [GP-FCC 01](GP-FCC-01.md) ar dtús más tú a thógann trealamh.

Rith na seiceálacha tagartha le Python 3.10 nó leagan níos déanaí:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Is oracal tástála í an tsamhail thagartha. Ní mór gan í a úsáid chun trealamh a rialú.

## Glac páirt

Féadann aon duine tuairimí a thabhairt, athruithe a mholadh agus páirt a ghlacadh i gcinntí ar bhonn comhionann. Féach [rialachas](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) agus [ranníocaíocht](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Faigheann gach tuairim freagra foilsithe sa [logleabhar réitigh](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Is le cabhair meaisín a rinneadh na haistriúcháin agus níor athbhreithnigh innealtóirí a labhraíonn na teangacha go dúchasach iad go fóill. Tá an forlámhas ag an téacs Béarla. Féach an [polasaí aistriúcháin](https://github.com/gridpass/standards/blob/main/translations/README.md) chun ceann a cheartú nó a athbhreithniú.

## Ceadúnas

Téacs na sonraíochta, scéimeanna agus samplaí: CC BY 4.0. Cód tástála tagartha: Apache-2.0. Féach [ceadúnú](https://github.com/gridpass/standards/blob/main/LICENSE.md).
