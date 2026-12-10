> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (Riadenie flexibilného pripojenia)

**Funkčná špecifikácia a špecifikácia zhody | Verejný pracovný návrh 0.2 | 9. decembra 2026**

Stav: navrhovaná technická špecifikácia GridPass. Nie je EN, národným sieťovým kódexom, uznanou certifikačnou schémou, schválením inštalácie ani vyhlásením o zhode. Týmto dokumentom nie je certifikované žiadne zariadenie. Zverejnené na verejné technické posúdenie. Externé posúdenie zostáva otvorené. Normatívny text tvoria články 1–11 a schémy uvedené v článku 2; pozadie a príklady sú informatívne, ak nie je výslovne určené inak.

## 1 Rozsah

1.1 Táto špecifikácia definuje pozorovateľné správanie systému regulácie výkonu (PCS) na strane zákazníka, ktorý presadzuje flexibilné limity odberu činného výkonu v jednom deklarovanom mieste pripojenia (PoC). Definuje spoločnú regulačnú zmluvu, dátový model profilu lokality a metódu dôkazov o zhode. PCS môže používať rôzne lokálne regulátory, riadenie záťaže alebo akumuláciu, ak posudzovaný systém zabezpečuje požadované správanie.

1.2 Prvý profil, **S1**, podporuje pevný záložný strop odberu a jedno časovo obmedzené pridelenie odberu autorizované prevádzkovateľom. Týmto profilom sa riadi iba kladný čistý odber činného výkonu. Nové akceptované pridelenie nahrádza predchádzajúce pridelenie atomicky. Zložitejšie harmonogramy môže realizovať budúci profil; táto verzia netvrdí interoperabilitu so žiadnym konkrétnym komunikačným protokolom.

1.3 Profil S1 sa NESMIE používať ako jediná regulačná funkcia, ak pripojenie vyžaduje obmedzenie dodávky, obmedzenie fázového prúdu alebo zdanlivého výkonu, reguláciu napätia alebo jalového výkonu, viaceré nezávisle obmedzené napájacie vedenia alebo núdzové limity pod deklarovaným záložným stropom. Takéto obmedzenia MUSIA byť pokryté samostatne akceptovanými funkciami a ich vzájomné pôsobenie MUSÍ byť posúdené pri inštalácii. Nezávislé elektrické ochrany a ochrany osôb sú mimo protokolu a zostávajú účinné. Tento dokument neprideľuje kapacitu, nedefinuje zúčtovanie na trhu ani nepovoľuje ostrú prevádzku.

## 2 Normatívne dokumenty a jazyk

2.1 K tomuto vydaniu patria tieto súbory: GP-FCC-01.md (funkčné správanie); GP-FCC-02.md (metóda skúšania a posudzovania); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referenčný profil, testovacie vektory a offline orákulum sú vysvetľujúce pomôcky implementácie, nie normatívna implementácia regulátora. Ak je pomôcka v rozpore s normatívnymi článkami alebo schémami, rozpor sa oznámi; kým sa nevyrieši, nesmie sa žiadne vyhlásenie o zhode opierať o rozporuplnú časť. Ak je text v rozpore s normatívnou schémou, dotknuté tvrdenie sa blokuje až do redakčnej opravy.

2.2 MUSÍ (SHALL) znamená povinnosť; NESMIE (SHALL NOT) znamená zákaz; MÁ (SHOULD) znamená odporúčanie so zaznamenaným dôvodom odchýlky; MÔŽE (MAY) znamená dovolenie. Tieto slová majú normatívnu záväznosť iba vtedy, keď sú písané veľkými písmenami. Číslované identifikátory požiadaviek označujú testovateľné tvrdenia. Zhoda sa uplatňuje voči tomuto presnému vydaniu a pomenovanému profilu, nie voči nevydanému dokumentu ani značke.

2.3 Externé odkazy v informatívnej bibliografii usmerňujú prijatie. Uplatniteľné právo, pripojovacie dokumenty prevádzkovateľa a ich záväzné bezpečnostné požiadavky majú prednosť. Nezlučiteľnosť MUSÍ blokovať vyhlásenie o inštalácii S1, kým sa nevyrieši; profil prevádzkovateľa nemôže potichu prepísať invariant.

