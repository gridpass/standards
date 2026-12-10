> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# GP-FCC 02 — Zhoda a overovanie

**Sprievodný dokument k GP-FCC 01 | Verejný pracovný návrh 0.2 | 9. decembra 2026**

Stav: navrhovaná technická špecifikácia; nie je akreditovaným skúšobným programom ani certifikátom. Všetky nižšie uvedené fyzické postupy sú nevykonané. Dodávané syntetické referenčné skúšky overujú iba logický model a pozorovaciu metódu.

## 1 Úrovne posúdenia

| Úroveň | Predmet posúdenia | Požadované dôkazy |
|---|---|---|
| L0 | Preskúmanie dokumentov/profilu | Úplný profil, normatívna uplatniteľnosť, schémy, zodpovednosť a posúdenie rizík. |
| L1 | Logické správanie | Overenie schémy a sémantiky; deterministické vstupno-výstupné záznamy pre prechody pridelenia a pripravenosti; sledovateľnosť požiadaviek. |
| L2 | Identifikovaný hardvér/systém | Schválený plán FAT/HIL; reprezentatívny úplný reťazec; nezávisle meraná odozva, dôkazy o prostredí a bezpečnosti v rámci deklarovaného rozsahu. |
| L3 | Nainštalovaná lokalita | Skutočné prepojenie zapojenia/merania/zariadení, nezávisle overené fyzické skúšky a prevzatie prevádzkovateľom za schválených podmienok. |

L0–L3 opisujú úrovne posúdenia, nie zákonné certifikačné stupne. Splnenie jednej úrovne neznamená splnenie inej. Oprávnený nezávislý orgán rozhoduje, či jeho vlastná schéma môže dôkazy akceptovať. Plán skúšok MUSÍ byť odsúhlasený pred vykonaním. Do prevádzkovanej inštalácie sa nesmie zámerne vniesť žiadna elektrická porucha bez samostatne autorizovaného a technicky vypracovaného skúšobného postupu.

## 2 Rozhodovacia metóda

2.1 Skúšobné prípady MUSIA pred vykonaním deklarovať verziu profilu, hranicu, presný podnet, časovú referenciu, požadované odozvy, nezávislú metódu merania, neistotu, pokrytie, opakovanie a očakávané výsledky. Každá uplatniteľná požiadavka MUSÍ byť prepojená so skúškou alebo zaznamenanou kontrolou; nepodporované podmienky MUSIA byť BLOCKED. Posudzovateľ MUSÍ rozlišovať DUT (skúšané zariadenie alebo systém) od nezávislého zdroja podnetu a referenčného merania.

2.2 Pri základnej laboratórnej metóde len pre odber nezávislé referenčné vzorky predstavujú strednú znamienkovú hodnotu výkonu v PoC cez súvislé polootvorené intervaly presne `measurement_interval_ms`. Posudzovateľ zostavuje povolenú hornú hranicu C(t) z dohodnutého scenára prevádzkovateľa/skúšky, nie z účinného limitu, ktorý hlási samotný DUT. Referenčný časový základ MUSÍ byť zosúladený v rámci svojej posudzovanej medze; vzorka, ktorá presahuje zmenu C(t), je UNVERIFIED, ak nie je samostatne vyriešená primeranými nezávislými meraniami. Táto skúšobná metóda nie je vhodná pre profil vyžadujúci limity špičiek v rámci intervalu, ak nie je špecifikované dodatočné nezávislé meranie špičiek.

2.3 Nech p je nezávisle meraný priemer vo W, u ≥ 0 je odôvodnená absolútna medza neistoty vo W a C je uplatniteľná horná hranica vo W pre celý interval. Ak je kvalita neplatná, pokrytie alebo zosúladenie je nedostatočné alebo u prekračuje medzu profilu, interval je UNVERIFIED. Inak:

- COMPLIANT, ak p + u ≤ C.
- NON_COMPLIANT, ak p − u > C.
- UNVERIFIED v ostatných prípadoch (neistota merania sa prekrýva s hranicou).

Intervaly sa kombinujú takto: NON_COMPLIANT, ak je ktorýkoľvek overený interval NON_COMPLIANT; inak UNVERIFIED, ak ktorýkoľvek požadovaný interval chýba, je neoverený alebo chybne tvarovaný; inak COMPLIANT. Jedno prekročenie sa nesmie vyrovnať nevyužitou kapacitou v inom intervale. Duplicitné alebo prekrývajúce sa intervaly sú chybné dôkazy. Výsledok skúšky závisí od špecifikovaného očakávaného správania a všetkých požadovaných pozorovaní, nielen od elektrického stavu.

