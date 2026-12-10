> Toto je strojově podporovaný překlad vydání 0.2.1 specifikace GP-FCC (anglicky), který dosud nezkontroloval inženýr, jehož mateřským jazykem je čeština. Jedinou závaznou verzí je anglický text. Opravy uvítáme na https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Řízení flexibilního připojení)

**Otevřená specifikace, která umožňuje zemi přejít od výhradně pevných připojení k síti ke smlouvám o flexibilním připojení.**

Vydání 0.2.1 · Veřejný pracovní návrh, výzva k připomínkám · 10. prosince 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Proč vznikla

Továrny, datová centra, nabíjecí stanice a akumulace čekají na kapacitu sítě celé roky. Smlouva o flexibilním připojení umožňuje lokalitě připojit se hned, pokud omezí svůj výkon, když je síť přetížena. Právo EU žádá od každého členského státu rámec pro takové smlouvy a vyžaduje, aby připojená lokalita instalovala „systém řízení výkonu, který je certifikován autorizovaným certifikátorem“ (směrnice (EU) 2019/944, článek 6a).

Žádný předpis neříká, co musí tento řídicí systém dělat. GP-FCC to říká. Poskytuje regulačním orgánům a provozovatelům soustav jeden text, na který se mohou odkazovat, výrobcům jedno chování, které mají postavit, a posuzovatelům jednu metodu, kterou mají zkoušet.

## Co balíček obsahuje

| Dokument | Pro koho | Obsah |
|---|---|---|
| [Průvodce přechodem](ADOPTION.md) | Ministerstva, regulační orgány, provozovatelé soustav | Kroky od výhradně pevných připojení ke flexibilním smlouvám, vzorový odkazový text a stav v 12 evropských systémech |
| [Šablona národní přílohy](NATIONAL_ANNEX_TEMPLATE.md) | Regulační orgány, provozovatelé soustav | 29 rozhodnutí, která činí země nebo provozovatel: hodnoty, rozhraní, posuzovatelé |
| [GP-FCC 01](GP-FCC-01.md) | Výrobci, inženýři lokalit | Funkční specifikace: 25 požadavků na limity, záložní režim, poruchy, opětovné spuštění a důkazy |
| [GP-FCC 02](GP-FCC-02.md) | Posuzovací orgány, laboratoře | Úrovně posuzování L0 až L3, rozhodovací pravidlo měření a 7 referenčních postupů |
| [Kontrolní seznam profilu lokality](SITE_PROFILE_CHECKLIST.md) | Provozovatelé, vlastníci lokalit | Co musí být známo a schváleno, než je lokalita povolena |
| [Schémata](https://github.com/gridpass/standards/tree/main/schemas), [zkoušky](https://github.com/gridpass/standards/tree/main/tests), [profily](https://github.com/gridpass/standards/tree/main/profiles) | Implementátoři | 3 schémata JSON, offline referenční model a 36 zkušebních scénářů |

## Jak to funguje, v pěti pravidlech

1. Lokalita má záložní limit, který smí vždy odebírat, a maximum, které smí odebírat jen s povolením.
2. Povolení je limit od provozovatele: limit, začátek a konec. Nové povolení nahrazuje staré.
3. Bez platného povolení, nebo pokud spojení, hodiny, měřidlo či akční členy nejsou v pořádku, je limitem záložní limit.
4. Po poruše se nic nevrací samo. Je třeba nové povolení a schválená opětovná aktivace.
5. Shoda se posuzuje podle nezávislého měřidla v místě připojení a nejistota měření se počítá v neprospěch lokality.

Čísla (jak rychle, jak přesně, které rozhraní) stanoví země ve své národní příloze. Pravidla zůstávají všude stejná, takže řídicí jednotku posouzenou v jedné zemi lze přijmout v jiné.

## Stav

Jde o pracovní návrh zveřejněný k připomínkování. Není to evropská norma, certifikát, kodex provozovatele soustavy ani povolení k provozu.

- Lhůta pro připomínky: od 9. prosince 2026 do 8. ledna 2027. Připomínky podávejte přes [problémy na GitHubu](https://github.com/gridpass/standards/issues).
- Všech 36 referenčních scénářů vyhovuje. Jsou offline a syntetické.
- Nebyl posouzen žádný hardware ani instalovaná lokalita. Dosud neexistuje žádná nezávislá implementace.
- Vydání 0.2.1 přidává průvodce přechodem, šablonu národní přílohy, dokumenty o správě a překlady. Normativní text, schémata a zkoušky jsou beze změny oproti 0.2.
- První profil, S1, pokrývá jedno místo připojení, odběr činného výkonu, vždy jedno povolení a pevný záložní režim.

## Použití

Pokud tvoříte pravidla, čtěte nejprve [průvodce přechodem](ADOPTION.md); pokud stavíte zařízení, čtěte nejprve [GP-FCC 01](GP-FCC-01.md).

Referenční kontroly spustíte s Pythonem 3.10 nebo novějším:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referenční model je zkušební orákulum. Nesmí se používat k řízení zařízení.

## Zapojte se

Kdokoli může připomínkovat, navrhovat změny a podílet se na rozhodování za rovných podmínek. Viz [správa](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) a [příspěvky](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Každá připomínka dostane zveřejněnou odpověď v [protokolu vypořádání](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Překlady jsou strojově podporované a dosud je nezkontrolovali inženýři, jejichž mateřským jazykem je čeština. Přednost má anglický text. Chcete-li některý opravit nebo zrecenzovat, viz [zásady překladů](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licence

Text specifikace, schémata a příklady: CC BY 4.0. Referenční zkušební kód: Apache-2.0. Viz [licencování](https://github.com/gridpass/standards/blob/main/LICENSE.md).
