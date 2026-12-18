> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# Přechod země na smlouvy o flexibilním připojení

**Průvodce pro ministerstva, regulační orgány a provozovatele soustav | Informativní | Vydání 0.2.1 | 10. prosince 2026**

Tento průvodce není právní poradenství. Právní a národní skutečnosti byly přečteny z uvedených zdrojů dne 10. prosince 2026 a mohou se změnit; před spoléháním na řádek ověřte zdroj.

## 1 Mezera, kterou tato specifikace vyplňuje

Kapacity sítě pro nové továrny, datová centra, nabíjecí stanice a akumulaci je v mnoha částech Evropy nedostatek. Smlouva o flexibilním připojení umožňuje lokalitě připojit se hned, za podmínky, že omezí svůj výkon, když je síť přetížena.

Právo EU o to již žádá. Směrnice (EU) 2024/1711 vložila do směrnice (EU) 2019/944 článek 6a. Regulační orgán nebo jiný příslušný orgán, pokud jej členský stát stanovil, „vytvoří rámec, který provozovatelům přenosových soustav a provozovatelům distribučních soustav umožní uzavírat smlouvy o flexibilním připojení v oblastech, kde je kapacita sítě pro nová připojení omezená nebo není k dispozici“. Tentýž článek končí jednou technickou větou:

> „Uživatel soustavy, který se připojuje prostřednictvím flexibilního připojení k síti, musí instalovat systém řízení výkonu, který je certifikován autorizovaným certifikátorem.“

Směrnice nedefinuje „systém řízení výkonu“ ani „autorizovaného certifikátora“. Ve vnitrostátních textech, které jsme četli, požadavek certifikované řídicí jednotky opakují pouze nizozemský návrh prováděcího zákona a dánská vyhláška o smlouvách o flexibilním připojení a žádný neříká, co má řídicí jednotka dělat, jak rychle, co se stane při selhání spojení s provozovatelem ani jak se měří shoda. Každý provozovatel proto píše vlastní odpověď, každý výrobce staví podle několika a certifikát z jedné země nic neznamená v další.

GP-FCC je hotová odpověď na tuto větu: smlouva o chování systému řízení výkonu (GP-FCC 01) a metoda jeho posuzování (GP-FCC 02). Je otevřená, volně použitelná a není vázána na žádného dodavatele ani protokol.

## 2 Kdo co rozhoduje

| Otázka | Rozhoduje | Kde je to zapsáno |
|---|---|---|
| Smějí provozovatelé nabízet flexibilní připojení, komu a kdy se stává pevným? | Zákonodárce a regulační orgán | Národní rámec podle článku 6a |
| Kolik kapacity je pevné a kolik flexibilní, v jakých časových blocích a za jaký poplatek za síť? | Provozovatel a zákazník v rámci rámce | Smlouva o připojení |
| Co musí řídicí jednotka zákazníka dělat, když obdrží limit, ztratí spojení, restartuje se nebo selže? | **GP-FCC 01** | Požadavky FCC-001 až FCC-025 |
| Jak rychle, jak přesně, přes jaké rozhraní a s jakým měřidlem? | Regulační orgán nebo provozovatel | Národní příloha (viz `NATIONAL_ANNEX_TEMPLATE.md`) |
| Jak se řídicí jednotka posuzuje a jaké důkazy ukazují, že limit byl dodržen? | **GP-FCC 02** | Úrovně L0 až L3, postupy P01 až P07 |
| Kdo smí posuzovat a certifikovat? | Členský stát | Národní příloha, položky NA-41 a NA-42 |
| Kolik stojí porušení? | Provozovatel a zákazník | Smlouva o připojení, mimo GP-FCC |

Specifikace se záměrně drží stranou přidělování kapacity, tarifů a trhů. Země ji může přijmout, aniž by cokoli z toho měnila.

## 3 Přechod v šesti krocích

