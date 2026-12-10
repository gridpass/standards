> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Riadenie flexibilného pripojenia)

**Otvorená špecifikácia, ktorá umožňuje krajine prejsť od výlučne pevných pripojení do sústavy k dohodám o flexibilnom pripojení.**

Vydanie 0.2.1 · Verejný pracovný návrh, výzva na pripomienky · 10. decembra 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Prečo vznikla

Továrne, dátové centrá, nabíjacie stanice a akumulácia čakajú na kapacitu siete celé roky. Dohoda o flexibilnom pripojení umožňuje lokalite pripojiť sa hneď, ak obmedzí svoj výkon vtedy, keď je sieť preťažená. Právo EÚ žiada od každého členského štátu rámec pre takéto dohody a vyžaduje, aby pripojená lokalita nainštalovala „systém regulácie výkonu, ktorý je certifikovaný oprávneným certifikačným orgánom“ (smernica (EÚ) 2019/944, článok 6a).

Žiadny predpis nestanovuje, čo má tento regulačný systém robiť. GP-FCC to stanovuje. Poskytuje regulačným orgánom a prevádzkovateľom sústav jeden text, na ktorý sa možno odkazovať, výrobcom jedno správanie, ktoré majú realizovať, a posudzovateľom jednu metódu skúšania.

## Čo balík obsahuje

| Dokument | Pre koho | Obsah |
|---|---|---|
| [Sprievodca prechodom](ADOPTION.md) | Ministerstvá, regulačné orgány, prevádzkovatelia sústav | Kroky od výlučne pevných pripojení k flexibilným dohodám, vzorový referenčný text a stav v 12 európskych systémoch |
| [Šablóna národnej prílohy](NATIONAL_ANNEX_TEMPLATE.md) | Regulačné orgány, prevádzkovatelia sústav | 29 rozhodnutí, ktoré krajina alebo prevádzkovateľ prijíma: hodnoty, rozhranie, posudzovatelia |
| [GP-FCC 01](GP-FCC-01.md) | Výrobcovia, inžinieri lokalít | Funkčná špecifikácia: 25 požiadaviek na limity, záložný režim, poruchy, opätovné spustenie a dôkazy |
| [GP-FCC 02](GP-FCC-02.md) | Posudzovacie orgány, laboratóriá | Úrovne posúdenia L0 až L3, rozhodovacie pravidlo merania a 7 referenčných postupov |
| [Kontrolný zoznam profilu lokality](SITE_PROFILE_CHECKLIST.md) | Prevádzkovatelia, vlastníci lokalít | Čo musí byť známe a schválené pred sprístupnením lokality |
| [Schémy](https://github.com/gridpass/standards/tree/main/schemas), [testy](https://github.com/gridpass/standards/tree/main/tests), [profily](https://github.com/gridpass/standards/tree/main/profiles) | Implementátori | 3 schémy JSON, offline referenčný model a 36 testovacích scenárov |

## Ako to funguje, v piatich pravidlách

1. Lokalita má záložný strop, ktorý smie odoberať vždy, a maximum, ktoré smie odoberať iba s oprávnením.
2. Oprávnením je pridelenie od prevádzkovateľa: strop, začiatok a koniec. Nové pridelenie nahrádza staré.
3. Bez platného pridelenia alebo vtedy, keď spojenie, hodiny, merač alebo akčné členy nie sú v poriadku, je limitom záložný strop.
4. Po poruche sa nič nevráti samo. Je potrebné nové pridelenie a oprávnená opätovná aktivácia.
5. Súlad sa posudzuje podľa nezávislého merača v mieste pripojenia a neistota merania ide na ťarchu lokality.

Čísla (ako rýchlo, ako presne, ktoré rozhranie) určuje krajina vo svojej národnej prílohe. Pravidlá zostávajú všade rovnaké, takže regulátor posúdený v jednej krajine môže byť akceptovaný v inej.

## Stav

Ide o pracovný návrh zverejnený na posúdenie. Nie je európskou normou, certifikátom, sieťovým kódexom ani povolením na prevádzku.

- Lehota na pripomienky: od 9. decembra 2026 do 8. januára 2027. Pripomienky zasielajte prostredníctvom [problémov na GitHube](https://github.com/gridpass/standards/issues).
- Všetkých 36 referenčných scenárov vyhovuje. Sú offline a syntetické.
- Nebolo posúdené žiadne zariadenie ani nainštalovaná lokalita. Zatiaľ neexistuje nezávislá implementácia.
- Vydanie 0.2.1 dopĺňa sprievodcu prechodom, šablónu národnej prílohy, dokumenty o riadení projektu a preklady. Normatívny text, schémy a testy sú nezmenené oproti vydaniu 0.2.
- Prvý profil, S1, pokrýva jedno miesto pripojenia, odber činného výkonu, jedno pridelenie naraz a pevný záložný režim.

## Použitie

Ak píšete predpisy, začnite [sprievodcom prechodom](ADOPTION.md); ak vyrábate zariadenia, začnite dokumentom [GP-FCC 01](GP-FCC-01.md).

Referenčné kontroly spustite s Pythonom 3.10 alebo novším:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referenčný model je testovacie orákulum. Nesmie sa používať na riadenie zariadení.

## Zapojte sa

Pripomienkovať, navrhovať zmeny a podieľať sa na rozhodnutiach môže ktokoľvek za rovnakých podmienok. Pozrite si [pravidlá riadenia projektu](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) a [príspevky](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Každá pripomienka dostane zverejnenú odpoveď v [zázname o vybavení pripomienok](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Preklady sú strojovo podporované a zatiaľ ich neskontrolovali inžinieri, ktorých materinským jazykom je príslušný jazyk. Rozhodujúci je anglický text. Opravu alebo kontrolu prekladu opisuje [politika prekladov](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licencia

Text špecifikácie, schémy a príklady: CC BY 4.0. Referenčný testovací kód: Apache-2.0. Pozrite si [licenčné podmienky](https://github.com/gridpass/standards/blob/main/LICENSE.md).
