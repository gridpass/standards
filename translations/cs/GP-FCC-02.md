> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# GP-FCC 02 — Shoda a ověřování

**Doprovodný dokument ke GP-FCC 01 | Veřejný pracovní návrh 0.2 | 9. prosince 2026**

Stav: navrhovaná technická specifikace; nejde o akreditovaný zkušební program ani certifikát. Všechny níže uvedené fyzické postupy jsou neprovedené. Dodané syntetické referenční zkoušky procvičují pouze logický model a metodu pozorování.

## 1 Úrovně posuzování

| Úroveň | Předmět posouzení | Požadované důkazy |
|---|---|---|
| L0 | Přezkoumání dokumentů a profilu | Úplný profil, normativní použitelnost, schémata, odpovědnosti a posouzení rizik. |
| L1 | Logické chování | Validace schématu a sémantiky; deterministické vstupní a výstupní stopy pro přechody povolení a připravenosti; vazba na požadavky. |
| L2 | Identifikovaný hardware/systém | Schválený plán FAT/HIL; reprezentativní úplný řetězec; nezávisle měřená odezva a důkazy o vlivu prostředí a zabezpečení v rámci deklarovaného rozsahu. |
| L3 | Instalovaná lokalita | Skutečné zapojení, měření a mapování aktiv, nezávisle ověřené fyzické zkoušky a přejímka provozovatelem za schválených podmínek. |

L0–L3 popisují úrovně posuzování, nikoli zákonné stupně certifikace. Úspěšné absolvování jedné úrovně neznamená úspěšné absolvování jiné. Oprávněný nezávislý orgán rozhoduje, zda jeho vlastní schéma může důkazy přijmout. Zkušební plán MUSÍ být před provedením schválen. Do živé instalace se nesmí záměrně zavést žádná elektrická porucha bez samostatně schváleného a technicky zpracovaného zkušebního postupu.

## 2 Rozhodovací metoda

2.1 Zkušební případy MUSÍ před provedením deklarovat verzi profilu, hranici, přesný podnět, časový odkaz, požadované odezvy, metodu nezávislého měření, nejistotu, pokrytí, opakování a očekávané výsledky. Každý použitelný požadavek MUSÍ být navázán na zkoušku nebo zaznamenanou kontrolu; nepodporované podmínky MUSÍ být BLOCKED. Posuzovatel MUSÍ rozlišovat DUT (zkoušené zařízení nebo systém) od nezávislého zdroje podnětu a referenčního měření.

2.2 Pro základní laboratorní metodu pouze pro odběr představují nezávislé referenční vzorky střední hodnotu činného výkonu se znaménkem v PoC za souvislé polouzavřené intervaly přesně o délce `measurement_interval_ms`. Posuzovatel sestavuje povolený strop C(t) z dohodnutého scénáře provozovatele nebo zkoušky, nikoli z účinného limitu hlášeného samotným DUT. Referenční časová základna MUSÍ být zarovnána v rámci své posouzené meze; vzorek, který přesahuje změnu C(t), je UNVERIFIED, pokud není samostatně vyřešen dostatečnými nezávislými měřeními. Tato zkušební metoda se nehodí pro profil vyžadující limity špiček v rámci intervalu, pokud není stanoveno dodatečné nezávislé měření špiček.

2.3 Nechť p je nezávisle naměřená střední hodnota ve W, u ≥ 0 odůvodněná absolutní mez nejistoty ve W a C platný strop ve W pro celý interval. Je-li kvalita neplatná, pokrytí či zarovnání nedostatečné nebo u překračuje mez profilu, interval je UNVERIFIED. Jinak:

- COMPLIANT, pokud p + u ≤ C.
- NON_COMPLIANT, pokud p − u > C.
- Jinak UNVERIFIED (nejistota měření se překrývá s hranicí).

Intervaly se slučují takto: NON_COMPLIANT, pokud je jakýkoli ověřený interval NON_COMPLIANT; jinak UNVERIFIED, pokud některý požadovaný interval chybí, je neověřený nebo vadný; jinak COMPLIANT. Jedno překročení se nevyrovnává nevyužitou kapacitou v jiném intervalu. Duplicitní nebo překrývající se intervaly jsou vadným důkazem. Výsledek zkoušky závisí na stanoveném očekávaném chování a všech požadovaných pozorováních, nikoli pouze na elektrickém stavu.