1. **Stanovte rámec.** Transponujte článek 6a: komu lze nabídnout flexibilní připojení, kritéria pro přechod na pevné připojení a kdy smí být flexibilní smlouva trvalá.
2. **Odkažte na specifikaci chování.** V rámci nebo v připojovacích podmínkách provozovatelů pojmenujte technickou specifikaci, kterou musí systém řízení výkonu splňovat. Část 4 uvádí vzorové znění.
3. **Vyplňte národní přílohu.** Stanovte národně určené hodnoty: dobu odezvy, přesnost měření, rozhraní přenášející limit, pravidlo záložního režimu. Šablona uvádí každé rozhodnutí, celkem 29. První verze může pokrýt jednu třídu zákazníků na jedné napěťové hladině.
4. **Určete posuzovatele.** Rozhodněte, které orgány smějí řídicí jednotku posuzovat a zda se přijímá posouzení z jiného členského státu. Vzájemné uznávání typového posouzení (úroveň L2) je to, co dělá společnou specifikaci užitečnou.
5. **Pilot.** Provozujte malý počet skutečných připojení s jedním nebo dvěma provozovateli. Zveřejněte národní přílohu, výsledky posouzení a nalezené problémy. Problémy odešlete výše jako připomínky ke specifikaci.
6. **Učiňte z ní výchozí stav.** Zařaďte odkaz do standardních připojovacích podmínek, stanovte datum, od něhož se jí nová flexibilní připojení řídí, a přílohu každoročně přezkoumávejte.

Kroky 2 až 4 ve většině soustav nevyžadují nový zákon; patří do podmínek provozovatele schválených regulačním orgánem.

## 4 Vzorový odkazový text

Ilustrativní znění pro rámec regulačního orgánu nebo připojovací podmínky provozovatele. Přizpůsobte je národní legislativní praxi.

> **Systém řízení výkonu.** (1) Uživatel soustavy připojený na základě smlouvy o flexibilním připojení musí instalovat a udržovat systém řízení výkonu, který vyhovuje GP-FCC, vydání [vydání], profil [profil], doplněnému národní přílohou [odkaz].
>
> (2) Shoda se prokazuje posouzením na úrovních požadovaných národní přílohou, které provede orgán uznaný podle [národní pravidlo]. Typové posouzení vydané v jiném členském státě podle téhož vydání a profilu se přijme pro ty části, které národní příloha nemění.
>
> (3) Provozovatel soustavy stanoví limit, dobu jeho platnosti a záložní kapacitu ve formě definované GP-FCC. Dodržení limitu se určuje z měření v místě připojení metodou podle GP-FCC 02.
>
> (4) Toto ustanovení nenahrazuje požadavky na ochranu, bezpečnost a kvalitu elektrické energie, které se na připojení vztahují.

Odkaz musí uvádět přesné vydání. GP-FCC je dnes pracovní návrh; pilot se na něj může odkazovat, závazné všeobecné podmínky by však měly počkat na stabilní vydání (část 7).

## 5 Kde Evropa stojí

Pokyny Komise k účinnému a včasnému připojování k síti (C/2025/6703, prosinec 2025) napočítaly 15 členských států s nějakou formou smlouvy o flexibilním připojení, v provozu nebo v přípravě. Tabulka ukazuje, co se po zařízení zákazníka u odběrných připojení požaduje, v textech, které jsme mohli otevřít. Požadavky se liší druhem, nejen hodnotou.

| Země | Nástroj | Co musí zařízení zákazníka dělat | Zdroj |
|---|---|---|---|
| Nizozemsko | Rozhodnutí regulačního orgánu o kodexu k nepevným přenosovým právům; návrh prováděcího zákona 36 990 | Návrh: certifikovaný systém řízení výkonu za předávacím místem. Současná praxe: přenosové právo alespoň po 85 % hodin, omezení oznámené den předem, bez specifikace zařízení | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Německo | Zákon o energetice, § 17 odst. 2b, smlouva o flexibilním připojení k síti; § 14a pro malé řiditelné zátěže | Smlouva obsahuje technické požadavky na omezení odběru nebo dodávky, stanovené podle provozovatele | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Rakousko | Zákon o elektrizační soustavě 2025, §§ 103 a 104 | Statická nebo dynamická žádaná hodnota čistého výkonu v místě připojení, signalizovaná provozovatelem | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgie, Flandry | Produkt provozovatele pro středonapěťová připojení od 100 kVA | Telekontrolní skříň, signál snížení v reálném čase, odezva do 3 minut, podpěťové relé, roční zkouška | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgie, Valonsko | Standardní středonapěťové smlouvy schválené v červnu 2026 | Pevná plus flexibilní kapacita; flexibilní část je neaktivní, dokud provozovatelé nemají řízení v reálném čase | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Dánsko | Vyhláška 890/2026 o smlouvách o flexibilním připojení; podmínky provozovatele pro připojení s omezeným přístupem k síti | Vyhláška: certifikovaný systém řízení výkonu, jehož vlastnosti a výkonnost stanoví metody provozovatelů. Podmínky provozovatele: provozovatel může zařízení odpojit nebo omezit; ztráta dálkového signálu zařízení odpojí; samostatné měření. Oznámená metoda provozovatele přenosové soustavy pro odběr v distribučních sítích: omezení do 12,5 minuty, zkouška nejvýše jednou za kalendářní rok | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polsko | Energetický zákon ve znění z roku 2026, smlouva o flexibilním připojení | V zákoně neurčeno; ponecháno připojovacím podmínkám | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francie | Optimalizovaná nabídka připojení provozovatele přenosové soustavy | Sezónní harmonogram hodin, kdy dodávka nebo odběr nejsou povoleny; žádný živý signál | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finsko | Podmíněná smlouva o připojení provozovatele přenosové soustavy, v přípravě | Řídicí signály provozovatele, přímé řídicí spojení, měření v reálném čase | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irsko | Politika připojení velkých uživatelů energie, prosinec 2025 | Provozovatelé mohou snížit kapacitu odběru nebo ji převést na nepevný status; žádná specifikace řídicí jednotky | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Švédsko | Studie provozovatele přenosové soustavy o podmíněných smlouvách, červen 2025 | Snížení zátěže při hrozícím přetížení; žádná specifikace signálu ani zařízení | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Velká Británie (mimo EU) | Technické doporučení G100, schémata omezení odběru a dodávky | Překročení opraveno ve výchozím nastavení do 1 minuty; bezpečný stav do 15 s od poruchy; typové zkoušky | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Španělsko, Itálie, Portugalsko a Maďarsko mají nástroje také, nebo je připravují; jejich primární texty pro odběrná připojení jsme dosud nečetli a vynecháváme je. Opravy a doplnění uvítáme jako issues.

