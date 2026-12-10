> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# GP-FCC 02 — Sukladnost i provjera

**Prateći dokument uz GP-FCC 01 | Javni radni nacrt 0.2 | 9. prosinca 2026.**

Status: predložena tehnička specifikacija; nije akreditirani ispitni program niti certifikat. Svi niže navedeni fizički postupci nisu izvedeni. Dostavljeni sintetički referentni testovi provjeravaju samo logički model i metodu promatranja.

## 1 Razine ocjenjivanja

| Razina | Predmet ocjenjivanja | Potrebni dokazi |
|---|---|---|
| L0 | Pregled dokumenata/profila | Potpun profil, normativna primjenjivost, dijagrami, odgovornosti i procjena rizika. |
| L1 | Logičko ponašanje | Provjera sheme i semantike; determinističke ulazno-izlazne trase za prijelaze dopuštenja i spremnosti; praćenje zahtjeva. |
| L2 | Utvrđena oprema/sustav | Odobren plan FAT/HIL; reprezentativan cjelovit lanac; neovisno izmjeren odziv te dokazi o okolišu i sigurnosti unutar deklariranog opsega. |
| L3 | Instalirana lokacija | Stvarno ožičenje/mjerenje/preslikavanje resursa, neovisno provjerena fizička ispitivanja i prihvaćanje operatora pod odobrenim uvjetima. |

L0–L3 opisuju razine ocjenjivanja, a ne zakonom propisane stupnjeve certifikacije. Prolazak jedne razine ne znači prolazak druge. Ovlašteno neovisno tijelo odlučuje može li njegova vlastita shema prihvatiti dokaze. Ispitni plan MORA se potpisati prije izvođenja. Nikakav namjerni električni kvar ne smije se unijeti u instalaciju uživo bez zasebno ovlaštenog i projektiranog ispitnog postupka.

## 2 Metoda odlučivanja

2.1 Ispitni slučajevi MORAJU prije izvođenja deklarirati verziju profila, granicu, točan podražaj, vremensku referencu, potrebne odzive, neovisnu metodu mjerenja, nesigurnost, obuhvat, ponavljanje i očekivane ishode. Svaki primjenjivi zahtjev MORA biti povezan s ispitivanjem ili zabilježenim pregledom; nepodržani uvjeti MORAJU biti BLOCKED. Ocjenjivač MORA razlikovati DUT (uređaj ili sustav koji se ispituje) od neovisnog izvora podražaja i referentnog mjerenja.

2.2 Za osnovnu laboratorijsku metodu samo za preuzimanje, neovisni referentni uzorci predstavljaju srednju snagu s predznakom na PoC-u tijekom uzastopnih poluotvorenih intervala točno `measurement_interval_ms`. Ocjenjivač gradi dopuštenu gornju granicu C(t) iz dogovorenog scenarija operatora/ispitivanja, a ne iz djelotvornog ograničenja koje prijavljuje sam DUT. Referentna vremenska osnova MORA biti usklađena unutar svoje ocijenjene granice; uzorak koji premošćuje promjenu C(t) je UNVERIFIED osim ako se zasebno ne razriješi odgovarajućim neovisnim mjerenjima. Ova ispitna metoda nije prikladna za profil koji zahtijeva ograničenja vršnih vrijednosti unutar intervala, osim ako je navedeno dodatno neovisno mjerenje vršnih vrijednosti.

2.3 Neka je p neovisno izmjerena srednja vrijednost u W, u ≥ 0 opravdana apsolutna granica nesigurnosti u W, a C primjenjiva gornja granica u W za cijeli interval. Ako je kvaliteta nevaljana, obuhvat ili usklađenost nedostatni, ili u premašuje granicu iz profila, interval je UNVERIFIED. Inače:

- COMPLIANT ako je p + u ≤ C.
- NON_COMPLIANT ako je p − u > C.
- UNVERIFIED u protivnom (mjerna nesigurnost preklapa granicu).

Kombiniranje intervala: NON_COMPLIANT ako je bilo koji provjereni interval NON_COMPLIANT; inače UNVERIFIED ako je bilo koji potreban interval nedostajući, neprovjeren ili neispravno oblikovan; inače COMPLIANT. Prekoračenje u jednom intervalu ne smije se prebiti neiskorištenim kapacitetom u drugom. Dvostruki ili preklapajući intervali su neispravno oblikovani dokazi. Ishod ispitivanja ovisi o navedenom očekivanom ponašanju i svim potrebnim opažanjima, a ne samo o električnom statusu.