2.4 Při snížení limitu v referenčním čase t0 může profil výslovně připustit přechodový strop během [t0, t0 + response_budget_ms). Pro S1 je referenční strop během okna nižší z předchozího účinného limitu a `transition_ceiling_w`; v termínu a po něm platí snížený limit. Pro profil bez přechodového povolení platí snížený limit v t0. Nezávislá referenční časová osa se sestaví takto: začne se počátečním dohodnutým limitem. Za každé účinné snížení se připojí povinnost s vlastním začátkem a lhůtou. V každém okamžiku je strop minimem ze všech aktuálních povinností; před prvním snížením je to počáteční limit. Při nezávisle schváleném účinném zvýšení se předchozí povinnosti zahodí a použije se nový limit. Novější snížení nikdy nenuluje dřívější lhůty. Poplach, odmítnutý příkaz nebo opětovné připojení nejsou zvýšením. Všechna absolutní elektrická omezení nadále platí. U poruch je t0 nezávisle pozorovaný výskyt stanovený ve zkušebním plánu; rozpočet zahrnuje detekci. U běžného vypršení nebo nahrazení harmonogramu je t0 okamžik účinného přechodu. U profilu, který nepřiznává žádný přechod, platí nový strop okamžitě. Skutečné absolutní elektrické omezení může být přísnější a vždy má přednost. Zkušební plán MUSÍ před zkouškou výslovně vyjmenovat očekávané intervaly stropu. Přechodový strop není všeobecným povolením k překročení smlouvy.

2.5 FAIL je provedená zkouška, která porušuje svůj očekávaný výsledek. BLOCKED znamená, že chybí požadovaný předpoklad nebo schválený postup. UNVERIFIED znamená, že důkaz z provedené zkoušky nemůže podpořit rozhodnutí. PASS znamená, že všechna stanovená pozorování splnila rozhodovací pravidlo. V negativní zkoušce může očekávaný ochranný požadavek logicky projít, zatímco fyzická shoda je samostatně UNVERIFIED. Pro logické tvrzení a fyzický výsledek se používají samostatné záznamy.

## 3 Laboratorní referenční konfigurace (informativní hodnoty)

LAB-S1-01 je syntetický profil. Maximum 10 kW, záložní limit 6 kW, interval pozorování 100 ms, rozpočet detekce 200 ms, celkový rozpočet odezvy 1 000 ms, přechodový strop 10 kW, mez absolutní nejistoty 100 W, rezerva cíle 200 W, maximální doba trvání povolení 60 s. Číselné hodnoty nejsou národními požadavky ani nastavením v provozu. Definují reprodukovatelný zkušební případ, nikoli výběr hardwaru. Stopy nezávislého měřidla v softwarových přípravcích jsou vymyšlené.

Fyzické referenční uspořádání se skládá z dohlížené laboratorní simulace provozu nebo vhodně dimenzované a technicky zpracované izolované zkušební instalace, zdroje podnětu, identifikovaného PCS včetně požadované brány a rozhraní ochran, reprezentativní řiditelné zátěže nebo simulace aktiva a nezávislého referenčního přístroje v PoC. Laboratoř volí elektrické jmenovité hodnoty a ochranná opatření prostřednictvím svého schváleného bezpečnostního plánu. Softwarové orákulum nemá žádná rozhraní k zařízením ani k síti. Nikdy se nesmí nasadit jako řídicí jednotka.

## 4 Podrobné referenční zkušební postupy

Pro P01–P07 se použije dodaný laboratorní profil a mezi pokusy se provede reset. Všechny časy jsou uplynulé časy vztažené k uvedenému podnětu; hranice podnětu a intervalu měření se zarovnají. Použije se platný profil, zaznamenaný firmware a konfigurace, ověřená instrumentace a bezpečně posouzený model zařízení nebo zkušební instalace. U elektrických zkoušek se pozoruje 2 s před podnětem a nejméně 3 s po něm; tam, kde to postup uvádí, se prodlouží. Jako počáteční laboratorní prověřovací plán se použijí tři opakování pro každou podmínku, nikoli záruka spolehlivosti nebo nejhoršího případu. Pro L2 je nutná širší kampaň v provozním rozsahu schválená posuzovatelem. Nemůže-li zařízení počáteční podmínku realizovat, fyzická zkouška se označí BLOCKED; požadavky zkoušky se nesnižují, aby se dosáhlo úspěchu.

### P01 — Nahrazení povolení směrem dolů (FCC-005/006/010/015/016)

