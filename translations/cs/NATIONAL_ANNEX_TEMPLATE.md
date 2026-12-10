> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# Šablona národní přílohy GP-FCC

**Informativní | Vydání 0.2.1 | 10. prosince 2026**

GP-FCC 01 stanoví chování řídicí jednotky flexibilního připojení a čísla ponechává profilu (GP-FCC 01, 4.2: „Neexistují univerzální limity doby odezvy ani překročení pro S1“). Národní příloha je místo, kde regulační orgán, provozovatel soustavy nebo národní normalizační komise tato čísla stanoví a uvede použitelná národní pravidla. Jedna příloha pro zemi, nebo pro provozovatele, pokud národní pravidla volbu ponechávají provozovatelům.

Tento soubor zkopírujte do `national/<country code>/ANNEX.md`, vyplňte každý řádek a odešlete jej jako pull request nebo jej zveřejněte sami. Prázdný řádek znamená „nerozhodnuto“; profil lokality se nesmí opírat o nerozhodnutý parametr.

## A. Identita

| Položka | Záznam |
|---|---|
| Země a případně provozovatel nebo region | |
| Vydávající orgán a jeho pravomoc vydat tuto přílohu | |
| Odkazované vydání a profil GP-FCC (například 0.2, S1) | |
| Verze přílohy, datum a stav (návrh, konzultace, platná) | |
| Kontakt pro připomínky | |
| Jazyk závazného textu | |

## B. Právní základ a rozsah

| ID | Rozhodnutí | Záznam |
|---|---|---|
| NA-01 | Vnitrostátní předpis, který umožňuje smlouvy o flexibilním připojení (zákon, kodex provozovatele soustavy, cenové rozhodnutí, pravidlo provozovatele), s odkazem | |
| NA-02 | Třídy zákazníků, napěťové hladiny a připojovací kapacity, na které se příloha vztahuje | |
| NA-03 | Kdo je „provozovatel“ a „autorita“ podle GP-FCC 01 FCC-004 (provozovatel distribuční soustavy, provozovatel přenosové soustavy, pověřená platforma) | |
| NA-04 | Národní pravidla, která mají přednost před GP-FCC (GP-FCC 01, 2.3), uvedená odkazem | |
| NA-05 | Funkce mimo S1, které národní pravidla navíc vyžadují (omezení dodávky, jalový výkon, fázový proud; GP-FCC 01, 1.3), a dokumenty, které je upravují | |

## C. Národně stanovené parametry

Každý parametr je polem profilu lokality (`schemas/profile.schema.json`). Uveďte pevnou hodnotu, povolený rozsah nebo pravidlo, kterým provozovatel parametr pro lokalitu stanoví. Uveďte zdroj pravidla.

| ID | Pole profilu | Význam | Národní hodnota, rozsah nebo pravidlo |
|---|---|---|---|
| NA-10 | `fallback_w` | Jak se odvodí záložní limit F (například pevná kapacita ve smlouvě o připojení) | |
| NA-11 | `max_import_w` | Jak se odvodí maximální limit M | |
| NA-12 | `max_allowance_ms` | Nejdelší platnost jednoho povolení | |
| NA-13 | `detection_budget_ms` | Nejdelší doba k detekci ztráty podmínky připravenosti | |
| NA-14 | `response_budget_ms` | Nejdelší doba od události do odběru na úrovni sníženého limitu nebo pod ní, včetně detekce | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Zda smí odběr během rozpočtu odezvy zůstat nad sníženým limitem a jaký strop pak platí | |
| NA-16 | `measurement_interval_ms` | Průměrovací interval referenčního měření | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Povolená nejistota měření a minimální řídicí rezerva | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Perioda vyhodnocování a maximální stáří měření a stavu cesty k provozovateli | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Kvalita času | |
| NA-20 | `max_recovery_ramp_w_per_s` | Nejrychlejší povolený nárůst odběru po skončení omezení | |

## D. Rozhraní, měření a ochrana

| ID | Rozhodnutí | Záznam |
|---|---|---|
| NA-30 | Telekontrolní rozhraní, které přenáší povolení (protokol, vydání, profil provozovatele), a jeho mapování na kanonický příkaz (`schemas/command.schema.json`) | |
| NA-31 | Jak se ověřuje původ příkazu a jaké požadavky na zabezpečení platí (FCC-004) | |
| NA-32 | Přijatelné zdroje času a politika při ztrátě hodin (FCC-007) | |
| NA-33 | Referenční přístroj: požadovaná třída přesnosti, vlastnictví a zda může sloužit fakturační měřidlo (FCC-016) | |
| NA-34 | Kdy je vyžadována nezávislá ochranná funkce a které koncové akce jsou povoleny (FCC-011, FCC-017) | |
| NA-35 | Opětovná aktivace: kdo ji smí schválit a jakými prostředky (FCC-009, FCC-012) | |

## E. Posuzování a životní cyklus

| ID | Rozhodnutí | Záznam |
|---|---|---|
| NA-40 | Úrovně posuzování podle GP-FCC 02 (L0 až L3) vyžadované před provozem, podle třídy zákazníka | |
| NA-41 | Orgány uznané k posuzování a základ tohoto uznání | |
| NA-42 | Zda se přijímá typové posouzení (L2) uznaným orgánem v jiné zemi | |
| NA-43 | Interval pravidelného ověřování a co spouští nové posouzení (FCC-024) | |
| NA-44 | Doba uchovávání důkazů, kdo smí přistupovat k záznamům a právní základ ochrany údajů (FCC-019, FCC-021) | |
| NA-45 | Hlášení incidentů a intervalů bez shody: komu a jak rychle (FCC-025) | |
| NA-46 | Důsledek intervalu bez shody podle smlouvy o připojení (pouze odkaz; obchodní podmínky zůstávají mimo GP-FCC) | |

## F. Co příloha změnit nemůže

Příloha stanoví hodnoty a určuje orgány. Nemění chování, díky němuž jsou dvě implementace zaměnitelné. Ve všech zemích platí následující (GP-FCC 01, 2.3):

1. Neplatný, opožděný, přehraný nebo neautentizovaný příkaz nikdy neuvolní limit (FCC-005).
2. Nově přijaté povolení nahradí předchozí zcela (FCC-006).
3. Bez platného, aktivního povolení a úplné připravenosti je limitem záložní limit F (FCC-007, FCC-010).
4. Ztráta podmínky připravenosti deaktivuje řídicí jednotku a zahodí povolení (FCC-011).
5. Nic se neobnovuje automaticky: je třeba nový příkaz a schválená opětovná aktivace (FCC-012).
6. Shoda se posuzuje podle nezávislého měření v místě připojení, přičemž nejistota se počítá v neprospěch lokality (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Výsledek zkoušky, elektrický stav a kvalita důkazů se zaznamenávají samostatně (FCC-022).

Národní potřeba, která je v rozporu s některým z těchto bodů, je připomínkou ke specifikaci, nikoli položkou přílohy. Podejte ji jako problém (issue), aby ji další vydání mohlo vyřešit pro všechny.

## G. Odchylky a otevřené body

| Článek nebo pole | Národní odchylka nebo otevřená otázka | Důvod | Předáno výše (odkaz na issue) |
|---|---|---|---|
| | | | |
