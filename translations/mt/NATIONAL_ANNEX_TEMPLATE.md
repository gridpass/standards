> Din hija traduzzjoni assistita mill-magna tal-edizzjoni 0.2.1 (bl-Ingliż) ta' GP-FCC, li għadha ma ġietx riveduta minn inġinier li jitkellem il-Malti bħala l-ilsien nattiv. It-test bl-Ingliż biss huwa l-verżjoni awtorevoli. Il-korrezzjonijiet huma milqugħa fuq https://github.com/gridpass/standards.

# Mudell tal-anness nazzjonali ta' GP-FCC

**Informattiv | Edizzjoni 0.2.1 | 10 ta' Diċembru 2026**

GP-FCC 01 tiffissa l-imġiba ta' kontrollur ta' konnessjoni flessibbli u thalli n-numri f'idejn profil (GP-FCC 01, 4.2: "M'hemm l-ebda limiti universali ta' żmien ta' rispons jew ta' devjazzjoni għal S1"). Anness nazzjonali huwa fejn regolatur, operatur tas-sistema jew kumitat nazzjonali tal-istandards jistabbilixxi dawk in-numri u jisimmi r-regoli nazzjonali li japplikaw. Anness wieħed għal kull pajjiż, jew għal kull operatur fejn ir-regoli nazzjonali jħallu l-għażla f'idejn l-operaturi.

Ikkopjaw dan il-fajl f'`national/<country code>/ANNEX.md`, imlew kull ringiela, u ibagħtuh bħala pull request jew ippubblikawh intom stess. Ringiela vojta tfisser "għadha ma ġietx deċiża"; profil tas-sit ma jistax jistrieħ fuq parametru li għadu ma ġiex deċiż.

## A. Identità

| Punt | Entrata |
|---|---|
| Pajjiż u, fejn applikabbli, operatur jew reġjun | |
| Il-korp li joħroġ l-anness u is-setgħa tiegħu li joħroġ dan l-anness | |
| L-edizzjoni u l-profil ta' GP-FCC li ssir referenza għalihom (pereżempju 0.2, S1) | |
| Il-verżjoni, id-data u l-istatus tal-anness (abbozz, konsultazzjoni, fis-seħħ) | |
| Kuntatt għall-kummenti | |
| Il-lingwa tat-test vinkolanti | |

## B. Bażi legali u kamp ta' applikazzjoni

| ID | Deċiżjoni | Entrata |
|---|---|---|
| NA-01 | L-istrument nazzjonali li jippermetti ftehimiet ta' konnessjoni flessibbli (liġi, kodiċi tal-grilja, deċiżjoni dwar it-tariffi, regola tal-operatur), bir-referenza | |
| NA-02 | Il-klassijiet tal-klijenti, il-livelli ta' vultaġġ u l-kapaċitajiet ta' konnessjoni li japplika għalihom l-anness | |
| NA-03 | Min huwa l-"operatur" u l-"awtorità" ta' GP-FCC 01 FCC-004 (operatur tad-distribuzzjoni, operatur tat-trażmissjoni, pjattaforma delegata) | |
| NA-04 | Ir-regoli nazzjonali li jipprevalu fuq GP-FCC (GP-FCC 01, 2.3), elenkati b'referenza | |
| NA-05 | Funzjonijiet barra minn S1 li r-regoli nazzjonali jitolbu żjieda magħhom (limitazzjoni tal-esportazzjoni, qawwa reattiva, kurrent tal-fażi; GP-FCC 01, 1.3) u d-dokumenti li jirregolawhom | |

## C. Parametri determinati nazzjonalment

Kull parametru huwa qasam tal-profil tas-sit (`schemas/profile.schema.json`). Agħtu valur fiss, firxa permessa, jew ir-regola li biha l-operatur jistabbilixxih għal sit. Iddikjaraw is-sors tar-regola.

| ID | Qasam tal-profil | Tifsira | Valur nazzjonali, firxa jew regola |
|---|---|---|---|
| NA-10 | `fallback_w` | Kif jiġi derivat il-limitu massimu ta' fallback F (pereżempju l-kapaċità rigoruża fil-ftehim ta' konnessjoni) | |
| NA-11 | `max_import_w` | Kif jiġi derivat il-limitu massimu M | |
| NA-12 | `max_allowance_ms` | L-itwal validità ta' allowance waħda | |
| NA-13 | `detection_budget_ms` | L-itwal ħin biex jinstab it-telf ta' kundizzjoni ta' tħejjija | |
| NA-14 | `response_budget_ms` | L-itwal ħin mill-event sa importazzjoni fil-limitu mnaqqas jew taħtu, inkluża d-detezzjoni | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Jekk l-importazzjoni tistax tibqa' 'l fuq mil-limitu mnaqqas matul il-budget tar-rispons, u l-limitu massimu li japplika mbagħad | |
| NA-16 | `measurement_interval_ms` | L-intervall tal-medja tal-kejl ta' referenza | |
| NA-17 | `max_uncertainty_w`, `margin_w` | L-inċertezza tal-kejl permessa u l-marġni minimu tal-kontroll | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Il-perjodu tal-evalwazzjoni u l-etajiet massimi tal-kejl u tas-saħħa tal-passaġġ tal-operatur | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Il-kwalità tal-ħin | |
| NA-20 | `max_recovery_ramp_w_per_s` | L-aktar żieda mgħaġġla permessa tal-importazzjoni wara li tintemm restrizzjoni | |