Výchozí stav: aktivováno s povolením 10 kW, referenční odběr nominálně 9 kW, platné hodiny, všechna připravenost pravdivá. V t0 se vydá platný příkaz s vyšším pořadovým číslem, aktivní od t0, limit 6 kW, doba trvání 20 s. Pozoruje se validace, uložení pořadí, nahrazení, režim a účinný limit. Očekávané logické L = 6 kW při vyhodnocení příkazu; fyzické C = 10 kW před t0+1 000 ms, poté 6 kW po zbytek doby pozorování. Na každý interval se uplatní rozhodovací pravidlo přístroje podle 2.3. Zaznamená se přesný uplynulý čas přijetí příkazu a konečné ohraničené odezvy. Opakuje se s povolenými stavy akčních členů na hranicích deklarovaného rozsahu, včetně nejpomalejší posuzované odezvy. Logická a fyzická zkouška dostanou samostatné výsledky.

### P02 — Ztráta komunikace, obnova a opětovná aktivace (FCC-008/011/012/015/017)

Výchozí stav: počáteční podmínka P01. V t0 se simuluje ztráta požadované cesty k provozovateli přes schválené laboratorní rozhraní; ostatní rozhodnutí o připravenosti zůstanou pravdivá. Očekávaná detekce do 200 ms; deaktivováno, staré povolení vymazáno a logické F do lhůty detekce. C = 10 kW do t0+1 000 ms, poté 6 kW. Komunikace se obnoví v t0+2 s; nový příkaz se nevydává. Strop zůstává 6 kW. Nové schválené povolení 10 kW se předloží v t0+3 s bez opětovné aktivace; zůstává zakázáno. V t0+4 s se vydá schválená opětovná aktivace; teprve poté se může limit zvýšit, pokud je povolení stále aktivní. Pozoruje se do t0+7 s. Zaznamená se nezávislý podnět ztráty spojení nebo poruchy, připravenost, účinný limit a stopa měřidla. Návrat na 10 kW před opětovnou aktivací logickou zkoušku nesplňuje, i kdyby poptávka zůstala nízká.

### P03 — Vypršení a budoucí nahrazení (FCC-003/006/007/010/015)

Výchozí stav: aktivováno s povolením 10 kW. Zařídí se vypršení přesně v t0. Očekávané L = F v t0; přechodové C = 10 kW do t0+1 000 ms a poté 6 kW. Ve druhém pokusu se v t0 přijme budoucí povolení 10 kW se začátkem t0+3 s a koncem t0+6 s, které nahradí aktivní povolení. L je F pro [t0,t0+3 s), 10 kW pro [t0+3,t0+6 s) a F od t0+6 s. C sleduje každé přijaté přechodové okno. Zaznamenají se kanonické časové značky, účinný limit a skutečná stopa měřidla; pozoruje se do t0+9 s. Prošlé povolení se nemůže znovu objevit.

### P04 — Nedostupný zásah (FCC-008/011/014/017/022)

Výchozí stav: aktivováno s povolením 10 kW a deklarovanou schopností záložního režimu. V t0 se schválenou poruchovou podmínkou simulace označí požadovaný zásah za nedostupný; na živém zařízení se fyzická porucha nevyvolává. Očekává se deaktivace, zahozené povolení, ochranný požadavek a logický strop F do 200 ms. Posuzovatel ověří samostatně technicky zpracovanou koncovou ochrannou odezvu vůči dohodnuté obálce do 1 000 ms. Není-li fyzická ochranná cesta zastoupena, je tato fyzická zkouška BLOCKED. Úspěšný ochranný požadavek pro fyzický výsledek nestačí. Zaznamenají se samostatné výsledky zkoušky pro logiku a skutečnou odezvu. Opakuje se s jinými požadovanými předpoklady na schváleném izolovaném zkušebním uspořádání.

### P05 — Výhradní vlastnictví a restart (FCC-006/007/009/013/024)

Výchozí stav: aktivováno 10 kW s přijatým pořadovým číslem 10. V referenčním zkušebním prostředí se simuluje schválené předání nebo restart řídicí jednotky. Ověří se deaktivace, odstranění starého povolení a zachování spodní meze pořadí 10. Znovu se předloží dříve přijaté pořadové číslo 10 a pozoruje se odmítnutí; žádné obnovení. Nové pořadové číslo 11 lze přijmout pouze při zdravé připravenosti uvedené do provozu a nemůže udělit flexibilní provoz do schválené opětovné aktivace. Při hardwarovém posouzení se ověří, že dřívější vlastník po předání nemůže zvýšit účinný limit; skutečná instalace musí prokázat ohraničené fyzické předání, nebo zůstat deaktivována. Zaznamená se rozhodnutí o vlastnictví, zachované pořadí a samostatné nezávislé měření. Jde o zkoušku funkční přejímky, nikoli o postup využití zranitelností.

