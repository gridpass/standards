> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (upravljanje fleksibilnim priključkom)

**Otvorena specifikacija koja državi omogućuje prijelaz s isključivo nepromjenjivih priključenja na mrežu na fleksibilne ugovore o priključenju.**

Izdanje 0.2.1 · Javni radni nacrt, poziv na komentare · 10. prosinca 2026.

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Zašto postoji

Tvornice, podatkovni centri, punionice i spremnici energije godinama čekaju na mrežni kapacitet. Fleksibilni ugovor o priključenju omogućuje mjestu da se priključi odmah ako ograničava svoju snagu kada je mreža opterećena do granica. Pravo EU-a od svake države članice traži okvir za takve ugovore te zahtijeva da priključeno mjesto instalira „sustav za regulaciju električne energije koji je certificirao ovlašteni certifikator” (Direktiva (EU) 2019/944, članak 6.a).

Nijedan propis ne određuje što taj regulacijski sustav mora raditi. GP-FCC to određuje. Regulatorima i operatorima sustava daje jedan tekst na koji se mogu pozivati, proizvođačima jedno ponašanje koje trebaju ostvariti, a ocjenjivačima jednu metodu ispitivanja.

## Što sadrži paket

| Dokument | Za koga | Sadržaj |
|---|---|---|
| [Vodič za prijelaz](ADOPTION.md) | Ministarstva, regulatori, operatori sustava | Koraci od isključivo nepromjenjivih priključenja do fleksibilnih ugovora, uzorak referentnog teksta i stanje u 12 europskih sustava |
| [Predložak nacionalnog priloga](NATIONAL_ANNEX_TEMPLATE.md) | Regulatori, operatori sustava | 29 odluka koje donosi država ili operator: vrijednosti, sučelje, ocjenjivači |
| [GP-FCC 01](GP-FCC-01.md) | Proizvođači, inženjeri na lokaciji | Funkcionalna specifikacija: 25 zahtjeva o ograničenjima, zamjenskom stanju, kvarovima, ponovnom pokretanju i dokazima |
| [GP-FCC 02](GP-FCC-02.md) | Tijela za ocjenjivanje, laboratoriji | Razine ocjenjivanja od L0 do L3, pravilo odlučivanja o mjerenju i 7 referentnih postupaka |
| [Kontrolni popis profila lokacije](SITE_PROFILE_CHECKLIST.md) | Operatori, vlasnici lokacija | Što se mora znati i odobriti prije nego što se lokacija omogući |
| [Sheme](https://github.com/gridpass/standards/tree/main/schemas), [testovi](https://github.com/gridpass/standards/tree/main/tests), [profili](https://github.com/gridpass/standards/tree/main/profiles) | Implementatori | 3 JSON sheme, izvanmrežni referentni model i 36 ispitnih scenarija |

## Kako radi, u pet pravila

1. Lokacija ima zamjensku gornju granicu koju smije preuzimati uvijek, i najveću granicu koju smije preuzimati samo uz dopuštenje.
2. Dopuštenje je odobrenje operatora: gornja granica, početak i kraj. Novo dopuštenje zamjenjuje staro.
3. Bez valjanog dopuštenja, ili kada veza, sat, brojilo ili izvršni članovi nisu ispravni, ograničenje je zamjenska gornja granica.
4. Nakon kvara ništa se ne vraća samo od sebe. Potrebni su novo dopuštenje i ovlaštena ponovna aktivacija.
5. Usklađenost se ocjenjuje prema neovisnom brojilu na priključnom mjestu, a mjerna nesigurnost ide na štetu lokacije.

Država u svojem nacionalnom prilogu određuje brojčane vrijednosti (koliko brzo, koliko točno, putem kojeg sučelja). Pravila su svugdje ista, pa se regulacijski uređaj ocijenjen u jednoj državi može prihvatiti u drugoj.

## Status

Ovo je radni nacrt objavljen radi pregleda. Nije europska norma, certifikat, mrežna pravila niti dopuštenje za rad.

- Razdoblje za komentare: od 9. prosinca 2026. do 8. siječnja 2027. Komentirajte putem [GitHub issues](https://github.com/gridpass/standards/issues).
- Svih 36 referentnih scenarija prolazi. Izvanmrežni su i sintetički.
- Nije ocijenjena nikakva oprema ni ugrađena lokacija. Još ne postoji neovisna implementacija.
- Izdanje 0.2.1 dodaje vodič za prijelaz, predložak nacionalnog priloga, dokumente o upravljanju i prijevode. Normativni tekst, sheme i testovi nepromijenjeni su u odnosu na 0.2.
- Prvi profil, S1, obuhvaća jedno priključno mjesto, preuzimanje radne snage, jedno dopuštenje istodobno i nepromjenjivu zamjensku granicu.

## Primjena

Ako pišete pravila, najprije pročitajte [vodič za prijelaz](ADOPTION.md); ako gradite opremu, najprije pročitajte [GP-FCC 01](GP-FCC-01.md).

Referentne provjere pokrenite s Pythonom 3.10 ili novijim:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Referentni model služi kao ispitni orakul. Ne smije se koristiti za upravljanje opremom.

## Sudjelovanje

Svatko može komentirati, predlagati izmjene i sudjelovati u odlukama pod jednakim uvjetima. Pogledajte [upravljanje](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) i [doprinošenje](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Svaki komentar dobiva objavljen odgovor u [evidenciji rješavanja komentara](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Prijevodi su strojno potpomognuti i još ih nisu pregledali inženjeri čiji je materinski jezik hrvatski. Prevladava engleski tekst. Kako biste ispravili prijevod ili ga pregledali, pogledajte [pravila o prijevodima](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licencija

Tekst specifikacije, sheme i primjeri: CC BY 4.0. Referentni ispitni kod: Apache-2.0. Pogledajte [licenciranje](https://github.com/gridpass/standards/blob/main/LICENSE.md).
