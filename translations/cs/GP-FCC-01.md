> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (Řízení flexibilního připojení)

**Funkční specifikace a specifikace shody | Veřejný pracovní návrh 0.2 | 9. prosince 2026**

Stav: navrhovaná technická specifikace GridPass. Nejde o EN, národní kodex provozovatele soustavy, uznávané schéma certifikace, schválení instalace ani prohlášení o shodě. Tento dokument nic necertifikuje. Zveřejněno k veřejnému technickému připomínkování. Externí posouzení zůstává otevřené. Normativní text tvoří články 1–11 a schémata uvedená v článku 2; východiska a příklady jsou informativní, pokud není výslovně stanoveno jinak.

## 1 Předmět

1.1 Tato specifikace definuje pozorovatelné chování systému řízení výkonu (PCS) na straně zákazníka, který prosazuje flexibilní limity odběru činného výkonu v jednom deklarovaném místě připojení (PoC). Definuje společnou řídicí smlouvu, datový model profilu lokality a metodu dokládání shody. PCS může využívat různé místní řídicí jednotky, řízení zátěže nebo akumulaci, pokud posuzovaný systém zajišťuje požadované chování.

1.2 První profil, **S1**, podporuje pevný záložní limit odběru a jediné časově omezené povolení odběru vydané provozovatelem. Tento profil řídí pouze kladný čistý odběr činného výkonu. Nově přijaté povolení nahrazuje předchozí povolení atomicky. Složitější harmonogramy lze realizovat v budoucím profilu; tato verze netvrdí interoperabilitu s žádným konkrétním přenosovým protokolem.

1.3 S1 NESMÍ být použit jako jediná řídicí funkce tam, kde připojení vyžaduje omezení dodávky, omezení fázového proudu nebo zdánlivého výkonu, regulaci napětí nebo jalového výkonu, více nezávisle omezených přívodů nebo nouzové limity pod deklarovaným záložním limitem. Taková omezení MUSEJÍ být pokryta samostatně přijatými funkcemi a jejich součinnost MUSÍ být posouzena při instalaci. Nezávislé elektrické a osobní ochrany jsou mimo rozsah protokolu a zůstávají účinné. Tento dokument nepřiděluje kapacitu, nedefinuje tržní vypořádání ani nepovoluje provoz.

## 2 Normativní dokumenty a jazyk

2.1 K tomuto vydání patří tyto soubory: GP-FCC-01.md (funkční chování); GP-FCC-02.md (metoda zkoušení a posuzování); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referenční profil, zkušební vektory a offline orákulum jsou vysvětlující pomůcky pro implementaci, nikoli normativní implementace řídicí jednotky. Pokud jsou pomůcky v rozporu s normativními články nebo schématy, nesoulad se oznámí; do jeho vyřešení se na dotčenou část nesmí opírat žádné tvrzení o shodě. Je-li text v rozporu s normativním schématem, dotčené tvrzení je zablokováno až do redakční opravy.

2.2 MUSÍ (SHALL) znamená povinnost; NESMÍ (SHALL NOT) znamená zákaz; MĚL BY (SHOULD) znamená doporučení se zaznamenaným důvodem odchylky; SMÍ (MAY) znamená dovolení. Tato slova mají normativní platnost pouze psaná velkými písmeny. Číslované identifikátory požadavků označují testovatelná tvrzení. Shoda se prohlašuje vůči přesně tomuto vydání a pojmenovanému profilu, nikoli vůči nezverzovanému dokumentu ani značce.

2.3 Externí odkazy v informativní bibliografii usnadňují zavedení. Přednost mají platné právní předpisy, připojovací dokumenty provozovatele a jejich závazné požadavky na bezpečnost. Nesoulad MUSÍ blokovat tvrzení o instalaci S1, dokud není vyřešen; profil provozovatele nemůže mlčky přepsat invariant.

## 3 Pojmy a veličiny