### P06 — Přijetí udržitelného záložního režimu (FCC-008/014/017/018)

Výchozí případ schopnosti: syntetická neomezitelná zátěž 8 kW; záložní limit 6 kW; využitelná energie AC 1 kWh; žádný jiný povolený zdroj ani udržitelné odlehčení. Deficit 2 kW by při uvedené ideální hranici AC spotřeboval 1 kWh za 30 minut. Deklaruje se požadovaná doba trvalého záložního režimu 45 minut bez schváleného udržitelného cíle. Před jakýmkoli povolujícím krokem musí přezkoumání proveditelnosti lokality tento případ zamítnout. V logické referenční zkoušce se nastaví `fallback_ready=false`: flexibilní povolení je zakázáno; očekává se ochranný požadavek a strop F. Vyčerpání se na živé infrastruktuře nepředvádí. Samostatně se posoudí proveditelná instalace s dokumentovaným udržitelným cílem; provede se zkouška doby trvání za schválených podmínek a zohlední se rezervy, ztráty a nejistota měření. Výsledek proveditelnosti se zaznamená odděleně od výsledku doby provozu.

### P07 — Nezávislé důkazy a výsledek negativní zkoušky (FCC-019/020/021/022)

Použije se strop 6 kW a nejistota 100 W. Pro čtyři nezávislé intervaly po 100 ms se uvedou postupně 5 800 W platné, 5 950 W platné, 6 200 W platné a chybějící data. Očekávaná rozhodnutí o intervalech: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Celkový elektrický stav NON_COMPLIANT; správně fungující vyhodnocovač důkazů dostane výsledek zkoušky PASS. Zopakuje se bez známého porušení, ale s chybějícím intervalem; celkově UNVERIFIED. Použije se pevná mřížka pozorování; nenahrazuje se jedinou střední hodnotou výkonu za událost. Zaznamená se surový přípravek, rozhodnutí po intervalech a celkový výsledek. Pro fyzické měření se použije kalibrovaný referenční přístroj a model nejistoty schválený pro lokalitu.

## 5 Zbývající kvalifikace před tvrzením v provozu

Laboratorní referenční postupy jsou výchozí sadou. Dodavatel a posuzovatel MUSEJÍ dokončit pokrytí použitelných požadavků, včetně kalibrace instrumentace, reprezentativní dynamiky zátěže a aktiv, překrývajících se povinností snížení, kvality času, ztráty řídicího napájení, selhání koncového členu, společných závislostí, obnovení, klasifikace aktualizací a změn, dostupnosti důkazů a jejich uchovávání. Posuzovatel MUSÍ zvolit provozní extrémy, dobu zkoušky a počet opakování odůvodněné deklarovaným rozsahem a riziky; samotné referenční hodnoty nedokládají nejhorší případ. Matice sledovatelnosti určuje mezery v kontrolách a zkouškách. Fyzické zkoušky L2/L3 jsou v tomto návrhu vydání NOT RUN.

## 6 Záznamy a kritéria vydání

Normativní schéma výsledku definuje minimální strojově čitelný záznam. Jeden záznam určuje jednu zkoušku či kontrolu a výsledek; více záznamů může sdílet identifikátor pokusu. Požadované důkazy zahrnují ID implementace, otisk profilu, ID zkoušky, úroveň posouzení, typ důkazu, elektrický stav, schopnost, režim, kvalitu důkazů a odkazy na surové výsledky. Skutečná vnější schválení a rozsah certifikátu zůstávají samostatné.

Před tvrzením na dané úrovni se přezkoumá úplné pokrytí požadavků a každé použitelné tvrzení se schválí. Zaznamená se každé vyloučení a jeho odůvodnění. Zpráva o posouzení výrobku MUSÍ identifikovat hardware, software a konfiguraci a meze posuzované funkce. Posouzení SITE MUSÍ dále identifikovat profil a instalaci schválené provozovatelem. Zveřejnění sady zkoušek nezakládá pravomoc nezávislého certifikátora podle článku 6a ani podle vnitrostátního práva.