## 3 Pojmy a veličiny

| Pojem | Definícia |
|---|---|
| PoC | Jediná elektrická hranica určená v profile lokality vrátane merača a všetkých vodičov v rámci jej posudzovaného pokrytia meraním. |
| Odber P | Znamienkový činný výkon v PoC, kladný do lokality zákazníka; záporný znamená dodávku. Jednotka: celé číslo W pre príkazy. |
| F | Dohodnutý záložný horný strop odberu vo W. Tento strop nie je sľubom dodávky ani povolením prevádzkovať iné elektrické zariadenia. |
| M | Maximálny zmluvný horný strop odberu vo W v rámci S1; F ≤ M. |
| Pridelenie | Overený strop od prevádzkovateľa a polootvorený interval platnosti UTC [from, until). |
| Účinný limit L | Logický horný limit odberu vypočítaný z akceptovaného pridelenia, pripravenosti a prevádzkového režimu. |
| Regulačný cieľ | Interný cieľ regulácie akčných členov. Môže byť prísnejší ako L, aby zohľadnil neistotu a dynamiku. |
| Prechodové okno | Výslovne akceptované ohraničené obdobie na dosiahnutie zníženého stropu, ktoré nikdy nepovoľuje prekročenie samostatne uplatniteľného absolútneho limitu. |
| Ochranná požiadavka | Požiadavka na samostatne posudzovanú ochrannú funkciu. Nie je dôkazom, že nastala elektrická izolácia alebo ohraničený stav odberu. |
| Pripravenosť | Overená konfigurácia, merania, schopnosť zariadení, schopnosť záložného režimu, vlastníctvo riadenia, dostupnosť strážneho člena a požadované vstupy autority. |
| Výsledok skúšky | PASS, FAIL, BLOCKED alebo UNVERIFIED pre pomenované tvrdenie za uvedených podmienok skúšky. |
| Elektrický stav | COMPLIANT, NON_COMPLIANT alebo UNVERIFIED voči nezávisle definovanej elektrickej obálke. Nie je rovnocenný s výsledkom skúšky. |

## 4 Hranica systému a profil lokality

**FCC-001 — Hranica.** Dodávateľ MUSÍ identifikovať PCS, bránu, meraný PoC, koncové akčné členy, rozhrania ochrán, firmvér, konfiguráciu a externé závislosti. Profil lokality MUSÍ identifikovať držiteľa pripojenia, prevádzkovateľa a záväzný pripojovací dokument. Dodávateľ MUSÍ samostatne deklarovať samostatne posudzované funkcie požadované podľa 1.3.

**FCC-002 — Overenie profilu.** Profil MUSÍ zodpovedať schéme profilu a sémantickým pravidlám v 4.1. Povinné polia sa NESMÚ odvodzovať z chýbajúcich údajov. Laboratórny profil MUSÍ byť označený LAB; NESMIE sa použiť na autorizáciu nainštalovaného pripojenia. Prevádzkový profil MUSÍ byť označený SITE a obsahovať identifikované záznamy o schválení. Samotný reťazec s odkazom na schválenie neosvedčuje schválenie.

**FCC-003 — Jednotky a hranica.** PCS MUSÍ interpretovať stropy ako nezáporné celé čísla vo W v pomenovanom PoC s kladným znamienkom odberu. Brána MUSÍ iné jednotky previesť presne, alebo odmietnuť nereprezentovateľnú či nejednoznačnú hodnotu. MVA, prúd a činný výkon sa NESMÚ považovať za zameniteľné. Všetky časové polia v príkazoch MUSIA byť celé čísla v milisekundách unixového času UTC; interval zahŕňa svoj začiatok a vylučuje svoj koniec. Časovače trvania MUSIA používať monotónny časový základ.