| Pojem | Definice |
|---|---|
| PoC | Jediná elektrická hranice určená v profilu lokality, včetně měřidla a všech vodičů v rozsahu posuzovaného pokrytí měření. |
| Odebíraný výkon P | Činný výkon se znaménkem v PoC, kladný směrem do lokality zákazníka; záporný znamená dodávku. Jednotka: celé číslo ve W pro příkazy. |
| F | Dohodnutý záložní horní limit odběru ve W. Tento limit není příslibem dodávky ani povolením k provozu jiných elektrických zařízení. |
| M | Maximální sjednaný horní limit odběru ve W v rámci S1; F ≤ M. |
| Povolení | Ověřený limit vydaný provozovatelem a polouzavřený interval platnosti v UTC [from, until). |
| Účinný limit L | Logický horní limit odběru vypočtený z přijatého povolení, připravenosti a provozního režimu. |
| Řídicí cíl | Vnitřní cíl řízení akčního členu. Může být přísnější než L, aby zohlednil nejistotu a dynamiku. |
| Přechodové okno | Výslovně přijatá, omezená doba k dosažení sníženého limitu, která nikdy nedovoluje překročení samostatně platného absolutního limitu. |
| Ochranný požadavek | Požadavek vůči samostatně posuzované ochranné funkci. Není důkazem, že došlo k elektrickému odpojení nebo k ohraničenému stavu odběru. |
| Připravenost | Ověřená konfigurace, měření, schopnost aktiv, schopnost záložního režimu, vlastnictví řízení, dostupnost hlídače a požadované vstupy od autority. |
| Výsledek zkoušky | PASS, FAIL, BLOCKED nebo UNVERIFIED pro pojmenované tvrzení za uvedených zkušebních podmínek. |
| Elektrický stav | COMPLIANT, NON_COMPLIANT nebo UNVERIFIED vůči nezávisle definované elektrické obálce. Neodpovídá výsledku zkoušky. |

## 4 Hranice systému a profil lokality

**FCC-001 — Hranice.** Dodavatel MUSÍ identifikovat PCS, bránu, měřené PoC, koncové akční členy, rozhraní ochran, firmware, konfiguraci a vnější závislosti. Profil lokality MUSÍ identifikovat držitele připojení, provozovatele a závazný připojovací dokument. Dodavatel MUSÍ odděleně deklarovat samostatně posuzované funkce požadované podle 1.3.

**FCC-002 — Validace profilu.** Profil MUSÍ odpovídat schématu profilu a sémantickým pravidlům v 4.1. Povinná pole se NESMÍ odvozovat z chybějících dat. Laboratorní profil MUSÍ být označen LAB; NESMÍ být použit k povolení instalovaného připojení. Provozní profil MUSÍ být označen SITE a obsahovat identifikované záznamy o schválení. Samotný řetězec s odkazem na schválení schválení nedokládá.

**FCC-003 — Jednotky a hranice.** PCS MUSÍ chápat limity jako nezáporná celá čísla ve W v pojmenovaném PoC, s kladným znaménkem pro odběr. Brána MUSÍ jiné jednotky převést přesně nebo odmítnout hodnotu, kterou nelze vyjádřit nebo která je nejednoznačná. MVA, proud a činný výkon se NESMÍ považovat za zaměnitelné. Všechna časová pole v příkazech MUSÍ být celá čísla v milisekundách unixového času UTC; interval zahrnuje svůj začátek a nezahrnuje svůj konec. Časovače doby trvání MUSÍ používat monotónní časovou základnu.