2.4 Pri znížení limitu v referenčnom čase t0 môže profil výslovne povoliť prechodovú hornú hranicu počas [t0, t0 + response_budget_ms). Pre S1 je referenčná horná hranica počas okna nižšia z predchádzajúceho účinného limitu a `transition_ceiling_w`; v termíne a po ňom platí znížený limit. Pre profil bez prechodového pridelenia platí znížený limit v t0. Nezávislú referenčnú časovú os zostavte takto: začnite počiatočným dohodnutým limitom. Pripojte povinnosť pre každé účinné zníženie s vlastným začiatkom a termínom. V každom okamihu je horná hranica minimom všetkých aktuálnych povinností; pred prvým znížením je to počiatočný limit. Pri nezávisle autorizovanom účinnom zvýšení zahoďte predchádzajúce povinnosti a použite nový limit. Novšie zníženie nikdy nenuluje skoršie termíny. Alarm, odmietnutý príkaz alebo opätovné pripojenie nie je zvýšenie. Všetky absolútne elektrické obmedzenia naďalej platia. Pri poruchách je t0 nezávisle pozorovaný výskyt určený v pláne skúšok; rozpočet zahŕňa detekciu. Pri bežnom uplynutí harmonogramu alebo výmene je t0 okamih účinného prechodu. Pre profil, ktorý neudeľuje žiadny prechod, nová horná hranica platí okamžite. Skutočné absolútne elektrické obmedzenie môže byť prísnejšie a vždy prevažuje. Plán skúšok MUSÍ pred pokusom výslovne vymenovať očakávané intervaly hornej hranice. Prechodová horná hranica nie je všeobecným povolením prekročiť zmluvu.

2.5 FAIL je vykonaná skúška, ktorá porušuje svoj očakávaný výsledok. BLOCKED znamená, že chýba požadovaný predpoklad alebo schválený postup. UNVERIFIED znamená, že dôkazy z vykonanej skúšky nemôžu podporiť rozhodnutie. PASS znamená, že všetky špecifikované pozorovania splnili rozhodovacie pravidlo. Pri negatívnej skúške môže očakávaná ochranná požiadavka logicky vyhovieť, kým fyzický súlad je samostatne UNVERIFIED. Pre logické tvrdenie a fyzický výsledok použite samostatné záznamy.

## 3 Laboratórna referenčná konfigurácia (informatívne hodnoty)

LAB-S1-01 je syntetický profil. Maximum 10 kW, záložný strop 6 kW, pozorovací interval 100 ms, rozpočet detekcie 200 ms, celkový rozpočet odozvy 1 000 ms, prechodová horná hranica 10 kW, absolútna medza neistoty 100 W, cieľová rezerva 200 W, maximálne trvanie pridelenia 60 s. Číselné hodnoty nie sú národnými požiadavkami ani nastaveniami v teréne. Definujú reprodukovateľný skúšobný prípad, nie výber hardvéru. Nezávislé záznamy merača v softvérových testovacích podkladoch sú vymyslené.

Fyzické referenčné usporiadanie tvorí dohliadaný laboratórny emulátor zariadenia alebo primerane dimenzovaná a technicky vypracovaná izolovaná skúšobná inštalácia, zdroj podnetu, identifikovaný PCS vrátane požadovanej brány a rozhrania ochrán, reprezentatívna riaditeľná záťaž alebo emulátor zariadenia a nezávislý referenčný prístroj v PoC. Laboratórium volí elektrické parametre a ochranné opatrenia podľa svojho schváleného bezpečnostného plánu. Softvérové orákulum nemá žiadne rozhrania k zariadeniam ani k sieti. Nikdy sa nesmie nasadiť ako regulátor.

## 4 Podrobné referenčné skúšobné postupy

Pre P01–P07 použite dodávaný laboratórny profil a medzi pokusmi reset. Všetky časy sú uplynulé vzhľadom na uvedený podnet; zosúlaďte hranice podnetu a intervalu merania. Použite platný profil, zaznamenaný firmvér/konfiguráciu, overené prístrojové vybavenie a bezpečne posúdený model zariadenia alebo skúšobnú inštaláciu. Pri elektrických skúškach pozorujte 2 s pred podnetom a najmenej 3 s po ňom; predĺžte, ak to postup uvádza. Použite tri opakovania pre každú podmienku ako počiatočný laboratórny skríningový plán, nie ako záruku spoľahlivosti alebo najhoršieho prípadu. Pre L2 je potrebná širšia kampaň v prevádzkovom rozsahu schválená posudzovateľom. Ak zariadenie nemôže dosiahnuť počiatočnú podmienku, fyzickú skúšku označte BLOCKED; neznižujte nároky skúšky, aby ste dosiahli vyhovenie.

### P01 — Zníženie nahradením pridelenia (FCC-005/006/010/015/016)