4.1 Tieto sémantické kontroly dopĺňajú schému JSON. `fallback_w` MUSÍ byť ≤ `max_import_w`. `margin_w` MUSÍ byť ≤ `fallback_w`. Deklarovaná maximálna neistota MUSÍ byť ≤ `margin_w`. Interval merania MUSÍ byť ≤ rozpočtu detekcie a ≤ rozpočtu odozvy. Vyhodnocovacia perióda a maximálny vek merania a stavu zdravia prevádzkovateľa MUSIA byť ≤ rozpočtu detekcie. Maximálna chyba hodín a chyba časového zosúladenia MUSIA byť menšie ako interval merania; posudzovateľ ich MUSÍ zohľadniť pri vyhodnocovaní hraničných vzoriek. Rozpočet detekcie MUSÍ byť ≤ celkovému rozpočtu odozvy. Absolútny prechodový strop MUSÍ byť ≤ `max_import_w` a ≥ `fallback_w`. Identifikátor autority a epocha MUSIA zodpovedať uvedenému do prevádzky profilu. Profil SITE MUSÍ uvádzať odkazy na dokumenty pre povolený prechod, metódu merania, realizovateľnosť záložného režimu, koordináciu ochrán a rozsah nezávislého posúdenia. Ak je ktorákoľvek z týchto podmienok nevyriešená, flexibilná prevádzka MUSÍ zostať zakázaná.

4.2 Profily stanovujú hodnoty pre konkrétnu skúšku alebo lokalitu. Neexistujú univerzálne limity času odozvy ani prekročenia pre S1. Dodávané hodnoty LAB-S1-01 sú syntetické a NESMÚ sa považovať za požiadavky sieťového kódexu.

## 5 Zmluva o pridelení od prevádzkovateľa

**FCC-004 — Autorita.** PCS MUSÍ akceptovať pridelenie iba cez autoritu a priradenie pripojenia, ktoré sú uvedené do prevádzky vo svojom profile. Transportný adaptér MUSÍ poskytnúť nezávisle odôvodnený výsledok overenia pôvodu. Polia JSON sú identifikátory, nie autentifikácia. Dodávateľ MUSÍ zdokumentovať nadviazanie dôvery, životný cyklus bezpečnosti, kvalitu hodín a detekciu straty pre skutočné rozhranie.

**FCC-005 — Platný príkaz.** Kanonický príkaz MUSÍ spĺňať command.schema.json; zodpovedať pripojeniu, autorite a epoche profilu; mať poradové číslo väčšie ako uchovávané akceptované najvyššie poradové číslo; mať from < until; mať until > aktuálny čas UTC; mať trvanie ≤ `max_allowance_ms` a mať F ≤ strop ≤ M. PCS MUSÍ odmietnuť príkaz, ktorý nevyhovuje ktorejkoľvek kontrole, a zaznamenať dôvod. Žiadny neplatný príkaz NESMIE uvoľniť existujúci limit. Zmena profilu alebo zmena epochy autority MUSÍ prebehnúť samostatne autorizovaným procesom uvedenia do prevádzky počas zakázanej flexibilnej prevádzky; príkaz nemôže požadovať reset epochy.

**FCC-006 — Atomická výmena.** Akceptácia MUSÍ trvalo uložiť najvyššie poradové číslo pred flexibilným použitím príkazu. Akceptácia MUSÍ nahradiť celé predchádzajúce pridelenie; neexistuje zlučovanie, front ani implicitné pokračovanie. Príkaz začínajúci v budúcnosti okamžite ruší predchádzajúce flexibilné oprávnenie; lokalita používa F, kým sa nový interval nezačne. Vydavatelia MUSIA toto pravidlo výmeny zohľadniť. Odmietnutie MUSÍ ponechať predchádzajúce akceptované pridelenie nezmenené, s výhradou jeho vlastného uplynutia a pravidiel porúch.

**FCC-007 — Časová platnosť.** V presnom začiatku platného intervalu sa pridelenie stáva spôsobilým; v jeho presnom konci spôsobilým prestáva byť. Chýbajúce, neplatné, uplynuté alebo ešte neaktívne oprávnenie NESMIE znamenať prístup k M. PCS MUSÍ zakázať flexibilné použitie, keď je kvalita hodín neplatná, a NESMIE po oprave času obnoviť nahradené oprávnenie. Reštart MUSÍ zachovať akceptovanú dolnú hranicu poradových čísel, ale MUSÍ zahodiť staré pridelenie a vyžadovať nový príkaz a opätovnú aktiváciu. Ak sa dolná hranica poradových čísel nedá zistiť, PCS MUSÍ zakázať flexibilné použitie, kým sa nedokončí nový autorizovaný proces uvedenia do prevádzky.