4.1 Následující sémantické kontroly doplňují schéma JSON. `fallback_w` MUSÍ být ≤ `max_import_w`. `margin_w` MUSÍ být ≤ `fallback_w`. Deklarovaná maximální nejistota MUSÍ být ≤ `margin_w`. Interval měření MUSÍ být ≤ rozpočty detekce a odezvy. Perioda vyhodnocování a maximální stáří měření a stavu provozovatele MUSÍ být ≤ rozpočet detekce. Maximální chyba hodin a chyba časového zarovnání MUSÍ být menší než interval měření; posuzovatel je MUSÍ zohlednit při vyhodnocování vzorků na hranicích. Rozpočet detekce MUSÍ být ≤ celkový rozpočet odezvy. Absolutní strop přechodu MUSÍ být ≤ `max_import_w` a ≥ `fallback_w`. Identifikátor autority a epocha MUSÍ odpovídat profilu uvedenému do provozu. Profil SITE MUSÍ uvádět odkazy na dokumenty k povolenému přechodu, metodě měření, proveditelnosti záložního režimu, koordinaci ochran a rozsahu nezávislého posouzení. Pokud některá z těchto podmínek zůstává nevyřešena, flexibilní provoz MUSÍ zůstat zakázán.

4.2 Profily stanovují hodnoty pro konkrétní zkoušku nebo lokalitu. Neexistují univerzální limity doby odezvy ani překročení pro S1. Dodané hodnoty LAB-S1-01 jsou syntetické a NESMÍ se považovat za požadavky kodexu provozovatele soustavy.

## 5 Smlouva o povolení od provozovatele

**FCC-004 — Autorita.** PCS MUSÍ přijmout povolení pouze prostřednictvím autority a mapování připojení uvedených do provozu ve svém profilu. Přenosový adaptér MUSÍ dodat nezávisle odůvodněný výsledek ověření původu. Pole JSON jsou identifikátory, nikoli autentizace. Dodavatel MUSÍ zdokumentovat vytvoření důvěry, životní cyklus zabezpečení, kvalitu hodin a detekci ztráty pro skutečné rozhraní.

**FCC-005 — Platný příkaz.** Kanonický příkaz MUSÍ vyhovovat command.schema.json; odpovídat připojení, autoritě a epoše profilu; mít pořadové číslo větší než uchovávaná přijatá horní mez; mít from < until; mít until > aktuální UTC; mít dobu trvání ≤ `max_allowance_ms`; a mít F ≤ limit ≤ M. PCS MUSÍ odmítnout příkaz, který některou kontrolu nesplňuje, a zaznamenat důvod. Žádný neplatný příkaz NESMÍ uvolnit stávající limit. Změna profilu nebo změna epochy autority MUSÍ použít samostatně schválený proces uvedení do provozu, zatímco je flexibilní provoz zakázán; příkaz nemůže žádat o reset epochy.

**FCC-006 — Atomické nahrazení.** Přijetí MUSÍ před flexibilním použitím příkazu trvale uložit horní mez pořadového čísla. Přijetí MUSÍ nahradit celé předchozí povolení; neexistuje slučování, fronta ani implicitní pokračování. Příkaz začínající v budoucnosti okamžitě odebírá dosavadní flexibilní oprávnění; lokalita používá F, dokud nový interval nezačne. Vydavatelé MUSEJÍ toto pravidlo nahrazování zohlednit. Odmítnutí MUSÍ ponechat dříve přijaté povolení beze změny, s výhradou jeho vlastní expirace a pravidel pro poruchy.

**FCC-007 — Časová platnost.** Přesně na začátku platného intervalu se povolení stává způsobilým; přesně na jeho konci způsobilost zaniká. Chybějící, neplatné, prošlé nebo dosud neaktivní oprávnění NESMÍ znamenat přístup k M. PCS MUSÍ zakázat flexibilní použití, je-li kvalita hodin neplatná, a NESMÍ po opravě času obnovit nahrazené oprávnění. Restart MUSÍ zachovat přijatou spodní mez pořadí, ale MUSÍ zahodit staré povolení a vyžadovat nový příkaz a opětovnou aktivaci. Nelze-li spodní mez pořadí stanovit, PCS MUSÍ flexibilní použití zakázat, dokud není dokončen nový schválený proces uvedení do provozu.

