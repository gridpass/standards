> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (elastīgā pieslēguma vadība)

**Atvērta specifikācija, kas ļauj valstij pāriet no tikai konstantiem tīkla pieslēgumiem uz elastīga pieslēguma līgumiem.**

Izdevums 0.2.1 · Publisks darba projekts, atsauksmju apkopošana · 2026. gada 10. decembrī

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Kāpēc tā pastāv

Rūpnīcas, datu centri, uzlādes stacijas un enerģijas uzkrājēji gadiem gaida tīkla jaudu. Elastīga pieslēguma līgums ļauj objektam pieslēgties jau tagad, ja tas ierobežo savu jaudu brīžos, kad tīkls ir noslogots. ES tiesību akti prasa katrai dalībvalstij izveidot šādu līgumu satvaru un pieprasa, lai pieslēgtais objekts uzstāda "elektroenerģijas kontroles sistēmu, kuru sertificējusi pilnvarota sertifikācijas struktūra" (Direktīva (ES) 2019/944, 6.a pants).

Neviens tiesību akts nenosaka, kas šai kontroles sistēmai ir jādara. GP-FCC to nosaka. Tā dod regulatoriem un sistēmu operatoriem vienu tekstu, uz kuru atsaukties, ražotājiem vienu uzvedību, ko izveidot, un novērtētājiem vienu metodi, ko pārbaudīt.

## Kas ir komplektā

| Dokuments | Kam | Saturs |
|---|---|---|
| [Pārejas ceļvedis](ADOPTION.md) | Ministrijām, regulatoriem, sistēmu operatoriem | Soļi no tikai konstantiem pieslēgumiem uz elastīgiem līgumiem, parauga atsauces teksts un 12 Eiropas sistēmu stāvoklis |
| [Valsts pielikuma veidne](NATIONAL_ANNEX_TEMPLATE.md) | Regulatoriem, sistēmu operatoriem | 29 lēmumi, ko pieņem valsts vai operators: vērtības, saskarne, novērtētāji |
| [GP-FCC 01](GP-FCC-01.md) | Ražotājiem, objektu inženieriem | Funkcionālā specifikācija: 25 prasības par robežām, rezerves režīmu, kļūmēm, pārstartēšanu un pierādījumiem |
| [GP-FCC 02](GP-FCC-02.md) | Novērtēšanas struktūrām, laboratorijām | Novērtēšanas līmeņi no L0 līdz L3, mērījumu lēmuma noteikums un 7 references procedūras |
| [Objekta profila kontrolsaraksts](SITE_PROFILE_CHECKLIST.md) | Operatoriem, objektu īpašniekiem | Kas ir jāzina un jāapstiprina, pirms objekts tiek ieslēgts |
| [Shēmas](https://github.com/gridpass/standards/tree/main/schemas), [testi](https://github.com/gridpass/standards/tree/main/tests), [profili](https://github.com/gridpass/standards/tree/main/profiles) | Ieviesējiem | 3 JSON shēmas, bezsaistes references modelis un 36 testa scenāriji |

## Kā tas darbojas piecos noteikumos

1. Objektam ir rezerves robeža, ko tas drīkst ņemt vienmēr, un maksimums, ko tas drīkst ņemt tikai ar atļauju.
2. Atļauja ir operatora piešķirta pielaide: augšējā robeža, sākums un beigas. Jauna atļauja aizstāj iepriekšējo.
3. Ja nav derīgas atļaujas vai ja savienojums, pulkstenis, skaitītājs vai izpildmehānismi nav darba kārtībā, robeža ir rezerves robeža.
4. Pēc kļūmes nekas neatjaunojas pats no sevis. Ir nepieciešama jauna atļauja un pilnvarota atkārtota bruņošana.
5. Atbilstību vērtē pēc neatkarīga skaitītāja rādījumiem pieslēgumpunktā, un mērījuma nenoteiktība tiek ieskaitīta pret objektu.

Valsts savā valsts pielikumā nosaka skaitļus (cik ātri, cik precīzi, kāda saskarne). Noteikumi visur paliek tie paši, tāpēc vienā valstī novērtētu kontrolieri var atzīt citā valstī.

## Statuss

Šis ir darba projekts, kas publicēts izskatīšanai. Tas nav Eiropas standarts, sertifikāts, tīkla kodekss vai atļauja ekspluatācijai.

- Atsauksmju periods: no 2026. gada 9. decembra līdz 2027. gada 8. janvārim. Sūtiet atsauksmes, izmantojot [GitHub issues](https://github.com/gridpass/standards/issues).
- Visi 36 references scenāriji tiek izpildīti sekmīgi. Tie ir bezsaistes un sintētiski.
- Nav novērtēta neviena iekārta vai uzstādīts objekts. Neatkarīgas ieviešanas vēl nav.
- Izdevums 0.2.1 pievieno pārejas ceļvedi, valsts pielikuma veidni, pārvaldības dokumentus un tulkojumus. Normatīvais teksts, shēmas un testi nav mainīti salīdzinājumā ar 0.2.
- Pirmais profils S1 aptver vienu pieslēgumpunktu, aktīvās jaudas ņemšanu, vienu atļauju vienlaikus un fiksētu rezerves robežu.

## Lietošana

Ja izstrādājat noteikumus, vispirms lasiet [pārejas ceļvedi](ADOPTION.md), bet, ja ražojat iekārtas, vispirms lasiet [GP-FCC 01](GP-FCC-01.md).

Palaidiet references pārbaudes ar Python 3.10 vai jaunāku versiju:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

References modelis ir testa orākuls. To nedrīkst izmantot iekārtu vadībai.

## Piedalīšanās

Ikviens drīkst sniegt atsauksmes, ierosināt izmaiņas un piedalīties lēmumu pieņemšanā uz vienlīdzīgiem noteikumiem. Skatiet [pārvaldību](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) un [līdzdalības vadlīnijas](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Katra atsauksme saņem publicētu atbildi [atsauksmju izskatīšanas žurnālā](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Tulkojumi ir mašīnpalīdzībā veikti, un dzimtā valoda runājoši inženieri tos vēl nav pārskatījuši. Noteicošais ir angļu valodas teksts. Lai labotu vai pārskatītu tulkojumu, skatiet [tulkošanas politiku](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licence

Specifikācijas teksts, shēmas un piemēri: CC BY 4.0. References testu kods: Apache-2.0. Skatiet [licencēšanu](https://github.com/gridpass/standards/blob/main/LICENSE.md).
