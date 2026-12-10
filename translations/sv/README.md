> Detta är en maskinassisterad översättning av GP-FCC utgåva 0.2.1 (engelska) som ännu inte har granskats av en ingenjör med svenska som modersmål. Den engelska texten är den enda auktoritativa versionen. Rättelser är välkomna på https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (styrning av flexibel anslutning)

**En öppen specifikation som gör det möjligt för ett land att gå från enbart fasta nätanslutningar till avtal om flexibel anslutning.**

Utgåva 0.2.1 · Offentligt arbetsutkast, begäran om synpunkter · 10 december 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Varför den finns

Fabriker, datacenter, laddare och lager väntar år på nätkapacitet. Ett avtal om flexibel anslutning gör att en anläggning kan anslutas nu om den begränsar sin effekt när nätet är ansträngt. EU-rätten kräver att varje medlemsstat inrättar en ram för sådana avtal och att den anslutna anläggningen ska installera ”ett effektregleringssystem som är certifierat av en bemyndigad certifierare” (direktiv (EU) 2019/944, artikel 6a).

Ingen lag anger vad detta styrsystem måste göra. GP-FCC gör det. Specifikationen ger tillsynsmyndigheter och systemansvariga en text att hänvisa till, tillverkare ett beteende att bygga och bedömare en metod att prova.

## Vad paketet innehåller

| Dokument | För vem | Innehåll |
|---|---|---|
| [Övergångsguide](ADOPTION.md) | Ministerier, tillsynsmyndigheter, systemansvariga | Stegen från enbart fasta anslutningar till flexibla avtal, förslag till referenstext och hur läget ser ut i 12 europeiska system |
| [Mall för nationell bilaga](NATIONAL_ANNEX_TEMPLATE.md) | Tillsynsmyndigheter, systemansvariga | De 29 beslut som ett land eller en operatör fattar: värden, gränssnitt, bedömare |
| [GP-FCC 01](GP-FCC-01.md) | Tillverkare, anläggningsingenjörer | Funktionsspecifikation: 25 krav på gränser, reservläge, fel, omstart och underlag |
| [GP-FCC 02](GP-FCC-02.md) | Bedömningsorgan, laboratorier | Bedömningsnivåerna L0 till L3, beslutsregeln för mätningar och 7 referensprocedurer |
| [Checklista för anläggningsprofil](SITE_PROFILE_CHECKLIST.md) | Operatörer, anläggningsägare | Vad som måste vara känt och godkänt innan en anläggning aktiveras |
| [Scheman](https://github.com/gridpass/standards/tree/main/schemas), [tester](https://github.com/gridpass/standards/tree/main/tests), [profiler](https://github.com/gridpass/standards/tree/main/profiles) | Implementerare | 3 JSON-scheman, en referensmodell för frånkopplad körning och 36 testscenarier |

## Så fungerar det, i fem regler

1. Anläggningen har ett reservtak som den alltid får importera upp till och ett maximum som den bara får importera upp till med tillåtelse.
2. Tillåtelsen är en medgiven effekt från operatören: ett tak, en start och ett slut. En ny tillåtelse ersätter den gamla.
3. Utan giltig tillåtelse, eller när länken, klockan, mätaren eller ställdonen inte fungerar som de ska, är gränsen reservtaket.
4. Efter ett fel återgår ingenting av sig självt. En ny tillåtelse och en behörig återaktivering krävs.
5. Överensstämmelse bedöms utifrån en oberoende mätare vid anslutningspunkten, och mätosäkerheten räknas till anläggningens nackdel.

Ett land fastställer siffrorna (hur snabbt, hur noggrant, vilket gränssnitt) i sin nationella bilaga. Reglerna är desamma överallt, så en styrenhet som har bedömts i ett land kan godtas i ett annat.

## Status

Detta är ett arbetsutkast som publiceras för granskning. Det är ingen europeisk standard, inget certifikat, ingen nätkod och inget tillstånd att driva anläggning.

- Remissperiod: 9 december 2026 till 8 januari 2027. Lämna synpunkter via [GitHub issues](https://github.com/gridpass/standards/issues).
- De 36 referensscenarierna uppfyller sina krav. De körs frånkopplade och är syntetiska.
- Ingen maskinvara och ingen driftsatt anläggning har bedömts. Det finns ännu ingen oberoende implementering.
- Utgåva 0.2.1 lägger till övergångsguiden, mallen för nationell bilaga, styrdokument och översättningar. Den normativa texten, schemana och testerna är oförändrade från 0.2.
- Den första profilen, S1, omfattar en anslutningspunkt, import av aktiv effekt, en tillåtelse i taget och ett fast reservtak.

## Använd den

Läs [övergångsguiden](ADOPTION.md) först om du skriver regler, och [GP-FCC 01](GP-FCC-01.md) först om du bygger utrustning.

Kör referenskontrollerna med Python 3.10 eller senare:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referensmodellen är ett testorakel. Den får inte användas för att styra utrustning.

## Delta

Vem som helst får lämna synpunkter, föreslå ändringar och delta i besluten på lika villkor. Se [styrning](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) och [bidrag](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Varje synpunkt får ett publicerat svar i [dispositionsloggen](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Översättningarna är maskinassisterade och har ännu inte granskats av ingenjörer med respektive språk som modersmål. Den engelska texten har företräde. Se [översättningspolicyn](https://github.com/gridpass/standards/blob/main/translations/README.md) för att rätta eller granska en översättning.

## Licens

Specifikationstext, scheman och exempel: CC BY 4.0. Referenskod för tester: Apache-2.0. Se [licensvillkor](https://github.com/gridpass/standards/blob/main/LICENSE.md).