## 6 Provozní chování

**FCC-008 — Připravenost.** PCS MUSÍ sledovat a zpřístupňovat tato booleovská rozhodnutí: profil uvedený do provozu a trvalý stav pořadí jsou platné; cesta k provozovateli je v pořádku; hodiny jsou v pořádku; měření v PoC je v pořádku; dostupnost akčních členů je dostatečná; nezávislý hlídač je připraven, je-li vyžadován; výhradní vlastnictví řízení je platné; udržitelný záložní režim je proveditelný. Každé rozhodnutí MUSÍ mít zdokumentovaný zdroj a dobu platnosti. Chybějící, zastaralé nebo nejisté požadované rozhodnutí MUSÍ být považováno za nepravdivé. Požadované aktualizace stavu měření a cesty k provozovateli MUSEJÍ být v mezích stáří stanovených profilem. PCS MUSÍ vyhodnotit požadovanou připravenost a účinný limit alespoň jednou v každé deklarované periodě vyhodnocování, včetně deklarované hranice harmonogramu v rámci její časové tolerance. Přesnost hodin a času měření musí být posouzena vůči deklarovaným mezím. Požadovaný hlídač se nestává nezávislým pouhým spuštěním druhého procesu.

**FCC-009 — Spuštění a aktivace.** Spuštění a restart MUSÍ začínat v deaktivovaném stavu, bez aktivního povolení. Výslovná místní schválená opětovná aktivace MUSÍ být přijata pouze tehdy, jsou-li všechna požadovaná rozhodnutí o připravenosti pravdivá a od spuštění nebo od poslední poruchy bylo přijato platné, neprošlé povolení. Opětovná aktivace NESMÍ sama o sobě zvýšit limit. Odmítnutá opětovná aktivace NESMÍ změnit stávající aktivovaný stav. PCS MUSÍ implementovat pouze kombinace režimu a limitu uvedené v tabulce 1.

**FCC-010 — Volba limitu.** Jsou-li všechna rozhodnutí o připravenosti pravdivá a PCS je aktivován, L MUSÍ být rovno aktuálnímu limitu povolení v rámci jeho intervalu platnosti; jinak MUSÍ být L rovno F. Je-li ochranný požadavek vyžadován, logický strop zůstává F, ale elektrický stav tímto výstupem stanoven není. PCS MUSÍ zabránit tomu, aby optimalizační, nadřazený nebo požadavek aktiva zvýšil L. Vnitřní cíl MUSÍ zohlednit nastavenou rezervu a deklarovaná provozní omezení; cíl není důkazem shody.

**FCC-011 — Zpracování poruch.** Ztráta kterékoli požadované podmínky připravenosti MUSÍ PCS deaktivovat a zahodit aktuální povolení dříve, než může udělit další flexibilní práva. PCS MUSÍ požádat o samostatně posuzovanou ochrannou odezvu, není-li k dispozici platnost konfigurace či pořadí, měření, schopnost akčních členů, hlídač, vlastnictví řízení nebo udržitelný záložní režim. Je-li nepravdivá pouze připravenost spojení nebo hodin a platí všechny předpoklady záložního režimu, PCS MUSÍ požádat o záložní omezení. Detekce ztráty MUSÍ splnit rozpočet detekce profilu. Nezávislá fyzická odezva MUSÍ splnit celý rozpočet odezvy měřený od výskytu poruchy definovaného zkouškou, nikoli pouze od poplachu řídicí jednotky.

**FCC-012 — Obnova.** Obnovení komunikace, časové synchronizace nebo jiného předpokladu NESMÍ obnovit zahozené povolení ani systém automaticky znovu aktivovat. PCS MUSÍ po návratu připravenosti vyžadovat nový platný příkaz a výslovnou schválenou opětovnou aktivaci. Horní mez pořadového čísla MUSÍ poruchu přežít. PCS MUSÍ odmítat příkazy, dokud je jakékoli rozhodnutí o připravenosti nepravdivé. Běžné vypršení povolení bez poruchy PCS nedeaktivuje; další přijatá platná povolení se mohou stát způsobilými, dokud zůstává aktivován.

