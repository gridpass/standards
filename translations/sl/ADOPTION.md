> To je strojno podprt prevod izdaje 0.2.1 specifikacije GP-FCC (angleški izvirnik), ki ga še ni pregledal inženir, ki je materni govorec slovenščine. Edino veljavno besedilo je angleško. Popravki so dobrodošli na https://github.com/gridpass/standards.

# Prehod države na sporazume o prožni priključitvi

**Vodnik za ministrstva, regulativne organe in operaterje sistemov | Informativno | Izdaja 0.2.1 | 10. decembra 2026**

Ta vodnik ni pravni nasvet. Pravna in nacionalna dejstva so bila prebrana iz navedenih virov 10. decembra 2026 in se lahko spremenijo; pred zanašanjem na posamezno vrstico preverite vir.

## 1 Vrzel, ki jo zapolnjuje ta specifikacija

Omrežne zmogljivosti za nove tovarne, podatkovne centre, polnilnice in hranilnike energije je v velikem delu Evrope premalo. Sporazum o prožni priključitvi omogoča, da se lokacija priključi takoj, pod pogojem, da omeji svojo moč, kadar je omrežje obremenjeno.

Pravo EU to že zahteva. Direktiva (EU) 2024/1711 je Direktivi (EU) 2019/944 dodala člen 6a. Regulativni organ ali drug pristojni organ „razvije okvir, ki operaterjem prenosnih sistemov in operaterjem distribucijskih sistemov omogoča sklepanje sporazumov o prožni priključitvi na območjih, na katerih je razpoložljivost omrežnih zmogljivosti za nove priključitve omejena ali pa je sploh ni“. Isti člen se konča z enim tehničnim stavkom:

> „Od uporabnika sistema, ki je povezan prek prožne priključitve na omrežje, se zahteva, da namesti sistem za nadzor električne energije, ki ga je certificiral pooblaščeni izdajatelj certifikatov.“

Direktiva ne opredeljuje ne „sistema za nadzor električne energije“ ne „pooblaščenega izdajatelja certifikatov“. V nacionalnih besedilih, ki smo jih prebrali, zahtevo po certificiranem krmilniku ponavljata samo nizozemski izvedbeni zakonski predlog in danska uredba o sporazumih o prožni priključitvi, nobeno pa ne določa, kaj mora krmilnik početi, kako hitro, kaj se zgodi, ko povezava z operaterjem odpove, ali kako se meri skladnost. Zato vsak operater napiše svoj odgovor, vsak proizvajalec gradi po več njih, potrdilo iz ene države pa v naslednji ne pomeni nič.

GP-FCC je pripravljen odgovor na ta stavek: pogodba o delovanju sistema za nadzor električne energije (GP-FCC 01) in metoda za njegovo ocenjevanje (GP-FCC 02). Je odprt, prosto uporaben in ni vezan na nobenega dobavitelja ali protokol.

## 2 Kdo o čem odloča

| Vprašanje | Kdo odloča | Kje je zapisano |
|---|---|---|
| Ali smejo operaterji ponujati prožne priključitve, komu in kdaj postanejo fiksne? | Zakonodajalec in regulativni organ | Nacionalni okvir po členu 6a |
| Koliko zmogljivosti je fiksne in koliko prožne, v katerih časovnih blokih, po kakšni omrežnini? | Operater in odjemalec, znotraj okvira | Priključna pogodba |
| Kaj mora krmilnik pri odjemalcu storiti, ko prejme omejitev, izgubi povezavo, se znova zažene ali odpove? | **GP-FCC 01** | Zahteve FCC-001 do FCC-025 |
| Kako hitro, kako natančno, prek katerega vmesnika, s katerim merilnikom? | Regulativni organ ali operater | Nacionalni dodatek (glej `NATIONAL_ANNEX_TEMPLATE.md`) |
| Kako se krmilnik ocenjuje in kateri dokazi kažejo, da je bila omejitev upoštevana? | **GP-FCC 02** | Ravni L0 do L3, postopki P01 do P07 |
| Kdo sme ocenjevati in certificirati? | Država članica | Nacionalni dodatek, vnosa NA-41 in NA-42 |
| Koliko stane kršitev? | Operater in odjemalec | Priključna pogodba, zunaj GP-FCC |

Specifikacija se namenoma ne ukvarja z dodeljevanjem zmogljivosti, tarifami in trgi. Država jo lahko sprejme, ne da bi karkoli od tega spremenila.

## 3 Prehod v šestih korakih

