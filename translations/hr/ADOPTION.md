> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# Prijelaz države na fleksibilne ugovore o priključenju

**Vodič za ministarstva, regulatore i operatore sustava | Informativno | Izdanje 0.2.1 | 10. prosinca 2026.**

Ovaj vodič nije pravni savjet. Pravne i nacionalne činjenice pročitane su iz navedenih izvora 10. prosinca 2026. i mogu se promijeniti; prije oslanjanja na neki redak provjerite izvor.

## 1 Praznina koju ova specifikacija popunjava

Mrežnog kapaciteta za nove tvornice, podatkovne centre, punionice i spremnike energije nedostaje u većem dijelu Europe. Fleksibilni ugovor o priključenju omogućuje mjestu da se priključi odmah, pod uvjetom da ograničava svoju snagu kada je mreža opterećena do granica.

Pravo EU-a to već traži. Direktivom (EU) 2024/1711 u Direktivu (EU) 2019/944 dodan je članak 6.a. Regulatorno tijelo, ili drugo nadležno tijelo, „izrađuje okvir za operatore prijenosnih sustava i operatore distribucijskih sustava kako bi se ponudila mogućnost uspostave fleksibilnih ugovora o priključenju na područjima na kojima je mrežni kapacitet za nove priključke ograničen ili ga uopće nema”. Isti članak završava jednom tehničkom rečenicom:

> „Korisnik sustava koji se priključuje putem fleksibilnog priključka na mrežu dužan je instalirati sustav za regulaciju električne energije koji je certificirao ovlašteni certifikator.”

Direktiva ne definira ni „sustav za regulaciju električne energije” ni „ovlaštenog certifikatora”. U nacionalnim tekstovima koje smo pročitali samo nizozemski zakonski prijedlog i danska uredba o fleksibilnim ugovorima o priključenju ponavljaju zahtjev za certificiranim regulacijskim uređajem, a nijedan ne kaže što regulacijski uređaj mora činiti, koliko brzo, što se događa kada veza s operatorom zakaže niti kako se mjeri usklađenost. Zato svaki operator piše vlastiti odgovor, svaki proizvođač gradi prema nekoliko njih, a certifikat iz jedne države ne vrijedi ništa u sljedećoj.

GP-FCC je gotov odgovor na tu rečenicu: ugovor o ponašanju sustava za regulaciju električne energije (GP-FCC 01) i metoda njegova ocjenjivanja (GP-FCC 02). Otvoren je, slobodan za uporabu i nije vezan ni uz jednog dobavljača ni uz protokol.

## 2 Tko o čemu odlučuje