**FCC-013 — Vlastnictví a předání.** Posuzovaná instalace MUSÍ zajistit, aby flexibilní provoz mohla udělit nebo zachovat pouze schválená řídicí cesta. Předání řízení, plánovaná údržba a odstavení MUSÍ před uvolněním autority buď deaktivovat, nebo přenést na ověřenou ohraničenou prosazující cestu; příjemce a jeho účinný limit MUSÍ být ověřeny. Zpožděné akce dřívějšího vlastníka NESMÍ zvýšit přijatý limit. Instalace MUSÍ posoudit společné závislosti a skutečnou odezvu koncových členů.

**Tabulka 1 — Uspořádaný výběr režimu při každém vyhodnocení.** Vyhodnocuje se shora dolů. Přísnější ochranná funkce zůstává rozhodující bez ohledu na tyto režimy. Pevné F je logický strop, i když fyzické prosazení není dostupné.

| Podmínka | Režim | L | Aktivováno / povolení |
|---|---|---|---|
| Připravenost konfigurace/pořadí, měření, akčního členu, hlídače, vlastnictví nebo záložního režimu je nepravdivá | PROTECTIVE_REQUESTED | F | Ne / vymazáno |
| Jinak je spojení nebo čas nepravdivý | FALLBACK | F | Ne / vymazáno |
| Vše připraveno; neaktivováno | INHIBITED | F | Ne / zachováno pouze je-li nově přijato |
| Vše připraveno; aktivováno; povolení aktivní | ENFORCING | Limit povolení | Ano / zachováno |
| Vše připraveno; aktivováno; žádné aktivní povolení | FALLBACK | F | Ano / zachováno do vypršení |

6.1 V jediném okamžiku vyhodnocení se uplatní nejprve restart; poté připravenost a vypršení; poté validace příkazu a atomické nahrazení; poté schválená opětovná aktivace; poté volba režimu a L. Porucha v tomto okamžiku má přednost před příkazem nebo opětovnou aktivací. Připravenost se vyhodnocuje před povolením jakékoli fyzické flexibilní zátěže. Logický referenční model přijímá ověřená rozhodnutí o připravenosti a syntetické časové značky; neimplementuje skutečnou bránu, hlídací obvod ani ochranný akční člen.

## 7 Fyzický výkon a udržitelné připuštění

**FCC-014 — Případ připuštění.** Před povolením flexibilního provozu MUSÍ instalace prokázat proveditelnou ohraničenou odezvu po dohodnutou dobu a v nejhorších posuzovaných podmínkách, s použitím skutečně řiditelných aktiv, využitelné energie, výkonu, odezvy a rezerv. Případ záložního režimu MUSÍ určit udržitelný konečný stav po vyčerpání konečné akumulace. Neznámá nebo nedostatečná schopnost MUSÍ flexibilní provoz zakázat. Samotný štítkový výkon nebo predikce optimalizace se NESMÍ počítat jako důkaz schopnosti.

**FCC-015 — Měřená odezva.** PCS a jeho posuzované vnější funkce MUSEJÍ dosáhnout nezávisle stanovené elektrické obálky v GP-FCC-02. Celková doba odezvy zahrnuje detekci poruchy, komunikaci, řízení, pohyb akčního členu a ustálení. Profil MUSÍ definovat referenční událost, rozpočet detekce, úplný rozpočet odezvy a povolenou obálku přechodu. Každá změna limitu směrem dolů MUSÍ být posuzována samostatně; pozdější změna směrem dolů NESMÍ prodloužit lhůtu odezvy dřívější změny. Schválené zvýšení může nahradit pouze příslušnou dřívější povinnost, když nové oprávnění skutečně nabude platnosti. Pokud není výslovně přijato žádné přechodové povolení (`transition_allowed=false`), žádné se nepředpokládá.