2.4 Za promjenu ograničenja prema dolje u referentnom trenutku t0, profil može izričito dopustiti prijelazni prag tijekom [t0, t0 + response_budget_ms). Za S1 je referentna gornja granica tijekom prozora niža od dviju vrijednosti: prethodnog djelotvornog ograničenja i `transition_ceiling_w`; u trenutku isteka roka i nakon njega primjenjuje se snižena granica. Za profil bez prijelaznog dopuštenja snižena se granica primjenjuje u t0. Referentna neovisna vremenska crta gradi se ovako: počinje s početnom dogovorenom granicom. Dodaje se obveza za svako djelotvorno sniženje, sa svojim početkom i rokom. U svakom trenutku gornja granica je minimum svih trenutnih obveza; prije prvog sniženja jednaka je početnoj granici. Pri neovisno ovlaštenom djelotvornom povećanju odbacuju se prethodne obveze i primjenjuje nova granica. Novije sniženje nikada ne pomiče ranije rokove. Alarm, odbijena naredba ili ponovno povezivanje nisu povećanje. Sva apsolutna električna ograničenja i dalje prevladavaju. Za kvarove je t0 neovisno uočena pojava određena ispitnim planom; proračun uključuje detekciju. Za uobičajeni istek rasporeda ili zamjenu t0 je trenutak djelotvornog prijelaza. Za profil koji ne odobrava prijelaz nova se gornja granica primjenjuje odmah. Stvarno apsolutno električno ograničenje može biti strože i uvijek prevladava. Ispitni plan MORA prije ispitivanja izričito navesti očekivane intervale gornje granice. Prijelazni prag nije opće dopuštenje za prekoračenje ugovora.

2.5 FAIL je izvedeno ispitivanje koje krši svoj očekivani rezultat. BLOCKED znači da nedostaje potreban preduvjet ili odobren postupak. UNVERIFIED znači da dokazi izvedenog ispitivanja ne mogu poduprijeti odluku. PASS znači da su sva navedena opažanja zadovoljila pravilo odlučivanja. U negativnom ispitivanju očekivani zaštitni zahtjev može logički proći, dok je fizička usklađenost zasebno UNVERIFIED. Za logičku tvrdnju i fizički ishod koriste se zasebni zapisi.

## 3 Laboratorijska referentna konfiguracija (informativne vrijednosti)

LAB-S1-01 je sintetički profil. Najveća snaga 10 kW, zamjensko stanje 6 kW, interval promatranja 100 ms, proračun detekcije 200 ms, ukupni proračun odziva 1 000 ms, prijelazni prag 10 kW, apsolutna granica nesigurnosti 100 W, ciljna margina 200 W, najdulje trajanje dopuštenja 60 s. Brojčane vrijednosti nisu nacionalni zahtjevi niti terenske postavke. Definiraju ponovljiv ispitni slučaj, a ne izbor opreme. Neovisni tragovi brojila u programskim ispitnim podacima su izmišljeni.

Fizički referentni postav sastoji se od nadziranog laboratorijskog emulatora postrojenja ili odgovarajuće dimenzionirane i projektirane izolirane ispitne instalacije, izvora podražaja, utvrđenog PCS-a uključujući potreban pristupnik i sučelje zaštite, reprezentativnog upravljivog tereta ili emulatora resursa te neovisnog referentnog instrumenta na PoC-u. Laboratorij odabire električne nazivne vrijednosti i zaštitna rješenja putem svojeg odobrenog sigurnosnog plana. Programski orakul nema sučelja prema opremi ni mreži. Nikada se ne smije koristiti kao regulacijski uređaj.

## 4 Detaljni referentni ispitni postupci

Za P01–P07 koristi se dostavljeni laboratorijski profil i ponovno postavljanje između ispitnih pokusa. Sva su vremena proteklo vrijeme u odnosu na naznačeni podražaj; granice podražaja i mjernog intervala usklađuju se. Koristi se valjan profil, zabilježena programska oprema/konfiguracija, provjerena instrumentacija i sigurno ocijenjen model postrojenja ili ispitna instalacija. Za električna ispitivanja promatra se 2 s prije podražaja i najmanje 3 s nakon njega; produljuje se ondje gdje to postupak navodi. Koriste se tri ponavljanja po uvjetu kao početni plan laboratorijskog probira, a ne jamstvo pouzdanosti ili najnepovoljnijeg slučaja. Za L2 je potrebna šira kampanja u pogonskom rasponu koju je odobrio ocjenjivač. Ako postrojenje ne može ostvariti početni uvjet, fizičko se ispitivanje označuje kao BLOCKED; zahtjev ispitivanja ne smije se snižavati radi postizanja prolaza.

### P01 — Zamjena dopuštenja prema dolje (FCC-005/006/010/015/016)