| Pitanje | Tko odlučuje | Gdje je zapisano |
|---|---|---|
| Smiju li operatori nuditi fleksibilne priključke, kome i kada oni postaju nepromjenjivi? | Zakonodavac i regulator | Nacionalni okvir prema članku 6.a |
| Koliko je kapaciteta nepromjenjivo, a koliko fleksibilno, u kojim vremenskim blokovima i uz koju mrežnu naknadu? | Operator i kupac, unutar okvira | Ugovor o priključenju |
| Što regulacijski uređaj kupca mora činiti kada primi ograničenje, izgubi vezu, se ponovno pokrene ili otkaže? | **GP-FCC 01** | Zahtjevi FCC-001 do FCC-025 |
| Koliko brzo, koliko točno, putem kojeg sučelja, s kojim brojilom? | Regulator ili operator | Nacionalni prilog (vidjeti `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kako se regulacijski uređaj ocjenjuje i koji dokazi pokazuju da je ograničenje poštovano? | **GP-FCC 02** | Razine L0 do L3, postupci P01 do P07 |
| Tko smije ocjenjivati i certificirati? | Država članica | Nacionalni prilog, stavke NA-41 i NA-42 |
| Koliko košta kršenje? | Operator i kupac | Ugovor o priključenju, izvan GP-FCC |

Specifikacija se namjerno drži podalje od dodjele kapaciteta, tarifa i tržišta. Država je može usvojiti bez izmjene bilo čega od toga.

## 3 Prijelaz u šest koraka

1. **Odrediti okvir.** Prenijeti članak 6.a: kome se smije ponuditi fleksibilni priključak, kriteriji za pretvaranje u nepromjenjiv i kada fleksibilni ugovor smije biti trajan.
2. **Pozvati se na specifikaciju ponašanja.** U okviru ili u priključnim uvjetima operatora imenovati tehničku specifikaciju koju sustav za regulaciju električne energije mora ispunjavati. Odjeljak 4 daje uzorak formulacije.
3. **Popuniti nacionalni prilog.** Odrediti nacionalno utvrđene vrijednosti: vrijeme odziva, točnost mjerenja, sučelje kojim se prenosi ograničenje, pravilo o zamjenskom stanju. Predložak navodi sve odluke, ukupno 29. Prva verzija može obuhvatiti jednu klasu kupaca na jednoj naponskoj razini.
4. **Imenovati ocjenjivače.** Odlučiti koja tijela smiju ocjenjivati regulacijski uređaj i prihvaća li se ocjena iz druge države članice. Uzajamno prihvaćanje tipskog ocjenjivanja (razina L2) ono je što zajedničku specifikaciju čini vrijednom.
5. **Pilot.** Provesti mali broj stvarnih priključenja s jednim ili dva operatora. Objaviti nacionalni prilog, rezultate ocjenjivanja i uočene probleme. Probleme poslati prema gore kao komentare na specifikaciju.
6. **Učiniti je zadanom.** Uvrstiti referencu u standardne priključne uvjete, odrediti datum od kojeg se novi fleksibilni priključci ravnaju prema njoj i svake godine preispitati prilog.

Koraci od 2 do 4 u većini sustava ne zahtijevaju novi zakon; nalaze se u uvjetima operatora koje odobrava regulator.

## 4 Uzorak referentnog teksta

Ilustrativna formulacija za okvir regulatora ili priključne uvjete operatora. Prilagodite je nacionalnoj redakcijskoj praksi.

> **Sustav za regulaciju električne energije.** (1) Korisnik sustava priključen na temelju fleksibilnog ugovora o priključenju mora instalirati i održavati sustav za regulaciju električne energije koji je sukladan GP-FCC, izdanje [edition], profil [profile], kako je dopunjen nacionalnim prilogom [reference].
>
> (2) Sukladnost se dokazuje ocjenjivanjem na razinama koje zahtijeva nacionalni prilog, a provodi ga tijelo priznato prema [national rule]. Tipsko ocjenjivanje izdano u drugoj državi članici za isto izdanje i profil mora se prihvatiti za dijelove koje nacionalni prilog ne mijenja.
>
> (3) Operator sustava mora navesti ograničenje, njegovo razdoblje valjanosti i zamjenski kapacitet u obliku definiranom u GP-FCC. Usklađenost s ograničenjem utvrđuje se mjerenjem na priključnom mjestu, metodom iz GP-FCC 02.
>
> (4) Ova odredba ne zamjenjuje zahtjeve za zaštitu, sigurnost i kvalitetu električne energije koji se primjenjuju na priključak.

Referenca mora navesti točno izdanje. GP-FCC je danas radni nacrt; pilot se može pozvati na njega, a obvezujuće opće uvjete treba pričekati do stabilnog izdanja (odjeljak 7).

## 5 Gdje je Europa

Smjernice Komisije o učinkovitim i pravodobnim priključenjima na mrežu (C/2025/6703, prosinac 2025.) broje 15 država članica s nekim oblikom fleksibilnog ugovora o priključenju, u pogonu ili u pripremi. Tablica prikazuje što se od opreme kupca zahtijeva, za priključke potrošnje, u tekstovima koje smo mogli otvoriti. Zahtjevi se razlikuju po vrsti, a ne samo po vrijednosti.

| Država | Instrument | Što oprema kupca mora činiti | Izvor |
|---|---|---|---|
| Nizozemska | Odluke regulatora o kodeksu o prijenosnim pravima koja nisu nepromjenjiva; zakonski prijedlog 36 990 | Prijedlog: certificirani sustav za regulaciju električne energije iza prijenosne točke. Trenutačna praksa: pravo prijenosa u najmanje 85 % sati, ograničenje najavljeno dan unaprijed, bez specifikacije uređaja | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Njemačka | Zakon o energetskom gospodarstvu, članak 17. stavak 2.b, ugovor o fleksibilnom priključku na mrežu; članak 14.a za male upravljive terete | Ugovor sadrži tehničke zahtjeve za ograničavanje preuzimanja ili isporuke, određene po operatoru | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austrija | Zakon o elektroenergetskom gospodarstvu 2025., članci 103. i 104. | Statička ili dinamička zadana vrijednost neto snage na priključnom mjestu, koju signalizira operator | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgija, Flandrija | Proizvod operatora za srednjenaponske priključke od 100 kVA | Ormar daljinskog vođenja, signal smanjenja u stvarnom vremenu, odziv unutar 3 minute, relej podnapona, godišnje ispitivanje | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgija, Valonija | Standardni srednjenaponski ugovori odobreni u lipnju 2026. | Nepromjenjivi plus fleksibilni kapacitet; fleksibilni dio neaktivan dok operatori nemaju upravljanje u stvarnom vremenu | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danska | Uredba 890/2026 o fleksibilnim ugovorima o priključenju; uvjeti operatora za priključenje s ograničenim pristupom mreži | Uredba: certificirani sustav za regulaciju električne energije, čija se svojstva i radne značajke utvrđuju u metodama operatora. Uvjeti operatora: operator može isključiti ili smanjiti postrojenje; gubitak daljinskog signala isključuje ga; zasebno mjerenje. Prijavljena metoda operatora prijenosnog sustava za potrošnju u distribucijskim mrežama: smanjenje unutar 12,5 minuta, ispitivanje najviše jednom u kalendarskoj godini | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Poljska | Energetski zakon kako je izmijenjen 2026., fleksibilni ugovor o priključenju | Nije određeno zakonom; prepušteno uvjetima priključenja | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francuska | Optimizirana ponuda priključenja operatora prijenosnog sustava | Sezonski raspored sati u kojima isporuka ili preuzimanje nisu dopušteni; nema signala uživo | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finska | Uvjetni ugovor o priključenju operatora prijenosnog sustava, u pripremi | Upravljački signali operatora, izravna upravljačka veza, mjerenja u stvarnom vremenu | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irska | Politika priključenja velikih korisnika energije, prosinac 2025. | Operatori mogu smanjiti kapacitet preuzimanja ili ga prebaciti u status koji nije nepromjenjiv; nema specifikacije regulacijskog uređaja | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Švedska | Studija operatora prijenosnog sustava o uvjetnim ugovorima, lipanj 2025. | Smanjenje opterećenja kada prijeti preopterećenje; nema specifikacije signala ni uređaja | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Velika Britanija (izvan EU-a) | Inženjerska preporuka G100, sheme ograničenja preuzimanja i isporuke | Odstupanje ispravljeno unutar 1 minute prema zadanim postavkama; sigurnosno stanje unutar 15 s od kvara; tipsko ispitivanje | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Španjolska, Italija, Portugal i Mađarska također imaju ili pripremaju instrumente; njihove primarne tekstove za priključke potrošnje još nismo pročitali pa ih izostavljamo. Ispravci i dopune dobrodošli su kao issues.

## 6 Odnos prema postojećim normama

GP-FCC ne zamjenjuje mrežna pravila, normu o zaštiti niti komunikacijski protokol. Definira ponašanje između njih.

- **Komunikacijski protokoli** (IEC 60870-5-104, IEC 61850, OpenADR 3, nacionalna sučelja u stvarnom vremenu) prenose ograničenje. Nacionalni prilog imenuje protokol i preslikava ga na dopuštenje GP-FCC (stavka NA-30).
- **prEN 50763** (CENELEC, u fazi javne rasprave 2026.) obuhvaća ocjenjivanje usluga fleksibilnosti iz perspektive mreže. Odnosi se na usluge, a ne na regulacijski uređaj fleksibilnog priključka. Usporedba točku po točku otvoren je posao.
- **CLC/prTS 50783-1** (zahtjevi za upravljive terete, novi projekt) najbliža je europska radna stavka o regulaciji na strani tereta. Njezin tekst još nije javan.
- **ENA EREC G100** najpotpunije je postojeće nacionalno pravilo o ograničenju preuzimanja. GP-FCC preuzima njegovo razdvajanje pogonskih stanja, tipske provjere i provjere instalacije.

Nismo pronašli europsku ni međunarodnu radnu stavku o sustavu za regulaciju električne energije iz članka 6.a niti o njegovu certificiranju. Ako postoji, javite nam.

## 7 Od nacrta do norme

Vlada ne bi smjela ovisiti o dokumentu jedne tvrtke. Planirani put:

1. **Javni pregled** ovog nacrta, otvoren do 8. siječnja 2027., uz objavu svakog komentara i odluke o njemu.
2. **Pilotni projekti i neovisne implementacije.** Kasnije se izdanje naziva stabilnim tek nakon najmanje dvije neovisno izgrađene implementacije i jedne ocijenjene instalacije.
3. **Sporazum radionice CENELEC.** Radionica je otvorena svakoj zainteresiranoj strani, vodi je nacionalni odbor i daje dokument valjan 3 godine koji kasnije može postati tehnička specifikacija ili europska norma. Radionicu mora ugostiti nacionalni odbor; operatori i regulatori koji žele taj put mogu to reći u prijavi (issue).
4. **Predaja.** Kada rad preuzme priznato tijelo, mjerodavan je tekst tog tijela, a ovaj repozitorij postaje njegov ispitni paket.

## 8 Što vam ovaj nacrt još ne daje

- Prvi profil, S1, obuhvaća jedno priključno mjesto, preuzimanje radne snage, jedno vremenski ograničeno dopuštenje istodobno i nepromjenjivu zamjensku granicu. Rasporedi po vremenskim blokovima za cijelu godinu, ograničenja isporuke i više napajanja zahtijevaju kasniji profil.
- Nijedna oprema ni lokacija nije ocijenjena prema njemu. 36 referentnih testova izvanmrežno je i sintetičko.
- Nijedno tijelo za ocjenjivanje nije pristalo certificirati prema njemu.
- Prijevodi su strojno potpomognuti i još ih nisu pregledali inženjeri čiji je materinski jezik hrvatski. Prevladava engleski tekst.
