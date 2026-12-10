> To je strojno podprt prevod izdaje 0.2.1 specifikacije GP-FCC (angleški izvirnik), ki ga še ni pregledal inženir, ki je materni govorec slovenščine. Edino veljavno besedilo je angleško. Popravki so dobrodošli na https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (Nadzor prožne priključitve)

**Odprta specifikacija, ki državi omogoča prehod od izključno fiksnih omrežnih priključitev k sporazumom o prožni priključitvi.**

Izdaja 0.2.1 · Javni delovni osnutek, poziv k pripombam · 10. decembra 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Zakaj obstaja

Tovarne, podatkovni centri, polnilnice in hranilniki energije leta čakajo na omrežne zmogljivosti. Sporazum o prožni priključitvi omogoča, da se lokacija priključi takoj, če omeji svojo moč, kadar je omrežje obremenjeno. Pravo EU od vsake države članice zahteva okvir za take sporazume in od priključenega uporabnika zahteva, da namesti „sistem za nadzor električne energije, ki ga je certificiral pooblaščeni izdajatelj certifikatov“ (Direktiva (EU) 2019/944, člen 6a).

Nobena zakonodaja ne določa, kaj mora ta krmilni sistem početi. GP-FCC to določa. Regulativnim organom in operaterjem sistemov daje eno besedilo, na katero se lahko sklicujejo, proizvajalcem eno delovanje, ki ga morajo izdelati, ocenjevalcem pa eno metodo preskušanja.

## Kaj vsebuje paket

| Dokument | Za koga | Vsebina |
|---|---|---|
| [Vodnik za prehod](ADOPTION.md) | Ministrstva, regulativni organi, operaterji sistemov | Koraki od izključno fiksnih priključitev do prožnih sporazumov, vzorčno referenčno besedilo in stanje v 12 evropskih sistemih |
| [Predloga nacionalnega dodatka](NATIONAL_ANNEX_TEMPLATE.md) | Regulativni organi, operaterji sistemov | 29 odločitev, ki jih sprejme država ali operater: vrednosti, vmesnik, ocenjevalci |
| [GP-FCC 01](GP-FCC-01.md) | Proizvajalci, inženirji na lokacijah | Funkcionalna specifikacija: 25 zahtev o omejitvah, nadomestni omejitvi, okvarah, ponovnem zagonu in dokazih |
| [GP-FCC 02](GP-FCC-02.md) | Ocenjevalni organi, laboratoriji | Ravni ocenjevanja od L0 do L3, pravilo merilnega odločanja in 7 referenčnih postopkov |
| [Kontrolni seznam profila lokacije](SITE_PROFILE_CHECKLIST.md) | Operaterji, lastniki lokacij | Kaj mora biti znano in odobreno, preden se lokacija omogoči |
| [Sheme](https://github.com/gridpass/standards/tree/main/schemas), [preskusi](https://github.com/gridpass/standards/tree/main/tests), [profili](https://github.com/gridpass/standards/tree/main/profiles) | Izvajalci | 3 sheme JSON, referenčni model brez povezave in 36 preskusnih scenarijev |

## Kako deluje, v petih pravilih

1. Lokacija ima nadomestno zgornjo mejo, ki jo lahko vedno odjema, in največjo mejo, ki jo lahko odjema samo z dovoljenjem.
2. Dovoljenje je dovolilo operaterja: zgornja meja, začetek in konec. Novo dovolilo nadomesti staro.
3. Brez veljavnega dovolila ali kadar povezava, ura, merilnik ali aktuatorji niso brezhibni, je omejitev nadomestna zgornja meja.
4. Po okvari se nič ne vrne samo od sebe. Potrebna sta novo dovolilo in pooblaščena ponovna aktivacija.
5. Skladnost se presoja po neodvisnem merilniku v priključni točki, merilna negotovost pa gre v breme lokacije.

Država v nacionalnem dodatku določi številke (kako hitro, kako natančno, prek katerega vmesnika). Pravila ostajajo povsod enaka, zato je mogoče krmilnik, ocenjen v eni državi, sprejeti v drugi.

## Status

To je delovni osnutek, objavljen v pregled. Ni evropski standard, potrdilo, omrežna pravila ali dovoljenje za obratovanje.

- Obdobje za pripombe: od 9. decembra 2026 do 8. januarja 2027. Pripombe pošljite prek [prijav na GitHubu](https://github.com/gridpass/standards/issues).
- 36 referenčnih scenarijev uspešno poteka. So brez povezave in sintetični.
- Ocenjena ni bila nobena strojna oprema ali vgrajena lokacija. Neodvisne izvedbe še ni.
- Izdaja 0.2.1 dodaja vodnik za prehod, predlogo nacionalnega dodatka, dokumente o upravljanju in prevode. Normativno besedilo, sheme in preskusi so nespremenjeni glede na 0.2.
- Prvi profil, S1, zajema eno priključno točko, odjem delovne moči, eno dovolilo naenkrat in fiksno nadomestno omejitev.

## Uporaba

Če pišete pravila, najprej preberite [vodnik za prehod](ADOPTION.md); če izdelujete opremo, najprej preberite [GP-FCC 01](GP-FCC-01.md).

Referenčne preglede zaženite s Pythonom 3.10 ali novejšim:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referenčni model je preskusni orakelj. Ne sme se uporabljati za krmiljenje opreme.

## Sodelovanje

Vsak lahko poda pripombe, predlaga spremembe in sodeluje pri odločitvah na enakih pogojih. Glej [upravljanje](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) in [prispevanje](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Vsaka pripomba dobi objavljen odgovor v [dnevniku odločitev](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Prevodi so strojno podprti in jih inženirji, ki so materni govorci, še niso pregledali. Prevladuje angleško besedilo. Za popravek ali pregled prevoda glej [politiko prevajanja](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licenca

Besedilo specifikacije, sheme in primeri: CC BY 4.0. Referenčna preskusna koda: Apache-2.0. Glej [licenciranje](https://github.com/gridpass/standards/blob/main/LICENSE.md).