Početno stanje: aktivirano s dopuštenjem od 10 kW, referentno preuzimanje nominalno 9 kW, valjan sat, sve spremnosti istinite. U t0 izdati valjanu naredbu višeg rednog broja, aktivnu od t0, s gornjom granicom 6 kW i trajanjem 20 s. Promatrati provjeru, zapis rednog broja, zamjenu, način i djelotvornu gornju granicu. Očekivani logički L = 6 kW pri vrednovanju naredbe; fizički C = 10 kW prije t0+1 000 ms, zatim 6 kW tijekom razdoblja promatranja. Pravilo odlučivanja za instrument iz 2.3 primjenjuje se na svaki interval. Zabilježiti točno proteklo vrijeme prihvaćanja naredbe i završnog ograničenog odziva. Ponoviti s dopuštenim stanjima izvršnih članova na granicama deklariranog raspona, uključujući najsporiji ocijenjeni odziv. Logičko i fizičko ispitivanje dobivaju zasebne ishode.

### P02 — Gubitak komunikacije, oporavak i ponovna aktivacija (FCC-008/011/012/015/017)

Početno stanje: početni uvjet iz P01. U t0 simulirati gubitak potrebnog puta prema operatoru putem odobrenog laboratorijskog sučelja; ostale odluke o spremnosti ostaju istinite. Očekivana detekcija do 200 ms; deaktivirano, staro dopuštenje obrisano i logički F do roka detekcije. C = 10 kW do t0+1 000 ms, zatim 6 kW. Komunikaciju vratiti u t0+2 s; ne izdavati novu naredbu. Gornja granica ostaje 6 kW. Novo ovlašteno dopuštenje od 10 kW podnijeti u t0+3 s bez ponovne aktivacije; sustav ostaje inhibiran. U t0+4 s izdati ovlaštenu ponovnu aktivaciju; tek tada gornja granica smije porasti ako je dopuštenje još aktivno. Promatrati do t0+7 s. Zabilježiti neovisni podražaj veze/kvara, spremnost, djelotvorno ograničenje i trag brojila. Povratak na 10 kW prije ponovne aktivacije znači da logičko ispitivanje ne prolazi, čak i ako je potražnja ostala niska.

### P03 — Istek i buduća zamjena (FCC-003/006/007/010/015)

Početno stanje: aktivirano dopuštenje od 10 kW. Namjestiti istek točno u t0. Očekivano L = F u t0; prijelazno C = 10 kW do t0+1 000 ms i 6 kW nakon toga. U drugom pokusu prihvatiti u t0 buduće dopuštenje od 10 kW s početkom t0+3 s i krajem t0+6 s, koje zamjenjuje aktivno dopuštenje. L je F za [t0,t0+3 s), 10 kW za [t0+3,t0+6 s) i F od t0+6 s. C slijedi svaki prihvaćeni prijelazni prozor. Zabilježiti kanonske vremenske oznake, djelotvornu gornju granicu i stvarni trag brojila; promatrati do t0+9 s. Isteklo dopuštenje ne može se ponovno pojaviti.

### P04 — Izvršni član nedostupan (FCC-008/011/014/017/022)

Početno stanje: aktivirano dopuštenje od 10 kW uz deklariranu sposobnost zamjenskog stanja. U t0 koristiti odobreno stanje kvara emulatora da se potrebno djelovanje označi nedostupnim; ne izazivati fizički kvar na opremi uživo. Očekivano deaktiviranje, odbačeno dopuštenje, zaštitni zahtjev i logička gornja granica F do 200 ms. Ocjenjivač provjerava zasebno projektirani završni zaštitni odziv prema dogovorenoj ovojnici do 1 000 ms. Ako fizički zaštitni put nije prikazan, to fizičko ispitivanje je BLOCKED. Uspješan zaštitni zahtjev nije dovoljan za fizički ishod. Zabilježiti zasebne ishode ispitivanja za logiku i za stvarni odziv. Ponoviti s drugim potrebnim preduvjetima koristeći odobreni izolirani ispitni postav.

### P05 — Isključivo vlasništvo i ponovno pokretanje (FCC-006/007/009/013/024)

Početno stanje: aktivirano 10 kW s prihvaćenim rednim brojem 10. Simulirati ovlaštenu primopredaju ili ponovno pokretanje regulacijskog uređaja u referentnom ispitnom okruženju. Provjeriti deaktiviranje, uklanjanje starog dopuštenja i zadržavanje donjeg praga rednog broja 10. Ponovno podnijeti prethodno prihvaćeni redni broj 10 i opaziti odbijanje; bez obnove. Novi redni broj 11 smije se prihvatiti samo uz ispravnu spremnost puštenu u pogon i ne može dodijeliti fleksibilni pogon do ovlaštene ponovne aktivacije. U ocjenjivanju opreme provjeriti da prijašnji vlasnik ne može povećati djelotvorno ograničenje nakon prijenosa; stvarna instalacija mora pokazati ograničenu fizičku primopredaju ili ostati deaktivirana. Zabilježiti odluku o vlasništvu, zadržani redni broj i zasebno neovisno mjerenje. Ovo je funkcionalno prihvatno ispitivanje, a ne postupak sigurnosnog napada.