**FCC-016 — Jištění měření.** Lokalita MUSÍ pro ověřování v PoC poskytnout nezávislé referenční měření. Pokrytí měření, znaménko, převody CT/VT, nejistota, časové zarovnání, interval, kvalita a zacházení s chybějícími daty MUSEJÍ být ověřeny. Potvrzení, požadovaný výkon aktiva a vypočtený výkon baterie NESMÍ nahrazovat měřený odběr v PoC. Nelze předpokládat, že přístroj je přesný jen proto, že se shodují dva softwarové procesy.

**FCC-017 — Koncová akce.** Instalace MUSÍ ověřit úplnou ohraničenou odezvu, včetně částečného nebo nezdařeného zásahu, ztráty vykonávání řídicí jednotky nebo řídicího napájení, ztráty požadovaného měření a relevantních společných závislostí. Ochranný požadavek nebo poplach se NESMÍ považovat za dosaženou elektrickou shodu. Ochranná koncepce MUSÍ respektovat platné požadavky na bezpečnost osob, elektrickou ochranu a kritické zátěže. Nelze-li je sladit, instalace pro tento profil není způsobilá.

**FCC-018 — Obnovení a kvalita služby.** PCS MUSÍ během obnovení a dobíjení dodržovat aktuální účinný limit. Profil MUSÍ stanovit povolenou rychlost obnovení a samostatně posuzovanou politiku obnovení. Požadované zvýšení vnitřního cíle výkonu NESMÍ překročit maximální rampu obnovení profilu; lokalita s odlišnou požadovanou metodou obnovení musí zdokumentovat schválenou součinnost a zůstat v této mezi. Instalace MUSÍ samostatně od shody s elektrickým limitem zaznamenávat využitelnou dodatečnou kapacitu, dobu omezení, dostupnost, energetickou rezervu a přerušení dodávky zákazníkům; tvrzení o shodě s S1 neimplikuje žádnou minimální využitelnou kapacitu.

## 8 Důkazy a rozhodnutí

**FCC-019 — Záznamy událostí.** PCS MUSÍ uchovávat nebo exportovat časově zarovnaný záznam identity profilu a konfigurace, přijatého povolení a výsledku validace, přechodů připravenosti, účinného limitu, provozního režimu, akcí příkazů, koncové zpětné vazby, vzorků měřidla a kvality dat. Zdrojová a odvozená data MUSÍ být rozlišitelná. Nezávislá zkušební měření MUSÍ být uchovávána odděleně od měření hlášených řídicí jednotkou.

**FCC-020 — Pokrytí a nejistota.** Posuzovatel MUSÍ uplatnit pravidla pozorování v GP-FCC-02. Chybějící, zastaralá, nezarovnaná nebo nejistá data NESMÍ prokazovat shodu. Pozorované porušení MUSÍ zůstat viditelné, i když jsou jiné intervaly neověřeny. Průměrování měření NESMÍ zakrývat porušení v okně pozorování definovaném v profilu.

**FCC-021 — Integrita a dostupnost důkazů.** Důkazy MUSEJÍ být vázány na přesně zkoušenou implementaci, konfiguraci, podnět, přístroj a časovou základnu. Posuzovatel MUSÍ zaznamenat kontrolní součty a evidenci nakládání s exportovanými záznamy. Selhání záznamu MUSÍ být deklarováno a NESMÍ vypnout požadované prosazování. Ztráta požadovaných důkazů MUSÍ být řešena dohodnutou provozní politikou; kontrolní součet fyzickou pravdu nedokládá.

**FCC-022 — Oddělené výsledky.** Záznam výsledku MUSÍ odpovídat result.schema.json a rozlišovat výsledek zkoušky, pozorovaný elektrický stav, schopnost, provozní režim a kvalitu důkazů. Negativní zkouška může projít, protože porucha byla správně odmítnuta nebo zpracována, i když je pozorovaný elektrický stav NON_COMPLIANT. Žádné tvrzení o zkoušce se NESMÍ opírat o neprovedenou nebo zablokovanou zkoušku.

