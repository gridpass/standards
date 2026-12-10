> Ez a GP-FCC 0.2.1 kiadásának (angol) gépi támogatással készült fordítása, amelyet magyar anyanyelvű mérnök még nem vizsgált át. Az egyetlen hiteles változat az angol szöveg. A javításokat szívesen fogadjuk a https://github.com/gridpass/standards oldalon.

# GP-FCC: Flexible Connection Control (rugalmas csatlakozásszabályozás)

**Nyílt specifikáció, amely lehetővé teszi egy ország számára, hogy a kizárólag garantált hálózati csatlakozásokról rugalmas hálózati csatlakozási szerződésekre térjen át.**

0.2.1 kiadás · Nyilvános munkaváltozat, észrevételek kérése · 2026. december 10.

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Miért létezik

A gyárak, adatközpontok, töltők és tárolók évekig várnak a hálózati kapacitásra. A rugalmas hálózati csatlakozási szerződés lehetővé teszi, hogy egy telephely már most csatlakozzon, ha korlátozza a teljesítményét, amikor a hálózat szűk keresztmetszetbe ütközik. Az uniós jog minden tagállamtól keretet kér az ilyen szerződésekhez, és előírja, hogy a csatlakozó telephely „bejegyzett tanúsító által tanúsított teljesítményszabályozó rendszert” telepítsen ((EU) 2019/944 irányelv, 6a. cikk).

Egyetlen jogszabály sem mondja meg, mit kell ennek a szabályozó rendszernek tennie. A GP-FCC megmondja. A szabályozó hatóságoknak és a rendszerüzemeltetőknek egy hivatkozható szöveget, a gyártóknak egy megépítendő viselkedést, az értékelőknek egy vizsgálati módszert ad.

## Mi van a csomagban

| Dokumentum | Kinek | Tartalom |
|---|---|---|
| [Átállási útmutató](ADOPTION.md) | Minisztériumok, szabályozó hatóságok, rendszerüzemeltetők | A lépések a kizárólag garantált csatlakozásoktól a rugalmas szerződésekig, hivatkozási mintaszöveg, és hol tart 12 európai rendszer |
| [Nemzeti melléklet sablonja](NATIONAL_ANNEX_TEMPLATE.md) | Szabályozó hatóságok, rendszerüzemeltetők | A 29 döntés, amelyet egy ország vagy üzemeltető meghoz: értékek, interfész, értékelők |
| [GP-FCC 01](GP-FCC-01.md) | Gyártók, telephelyi mérnökök | Funkcionális specifikáció: 25 követelmény a korlátokról, a visszaesésről, a hibákról, az újraindításról és a bizonyítékokról |
| [GP-FCC 02](GP-FCC-02.md) | Megfelelőségértékelő szervezetek, laboratóriumok | Az L0–L3 értékelési szintek, a mérési döntési szabály és 7 referenciaeljárás |
| [Telephelyi profil ellenőrzőlistája](SITE_PROFILE_CHECKLIST.md) | Üzemeltetők, telephelytulajdonosok | Mit kell ismerni és jóváhagyni egy telephely engedélyezése előtt |
| [Sémák](https://github.com/gridpass/standards/tree/main/schemas), [vizsgálatok](https://github.com/gridpass/standards/tree/main/tests), [profilok](https://github.com/gridpass/standards/tree/main/profiles) | Megvalósítók | 3 JSON-séma, egy offline referenciamodell és 36 vizsgálati forgatókönyv |

## Hogyan működik, öt szabályban

1. A telephelynek van egy visszaesési korlátja, amelyet mindig vételezhet, és egy legnagyobb értéke, amelyet csak engedéllyel vételezhet.
2. Az engedély az üzemeltetőtől származó engedély (allowance): egy korlát, egy kezdet és egy vég. Az új engedély felváltja a régit.
3. Érvényes engedély nélkül, vagy ha a kapcsolat, az óra, a mérő vagy a beavatkozószervek nem épek, a korlát a visszaesési korlát.
4. Hiba után semmi sem áll vissza magától. Új engedély és engedélyezett újraélesítés szükséges.
5. A megfelelést a csatlakozási pontnál elhelyezett független mérő alapján ítélik meg, és a mérési bizonytalanság a telephely terhére esik.

Egy ország a számértékeket (milyen gyorsan, milyen pontosan, melyik interfészen) a nemzeti mellékletében állapítja meg. A szabályok mindenhol ugyanazok maradnak, így az egyik országban értékelt szabályozót egy másik országban is el lehet fogadni.

## Státusz

Ez egy felülvizsgálatra közzétett munkaváltozat. Nem európai szabvány, nem tanúsítvány, nem hálózati szabályzat és nem üzemeltetési engedély.

- Észrevételezési időszak: 2026. december 9-től 2027. január 8-ig. Észrevételt a [GitHub issues](https://github.com/gridpass/standards/issues) oldalon lehet tenni.
- A 36 referencia-forgatókönyv megfelel. Offline és szintetikus.
- Egyetlen hardvert vagy telepített telephelyet sem értékeltek. Független megvalósítás még nem létezik.
- A 0.2.1 kiadás hozzáadja az átállási útmutatót, a nemzeti melléklet sablonját, az irányítási dokumentumokat és a fordításokat. A normatív szöveg, a sémák és a vizsgálatok változatlanok a 0.2 kiadáshoz képest.
- Az első profil, az S1, egy csatlakozási pontot, a hatásosteljesítmény-vételezést, egyszerre egy engedélyt és rögzített visszaesést fed le.

## Használat

Ha szabályokat ír, az [átállási útmutatóval](ADOPTION.md) kezdje, ha berendezést épít, a [GP-FCC 01](GP-FCC-01.md) dokumentummal.

A referencia-ellenőrzéseket Python 3.10 vagy újabb verzióval kell futtatni:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

A referenciamodell vizsgálati etalon. Berendezés szabályozására nem szabad használni.

## Részvétel

Bárki észrevételt tehet, módosítást javasolhat és egyenlő feltételekkel részt vehet a döntésekben. Lásd az [irányítást](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) és a [közreműködést](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Minden észrevétel nyilvános választ kap az [elbírálási naplóban](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

A fordítások gépi támogatással készültek, és anyanyelvű mérnökök még nem vizsgálták át őket. Az angol szöveg az irányadó. Egy fordítás javításához vagy felülvizsgálatához lásd a [fordítási szabályzatot](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licenc

A specifikáció szövege, a sémák és a példák: CC BY 4.0. A referencia-vizsgálati kód: Apache-2.0. Lásd a [licencelést](https://github.com/gridpass/standards/blob/main/LICENSE.md).