1. **Določite okvir.** Prenesite člen 6a: kdo lahko dobi ponudbo prožne priključitve, merila za pretvorbo v fiksno in kdaj je lahko sporazum o prožni priključitvi trajen.
2. **Sklicujte se na specifikacijo delovanja.** V okviru ali v priključnih pogojih operaterjev poimenujte tehnično specifikacijo, ki jo mora sistem za nadzor električne energije izpolnjevati. Poglavje 4 podaja vzorčno besedilo.
3. **Izpolnite nacionalni dodatek.** Določite nacionalno opredeljene vrednosti: odzivni čas, merilno natančnost, vmesnik, ki prenaša omejitev, pravilo za nadomestno omejitev. Predloga našteje vse odločitve, skupaj 29. Prva različica lahko zajame en razred odjemalcev na eni napetostni ravni.
4. **Imenujte ocenjevalce.** Odločite, kateri organi smejo ocenjevati krmilnik in ali se sprejme ocena iz druge države članice. Medsebojno priznavanje tipskega ocenjevanja (raven L2) je tisto, zaradi česar je skupna specifikacija smiselna.
5. **Pilotni projekt.** Izvedite majhno število resničnih priključitev z enim ali dvema operaterjema. Objavite nacionalni dodatek, rezultate ocenjevanja in ugotovljene težave. Težave pošljite navzgor kot pripombe k specifikaciji.
6. **Uveljavite kot privzeto.** Vključite sklic v standardne priključne pogoje, določite datum, od katerega nove prožne priključitve sledijo specifikaciji, in dodatek vsako leto pregledajte.

Koraki od 2 do 4 v večini sistemov ne zahtevajo nove zakonodaje; spadajo v pogoje operaterjev, ki jih odobri regulativni organ.

## 4 Vzorčno referenčno besedilo

Ponazoritveno besedilo za okvir regulativnega organa ali priključne pogoje operaterja. Prilagodite ga nacionalni tehniki pravnega urejanja.

> **Sistem za nadzor električne energije.** (1) Uporabnik sistema, priključen na podlagi sporazuma o prožni priključitvi, mora namestiti in vzdrževati sistem za nadzor električne energije, ki je skladen z GP-FCC, izdaja [edition], profil [profile], kot ga dopolnjuje nacionalni dodatek [reference].
>
> (2) Skladnost se dokazuje z ocenjevanjem na ravneh, ki jih zahteva nacionalni dodatek, ki ga opravi organ, priznan na podlagi [national rule]. Tipsko ocenjevanje, izdano v drugi državi članici za isto izdajo in isti profil, se sprejme za tiste dele, ki jih nacionalni dodatek ne spreminja.
>
> (3) Operater sistema navede omejitev, njeno obdobje veljavnosti in nadomestno zmogljivost v obliki, ki jo določa GP-FCC. Skladnost z omejitvijo se ugotavlja z meritvijo v priključni točki, po metodi iz GP-FCC 02.
>
> (4) Ta določba ne nadomešča zahtev glede zaščite, varnosti in kakovosti električne energije, ki veljajo za priključitev.

Sklic mora poimenovati točno določeno izdajo. GP-FCC je danes delovni osnutek; pilotni projekt se lahko nanj sklicuje, zavezujoči splošni pogoji pa bi morali počakati na stabilno izdajo (poglavje 7).

## 5 Stanje v Evropi

Smernice Komisije o učinkovitih in pravočasnih priključitvah na omrežje (C/2025/6703, december 2025) navajajo 15 držav članic z neko obliko sporazuma o prožni priključitvi, v obratovanju ali v pripravi. Preglednica prikazuje, kaj mora oprema odjemalca početi pri priključitvah odjema, v besedilih, ki smo jih lahko odprli. Zahteve se razlikujejo po vrsti, ne le po vrednosti.

