> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (joustavan liitynnän ohjaus)

**Avoin määritys, jonka avulla maa voi siirtyä pelkästään kiinteistä verkkoliitynnöistä joustaviin liittymissopimuksiin.**

Painos 0.2.1 · Julkinen työluonnos, kommenttikierros · 10. joulukuuta 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Miksi määritys on olemassa

Tehtaat, datakeskukset, latauspisteet ja varastot odottavat verkkokapasiteettia vuosia. Joustava liittymissopimus mahdollistaa kohteen liittämisen heti, jos kohde rajoittaa tehoaan verkon ollessa ruuhkautunut. EU-lainsäädäntö edellyttää jokaiselta jäsenvaltiolta kehystä tällaisille sopimuksille ja velvoittaa liitetyn kohteen asentamaan "valtuutetun todentajan sertifioiman tehonohjausjärjestelmän" (direktiivi (EU) 2019/944, 6 a artikla).

Mikään säädös ei kerro, mitä tämän ohjausjärjestelmän on tehtävä. GP-FCC kertoo. Se antaa sääntelyviranomaisille ja verkonhaltijoille yhden viitattavan tekstin, valmistajille yhden toteutettavan toimintatavan ja arvioijille yhden testausmenetelmän.

## Mitä paketti sisältää

| Asiakirja | Kenelle | Sisältö |
|---|---|---|
| [Siirtymäopas](ADOPTION.md) | Ministeriöt, sääntelyviranomaiset, verkonhaltijat | Vaiheet pelkistä kiinteistä liitynnöistä joustaviin sopimuksiin, mallisäädösteksti ja 12 eurooppalaisen järjestelmän tilanne |
| [Kansallisen liitteen pohja](NATIONAL_ANNEX_TEMPLATE.md) | Sääntelyviranomaiset, verkonhaltijat | Maan tai verkonhaltijan tekemät 29 päätöstä: arvot, rajapinta, arvioijat |
| [GP-FCC 01](GP-FCC-01.md) | Valmistajat, kohteiden suunnittelijat | Toiminnallinen määritys: 25 vaatimusta rajoista, varatoiminnosta, vioista, uudelleenkäynnistyksestä ja näytöstä |
| [GP-FCC 02](GP-FCC-02.md) | Arviointilaitokset, laboratoriot | Arviointitasot L0–L3, mittauksen päätössääntö ja 7 vertailumenettelyä |
| [Kohdeprofiilin tarkistuslista](SITE_PROFILE_CHECKLIST.md) | Verkonhaltijat, kohteiden omistajat | Mitä on tiedettävä ja hyväksyttävä ennen kuin kohde otetaan käyttöön |
| [Skeemat](https://github.com/gridpass/standards/tree/main/schemas), [testit](https://github.com/gridpass/standards/tree/main/tests), [profiilit](https://github.com/gridpass/standards/tree/main/profiles) | Toteuttajat | 3 JSON-skeemaa, offline-vertailumalli ja 36 testiskenaariota |

## Toimintaperiaate viidellä säännöllä

1. Kohteella on varaoton yläraja, jonka se saa aina ottaa verkosta, sekä enimmäisraja, jonka se saa ottaa vain luvalla.
2. Lupa on verkonhaltijan antama ottolupa: yläraja, alkuhetki ja loppuhetki. Uusi ottolupa korvaa vanhan.
3. Ilman voimassa olevaa ottolupaa tai silloin, kun yhteys, kello, mittari tai toimilaitteet eivät ole kunnossa, rajana on varaoton yläraja.
4. Vian jälkeen mikään ei palaudu itsestään. Tarvitaan uusi ottolupa ja valtuutettu uudelleenaktivointi.
5. Vaatimustenmukaisuus arvioidaan liitäntäpisteen riippumattomasta mittarista, ja mittausepävarmuus luetaan kohteen vahingoksi.

Maa määrittää luvut (kuinka nopeasti, kuinka tarkasti, mikä rajapinta) kansallisessa liitteessään. Säännöt pysyvät kaikkialla samoina, joten yhdessä maassa arvioitu ohjain voidaan hyväksyä toisessa.

## Tila

Tämä on arvioitavaksi julkaistu työluonnos. Se ei ole eurooppalainen standardi, sertifikaatti, verkkosäännöstö eikä käyttölupa.

- Kommentointiaika: 9. joulukuuta 2026 – 8. tammikuuta 2027. Kommentit annetaan [GitHub-issueiden](https://github.com/gridpass/standards/issues) kautta.
- Kaikki 36 vertailuskenaariota läpäistään. Ne ovat offline-skenaarioita ja synteettisiä.
- Mitään laitteistoa tai asennettua kohdetta ei ole arvioitu. Riippumatonta toteutusta ei ole vielä olemassa.
- Painos 0.2.1 lisää siirtymäoppaan, kansallisen liitteen pohjan, hallintoasiakirjat ja käännökset. Normatiivinen teksti, skeemat ja testit ovat ennallaan versioon 0.2 verrattuna.
- Ensimmäinen profiili, S1, kattaa yhden liitäntäpisteen, pätötehon oton, yhden ottoluvan kerrallaan ja kiinteän varaoton ylärajan.

## Käyttö

Lue ensin [siirtymäopas](ADOPTION.md), jos laadit sääntöjä, ja ensin [GP-FCC 01](GP-FCC-01.md), jos rakennat laitteita.

Aja vertailutarkistukset Pythonilla 3.10 tai uudemmalla:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Vertailumalli on testioraakkeli. Sitä ei saa käyttää laitteiden ohjaamiseen.

## Osallistuminen

Kuka tahansa voi kommentoida, ehdottaa muutoksia ja osallistua päätöksentekoon yhdenvertaisesti. Katso [hallintomalli](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) ja [osallistumisohje](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Jokaiseen kommenttiin annetaan julkinen vastaus [käsittelylokissa](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Käännökset ovat koneavusteisia, eikä äidinkieliset insinöörit ole vielä tarkastaneet niitä. Englanninkielinen teksti on ensisijainen. Käännöksen korjaamisesta tai tarkastamisesta kerrotaan [käännöskäytännössä](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Lisenssi

Määritysteksti, skeemat ja esimerkit: CC BY 4.0. Vertailutestien koodi: Apache-2.0. Katso [lisensointi](https://github.com/gridpass/standards/blob/main/LICENSE.md).