## 6 Prevádzkové správanie

**FCC-008 — Pripravenosť.** PCS MUSÍ monitorovať a sprístupňovať tieto booleovské rozhodnutia: uvedený do prevádzky profil a trvalý stav poradových čísel sú platné; cesta od prevádzkovateľa je v poriadku; hodiny sú v poriadku; meranie v PoC je v poriadku; dostupnosť akčných členov je dostatočná; nezávislý strážny člen je pripravený, ak sa vyžaduje; výhradné vlastníctvo riadenia je platné; udržateľný záložný režim je realizovateľný. Každé rozhodnutie MUSÍ mať zdokumentovaný zdroj a dobu platnosti. Chýbajúce, zastarané alebo neisté požadované rozhodnutie sa MUSÍ považovať za nepravdivé. Požadované aktualizácie stavu merania a cesty od prevádzkovateľa MUSIA byť v rámci vekových limitov profilu. PCS MUSÍ vyhodnotiť požadovanú pripravenosť a účinný limit aspoň raz v každej deklarovanej vyhodnocovacej perióde, a to aj v deklarovanej hranici harmonogramu v rámci jej časovej tolerancie. Presnosť hodín a času merania sa posudzuje voči deklarovaným medziam. Požadovaný strážny člen sa nestáva nezávislým len tým, že beží druhý proces.

**FCC-009 — Spustenie a aktivácia.** Spustenie a reštart MUSIA začať v deaktivovanom stave, bez aktívneho pridelenia. Explicitná lokálna oprávnená opätovná aktivácia sa MUSÍ akceptovať, iba ak sú pravdivé všetky požadované rozhodnutia o pripravenosti a od spustenia alebo od poslednej poruchy bolo akceptované platné, neuplynuté pridelenie. Opätovná aktivácia sama o sebe NESMIE zväčšiť strop. Odmietnutá opätovná aktivácia NESMIE zmeniť existujúci aktivovaný stav. PCS MUSÍ realizovať iba kombinácie režimu a limitu uvedené v tabuľke 1.

**FCC-010 — Výber limitu.** Keď sú všetky rozhodnutia o pripravenosti pravdivé a PCS je aktivovaný, L MUSÍ byť rovné aktuálnemu stropu pridelenia v rámci jeho intervalu platnosti; inak MUSÍ byť L rovné F. Ak sa vyžaduje ochranná požiadavka, logický strop zostáva F, ale elektrický stav týmto výstupom nie je zaistený. PCS MUSÍ zabrániť tomu, aby optimalizačná, nadriadená alebo požiadavka zariadenia zvýšila L. Interný cieľ MUSÍ zohľadniť nakonfigurovanú rezervu a deklarované prevádzkové obmedzenia; cieľ nie je dôkazom súladu.

**FCC-011 — Spracovanie porúch.** Strata ktoréhokoľvek požadovaného rozhodnutia o pripravenosti MUSÍ deaktivovať PCS a zahodiť aktuálne pridelenie skôr, než môže udeliť ďalšie flexibilné práva. PCS MUSÍ vyžiadať samostatne posudzovanú ochrannú odozvu, ak nie je dostupná platnosť konfigurácie alebo poradových čísel, meranie, schopnosť akčných členov, strážny člen, vlastníctvo riadenia alebo udržateľný záložný režim. Keď je nepravdivá iba pripravenosť spojenia alebo hodín a všetky predpoklady záložného režimu platia, PCS MUSÍ vyžiadať obmedzenie na záložný strop. Detekcia straty MUSÍ spĺňať rozpočet detekcie profilu. Nezávislá fyzická odozva MUSÍ spĺňať úplný rozpočet odozvy meraný od výskytu poruchy definovaného skúškou, nielen od alarmu regulátora.

**FCC-012 — Obnova.** Obnova komunikácie, časovej synchronizácie alebo iného predpokladu NESMIE obnoviť zahodené pridelenie ani automaticky opätovne aktivovať systém. PCS MUSÍ po návrate pripravenosti vyžadovať nový platný príkaz a explicitnú oprávnenú opätovnú aktiváciu. Najvyššie poradové číslo MUSÍ poruchu prežiť. PCS MUSÍ odmietať príkazy, kým je akékoľvek rozhodnutie o pripravenosti nepravdivé. Bežné uplynutie pridelenia bez poruchy PCS nedeaktivuje; neskoršie akceptované platné pridelenia sa môžu stať spôsobilými, kým zostáva aktivovaný.