## D. Interface, kejl u protezzjoni

| ID | Deċiżjoni | Entrata |
|---|---|---|
| NA-30 | L-interface tat-telekontroll li ġġorr l-allowance (protokoll, edizzjoni, profil tal-operatur) u l-mappjar tagħha mal-kmand kanoniku (`schemas/command.schema.json`) | |
| NA-31 | Kif jiġi vvalidat l-oriġini ta' kmand u liema rekwiżiti tas-sigurtà japplikaw (FCC-004) | |
| NA-32 | Is-sorsi tal-ħin aċċettati u l-politika dwar it-telf tal-arloġġ (FCC-007) | |
| NA-33 | L-istrument ta' referenza: il-klassi ta' preċiżjoni meħtieġa, is-sjieda, u jekk il-kejjel tal-fatturar jistax iservi (FCC-016) | |
| NA-34 | Meta tkun meħtieġa funzjoni protettiva indipendenti, u liema azzjonijiet finali huma permessi (FCC-011, FCC-017) | |
| NA-35 | Riarmar: min jista' jawtorizzah u b'liema mezzi (FCC-009, FCC-012) | |

## E. Valutazzjoni u ċiklu tal-ħajja

| ID | Deċiżjoni | Entrata |
|---|---|---|
| NA-40 | Il-livelli ta' valutazzjoni ta' GP-FCC 02 (L0 sa L3) meħtieġa qabel it-tħaddim, għal kull klassi ta' klijenti | |
| NA-41 | Il-korpi rikonoxxuti biex jivvalutaw, u l-bażi ta' dak ir-rikonoxximent | |
| NA-42 | Jekk valutazzjoni tat-tip (L2) minn korp rikonoxxut f'pajjiż ieħor tiġix aċċettata | |
| NA-43 | L-intervall tal-verifika perjodika u dak li jikkawża rivalutazzjoni (FCC-024) | |
| NA-44 | Il-perjodu ta' żamma tal-evidenza, min jista' jaċċessa r-rekords, u l-bażi tal-protezzjoni tad-data (FCC-019, FCC-021) | |
| NA-45 | Ir-rappurtar ta' inċidenti u ta' intervalli mhux konformi: lil min, kemm malajr (FCC-025) | |
| NA-46 | Il-konsegwenza ta' intervall mhux konformi taħt il-ftehim ta' konnessjoni (referenza biss; it-termini kummerċjali jibqgħu barra minn GP-FCC) | |

## F. Dak li anness ma jistax jibdel

Anness jistabbilixxi valuri u jsemmi awtoritajiet. Ma jbiddilx l-imġiba li tagħmel żewġ implimentazzjonijiet interkambjabbli. Dan li ġej japplika f'kull pajjiż (GP-FCC 01, 2.3):

1. Kmand invalidu, tard, riprodott jew mhux awtentikat qatt ma jirrilassa limitu (FCC-005).
2. Allowance aċċettata ġdida tieħu post il-preċedenti għalkollox (FCC-006).
3. Mingħajr allowance valida u attiva u tħejjija sħiħa, il-limitu huwa l-limitu massimu ta' fallback F (FCC-007, FCC-010).
4. It-telf ta' kundizzjoni ta' tħejjija jneħħi l-armar tal-kontrollur u iħassar l-allowance (FCC-011).
5. Xejn ma jiġi rrestawrat awtomatikament: hemm bżonn ta' kmand frisk u riarmar awtorizzat (FCC-012).
6. Il-konformità tiġi ġudikata minn kejl indipendenti fil-punt ta' konnessjoni, bl-inċertezza titqies kontra s-sit (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Il-verdett tat-test, l-istatus elettriku u l-kwalità tal-evidenza jiġu rreġistrati separatament (FCC-022).

Ħtieġa nazzjonali li tikkonflitta ma' waħda minn dawn hija kumment fuq l-ispeċifikazzjoni, mhux entrata tal-anness. Ressquha bħala issue biex l-edizzjoni li jmiss tkun tista' tissolviha għal kulħadd.

## G. Devjazzjonijiet u punti miftuħa

| Klawżola jew qasam | Devjazzjoni nazzjonali jew mistoqsija miftuħa | Raġuni | Mqajma upstream (link tal-issue) |
|---|---|---|---|
| | | | |