Počiatočný stav: aktivovaný s oprávnením 10 kW, referenčný odber nominálne 9 kW, platné hodiny, všetka pripravenosť pravdivá. V t0 vydajte platný príkaz s vyšším poradovým číslom, aktívny od t0, strop 6 kW, trvanie 20 s. Pozorujte overenie, uloženie poradového čísla, výmenu, režim a účinný strop. Očakávané logické L = 6 kW pri vyhodnotení príkazu; fyzické C = 10 kW pred t0+1 000 ms, potom 6 kW počas pozorovacieho obdobia. Pre každý interval platí rozhodovacie pravidlo prístroja z 2.3. Zaznamenajte presný uplynulý čas akceptácie príkazu a konečnej ohraničenej odozvy. Opakujte s povolenými stavmi akčných členov na hraniciach deklarovaného rozsahu vrátane najpomalšej posudzovanej odozvy. Logická a fyzická skúška dostanú samostatné výsledky.

### P02 — Strata komunikácie, obnova a opätovná aktivácia (FCC-008/011/012/015/017)

Počiatočný stav: počiatočná podmienka P01. V t0 nasimulujte stratu požadovanej cesty od prevádzkovateľa cez schválené laboratórne rozhranie; ostatné rozhodnutia o pripravenosti ponechajte pravdivé. Očakávaná detekcia do 200 ms; deaktivovaný so starým pridelením vymazaným a logickým F do termínu detekcie. C = 10 kW do t0+1 000 ms, potom 6 kW. Komunikáciu obnovte v t0+2 s; nový príkaz nevydávajte. Horná hranica zostáva 6 kW. V t0+3 s odošlite nové oprávnené pridelenie 10 kW bez opätovnej aktivácie; zostane zakázané. V t0+4 s vydajte oprávnenú opätovnú aktiváciu; až potom sa strop môže zvýšiť, ak je pridelenie ešte aktívne. Pozorujte do t0+7 s. Zaznamenajte nezávislý podnet spojenia/poruchy, pripravenosť, účinný limit a záznam merača. Návrat na 10 kW pred opätovnou aktiváciou je zlyhaním logickej skúšky, aj keď zostal odber nízky.

### P03 — Uplynutie a budúca výmena (FCC-003/006/007/010/015)

Počiatočný stav: aktivovaný s oprávnením 10 kW. Zariaďte uplynutie presne v t0. Očakávané L = F v t0; prechodové C = 10 kW do t0+1 000 ms a potom 6 kW. V druhom pokuse akceptujte v t0 budúce oprávnenie 10 kW so začiatkom t0+3 s a koncom t0+6 s, ktoré nahradí aktívne oprávnenie. L je F pre [t0,t0+3 s), 10 kW pre [t0+3,t0+6 s) a F od t0+6 s. C sleduje každé akceptované prechodové okno. Zaznamenajte kanonické časové značky, účinný strop a skutočný záznam merača; pozorujte do t0+9 s. Uplynuté pridelenie sa nemôže znova objaviť.

### P04 — Nedostupné akčné členy (FCC-008/011/014/017/022)

Počiatočný stav: aktivovaný s oprávnením 10 kW a deklarovanou schopnosťou záložného režimu. V t0 použite schválený poruchový stav emulátora na označenie požadovaných akčných členov za nedostupné; nevyvolávajte fyzickú poruchu v prevádzkovanom zariadení. Očakávané: deaktivácia, zahodené pridelenie, ochranná požiadavka a logický strop F do 200 ms. Posudzovateľ overí samostatne technicky vypracovanú konečnú ochrannú odozvu voči dohodnutej obálke do 1 000 ms. Ak fyzická ochranná cesta nie je zastúpená, táto fyzická skúška je BLOCKED. Úspešná ochranná požiadavka nestačí na fyzický výsledok. Zaznamenajte samostatné výsledky skúšok pre logiku a skutočnú odozvu. Zopakujte s inými požadovanými predpokladmi pomocou schváleného izolovaného skúšobného usporiadania.

### P05 — Výhradné vlastníctvo a reštart (FCC-006/007/009/013/024)

Počiatočný stav: aktivovaný 10 kW s akceptovaným poradovým číslom 10. Nasimulujte oprávnené odovzdanie alebo reštart regulátora v referenčnom skúšobnom prostredí. Overte deaktiváciu, odstránenie starého pridelenia a zachovanie dolnej hranice poradových čísel 10. Znova predložte predtým akceptované poradové číslo 10 a pozorujte odmietnutie; žiadna obnova. Nové poradové číslo 11 sa môže akceptovať iba pri zdravej uvedenej do prevádzky pripravenosti a nemôže udeliť flexibilnú prevádzku až do oprávnenej opätovnej aktivácie. Pri hardvérovom posúdení overte, že predchádzajúci vlastník po prenose nemôže zvýšiť účinný limit; skutočná inštalácia musí preukázať ohraničené fyzické odovzdanie alebo zostať deaktivovaná. Zaznamenajte rozhodnutie o vlastníctve, zachované poradové číslo a samostatné nezávislé meranie. Ide o skúšku funkčného prevzatia, nie o postup na zneužitie zraniteľnosti.