## 6 Vztah k existujícím normám

GP-FCC nenahrazuje kodex provozovatele soustavy, ochrannou normu ani komunikační protokol. Definuje chování mezi nimi.

- **Komunikační protokoly** (IEC 60870-5-104, IEC 61850, OpenADR 3, národní rozhraní v reálném čase) přenášejí limit. Národní příloha pojmenuje protokol a mapuje jej na povolení GP-FCC (položka NA-30).
- **prEN 50763** (CENELEC, v roce 2026 v připomínkovém řízení) se týká posuzování služeb flexibility z pohledu sítě. Týká se služeb, nikoli řídicí jednotky flexibilního připojení. Porovnání po jednotlivých článcích je otevřená práce.
- **CLC/prTS 50783-1** (požadavky na dispečersky řiditelné zátěže, nový projekt) je nejbližší evropská pracovní položka k řízení na straně zátěže. Její text zatím není veřejný.
- **ENA EREC G100** je nejúplnější existující národní pravidlo pro omezení odběru. GP-FCC přebírá jeho oddělení provozních stavů, typového ověřování a ověřování instalace.

Nenašli jsme žádnou evropskou ani mezinárodní pracovní položku k systému řízení výkonu podle článku 6a ani k jeho certifikaci. Pokud nějaká existuje, sdělte nám to.

## 7 Od návrhu k normě

Vláda by neměla být závislá na dokumentu jedné společnosti. Plánovaná cesta:

1. **Veřejné připomínkování** tohoto návrhu, otevřené do 8. ledna 2027, se zveřejněním každé připomínky a jejího vypořádání.
2. **Piloty a nezávislé implementace.** Pozdější vydání se označí za stabilní až po nejméně dvou nezávisle vytvořených implementacích a jedné posouzené instalaci.
3. **Dohoda workshopu CENELEC (CWA).** Workshop je otevřený každé zainteresované straně, vede jej národní komise a jeho výsledkem je dokument platný 3 roky, který se může později stát technickou specifikací nebo evropskou normou. Musí jej hostit národní komise; provozovatelé a regulační orgány, kteří tuto cestu chtějí, to mohou uvést v issue.
4. **Předání.** Jakmile práci převezme uznaný orgán, přednost má jeho text a tento repozitář se stane jeho sadou zkoušek.

## 8 Co vám tento návrh zatím neposkytuje

- První profil, S1, pokrývá jedno místo připojení, odběr činného výkonu, vždy jedno časově omezené povolení a pevný záložní režim. Harmonogramy v časových blocích na celý rok, limity dodávky a více přívodů vyžadují pozdější profil.
- Proti němu nebyl posouzen žádný hardware ani lokalita. 36 referenčních zkoušek je offline a syntetických.
- Žádný posuzovací orgán nesouhlasil s certifikací podle něj.
- Překlady jsou strojově podporované a dosud je nezkontrolovali inženýři, jejichž mateřským jazykem je čeština. Přednost má anglický text.