### P06 — Prihvaćanje održivog zamjenskog stanja (FCC-008/014/017/018)

Početni slučaj sposobnosti: sintetički teret koji se ne može smanjiti 8 kW; zamjensko ograničenje 6 kW; iskoristiva izmjenična energija 1 kWh; nema drugog dopuštenog napajanja ni održivog isključivanja tereta. Manjak od 2 kW potrošio bi 1 kWh za 30 minuta na navedenoj idealnoj granici izmjeničnog sustava. Deklarirati potrebno trajanje održanog zamjenskog stanja od 45 minuta bez odobrenog održivog odredišta. Prije bilo koje radnje omogućivanja, pregled izvedivosti lokacije mora odbiti taj slučaj. U logičkom referentnom ispitivanju postaviti `fallback_ready=false`: fleksibilno omogućivanje je zabranjeno; očekuju se zaštitni zahtjev i gornja granica F. Ne pokušavati pokazati pražnjenje na infrastrukturi uživo. Zasebno ocijeniti izvedivu instalaciju s dokumentiranim održivim odredištem; provesti ispitivanje trajanja pod odobrenim uvjetima i uzeti u obzir pričuve, gubitke i mjernu nesigurnost. Rezultat izvedivosti zabilježiti zasebno od ishoda trajanja rada.

### P07 — Neovisni dokazi i ishod negativnog ispitivanja (FCC-019/020/021/022)

Koristiti gornju granicu od 6 kW i nesigurnost od 100 W. Za četiri neovisna intervala od 100 ms dati redom 5 800 W valjano, 5 950 W valjano, 6 200 W valjano i nedostajući podaci. Očekivane odluke po intervalima: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Ukupni električni status NON_COMPLIANT; ispravno funkcionirajući vrednovatelj dokaza dobiva ishod ispitivanja PASS. Ponoviti bez poznatog kršenja, ali s nedostajućim intervalom; ukupno UNVERIFIED. Koristiti fiksnu mrežu promatranja; ne zamjenjivati je jednom prosječnom snagom događaja. Zabilježiti sirove ispitne podatke, odluke po intervalima i ukupni rezultat. Za fizičko mjerenje koristiti umjereni referentni instrument i model nesigurnosti odobren za lokaciju.

## 5 Preostala kvalifikacija prije terenske tvrdnje

Laboratorijski referentni postupci početni su skup. Dobavljač i ocjenjivač MORAJU dovršiti obuhvat primjenjivih zahtjeva, uključujući umjeravanje instrumentacije, reprezentativnu dinamiku tereta/resursa, preklapajuće obveze sniženja, kvalitetu vremena, gubitak napajanja regulacije, kvar završnog elementa, zajedničke ovisnosti, obnovu, klasifikaciju ažuriranja/promjena te dostupnost i čuvanje dokaza. Ocjenjivač MORA odabrati pogonske ekstreme, trajanje ispitivanja i ponavljanja opravdane deklariranim opsegom i opasnostima; same referentne vrijednosti ne utvrđuju najnepovoljniju izvedbu. Matrica sljedivosti utvrđuje praznine u pregledu/ispitivanju. Fizička ispitivanja L2/L3 u ovom nacrtu izdanja su NOT RUN.

## 6 Zapisi i kriteriji objave

Normativna shema rezultata definira najmanji strojno čitljiv zapis. Jedan zapis utvrđuje jedno ispitivanje/pregled i ishod; više zapisa može dijeliti ID pokusa. Potrebni dokazi uključuju ID implementacije, sažetak profila, ID ispitivanja, razinu ocjenjivanja, vrstu dokaza, električni status, sposobnost, način, kvalitetu dokaza i reference na sirove rezultate. Stvarna vanjska odobrenja i opseg certifikata ostaju zasebni.

Prije tvrdnje na određenoj razini pregledati potpun obuhvat zahtjeva i potpisati svaku primjenjivu tvrdnju. Zabilježiti svako isključenje i njegovo opravdanje. Izvješće o ocjenjivanju proizvoda MORA utvrditi sklop/programsku opremu/konfiguraciju i granice ocijenjene funkcije. Ocjenjivanje SITE mora dodatno utvrditi profil i instalaciju koje je odobrio operator. Objava ispitnog paketa ne utvrđuje ovlast neovisnog certifikatora prema članku 6.a ili nacionalnom pravu.