| Država | Instrument | Kaj mora oprema odjemalca početi | Vir |
|---|---|---|---|
| Nizozemska | Odločitve regulativnega organa o kodeksu za nefiksne pravice do prenosa; izvedbeni zakonski predlog 36 990 | Predlog: certificiran sistem za nadzor električne energije za prevzemno-predajnim mestom. Trenutna praksa: pravica do prenosa za vsaj 85 % ur, omejitev napovedana dan vnaprej, brez specifikacije naprave | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Nemčija | Zakon o energetskem gospodarstvu, člen 17(2b), sporazum o prožni priključitvi na omrežje; člen 14a za majhna krmiljena bremena | Sporazum vsebuje tehnične zahteve za omejevanje odvzema ali dovajanja, določene po operaterjih | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Avstrija | Zakon o elektrogospodarstvu 2025, razdelka 103 in 104 | Statična ali dinamična nastavljena vrednost za neto moč v priključni točki, ki jo signalizira operater | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgija, Flandrija | Produkt operaterja za srednjenapetostne priključke od 100 kVA | Telekrmilna omara, signal za zmanjšanje v realnem času, odziv v 3 minutah, podnapetostni rele, letni preskus | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgija, Valonija | Standardne srednjenapetostne pogodbe, odobrene junija 2026 | Fiksna in prožna zmogljivost; prožni del neaktiven, dokler operaterji nimajo krmiljenja v realnem času | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danska | Uredba 890/2026 o sporazumih o prožni priključitvi; pogoji operaterja za priključitev z omejenim dostopom do omrežja | Uredba: certificiran sistem za nadzor električne energije, katerega lastnosti in zmogljivost določajo metode operaterjev. Pogoji operaterja: operater lahko napravo izklopi ali zmanjša njeno moč; izguba oddaljenega signala napravo izklopi; ločeno merjenje. Priglašena metoda operaterja prenosnega sistema za odjem v distribucijskih omrežjih: zmanjšanje v 12,5 minute, preskus največ enkrat na koledarsko leto | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Poljska | Energetski zakon, kot je bil spremenjen leta 2026, sporazum o prožni priključitvi | V zakonu ni določeno; prepuščeno priključnim pogojem | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francija | Optimizirana priključna ponudba operaterja prenosnega sistema | Sezonski urnik ur, v katerih dovajanje ali odvzem ni dovoljen; brez signala v živo | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finska | Pogojni sporazum o priključitvi operaterja prenosnega sistema, v pripravi | Krmilni signali operaterja, neposredna krmilna povezava, meritve v realnem času | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irska | Politika priključevanja velikih porabnikov energije, december 2025 | Operaterji lahko zmanjšajo zmogljivost odjema ali jo prestavijo v nefiksni status; brez specifikacije krmilnika | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Švedska | Študija operaterja prenosnega sistema o pogojnih sporazumih, junij 2025 | Zmanjšanje obremenitve, ko grozi preobremenitev; brez specifikacije signala ali naprave | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Velika Britanija (zunaj EU) | Inženirsko priporočilo G100, sheme omejevanja odjema in oddaje | Odstopanje se privzeto odpravi v 1 minuti; varno stanje v 15 s po okvari; tipsko preskušanje | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Španija, Italija, Portugalska in Madžarska prav tako imajo ali pripravljajo instrumente; njihovih primarnih besedil za priključitve odjema še nismo prebrali in jih izpuščamo. Popravki in dopolnitve so dobrodošli kot prijave (issues).

## 6 Razmerje do obstoječih standardov

GP-FCC ne nadomešča omrežnih pravil, standarda za zaščito ali komunikacijskega protokola. Določa delovanje med njimi.

- **Komunikacijski protokoli** (IEC 60870-5-104, IEC 61850, OpenADR 3, nacionalni vmesniki v realnem času) prenašajo omejitev. Nacionalni dodatek poimenuje protokol in ga preslika na dovolilo GP-FCC (vnos NA-30).
- **prEN 50763** (CENELEC, v javni razpravi leta 2026) zajema ocenjevanje storitev prožnosti z vidika omrežja. Zadeva storitve, ne krmilnika prožne priključitve. Primerjava po posameznih točkah je odprto delo.
- **CLC/prTS 50783-1** (zahteve za upravljiva bremena, nov projekt) je najbližja evropska delovna naloga o krmiljenju na strani bremena. Njegovo besedilo še ni javno.
- **ENA EREC G100** je najpopolnejše obstoječe nacionalno pravilo za omejevanje odjema. GP-FCC povzema njegovo ločevanje obratovalnih stanj, tipskega preverjanja in preverjanja inštalacije.

Nismo našli nobene evropske ali mednarodne delovne naloge o sistemu za nadzor električne energije iz člena 6a ali o njegovem certificiranju. Če obstaja, nam sporočite.

## 7 Od osnutka do standarda

Vlada ne bi smela biti odvisna od dokumenta enega podjetja. Načrtovana pot:

1. **Javni pregled** tega osnutka, odprt do 8. januarja 2027, z objavo vsake pripombe in odločitve o njej.
2. **Pilotni projekti in neodvisne izvedbe.** Poznejša izdaja se imenuje stabilna šele po vsaj dveh neodvisno zgrajenih izvedbah in eni ocenjeni inštalaciji.
3. **Sporazum z delavnice CENELEC (CWA).** Delavnica je odprta za vse zainteresirane strani, jo vodi nacionalni odbor in prinese dokument z veljavnostjo 3 leta, ki lahko pozneje postane tehnična specifikacija ali evropski standard. Gostiti jo mora nacionalni odbor; operaterji in regulativni organi, ki želijo to pot, to lahko povedo v prijavi (issue).
4. **Predaja.** Ko delo prevzame priznan organ, prevlada besedilo tega organa, ta repozitorij pa postane njegov preskusni nabor.

## 8 Česa ta osnutek še ne zagotavlja

- Prvi profil, S1, zajema eno priključno točko, odjem delovne moči, eno časovno omejeno dovolilo naenkrat in fiksno nadomestno omejitev. Razporedi časovnih blokov za celo leto, omejitve oddaje in več napajanj zahtevajo poznejši profil.
- Glede nanj ni bila ocenjena nobena strojna oprema ali lokacija. 36 referenčnih preskusov je brez povezave in sintetičnih.
- Noben ocenjevalni organ se ni strinjal, da bo certificiral po njem.
- Prevodi so strojno podprti in jih inženirji, ki so materni govorci, še niso pregledali. Prevladuje angleško besedilo.
