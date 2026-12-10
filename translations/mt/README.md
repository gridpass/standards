> Din hija traduzzjoni assistita mill-magna tal-edizzjoni 0.2.1 (bl-Ingliż) ta' GP-FCC, li għadha ma ġietx riveduta minn inġinier li jitkellem il-Malti bħala l-ilsien nattiv. It-test bl-Ingliż biss huwa l-verżjoni awtorevoli. Il-korrezzjonijiet huma milqugħa fuq https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Kontroll tal-Konnessjoni Flessibbli)

**Speċifikazzjoni miftuħa li tippermetti lil pajjiż jinqala' minn konnessjonijiet bil-grilja li huma biss rigorużi għal ftehimiet ta' konnessjoni flessibbli.**

Edizzjoni 0.2.1 · Abbozz tax-xogħol pubbliku, talba għal kummenti · 10 ta' Diċembru 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Għaliex teżisti

Fabbriki, ċentri tad-data, ċarġers u ħżin tal-enerġija jistennew snin sħaħ għall-kapaċità tal-grilja. Ftehim ta' konnessjoni flessibbli jippermetti lil sit jinqabad issa jekk jillimita l-qawwa tiegħu meta n-network ikun ristrett. Id-dritt tal-UE jitlob lil kull Stat Membru qafas għal dawn il-ftehimiet, u jitlob li s-sit konness jinstalla "sistema ta' kontroll tal-enerġija li tkun iċċertifikata minn ċertifikatur awtorizzat" (id-Direttiva (UE) 2019/944, l-Artikolu 6a).

Ebda liġi ma tgħid x'għandha tagħmel din is-sistema ta' kontroll. GP-FCC tagħmel dan. Tagħti lir-regolaturi u lill-operaturi tas-sistema test wieħed li jirreferu għalih, lill-manifatturi mġiba waħda li jibnu, u lill-assessuri metodu wieħed li jittestjaw bih.

## X'hemm fil-pakkett

| Dokument | Għal min | Kontenut |
|---|---|---|
| [Gwida tat-tranżizzjoni](ADOPTION.md) | Ministeri, regolaturi, operaturi tas-sistema | Il-passi minn konnessjonijiet rigorużi biss għal ftehimiet flessibbli, test ta' referenza mudell, u fejn qegħdin 12-il sistema Ewropea |
| [Mudell tal-anness nazzjonali](NATIONAL_ANNEX_TEMPLATE.md) | Regolaturi, operaturi tas-sistema | Id-29 deċiżjoni li pajjiż jew operatur jieħu: valuri, interface, assessuri |
| [GP-FCC 01](GP-FCC-01.md) | Manifatturi, inġiniera tas-siti | Speċifikazzjoni funzjonali: 25 rekwiżit dwar limiti, fallback, ħsarat, riavvjar u evidenza |
| [GP-FCC 02](GP-FCC-02.md) | Korpi ta' valutazzjoni, laboratorji | Livelli ta' valutazzjoni L0 sa L3, ir-regola tad-deċiżjoni tal-kejl u 7 proċeduri ta' referenza |
| [Lista ta' kontroll tal-profil tas-sit](SITE_PROFILE_CHECKLIST.md) | Operaturi, sidien tas-siti | Dak li jrid ikun magħruf u approvat qabel ma jiġi attivat sit |
| [Skemi](https://github.com/gridpass/standards/tree/main/schemas), [testijiet](https://github.com/gridpass/standards/tree/main/tests), [profili](https://github.com/gridpass/standards/tree/main/profiles) | Implimentaturi | 3 JSON Schemas, mudell ta' referenza offline u 36 xenarju ta' test |

## Kif taħdem, f'ħames regoli

1. Is-sit għandu limitu massimu ta' fallback li jista' dejjem jimporta, u massimu li jista' jimporta biss bil-permess.
2. Il-permess huwa allowance mill-operatur: limitu massimu, bidu u tmiem. Allowance ġdida tieħu post il-qadima.
3. Mingħajr allowance valida, jew meta l-link, l-arloġġ, il-kejjel jew l-attwaturi ma jkunux f'saħħithom, il-limitu huwa l-limitu massimu ta' fallback.
4. Wara ħsara xejn ma jiġi lura waħdu. Hemm bżonn ta' allowance friska u riarmar awtorizzat.
5. Il-konformità tiġi ġudikata minn kejjel indipendenti fil-punt ta' konnessjoni, u l-inċertezza tal-kejl tgħodd kontra s-sit.

Pajjiż jistabbilixxi n-numri (kemm malajr, kemm bi preċiżjoni, liema interface) fl-anness nazzjonali tiegħu. Ir-regoli jibqgħu l-istess kullimkien, għalhekk kontrollur li jkun ġie vvalutat f'pajjiż wieħed jista' jiġi aċċettat f'ieħor.

## Status

Dan huwa abbozz tax-xogħol ippubblikat għal reviżjoni. Mhuwiex standard Ewropew, ċertifikat, kodiċi tal-grilja jew permess biex isir it-tħaddim.

- Perjodu għall-kummenti: mid-9 ta' Diċembru 2026 sat-8 ta' Jannar 2027. Ikkummentaw permezz ta' [GitHub issues](https://github.com/gridpass/standards/issues).
- Is-36 xenarju ta' referenza jgħaddu. Huma offline u sintetiċi.
- L-ebda ħardwer jew sit installat ma ġie vvalutat. Għad m'hemm l-ebda implimentazzjoni indipendenti.
- L-edizzjoni 0.2.1 iżżid il-gwida tat-tranżizzjoni, il-mudell tal-anness nazzjonali, id-dokumenti tal-governanza u t-traduzzjonijiet. It-test normattiv, l-iskemi u t-testijiet ma nbidlux mill-0.2.
- L-ewwel profil, S1, jkopri punt ta' konnessjoni wieħed, importazzjoni ta' qawwa attiva, allowance waħda kull darba u fallback fiss.

## Kif tużaha

Aqraw l-ewwel il-[gwida tat-tranżizzjoni](ADOPTION.md) jekk tfasslu regoli, u [GP-FCC 01](GP-FCC-01.md) l-ewwel jekk tibnu t-tagħmir.

Mexxu l-verifiki ta' referenza b'Python 3.10 jew aktar riċenti:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Il-mudell ta' referenza huwa orakolu tat-test. M'għandux jintuża biex jikkontrolla t-tagħmir.

## Ipparteċipaw

Kulħadd jista' jikkummenta, jipproponi tibdiliet u jieħu sehem fid-deċiżjonijiet fuq bażi ugwali. Ara l-[governanza](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) u l-[kontribuzzjoni](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Kull kumment jirċievi tweġiba ppubblikata fil-[reġistru tad-dispożizzjonijiet](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

It-traduzzjonijiet huma assistiti mill-magna u għadhom ma ġewx riveduti minn inġiniera li jitkellmu l-lingwa nattivament. It-test bl-Ingliż jipprevali. Ara l-[politika tat-traduzzjoni](https://github.com/gridpass/standards/blob/main/translations/README.md) biex tikkoreġu jew tirrevedu waħda.

## Liċenzja

It-test tal-ispeċifikazzjoni, l-iskemi u l-eżempji: CC BY 4.0. Il-kodiċi tat-test ta' referenza: Apache-2.0. Ara l-[liċenzjar](https://github.com/gridpass/standards/blob/main/LICENSE.md).
