> Tai mašininiu būdu padedant parengtas GP-FCC 0.2.1 redakcijos (anglų k.) vertimas, kurio dar neperžiūrėjo gimtąja lietuvių kalba kalbantis inžinierius. Vienintelė autentiška versija yra anglų kalbos tekstas. Pataisymų laukiame adresu https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (lankstaus prijungimo valdymas)

**Atvira specifikacija, padedanti šaliai pereiti nuo tik garantuojamų tinklo jungčių prie lankstaus prijungimo susitarimų.**

0.2.1 redakcija · Viešas darbinis projektas, prašoma pastabų · 2026 m. gruodžio 10 d.

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Kodėl ji reikalinga

Gamyklos, duomenų centrai, įkrovimo stotelės ir energijos kaupimo įrenginiai metų metus laukia tinklo pajėgumo. Lankstaus prijungimo susitarimas leidžia objektą prijungti jau dabar, jeigu tinklo apkrovos metu jis riboja savo galią. ES teisė reikalauja, kad kiekviena valstybė narė parengtų tokių susitarimų sistemą, ir numato, kad prijungtas objektas turi įdiegti „įgalioto sertifikuotojo sertifikuotą galios reguliavimo sistemą“ (Direktyva (ES) 2019/944, 6a straipsnis).

Jokia teisės norma nenurodo, ką ta valdymo sistema turi daryti. GP-FCC tai nurodo. Reguliavimo institucijoms ir sistemos operatoriams ji suteikia vieną tekstą, į kurį galima daryti nuorodą, gamintojams – vieną elgseną, kurią reikia įgyvendinti, o vertintojams – vieną bandymo metodą.

## Kas įtraukta į rinkinį

| Dokumentas | Kam skirtas | Turinys |
|---|---|---|
| [Pereinamojo laikotarpio vadovas](ADOPTION.md) | Ministerijoms, reguliavimo institucijoms, sistemos operatoriams | Veiksmai, kuriais pereinama nuo tik garantuojamų jungčių prie lankstių susitarimų, pavyzdinis nuorodos tekstas ir 12 Europos sistemų padėtis |
| [Nacionalinio priedo šablonas](NATIONAL_ANNEX_TEMPLATE.md) | Reguliavimo institucijoms, sistemos operatoriams | 29 sprendimai, kuriuos priima šalis ar operatorius: vertės, sąsaja, vertintojai |
| [GP-FCC 01](GP-FCC-01.md) | Gamintojams, objektų inžinieriams | Funkcinė specifikacija: 25 reikalavimai dėl ribų, atsarginio režimo, gedimų, paleidimo iš naujo ir įrodymų |
| [GP-FCC 02](GP-FCC-02.md) | Vertinimo įstaigoms, laboratorijoms | Vertinimo lygiai nuo L0 iki L3, matavimo sprendimo taisyklė ir 7 etaloninės procedūros |
| [Objekto profilio kontrolinis sąrašas](SITE_PROFILE_CHECKLIST.md) | Operatoriams, objektų savininkams | Ką reikia žinoti ir patvirtinti prieš įjungiant objektą |
| [Schemos](https://github.com/gridpass/standards/tree/main/schemas), [bandymai](https://github.com/gridpass/standards/tree/main/tests), [profiliai](https://github.com/gridpass/standards/tree/main/profiles) | Diegėjams | 3 JSON schemos, autonominis etaloninis modelis ir 36 bandymų scenarijai |

## Kaip tai veikia: penkios taisyklės

1. Objektas turi atsarginę viršutinę ribą, kurią visada gali importuoti, ir didžiausią ribą, kurią gali importuoti tik gavęs leidimą.
2. Leidimas yra operatoriaus suteikiama apimtis: viršutinė riba, pradžia ir pabaiga. Naujas leidimas pakeičia ankstesnį.
3. Kai nėra galiojančio leidimo arba kai ryšys, laikrodis, skaitiklis ar vykdymo įtaisai neveikia tinkamai, riba yra atsarginė viršutinė riba.
4. Po gedimo niekas savaime negrįžta. Reikia naujo leidimo ir įgalioto pakartotinio aktyvavimo.
5. Atitiktis vertinama pagal nepriklausomo skaitiklio duomenis prijungimo taške, o matavimo neapibrėžtis skaičiuojama objekto nenaudai.

Skaičius (kaip greitai, kokiu tikslumu, per kokią sąsają) šalis nustato savo nacionaliniame priede. Taisyklės visur išlieka tos pačios, todėl vienoje šalyje įvertintą valdiklį galima pripažinti ir kitoje.

## Statusas

Tai darbinis projektas, paskelbtas peržiūrai. Tai nėra Europos standartas, sertifikatas, tinklo kodeksas ar leidimas eksploatuoti.

- Pastabų teikimo laikotarpis: nuo 2026 m. gruodžio 9 d. iki 2027 m. sausio 8 d. Pastabas teikite per [GitHub issues](https://github.com/gridpass/standards/issues).
- Visi 36 etaloniniai scenarijai įvykdomi sėkmingai. Jie atliekami autonomiškai ir yra sintetiniai.
- Joks įrenginys ar įrengtas objektas dar nebuvo vertinamas. Nepriklausomo įgyvendinimo dar nėra.
- 0.2.1 redakcijoje pridėtas pereinamojo laikotarpio vadovas, nacionalinio priedo šablonas, valdymo dokumentai ir vertimai. Normatyvinis tekstas, schemos ir bandymai nepakito nuo 0.2.
- Pirmasis profilis S1 apima vieną prijungimo tašką, aktyviosios galios importą, vienu metu galiojantį vieną leidimą ir pastovią atsarginę ribą.

## Naudojimas

Jei rašote taisykles, pirmiausia skaitykite [pereinamojo laikotarpio vadovą](ADOPTION.md), o jei kuriate įrangą, pirmiausia skaitykite [GP-FCC 01](GP-FCC-01.md).

Etaloninius patikrinimus paleiskite su Python 3.10 ar naujesne versija:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Etaloninis modelis yra bandymų orakulas. Jo negalima naudoti įrangai valdyti.

## Dalyvavimas

Kiekvienas gali teikti pastabas, siūlyti pakeitimus ir lygiomis teisėmis dalyvauti priimant sprendimus. Žr. [valdymo tvarką](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) ir [dalyvavimo taisykles](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Į kiekvieną pastabą skelbiamas atsakymas [pastabų nagrinėjimo žurnale](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Vertimai parengti mašininiu būdu padedant ir dar nėra peržiūrėti gimtąja kalba kalbančių inžinierių. Viršenybę turi anglų kalbos tekstas. Kaip ištaisyti ar peržiūrėti vertimą, žr. [vertimo tvarką](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licencija

Specifikacijos tekstas, schemos ir pavyzdžiai: CC BY 4.0. Etaloninis bandymų kodas: Apache-2.0. Žr. [licencijavimą](https://github.com/gridpass/standards/blob/main/LICENSE.md).
