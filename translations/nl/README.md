> Dit is een machinaal ondersteunde vertaling van GP-FCC editie 0.2.1 (Engels). Zij is nog niet beoordeeld door een Nederlandstalige ingenieur. De Engelse tekst is de enige authentieke versie. Correcties zijn welkom via https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control

**Een open specificatie waarmee een land kan overstappen van uitsluitend vaste netaansluitingen naar flexibeleaansluitovereenkomsten.**

Editie 0.2.1 · Openbaar conceptdocument voor commentaar · 10 december 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Waarom dit bestaat

Fabrieken, datacentra, laadpunten en opslagsystemen wachten jarenlang op netcapaciteit. Een flexibeleaansluitovereenkomst laat een locatie nu al aansluiten, mits zij haar vermogen beperkt wanneer het net congestie kent. Het EU-recht vraagt elke lidstaat om een kader voor dergelijke overeenkomsten en verplicht de aangesloten locatie tot het installeren van "een stroombeheersingssysteem dat door een erkende certificeringsinstantie is gecertificeerd" (Richtlijn (EU) 2019/944, artikel 6 bis).

Geen enkele wet bepaalt wat dat regelsysteem moet doen. GP-FCC doet dat wel. Het geeft regulators en systeembeheerders één tekst om naar te verwijzen, fabrikanten één gedrag om te bouwen en beoordelaars één methode om te testen.

## Wat het pakket bevat

| Document | Voor wie | Inhoud |
|---|---|---|
| [Transitiegids](ADOPTION.md) | Ministeries, regulators, systeembeheerders | De stappen van uitsluitend vaste aansluitingen naar flexibele overeenkomsten, een modelverwijzingstekst en de stand van zaken in 12 Europese stelsels |
| [Sjabloon voor de nationale bijlage](NATIONAL_ANNEX_TEMPLATE.md) | Regulators, systeembeheerders | De 29 besluiten die een land of beheerder neemt: waarden, interface, beoordelaars |
| [GP-FCC 01](GP-FCC-01.md) | Fabrikanten, locatie-ingenieurs | Functionele specificatie: 25 eisen over limieten, terugval, storingen, herstart en bewijsvoering |
| [GP-FCC 02](GP-FCC-02.md) | Beoordelingsinstanties, laboratoria | Beoordelingsniveaus L0 tot en met L3, de beslisregel voor metingen en 7 referentieprocedures |
| [Controlelijst voor het locatieprofiel](SITE_PROFILE_CHECKLIST.md) | Beheerders, locatie-eigenaren | Wat bekend en goedgekeurd moet zijn voordat een locatie wordt vrijgegeven |
| [Schema's](https://github.com/gridpass/standards/tree/main/schemas), [tests](https://github.com/gridpass/standards/tree/main/tests), [profielen](https://github.com/gridpass/standards/tree/main/profiles) | Implementeerders | 3 JSON-schema's, een offline referentiemodel en 36 testscenario's |

## Hoe het werkt, in vijf regels

1. De locatie heeft een terugvalplafond waarbinnen zij altijd mag afnemen, en een maximum waarbinnen zij alleen met toestemming mag afnemen.
2. Toestemming is een ruimte die de systeembeheerder verleent: een plafond, een begin en een einde. Een nieuwe toestemming vervangt de oude.
3. Zonder geldige toestemming, of wanneer de verbinding, de klok, de meter of de actuatoren niet in orde zijn, is de limiet het terugvalplafond.
4. Na een storing komt er niets vanzelf terug. Een nieuwe toestemming en een bevoegde heractivering zijn nodig.
5. Naleving wordt beoordeeld op basis van een onafhankelijke meter bij het aansluitpunt, en de meetonzekerheid gaat ten nadele van de locatie.

Een land stelt de getallen vast (hoe snel, hoe nauwkeurig, via welke interface) in zijn nationale bijlage. De regels blijven overal gelijk, zodat een regelaar die in het ene land is beoordeeld, in een ander land kan worden aanvaard.

## Status

Dit is een conceptdocument dat ter toetsing is gepubliceerd. Het is geen Europese norm, geen certificaat, geen netcode en geen toestemming voor bedrijfsvoering.

- Commentaarperiode: 9 december 2026 tot 8 januari 2027. Reageer via [GitHub-issues](https://github.com/gridpass/standards/issues).
- De 36 referentiescenario's slagen. Zij zijn offline en synthetisch.
- Er is geen hardware of geïnstalleerde locatie beoordeeld. Er bestaat nog geen onafhankelijke implementatie.
- Editie 0.2.1 voegt de transitiegids, het sjabloon voor de nationale bijlage, bestuursdocumenten en vertalingen toe. De normatieve tekst, de schema's en de tests zijn ongewijzigd ten opzichte van 0.2.
- Het eerste profiel, S1, behandelt één aansluitpunt, afname van actief vermogen, één toestemming tegelijk en een vast terugvalniveau.

## Gebruik

Lees eerst de [transitiegids](ADOPTION.md) als u regels opstelt, en eerst [GP-FCC 01](GP-FCC-01.md) als u apparatuur bouwt.

Voer de referentiecontroles uit met Python 3.10 of nieuwer:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Het referentiemodel is een testorakel. Het mag niet worden gebruikt om apparatuur te besturen.

## Deelnemen

Iedereen mag commentaar geven, wijzigingen voorstellen en op gelijke voet deelnemen aan besluitvorming. Zie [bestuur](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) en [bijdragen](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Op elk commentaar volgt een gepubliceerd antwoord in het [dispositielogboek](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Vertalingen zijn machinaal ondersteund en nog niet beoordeeld door Nederlandstalige ingenieurs. De Engelse tekst prevaleert. Zie het [vertaalbeleid](https://github.com/gridpass/standards/blob/main/translations/README.md) om een vertaling te corrigeren of te beoordelen.

## Licentie

Specificatietekst, schema's en voorbeelden: CC BY 4.0. Referentietestcode: Apache-2.0. Zie [licenties](https://github.com/gridpass/standards/blob/main/LICENSE.md).