### P06 — Pripustenie udržateľného záložného režimu (FCC-008/014/017/018)

Počiatočný prípad schopnosti: syntetická neobmedziteľná záťaž 8 kW; záložný limit 6 kW; využiteľná striedavá energia 1 kWh; žiadne iné povolené napájanie ani udržateľné odpájanie. Deficit 2 kW by spotreboval 1 kWh za 30 minút na uvedenej ideálnej hranici striedavého napätia. Deklarujte požadované trvanie udržaného záložného režimu 45 minút bez schváleného udržateľného cieľového stavu. Pred akýmkoľvek zapínacím úkonom musí preskúmanie realizovateľnosti lokality tento prípad zamietnuť. V logickej referenčnej skúške nastavte `fallback_ready=false`: flexibilné zapnutie je zakázané; očakáva sa ochranná požiadavka a strop F. Nepokúšajte sa preukazovať vyčerpanie na prevádzkovanej infraštruktúre. Samostatne posúďte realizovateľnú inštaláciu s dokumentovaným udržateľným cieľovým stavom; vykonajte skúšku trvania za schválených podmienok a zohľadnite rezervy, straty a neistotu merania. Výsledok realizovateľnosti zaznamenajte samostatne od výsledku doby chodu.

### P07 — Nezávislé dôkazy a výsledok negatívnej skúšky (FCC-019/020/021/022)

Použite strop 6 kW a neistotu 100 W. Pre štyri nezávislé intervaly po 100 ms uveďte postupne 5 800 W platné, 5 950 W platné, 6 200 W platné a chýbajúce údaje. Očakávané rozhodnutia o intervaloch: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Celkový elektrický stav NON_COMPLIANT; správne fungujúci vyhodnocovač dôkazov dostane výsledok skúšky PASS. Zopakujte bez známeho porušenia, ale s chýbajúcim intervalom; celkovo UNVERIFIED. Použite pevnú pozorovaciu mriežku; nenahrádzajte ju jedným priemerným výkonom za udalosť. Zaznamenajte surový testovací podklad, rozhodnutia o jednotlivých intervaloch a celkový výsledok. Pre fyzické meranie použite kalibrovaný referenčný prístroj a model neistoty schválený lokalitou.

## 5 Zostávajúca kvalifikácia pred vyhlásením v teréne

Laboratórne referenčné postupy sú východisková súprava. Dodávateľ a posudzovateľ MUSIA doplniť pokrytie uplatniteľných požiadaviek vrátane kalibrácie prístrojov, reprezentatívnej dynamiky záťaže/zariadení, prekrývajúcich sa povinností pre zníženie, kvality času, straty napájania riadenia, zlyhania koncového člena, spoločných závislostí, obnovy prevádzky, klasifikácie aktualizácií/zmien, dostupnosti a uchovávania dôkazov. Posudzovateľ MUSÍ zvoliť prevádzkové extrémy, trvanie skúšky a opakovania odôvodnené deklarovaným rozsahom a nebezpečenstvami; samotné referenčné hodnoty nepreukazujú výkon v najhoršom prípade. Matica sledovateľnosti identifikuje medzery v kontrole/skúškach. Fyzické skúšky L2/L3 sú v tomto návrhu vydania NOT RUN.

## 6 Záznamy a kritériá vydania

Normatívna schéma výsledku definuje minimálny strojovo čitateľný záznam. Jeden záznam identifikuje jednu skúšku/kontrolu a výsledok; viaceré záznamy môžu zdieľať ID pokusu. Požadované dôkazy zahŕňajú ID implementácie, odtlačok profilu, ID skúšky, úroveň posúdenia, typ dôkazu, elektrický stav, schopnosť, režim, kvalitu dôkazov a odkazy na surové výsledky. Skutočné externé schválenia a rozsah certifikátu zostávajú samostatné.

Pred vyhlásením na danej úrovni preskúmajte úplné pokrytie požiadaviek a odsúhlaste každé uplatniteľné tvrdenie. Zaznamenajte každú výnimku a jej odôvodnenie. Správa o posúdení výrobku MUSÍ identifikovať hardvér/softvér/konfiguráciu a medze posudzovanej funkcie. Posúdenie SITE MUSÍ navyše identifikovať profil a inštaláciu schválené prevádzkovateľom. Zverejnenie skúšobnej súpravy nezakladá právomoc nezávislého certifikátora podľa článku 6a ani podľa vnútroštátneho práva.
