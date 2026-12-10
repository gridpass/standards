> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# Šablóna národnej prílohy GP-FCC

**Informatívna | Vydanie 0.2.1 | 10. decembra 2026**

GP-FCC 01 stanovuje správanie regulátora flexibilného pripojenia a čísla ponecháva profilu (GP-FCC 01, 4.2: „Neexistujú univerzálne limity času odozvy ani prekročenia pre S1“). Národná príloha je miesto, kde regulačný orgán, prevádzkovateľ sústavy alebo národný normalizačný výbor stanovuje tieto čísla a určuje národné pravidlá, ktoré sa uplatňujú. Jedna príloha na krajinu alebo na prevádzkovateľa, ak národné pravidlá ponechávajú voľbu prevádzkovateľom.

Skopírujte tento súbor do `national/<country code>/ANNEX.md`, vyplňte každý riadok a pošlite ho ako pull request alebo ho zverejnite sami. Prázdny riadok znamená „nerozhodnuté“; profil lokality sa nemôže spoliehať na nerozhodnutý parameter.

## A. Identita

| Položka | Údaj |
|---|---|
| Krajina a prípadne prevádzkovateľ alebo región | |
| Vydávajúci orgán a jeho právomoc vydať túto prílohu | |
| Odkazované vydanie GP-FCC a profil (napríklad 0.2, S1) | |
| Verzia prílohy, dátum a stav (návrh, konzultácia, účinná) | |
| Kontakt na pripomienky | |
| Jazyk záväzného textu | |

## B. Právny základ a rozsah

| ID | Rozhodnutie | Údaj |
|---|---|---|
| NA-01 | Národný nástroj, ktorý umožňuje dohody o flexibilnom pripojení (zákon, sieťový kódex, tarifné rozhodnutie, pravidlo prevádzkovateľa), s odkazom | |
| NA-02 | Triedy zákazníkov, napäťové úrovne a pripojovacie kapacity, na ktoré sa príloha vzťahuje | |
| NA-03 | Kto je „prevádzkovateľ“ a „autorita“ podľa GP-FCC 01 FCC-004 (prevádzkovateľ distribučnej sústavy, prevádzkovateľ prenosovej sústavy, delegovaná platforma) | |
| NA-04 | Národné pravidlá, ktoré majú prednosť pred GP-FCC (GP-FCC 01, 2.3), uvedené odkazom | |
| NA-05 | Funkcie mimo S1, ktoré národné pravidlá požadujú navyše (obmedzenie dodávky, jalový výkon, fázový prúd; GP-FCC 01, 1.3), a dokumenty, ktorými sa riadia | |

## C. Národne stanovené parametre

Každý parameter je poľom profilu lokality (`schemas/profile.schema.json`). Uveďte pevnú hodnotu, povolený rozsah alebo pravidlo, ktorým prevádzkovateľ hodnotu pre lokalitu určuje. Uveďte zdroj pravidla.

| ID | Pole profilu | Význam | Národná hodnota, rozsah alebo pravidlo |
|---|---|---|---|
| NA-10 | `fallback_w` | Ako sa odvádza záložný strop F (napríklad z pevnej kapacity v zmluve o pripojení) | |
| NA-11 | `max_import_w` | Ako sa odvádza maximálny strop M | |
| NA-12 | `max_allowance_ms` | Najdlhšia platnosť jedného pridelenia | |
| NA-13 | `detection_budget_ms` | Najdlhší čas na zistenie straty podmienky pripravenosti | |
| NA-14 | `response_budget_ms` | Najdlhší čas od udalosti po odber na úrovni zníženého limitu alebo pod ním, vrátane detekcie | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Či môže odber počas rozpočtu odozvy zostať nad zníženým limitom a aká horná hranica sa vtedy uplatní | |
| NA-16 | `measurement_interval_ms` | Priemerovací interval referenčného merania | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Povolená neistota merania a minimálna regulačná rezerva | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Vyhodnocovacia perióda a maximálny vek merania a stavu zdravia cesty od prevádzkovateľa | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Kvalita času | |
| NA-20 | `max_recovery_ramp_w_per_s` | Najrýchlejšie povolené zvýšenie odberu po skončení obmedzenia | |

