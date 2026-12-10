> Tegemist on GP-FCC väljaande 0.2.1 (inglise keeles) masinabil koostatud tõlkega, mida emakeelne insener ei ole veel läbi vaadanud. Ainus autoriteetne tekst on ingliskeelne; parandusettepanekuid ootame aadressil https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (paindliku ühenduse juhtimine)

**Avatud spetsifikatsioon, mis aitab riigil minna üle ainult kindlatelt võrguühendustelt paindlikele ühendamislepingutele.**

Väljaanne 0.2.1 · Avalik tööversioon, ettepanekute kogumine · 10. detsember 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Miks see on olemas

Tehased, andmekeskused, laadijad ja salvestid ootavad võrgu võimsust aastaid. Paindlik ühendamisleping võimaldab objektil ühenduda kohe, kui ta piirab oma võimsust ajal, mil võrk on ülekoormatud. ELi õigus nõuab igalt liikmesriigilt selliste lepingute raamistikku ning palub ühendatud objektil paigaldada „energia juhtimissüsteem, mille on sertifitseerinud volitatud sertifitseerija“ (direktiiv (EL) 2019/944, artikkel 6a).

Ükski õigusakt ei ütle, mida see juhtimissüsteem peab tegema. GP-FCC ütleb. See annab reguleerijatele ja võrguettevõtjatele ühe viidatava teksti, tootjatele ühe ehitatava käitumise ja hindajatele ühe katsetatava meetodi.

## Mida pakett sisaldab

| Dokument | Kellele | Sisu |
|---|---|---|
| [Üleminekujuhend](ADOPTION.md) | Ministeeriumid, reguleerijad, võrguettevõtjad | Sammud ainult kindlatelt ühendustelt paindlikele lepingutele üleminekuks, näidisviitetekst ja see, kus asub 12 Euroopa süsteemi |
| [Riikliku lisa mall](NATIONAL_ANNEX_TEMPLATE.md) | Reguleerijad, võrguettevõtjad | 29 otsust, mille riik või võrguettevõtja teeb: väärtused, liides, hindajad |
| [GP-FCC 01](GP-FCC-01.md) | Tootjad, objekti insenerid | Funktsionaalne spetsifikatsioon: 25 nõuet piirangute, tagavararežiimi, rikete, taaskäivituse ja tõendite kohta |
| [GP-FCC 02](GP-FCC-02.md) | Hindamisasutused, laboratooriumid | Hindamistasemed L0 kuni L3, mõõtmise otsustusreegel ja 7 võrdlusmenetlust |
| [Objekti profiili kontrollnimekiri](SITE_PROFILE_CHECKLIST.md) | Võrguettevõtjad, objektide omanikud | Mida tuleb teada ja kinnitada enne objekti lubamist |
| [Skeemid](https://github.com/gridpass/standards/tree/main/schemas), [testid](https://github.com/gridpass/standards/tree/main/tests), [profiilid](https://github.com/gridpass/standards/tree/main/profiles) | Rakendajad | 3 JSON-skeemi, võrguühenduseta võrdlusmudel ja 36 testistsenaariumi |

## Kuidas see töötab, viies reeglis

1. Objektil on tagavaralimiit, mida ta tohib alati importida, ja maksimum, mida ta tohib importida ainult loa alusel.
2. Luba on võrguettevõtja antud võimsusluba: ülempiir, algus ja lõpp. Uus võimsusluba asendab vana.
3. Kui kehtivat võimsusluba ei ole või kui side, kell, arvesti või täiturid ei ole korras, on piiriks tagavaralimiit.
4. Pärast viga ei taastu miski iseenesest. Vaja on uut võimsusluba ja volitatud taasaktiveerimist.
5. Vastavust hinnatakse ühenduspunktis oleva sõltumatu arvesti põhjal ning mõõtemääramatus loetakse objekti kahjuks.

Riik määrab arvud (kui kiiresti, kui täpselt, mis liidese kaudu) oma riiklikus lisas. Reeglid on kõikjal samad, nii et ühes riigis hinnatud kontrollerit saab aktsepteerida teises.

## Staatus

See on läbivaatamiseks avaldatud tööversioon. See ei ole Euroopa standard, sertifikaat, võrgueeskiri ega tegutsemisluba.

- Märkuste esitamise aeg: 9. detsember 2026 kuni 8. jaanuar 2027. Märkusi saab esitada [GitHubi teemade](https://github.com/gridpass/standards/issues) kaudu.
- Kõik 36 võrdlusstsenaariumi läbitakse. Need on võrguühenduseta ja sünteetilised.
- Ühtegi riistvara ega paigaldatud objekti ei ole hinnatud. Sõltumatut teostust veel ei ole.
- Väljaanne 0.2.1 lisab üleminekujuhendi, riikliku lisa malli, juhtimisdokumendid ja tõlked. Normatiivne tekst, skeemid ja testid on samad mis väljaandes 0.2.
- Esimene profiil, S1, hõlmab ühte ühenduspunkti, aktiivvõimsuse importi, korraga ühte võimsusluba ja kindlat tagavaralimiiti.

## Kasutamine

Kui kirjutate reegleid, lugege kõigepealt [üleminekujuhendit](ADOPTION.md); kui ehitate seadmeid, lugege kõigepealt [GP-FCC 01](GP-FCC-01.md).

Käivitage võrdluskontrollid Python 3.10 või uuemaga:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Võrdlusmudel on testietalon. Seda ei tohi kasutada seadmete juhtimiseks.

## Osalemine

Igaüks võib esitada märkusi, teha muudatusettepanekuid ja osaleda otsustamisel võrdsetel alustel. Vt [juhtimiskord](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) ja [panustamisjuhend](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Igale märkusele antakse avalik vastus [märkuste registris](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Tõlked on masinabil koostatud ja emakeelsed insenerid ei ole neid veel läbi vaadanud. Ingliskeelne tekst on ülimuslik. Tõlke parandamiseks või läbivaatamiseks vt [tõlkimiskorda](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Litsents

Spetsifikatsiooni tekst, skeemid ja näited: CC BY 4.0. Võrdlustesti kood: Apache-2.0. Vt [litsentsimine](https://github.com/gridpass/standards/blob/main/LICENSE.md).
