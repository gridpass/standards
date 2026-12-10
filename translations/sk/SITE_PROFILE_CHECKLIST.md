> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# Kontrolný zoznam na dokončenie a prevzatie profilu lokality

Informatívny formulár na dokončenie profilu SITE. Syntetické hodnoty LAB sa nesmú kopírovať do skutočnej inštalácie. Každá položka musí mať odkaz na zdroj, revíziu, zodpovednú osobu a výsledok overenia. Zástupný údaj alebo odhad nie je schválenou autoritou.

| Položka | Požadovaný záznam | Prevzatie zodpovedá |
|---|---|---|
| Hranica pripojenia a práva | Jednopólová schéma PoC, identifikátor pripojenia, držiteľ zmluvy, prevádzkovateľ, napätie, maximálne a záložné stropy, rozsah a trvanie práv | Prevádzkovateľ a držiteľ pripojenia |
| Iné elektrické obmedzenia | Uplatniteľné obmedzenia ochrán, prúdu, zdanlivého výkonu, jalového výkonu, dodávky, fáz a napájacích vedení a posúdenie vzájomného pôsobenia | Elektrotechnický projektant lokality a prevádzkovateľ |
| Autorita a čas | Schválené priradenie diaľkového riadenia, rozsah overenia pôvodu, postup uvedenia epochy a poradového čísla do prevádzky, medza kvality UTC, vek stavu zdravia a politika pri strate hodín | Prevádzkovateľ / vlastník rozhrania |
| Meranie | Nezávislý referenčný merací prístroj, presnosť a neistota, prevody CT/VT, časové zosúladenie, interval, oneskorenie, pokrytie a politika kvality | Špecialista na meranie / posudzovateľ |
| Prechodová zmluva | Dohodnutá povolená obálka, absolútny strop, rozpočty detekcie a úplnej odozvy, referenčná udalosť a rampa obnovy | Prevádzkovateľ a inžinier lokality |
| Udržateľný záložný režim | Skutočná neobmedziteľná záťaž, využiteľné akumulátory a rezervy, autorita nad zariadeniami, trvanie udržania, scenáre strát a udržateľný cieľový stav | Prevádzka zariadenia a elektrotechnický projektant |
| Ochrana a vlastníctvo | Požadovaná nezávislá funkcia, závislosti, schválený konečný zásah, vlastníctvo riadenia, odovzdanie a ochrany kritickej záťaže | Elektrotechnický projektant lokality / projektant ochrán |
| Riadenie zmien | Posudzované verzie, povolené rozsahy parametrov, zmeny vyžadujúce regresiu alebo opätovné posúdenie, interval skúšky, politika zaznamenávania | Dodávateľ, prevádzkovateľ a posudzovací orgán |
| Posúdenie | Plán skúšok, záznamy o prístrojoch, totožnosť posudzovateľa a rozsah akreditácie alebo oprávnenia podľa potreby, odsúhlasenie FAT a SAT | Nezávislý posudzovací orgán a prevádzkovateľ |
| Hodnota pre zákazníka (samostatne) | Dohodnutá využiteľná dodatočná kapacita podľa intervalov, prerušenia, obmedzenia, rezervy a náklady na obnovu; východisková hodnota a obchodné podmienky prevzatia | Zákazník a dodávateľ |

Každú položku zaznačte ako VERIFIED, OPEN, REJECTED alebo NOT APPLICABLE s odôvodnením. Povinné polia profilu SITE, schválené bezpečnostné a prevádzkové podmienky a uplatniteľné dôkazy o posúdení musia byť overené pred ostrým povolením. Schéma profilu a sémantický validátor neoverujú právnu ani technickú pravdivosť odkazovaných dokumentov.