## D. Rozhranie, meranie a ochrana

| ID | Rozhodnutie | Údaj |
|---|---|---|
| NA-30 | Rozhranie diaľkového riadenia, ktoré prenáša pridelenie (protokol, vydanie, profil prevádzkovateľa), a jeho priradenie ku kanonickému príkazu (`schemas/command.schema.json`) | |
| NA-31 | Ako sa overuje pôvod príkazu a aké bezpečnostné požiadavky sa uplatňujú (FCC-004) | |
| NA-32 | Akceptované zdroje času a politika pri strate hodín (FCC-007) | |
| NA-33 | Referenčný prístroj: požadovaná trieda presnosti, vlastníctvo a či môže slúžiť fakturačný merač (FCC-016) | |
| NA-34 | Kedy sa vyžaduje nezávislá ochranná funkcia a ktoré konečné zásahy sú povolené (FCC-011, FCC-017) | |
| NA-35 | Opätovná aktivácia: kto ju môže autorizovať a akým spôsobom (FCC-009, FCC-012) | |

## E. Posúdenie a životný cyklus

| ID | Rozhodnutie | Údaj |
|---|---|---|
| NA-40 | Úrovne posúdenia podľa GP-FCC 02 (L0 až L3) požadované pred prevádzkou, podľa triedy zákazníkov | |
| NA-41 | Orgány uznané na posudzovanie a základ tohto uznania | |
| NA-42 | Či sa akceptuje typové posúdenie (L2) uznaným orgánom v inej krajine | |
| NA-43 | Interval periodického overovania a čo spúšťa opätovné posúdenie (FCC-024) | |
| NA-44 | Doba uchovávania dôkazov, kto môže pristupovať k záznamom a právny základ ochrany údajov (FCC-019, FCC-021) | |
| NA-45 | Hlásenie incidentov a nevyhovujúcich intervalov: komu a ako rýchlo (FCC-025) | |
| NA-46 | Dôsledok nevyhovujúceho intervalu podľa zmluvy o pripojení (iba odkaz; obchodné podmienky zostávajú mimo GP-FCC) | |

## F. Čo príloha nemôže zmeniť

Príloha stanovuje hodnoty a určuje orgány. Nemení správanie, vďaka ktorému sú dve implementácie zameniteľné. Nasledujúce platí v každej krajine (GP-FCC 01, 2.3):

1. Neplatný, oneskorený, zopakovaný alebo neautentifikovaný príkaz nikdy neuvoľní limit (FCC-005).
2. Nové akceptované pridelenie nahrádza predchádzajúce úplne (FCC-006).
3. Bez platného, aktívneho pridelenia a úplnej pripravenosti je limitom záložný strop F (FCC-007, FCC-010).
4. Strata podmienky pripravenosti deaktivuje regulátor a zahodí pridelenie (FCC-011).
5. Nič sa neobnovuje automaticky: je potrebný nový príkaz a oprávnená opätovná aktivácia (FCC-012).
6. Súlad sa posudzuje podľa nezávislého merania v mieste pripojenia, pričom neistota ide na ťarchu lokality (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Výsledok skúšky, elektrický stav a kvalita dôkazov sa zaznamenávajú samostatne (FCC-022).

Národná potreba, ktorá je v rozpore s jedným z týchto bodov, je pripomienkou k špecifikácii, nie položkou prílohy. Podajte ju ako problém (issue), aby ju mohlo ďalšie vydanie vyriešiť pre všetkých.

## G. Odchýlky a otvorené body

| Článok alebo pole | Národná odchýlka alebo otvorená otázka | Dôvod | Podané upstream (odkaz na issue) |
|---|---|---|---|
| | | | |
