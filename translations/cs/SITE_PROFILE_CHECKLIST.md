> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# Kontrolní seznam pro vyplnění a přejímku profilu lokality

Informativní formulář k vyplnění profilu SITE. Syntetické hodnoty LAB se nesmí kopírovat do skutečné instalace. Každá položka musí mít odkaz na zdroj, revizi, vlastníka a výsledek ověření. Zástupný údaj nebo odhad není schválenou autoritou.

| Položka | Požadovaný záznam | Vlastník přejímky |
|---|---|---|
| Hranice připojení a práva | Jednopólové schéma PoC, identifikátor připojení, držitel smlouvy, provozovatel, napětí, maximální a záložní limity, rozsah a doba trvání práv | Provozovatel a držitel připojení |
| Další elektrická omezení | Platná omezení ochran, proudu, zdánlivého výkonu, jalového výkonu, dodávky, fází a přívodů a posouzení součinnosti | Elektrotechnický projektant lokality a provozovatel |
| Autorita a čas | Schválené mapování telekontroly, rozsah ověření původu, postup pro epochu a pořadí při uvedení do provozu, mez kvality UTC, stáří stavu a politika při ztrátě hodin | Provozovatel / vlastník rozhraní |
| Měření | Nezávislý referenční přístroj, přesnost a nejistota, převody CT/VT, časové zarovnání, interval, latence, pokrytí a politika kvality | Specialista na měření / posuzovatel |
| Smlouva o přechodu | Dohodnutá povolená obálka, absolutní strop, rozpočty detekce a úplné odezvy, referenční událost a rampa obnovy | Provozovatel a inženýr lokality |
| Udržitelný záložní režim | Skutečná neomezitelná zátěž, využitelná akumulace a rezervy, pravomoc nad aktivy, trvalá doba, scénáře ztrát a udržitelný cíl | Provoz zařízení a elektrotechnický projektant |
| Ochrana a vlastnictví | Požadovaná nezávislá funkce, závislosti, schválená koncová akce, vlastnictví řízení, předání a ochrany kritických zátěží | Elektrotechnický projektant / projektant ochran lokality |
| Řízení změn | Posouzené verze, povolené rozsahy parametrů, změny vyžadující regresi nebo nové posouzení, interval kontrolní zkoušky, politika záznamů | Dodavatel, provozovatel a posuzovací orgán |
| Posouzení | Zkušební plán, záznamy o přístrojích, totožnost posuzovatele a rozsah akreditace či oprávnění podle potřeby, schválení FAT a SAT | Nezávislý posuzovací orgán a provozovatel |
| Hodnota pro zákazníka (samostatně) | Dohodnutá využitelná dodatečná kapacita po intervalech, přerušení, omezení, rezervy a náklady na obnovu; výchozí stav a obchodní podmínky přijetí | Zákazník a dodavatel |

Každá položka se zaznamená jako VERIFIED, OPEN, REJECTED nebo NOT APPLICABLE s odůvodněním. Povinná pole profilu SITE, schválené bezpečnostní a provozní podmínky a použitelné důkazy z posouzení musí být ověřeny před povolením v provozu. Schéma profilu a sémantický validátor neověřují právní ani technickou pravdivost odkazovaných dokumentů.