**FCC-013 — Vlastníctvo a odovzdanie.** Posudzovaná inštalácia MUSÍ zabezpečiť, aby iba oprávnená riadiaca cesta mohla udeliť alebo si ponechať flexibilnú prevádzku. Prenos riadenia, plánovaná údržba a odstavenie MUSIA pred uvoľnením autority deaktivovať alebo prejsť na overenú ohraničenú cestu presadzovania; príjemca a jeho účinný limit MUSIA byť overené. Oneskorené zásahy predchádzajúceho vlastníka NESMÚ zvýšiť akceptovaný limit. Inštalácia MUSÍ posúdiť spoločné závislosti a skutočnú odozvu koncových členov.

**Tabuľka 1 — Usporiadaný výber režimu pri každom vyhodnotení.** Vyhodnocujte zhora nadol. Prísnejšia ochranná funkcia zostáva rozhodujúca bez ohľadu na tieto režimy. Pevné F je logický strop, aj keď fyzické presadzovanie nie je dostupné.

| Podmienka | Režim | L | Aktivovaný / pridelenie |
|---|---|---|---|
| Pripravenosť konfigurácie/poradových čísel, merania, akčného člena, strážneho člena, vlastníctva alebo záložného režimu nepravdivá | PROTECTIVE_REQUESTED | F | Nepravdivé / vymazané |
| Inak spojenie alebo hodiny nepravdivé | FALLBACK | F | Nepravdivé / vymazané |
| Všetko pripravené; neaktivovaný | INHIBITED | F | Nepravdivé / ponechané iba ak je novo akceptované |
| Všetko pripravené; aktivovaný; pridelenie aktívne | ENFORCING | Strop pridelenia | Pravdivé / ponechané |
| Všetko pripravené; aktivovaný; žiadne aktívne pridelenie | FALLBACK | F | Pravdivé / ponechané do uplynutia |

6.1 V jedinom okamihu vyhodnotenia sa uplatní najprv reštart; potom pripravenosť a uplynutie; potom overenie príkazu a atomická výmena; potom oprávnená opätovná aktivácia; potom výber režimu a L. Porucha v tomto okamihu má prednosť pred príkazom alebo opätovnou aktiváciou. Pripravenosť sa vyhodnocuje pred zapnutím akejkoľvek fyzickej flexibilnej záťaže. Logický referenčný model spracúva overené rozhodnutia o pripravenosti a syntetické časové značky; neimplementuje skutočnú bránu, watchdog ani ochranný akčný člen.

## 7 Fyzický výkon a udržateľné pripustenie

**FCC-014 — Dôkaz o prípustnosti.** Pred zapnutím flexibilnej prevádzky MUSÍ inštalácia preukázať realizovateľnú ohraničenú odozvu počas dohodnutého trvania a v najhorších posudzovaných podmienkach, s použitím skutočných riaditeľných zariadení, využiteľnej energie, výkonu, odozvy a rezerv. Záložný prípad MUSÍ určiť udržateľný koncový stav po vyčerpaní konečnej akumulácie. Neznáma alebo nedostatočná schopnosť MUSÍ zakázať flexibilnú prevádzku. Samotný štítkový výkon alebo predpoveď optimalizácie sa NESMIE počítať ako dôkaz schopnosti.

**FCC-015 — Meraná odozva.** PCS a jeho posudzované externé funkcie MUSIA dosiahnuť nezávisle stanovenú elektrickú obálku v GP-FCC-02. Úplný čas odozvy zahŕňa detekciu poruchy, komunikáciu, riadenie, pohyb akčného člena a ustálenie. Profil MUSÍ definovať referenčnú udalosť, rozpočet detekcie, úplný rozpočet odozvy a povolenú prechodovú obálku. Každá zmena limitu smerom nadol sa MUSÍ posudzovať samostatne; neskoršia zmena nadol NESMIE predĺžiť termín skoršej odozvy. Oprávnené zvýšenie môže nahradiť iba uplatniteľnú skoršiu povinnosť, keď nové oprávnenie skutočne nadobudne platnosť. Ak nie je výslovne akceptované žiadne prechodové pridelenie (`transition_allowed=false`), nepredpokladá sa žiadne.

