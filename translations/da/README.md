> Dette er en maskinassisteret oversættelse af GP-FCC udgave 0.2.1 (engelsk). Den er endnu ikke gennemgået af en ingeniør med dansk som modersmål. Den engelske tekst er den eneste autoritative version. Rettelser modtages gerne på https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (fleksibel tilslutningsstyring)

**En åben specifikation, der gør det muligt for et land at gå fra udelukkende faste nettilslutninger til fleksible tilslutningsaftaler.**

Udgave 0.2.1 · Offentligt arbejdsudkast, anmodning om kommentarer · 10. december 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Hvorfor den findes

Fabrikker, datacentre, ladestationer og lagre venter i årevis på netkapacitet. En fleksibel tilslutningsaftale lader et anlæg tilslutte sig nu, hvis det begrænser sin effekt, når nettet er overbelastet. EU-retten kræver, at hver medlemsstat udarbejder en ramme for sådanne aftaler, og kræver, at det tilsluttede anlæg installerer »et effektreguleringssystem, der er certificeret af et godkendt certificeringsorgan« (direktiv (EU) 2019/944, artikel 6a).

Ingen lov fastlægger, hvad dette reguleringssystem skal gøre. Det gør GP-FCC. Specifikationen giver regulatorer og systemoperatører én tekst at henvise til, producenter én adfærd at bygge efter og vurderingsorganer én metode at afprøve efter.

## Hvad pakken indeholder

| Dokument | Til hvem | Indhold |
|---|---|---|
| [Overgangsvejledning](ADOPTION.md) | Ministerier, regulatorer, systemoperatører | Trinene fra udelukkende faste tilslutninger til fleksible aftaler, model for henvisningstekst og hvor 12 europæiske systemer står |
| [Skabelon til national bilagstekst](NATIONAL_ANNEX_TEMPLATE.md) | Regulatorer, systemoperatører | De 29 beslutninger, et land eller en operatør træffer: værdier, grænseflade, vurderingsorganer |
| [GP-FCC 01](GP-FCC-01.md) | Producenter, anlægsingeniører | Funktionel specifikation: 25 krav om grænser, tilbagefald, fejl, genstart og dokumentation |
| [GP-FCC 02](GP-FCC-02.md) | Vurderingsorganer, laboratorier | Vurderingsniveauer L0 til L3, afgørelsesreglen for målinger og 7 referenceprocedurer |
| [Tjekliste til anlægsprofil](SITE_PROFILE_CHECKLIST.md) | Operatører, anlægsejere | Hvad der skal være kendt og godkendt, før et anlæg frigives |
| [Skemaer](https://github.com/gridpass/standards/tree/main/schemas), [tests](https://github.com/gridpass/standards/tree/main/tests), [profiler](https://github.com/gridpass/standards/tree/main/profiles) | Implementatorer | 3 JSON-skemaer, en referencemodel til brug uden for drift og 36 testscenarier |

## Sådan virker det, i fem regler

1. Anlægget har et tilbagefaldsloft, som det altid må importere, og et maksimum, som det kun må importere med tilladelse.
2. Tilladelsen er en tildeling fra operatøren: et loft, et start- og et sluttidspunkt. En ny tildeling erstatter den gamle.
3. Uden en gyldig tildeling, eller når forbindelsen, uret, måleren eller aktuatorerne ikke er i orden, er grænsen tilbagefaldsloftet.
4. Efter en fejl vender intet tilbage af sig selv. Der kræves en ny tildeling og en autoriseret genaktivering.
5. Overensstemmelse vurderes ud fra en uafhængig måler i tilslutningspunktet, og måleusikkerheden tæller imod anlægget.

Et land fastsætter tallene (hvor hurtigt, hvor nøjagtigt, hvilken grænseflade) i sin nationale bilagstekst. Reglerne er de samme overalt, så en styringsenhed, der er vurderet i ét land, kan accepteres i et andet.

## Status

Dette er et arbejdsudkast, der er offentliggjort til gennemgang. Det er ikke en europæisk standard, et certifikat, en netkodeks eller en tilladelse til drift.

- Høringsperiode: 9. december 2026 til 8. januar 2027. Kommentér via [GitHub issues](https://github.com/gridpass/standards/issues).
- De 36 referencescenarier bestås. De kører uden for drift og er syntetiske.
- Intet udstyr og intet installeret anlæg er vurderet. Der findes endnu ingen uafhængig implementering.
- Udgave 0.2.1 tilføjer overgangsvejledningen, skabelonen til national bilagstekst, styringsdokumenter og oversættelser. Den normative tekst, skemaerne og testene er uændrede i forhold til 0.2.
- Den første profil, S1, omfatter ét tilslutningspunkt, import af aktiv effekt, én tildeling ad gangen og et fast tilbagefald.

## Sådan bruges den

Læs [overgangsvejledningen](ADOPTION.md) først, hvis du skriver regler, og [GP-FCC 01](GP-FCC-01.md) først, hvis du bygger udstyr.

Kør referencekontrollerne med Python 3.10 eller nyere:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referencemodellen er et testorakel. Den må ikke bruges til at styre udstyr.

## Deltag

Enhver må kommentere, foreslå ændringer og deltage i beslutninger på lige vilkår. Se [styring](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) og [bidrag](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Hver kommentar får et offentliggjort svar i [dispositionsloggen](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Oversættelserne er maskinassisterede og endnu ikke gennemgået af ingeniører med det pågældende sprog som modersmål. Den engelske tekst har forrang. Se [oversættelsespolitikken](https://github.com/gridpass/standards/blob/main/translations/README.md) for at rette eller gennemgå en oversættelse.

## Licens

Specifikationens tekst, skemaer og eksempler: CC BY 4.0. Referencetestkode: Apache-2.0. Se [licensering](https://github.com/gridpass/standards/blob/main/LICENSE.md).