## 9 Posuzování a životní cyklus

**FCC-023 — Rozsah tvrzení.** Dodavatel MUSÍ deklarovat podporované vydání a profil, zkoušený hardware, software a konfiguraci, rozhraní, hranici instalace, vyloučení a důkazy. Výsledek logické zkoušky shody není fyzické typové posouzení, přejímka lokality ani zákonný certifikát. Tvrzení MUSÍ určit, jaká úroveň posouzení podle GP-FCC-02 byla dokončena.

**FCC-024 — Změny.** Dodavatel a vlastník lokality MUSEJÍ udržovat klasifikaci změn: A, parametr v již posouzeném rozsahu s dokumentovanou validací; B, změna chování či softwaru vyžadující regresní a dotčené fyzické zkoušky; C, změna lokality nebo aktiva či topologie vyžadující přezkoumání instalace a dotčené zkoušky uvedení do provozu; D, změna rozsahu posuzování vyžadující rozhodnutí nezávislého orgánu. Neklasifikované změny MUSÍ pozastavit povolení flexibilního provozu nebo dotčené tvrzení do přezkoumání. Provozovatel a případný certifikátor si ponechávají vlastní pravomoc schvalovat změny.

**FCC-025 — Provozní odpovědnost.** Držitel připojení MUSÍ zůstat odpovědný za připojení a přijatý provozní plán lokality. Dodavatel MUSÍ poskytnout zdokumentované postupy uvedení do provozu, pravidelného ověřování, hlášení incidentů, podpory a obnovy konfigurace. Příslušný provozovatel a nezávislý posuzovací orgán MUSEJÍ určit vlastní přijetí a uznání. Schválení lokality je mimo pravomoc autora.

## 10 Zavedení a rozšíření

10.1 Implementace mohou používat jiné vnitřní reprezentace a rozhraní, pokud reprodukují sémantiku S1 a poskytují požadované důkazy. S1 nespecifikuje přenosový protokol, úroveň integrity bezpečnosti, jmenovité hodnoty zařízení ani certifikační značku. Skutečný telekontrolní profil a jeho posouzení bezpečnosti patří do procesu schvalování lokality. K implementaci kanonických záznamů není nutná žádná proprietární služba GridPass.

10.2 Budoucí profil pro plánovaná víceintervalová udělení, obousměrný výkon, omezení pro více PoC nebo dynamický záložní režim musí definovat vlastní schéma, sémantiku a zkoušky. Nesmí být za nezměněné verze vydáván za S1.

## 11 Prohlášení o shodě

Implementace MUSÍ uvést, které použitelné požadavky FCC byly posouzeny. Prohlášení o shodě MUSÍ uvádět každý požadavek a výsledek jeho zkoušky nebo kontroly, včetně vyloučení a blokujících překážek, a určit přesný profil a hranici posouzení. Tvrzení o shodě s daným rozsahem může podpořit pouze úplné použitelné posouzení. Veřejný návrh, validace schématu nebo úspěšná sada referenčního orákula se NESMÍ popisovat jako certifikát výrobku ani povolení k připojení.

## Informativní bibliografie

Tyto zdroje ovlivnily oddělení požadavků, datových modelů a ověřování. Nejsou převzaty celé a autorská práva k nim zůstávají jejich příslušným vlastníkům. Neprohlašuje se shoda s žádnou EN po jednotlivých článcích.

- ENA EREC G100 Issue 2 Amendment 2 (duben 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification a https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Směrnice (EU) 2024/1711, novela vkládající článek 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18. listopadu 2026), oficiální veřejný rozsah (pouze severoamerický odkaz): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 a RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ a https://www.rfc-editor.org/info/rfc8174/