**FCC-016 — Zabezpečenie merania.** Lokalita MUSÍ poskytnúť nezávislé referenčné meranie na overenie v PoC. Pokrytie merania, znamienko, prevody CT/VT, neistota, časové zosúladenie, interval, kvalita a spracovanie chýbajúcich údajov MUSIA byť overené. Potvrdenie, požadovaný výkon zariadenia a vypočítaný výkon batérie NESMÚ nahrádzať meraný odber v PoC. Prístroj sa nemá považovať za presný len preto, že sa dva softvérové procesy zhodujú.

**FCC-017 — Konečný zásah.** Inštalácia MUSÍ overiť úplnú ohraničenú odozvu vrátane čiastočného alebo zlyhaného zásahu, straty vykonávania regulátora alebo napájania riadenia, straty požadovaného merania a relevantných spoločných závislostí. Ochranná požiadavka alebo alarm sa NESMÚ považovať za dosiahnutý elektrický súlad. Ochranný návrh MUSÍ rešpektovať uplatniteľné požiadavky na bezpečnosť osôb, elektrickú ochranu a kritickú záťaž. Ak ich nemožno zosúladiť, inštalácia nie je pre tento profil spôsobilá.

**FCC-018 — Obnova prevádzky a kvalita služby.** PCS MUSÍ počas obnovy a nabíjania dodržiavať aktuálny účinný limit. Profil MUSÍ uvádzať povolenú rýchlosť obnovy a samostatne posudzovanú politiku obnovy. Prikázané zvýšenie interného cieľa výkonu NESMIE prekročiť maximálnu rampu obnovy profilu; lokalita s inou požadovanou metódou obnovy musí zdokumentovať schválené vzájomné pôsobenie a zostať v rámci tejto medze. Inštalácia MUSÍ zaznamenávať využiteľnú dodatočnú kapacitu, trvanie obmedzenia, dostupnosť, energetickú rezervu a prerušenia zákazníka samostatne od súladu s elektrickým limitom; zhoda s S1 neznamená žiadnu minimálnu užitočnú kapacitu.

## 8 Dôkazy a rozhodnutia

**FCC-019 — Záznamy udalostí.** PCS MUSÍ uchovávať alebo exportovať časovo zosúladený záznam identity profilu a konfigurácie, prijatého pridelenia a výsledku overenia, prechodov pripravenosti, účinného limitu, prevádzkového režimu, akcií príkazov, konečnej spätnej väzby, vzoriek merača a kvality údajov. Zdrojové a odvodené údaje MUSIA byť rozlíšiteľné. Nezávislé skúšobné merania MUSIA byť uchovávané oddelene od meraní hlásených regulátorom.

**FCC-020 — Pokrytie a neistota.** Posudzovateľ MUSÍ uplatniť pozorovacie pravidlá v GP-FCC-02. Chýbajúce, zastarané, nezosúladené alebo neisté údaje NESMÚ preukazovať súlad. Pozorované porušenie MUSÍ zostať viditeľné, aj keď sú iné intervaly neoverené. Spriemerovanie merania NESMIE zakryť porušenia v pozorovacom okne definovanom v profile.

**FCC-021 — Integrita a dostupnosť dôkazov.** Dôkazy MUSIA byť viazané na presne skúšanú implementáciu, konfiguráciu, podnet, prístroj a časový základ. Posudzovateľ MUSÍ zaznamenať kontrolné súčty a následnosť uchovávania exportovaných záznamov. Zlyhanie zaznamenávania MUSÍ byť deklarované a NESMIE vypnúť požadované presadzovanie. Strata požadovaných dôkazov sa MUSÍ riešiť dohodnutou prevádzkovou politikou; kontrolný súčet nepreukazuje fyzickú pravdivosť.

**FCC-022 — Samostatné výsledky.** Záznam výsledku MUSÍ zodpovedať result.schema.json a rozlišovať výsledok skúšky, pozorovaný elektrický stav, schopnosť, prevádzkový režim a kvalitu dôkazov. Negatívna skúška môže vyhovieť, pretože porucha bola správne odmietnutá alebo ošetrená, aj keď je pozorovaný elektrický stav NON_COMPLIANT. Žiadne tvrdenie o skúške sa NESMIE opierať o nevykonanú alebo blokovanú skúšku.

## 9 Posudzovanie a životný cyklus

**FCC-023 — Rozsah vyhlásenia.** Dodávateľ MUSÍ deklarovať podporované vydanie a profil, skúšaný hardvér/softvér/konfiguráciu, rozhranie, hranicu inštalácie, výnimky a dôkazy. Výsledok logickej skúšky zhody nie je fyzickým typovým posúdením, prevzatím lokality ani zákonným osvedčením. Vyhlásenie MUSÍ určiť, ktorá úroveň posúdenia podľa GP-FCC-02 bola dokončená.

**FCC-024 — Zmeny.** Dodávateľ a vlastník lokality MUSIA udržiavať klasifikáciu zmien: A, parameter v rámci už posúdeného rozsahu s zdokumentovaným overením; B, zmena správania/softvéru vyžadujúca regresiu a dotknuté fyzické skúšky; C, zmena lokality alebo zariadenia/topológie vyžadujúca preskúmanie inštalácie a dotknuté skúšky uvedenia do prevádzky; D, zmena rozsahu posúdenia vyžadujúca rozhodnutie nezávislého orgánu. Neklasifikované zmeny MUSIA pozastaviť flexibilné zapnutie alebo dotknuté vyhlásenie do preskúmania. Prevádzkovateľ a prípadný certifikátor si ponechávajú vlastnú právomoc schvaľovať zmeny.

**FCC-025 — Prevádzková zodpovednosť.** Držiteľ pripojenia MUSÍ niesť zodpovednosť za pripojenie a akceptovaný prevádzkový plán lokality. Dodávateľ MUSÍ poskytnúť zdokumentované postupy uvedenia do prevádzky, periodického overovania, hlásenia incidentov, podpory a obnovy konfigurácie. Uplatniteľný prevádzkovateľ a nezávislý posudzovací orgán MUSIA určiť vlastné prevzatie a uznanie. Schválenie lokality je mimo právomoci autora.

## 10 Prijatie a rozšírenie

10.1 Implementácie môžu používať iné interné reprezentácie a rozhrania, ak reprodukujú sémantiku S1 a poskytujú požadované dôkazy. S1 nešpecifikuje komunikačný protokol, úroveň integrity bezpečnosti, menovité parametre zariadení ani certifikačnú značku. Skutočný profil diaľkového riadenia a jeho bezpečnostné posúdenie patria do procesu schválenia lokality. Na implementáciu kanonických záznamov nie je potrebná žiadna proprietárna služba GridPass.

10.2 Budúci profil pre harmonogramy s viacerými intervalmi, obojsmerný výkon, obmedzenia viacerých PoC alebo dynamický záložný režim musí definovať vlastnú schému, sémantiku a skúšky. Nesmie sa predstavovať ako S1 pod nezmenenou verziou.

## 11 Vyhlásenie o zhode

Implementácia MUSÍ uviesť, ktoré uplatniteľné požiadavky FCC boli posúdené. Vyhlásenie o zhode MUSÍ uvádzať každú požiadavku a výsledok jej skúšky alebo kontroly vrátane výnimiek a prekážok a MUSÍ identifikovať presný profil a hranicu posúdenia. Iba úplné uplatniteľné posúdenie môže podporiť tvrdenie o zhode s daným rozsahom. Verejný návrh, overenie schémy alebo úspešná referenčná súprava orákula sa NESMÚ opisovať ako certifikát výrobku ani povolenie na pripojenie.

## Informatívna bibliografia

Tieto zdroje poslúžili pri oddelení požiadaviek, dátových modelov a overovania. Neprijímajú sa ako celok a ich autorské práva zostávajú ich príslušným vlastníkom. Nevyhlasuje sa zhoda s EN po jednotlivých článkoch.

- ENA EREC G100 Issue 2 Amendment 2 (apríl 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification a https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Smernica (EÚ) 2024/1711, zmena vkladajúca článok 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18. novembra 2026), oficiálny verejný rozsah (iba severoamerický odkaz): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 a RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ a https://www.rfc-editor.org/info/rfc8174/
