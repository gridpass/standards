> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (upravljanje fleksibilnim priključkom)

**Funkcionalna specifikacija i specifikacija sukladnosti | Javni radni nacrt 0.2 | 9. prosinca 2026.**

Status: predložena tehnička specifikacija GridPass. Nije EN, nacionalna mrežna pravila, priznata shema certifikacije, odobrenje instalacije niti izjava o sukladnosti. Ovim dokumentom nije certificirana nikakva oprema. Objavljeno radi javnog tehničkog pregleda. Vanjski pregled ostaje otvoren. Normativni tekst nalazi se u točkama 1–11 i u shemama navedenima u točki 2; pozadinske informacije i primjeri su informativni, osim ako je izričito određeno drukčije.

## 1 Područje primjene

1.1 Ova specifikacija definira vidljivo ponašanje sustava za regulaciju električne energije na strani kupca (PCS) koji provodi fleksibilna ograničenja preuzimanja radne snage na jednom deklariranom priključnom mjestu (PoC). Definira zajednički ugovor o regulaciji, podatkovni model profila lokacije i metodu dokazivanja sukladnosti. PCS može koristiti različite lokalne regulacijske uređaje, upravljanje teretom ili spremnike energije, uz uvjet da ocijenjeni sustav ostvaruje traženo ponašanje.

1.2 Prvi profil, **S1**, podržava nepromjenjivu zamjensku gornju granicu preuzimanja i jedno vremenski ograničeno dopuštenje preuzimanja koje je odobrio operator. Ovim se profilom regulira samo pozitivno neto preuzimanje radne snage. Novo prihvaćeno dopuštenje atomarno zamjenjuje prethodno dopuštenje. Složenije rasporede može ostvariti budući profil; ova verzija ne tvrdi interoperabilnost ni s jednim određenim komunikacijskim protokolom.

1.3 S1 se NE SMIJE upotrebljavati kao jedina regulacijska funkcija ondje gdje priključak zahtijeva ograničenje isporuke, ograničenje struje faze ili prividne snage, regulaciju napona ili jalove snage, više neovisno ograničenih napajanja ili izvanredna ograničenja ispod deklarirane zamjenske granice. Takva ograničenja MORAJU biti obuhvaćena zasebno prihvaćenim funkcijama, a njihovo međudjelovanje MORA se ocijeniti pri instalaciji. Neovisne električne zaštite i zaštite osoba nalaze se izvan protokola i ostaju na snazi. Ovaj dokument ne dodjeljuje kapacitet, ne definira tržišni obračun niti odobrava pogon uživo.

## 2 Normativni dokumenti i jezik

2.1 Sljedeće datoteke pripadaju ovom izdanju: GP-FCC-01.md (funkcionalno ponašanje); GP-FCC-02.md (metoda ispitivanja i ocjenjivanja); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referentni profil, ispitni vektori i izvanmrežni orakul objašnjavajuća su pomagala za implementaciju, a ne normativna implementacija regulacijskog uređaja. Ako su pomagala u proturječju s normativnim točkama ili shemama, nepodudarnost treba prijaviti; do rješenja se nijedna tvrdnja o sukladnosti ne smije oslanjati na proturječni dio. Ako su tekst i normativna shema u proturječju, pogođena tvrdnja je blokirana do uredničkog ispravka.

2.2 MORA (SHALL) znači obvezno; NE SMIJE (SHALL NOT) znači zabranjeno; TREBA (SHOULD) znači preporučeno, uz zabilježen razlog odstupanja; MOŽE (MAY) znači dopušteno. Te riječi imaju normativnu snagu samo kada su napisane velikim slovima. Numerirani identifikatori zahtjeva označuju provjerljive tvrdnje. Sukladnost se tvrdi u odnosu na točno ovo izdanje i imenovani profil, a ne u odnosu na dokument bez verzije ili na robnu marku.

2.3 Vanjske reference u informativnoj bibliografiji usmjeravaju primjenu. Primjenjivo pravo, priključni dokumenti operatora i njihovi obvezujući sigurnosni zahtjevi imaju prednost. Nespojivost MORA blokirati tvrdnju o S1 instalaciji dok se ne riješi; profil operatora ne može prešutno nadjačati invarijantu.

## 3 Pojmovi i veličine

| Pojam | Definicija |
|---|---|
| PoC | Jedinstvena električna granica utvrđena u profilu lokacije, uključujući brojilo i sve vodiče unutar njezina ocijenjenog mjernog obuhvata. |
| Snaga preuzimanja P | Radna snaga s predznakom na PoC-u, pozitivna prema lokaciji kupca; negativna vrijednost označuje isporuku. Jedinica: cijeli broj W za naredbe. |
| F | Dogovorena zamjenska gornja granica preuzimanja u W. Ta granica nije obećanje opskrbe niti dopuštenje za rad druge električne opreme. |
| M | Najveća ugovorena gornja granica preuzimanja u W unutar S1; F ≤ M. |
| Dopuštenje | Provjerena gornja granica koju je izdao operator i poluotvoreni interval valjanosti u UTC-u [from, until). |
| Djelotvorno ograničenje L | Logičko gornje ograničenje preuzimanja izračunano iz prihvaćenog dopuštenja, spremnosti i pogonskog načina. |
| Ciljna vrijednost regulacije | Unutarnji cilj regulacije izvršnih članova. Može biti stroža od L radi uzimanja u obzir nesigurnosti i dinamike. |
| Prijelazni prozor | Izričito prihvaćeno, ograničeno razdoblje za postizanje snižene granice, koje nikada ne odobrava prekoračenje zasebno primjenjive apsolutne granice. |
| Zaštitni zahtjev | Zahtjev upućen zasebno ocijenjenoj zaštitnoj funkciji. Nije dokaz da je nastupilo električno odvajanje ili ograničeno stanje preuzimanja. |
| Spremnost | Provjerena konfiguracija, mjerenja, sposobnost resursa, sposobnost zamjenskog stanja, vlasništvo nad regulacijom, dostupnost zaštitne funkcije i potrebni ulazi ovlasti. |
| Ishod ispitivanja | PASS, FAIL, BLOCKED ili UNVERIFIED za imenovanu tvrdnju pod navedenim ispitnim uvjetima. |
| Električni status | COMPLIANT, NON_COMPLIANT ili UNVERIFIED u odnosu na neovisno definiranu električnu ovojnicu. Nije istovjetan ishodu ispitivanja. |

## 4 Granica sustava i profil lokacije

**FCC-001 — Granica.** Dobavljač MORA utvrditi PCS, pristupnik, mjereni PoC, završne izvršne elemente, sučelja zaštite, programsku opremu, konfiguraciju i vanjske ovisnosti. Profil lokacije MORA utvrditi nositelja priključka, operatora i obvezujući priključni dokument. Dobavljač MORA zasebno deklarirati zasebno ocijenjene funkcije koje zahtijeva točka 1.3.

**FCC-002 — Provjera profila.** Profil MORA biti sukladan shemi profila i semantičkim pravilima iz točke 4.1. Obvezna polja NE SMIJU se zaključivati iz nedostajućih podataka. Laboratorijski profil MORA biti označen kao LAB; NE SMIJE se koristiti za odobravanje instaliranog priključka. Pogonski profil MORA biti označen kao SITE i sadržavati utvrđene zapise o odobrenju. Sam referentni niz znakova odobrenja ne dokazuje odobrenje.

**FCC-003 — Jedinice i granica.** PCS MORA tumačiti gornje granice kao nenegativne cijele brojeve u W na imenovanom PoC-u, s pozitivnim predznakom za preuzimanje. Pristupnik MORA druge jedinice pretvoriti točno ili odbiti vrijednost koja se ne može prikazati ili je dvosmislena. MVA, struja i radna snaga NE SMIJU se smatrati zamjenjivima. Sva vremenska polja u naredbama MORAJU biti cijeli brojevi UTC Unix milisekunde; interval uključuje svoj početak, a isključuje svoj kraj. Mjerači trajanja MORAJU koristiti monotonu vremensku osnovu.

4.1 Sljedeće semantičke provjere nadopunjuju JSON shemu. `fallback_w` MORA biti ≤ `max_import_w`. `margin_w` MORA biti ≤ `fallback_w`. Deklarirana najveća nesigurnost MORA biti ≤ `margin_w`. Mjerni interval MORA biti ≤ proračuni detekcije i odziva. Razdoblje vrednovanja i najveće starosti mjerenja i ispravnosti operatora MORAJU biti ≤ proračun detekcije. Najveća pogreška sata i pogreška vremenskog usklađivanja MORAJU biti manje od mjernog intervala; ocjenjivač ih MORA uzeti u obzir pri razrješavanju graničnih uzoraka. Proračun detekcije MORA biti ≤ ukupni proračun odziva. Apsolutni gornji prag prijelaza MORA biti ≤ `max_import_w` i ≥ `fallback_w`. Identifikator ovlasti i epoha MORAJU odgovarati profilu puštenom u pogon. SITE profil MORA odrediti dokumentne reference za dopušteni prijelaz, metodu mjerenja, izvedivost zamjenskog stanja, koordinaciju zaštite i opseg neovisnog ocjenjivanja. Ako je bilo koji od tih uvjeta neriješen, fleksibilni pogon MORA ostati inhibiran.

4.2 Profili utvrđuju vrijednosti za određeno ispitivanje ili lokaciju. Ne postoje opća ograničenja vremena odziva ni odstupanja za S1. Dostavljene vrijednosti LAB-S1-01 su sintetičke i NE SMIJU se smatrati zahtjevima mrežnih pravila.

## 5 Ugovor o dopuštenju operatora

**FCC-004 — Ovlast.** PCS MORA prihvatiti dopuštenje samo putem ovlasti i preslikavanja priključka puštenih u pogon u njegovu profilu. Prijenosni adapter MORA dostaviti neovisno obrazložen rezultat provjere podrijetla. JSON polja su identifikatori, a ne autentifikacija. Dobavljač MORA dokumentirati uspostavu povjerenja, sigurnosni životni ciklus, kvalitetu sata i detekciju gubitka za stvarno sučelje.

**FCC-005 — Valjana naredba.** Kanonska naredba MORA zadovoljavati command.schema.json; odgovarati priključku, ovlasti i epohi iz profila; imati redni broj veći od zadržane prihvaćene gornje oznake; imati from < until; imati until > trenutni UTC; imati trajanje ≤ `max_allowance_ms`; i imati F ≤ gornja granica ≤ M. PCS MORA odbiti naredbu koja ne zadovoljava neku od provjera i zabilježiti razlog. Nijedna nevaljana naredba NE SMIJE ublažiti postojeće ograničenje. Promjena profila ili promjena epohe ovlasti MORA se provesti zasebno ovlaštenim postupkom puštanja u pogon dok je fleksibilni pogon inhibiran; naredba ne može zahtijevati ponovno postavljanje epohe.

**FCC-006 — Atomarna zamjena.** Prihvaćanje MORA trajno zapisati gornju oznaku rednog broja prije fleksibilne uporabe naredbe. Prihvaćanje MORA zamijeniti cijelo prethodno dopuštenje; ne postoji spajanje, red čekanja niti implicitan nastavak. Naredba koja počinje u budućnosti odmah uklanja prethodno fleksibilno dopuštenje; lokacija koristi F dok ne počne novi interval. Izdavatelji MORAJU uzeti u obzir to pravilo zamjene. Odbijanje MORA ostaviti prethodno prihvaćeno dopuštenje nepromijenjenim, podložno njegovu vlastitom isteku i pravilima o kvaru.

**FCC-007 — Vremenska valjanost.** U točnom trenutku početka valjanog intervala dopuštenje postaje primjenjivo; u točnom trenutku kraja prestaje biti primjenjivo. Nedostajuće, nevaljano, isteklo ili još neaktivno dopuštenje NE SMIJE podrazumijevati pristup M. PCS MORA inhibirati fleksibilnu uporabu kada je kvaliteta sata nevaljana te NE SMIJE vratiti nadjačano dopuštenje nakon ispravka vremena. Ponovno pokretanje MORA sačuvati prihvaćeni donji prag rednog broja, ali MORA odbaciti staro dopuštenje i zahtijevati novu naredbu i ponovnu aktivaciju. Ako se donji prag rednog broja ne može utvrditi, PCS MORA inhibirati fleksibilnu uporabu dok se ne završi novi ovlašteni postupak puštanja u pogon.

## 6 Pogonsko ponašanje

**FCC-008 — Spremnost.** PCS MORA pratiti i izložiti sljedeće logičke odluke: profil pušten u pogon i trajno stanje rednog broja valjani; put prema operatoru ispravan; sat ispravan; mjerenje na PoC-u ispravno; dostupnost izvršnih članova dostatna; neovisna zaštitna funkcija spremna kada se zahtijeva; isključivo vlasništvo nad regulacijom valjano; održivo zamjensko stanje izvedivo. Svaka odluka MORA imati dokumentiran izvor i razdoblje valjanosti. Nedostajuća, zastarjela ili nesigurna potrebna odluka MORA se smatrati netočnom. Potrebna ažuriranja ispravnosti mjerenja i puta prema operatoru MORAJU biti unutar granica starosti iz profila. PCS MORA vrednovati potrebnu spremnost i djelotvorno ograničenje barem jednom unutar svakog deklariranog razdoblja vrednovanja, uključujući na deklariranoj granici rasporeda unutar njegove vremenske tolerancije. Točnost sata i vremena mjerenja ocjenjuje se prema deklariranim granicama. Potrebna zaštitna funkcija ne postaje neovisna samo zato što se izvodi drugi proces.

**FCC-009 — Pokretanje i aktivacija.** Pokretanje i ponovno pokretanje MORAJU započeti deaktivirano, bez aktivnog dopuštenja. Izričita lokalna ovlaštena ponovna aktivacija MORA se prihvatiti samo ako su sve potrebne odluke o spremnosti istinite i ako je od pokretanja ili od posljednjeg kvara prihvaćeno valjano, neisteklo dopuštenje. Ponovna aktivacija NE SMIJE sama po sebi povećati gornju granicu. Odbijena ponovna aktivacija NE SMIJE promijeniti postojeće stanje aktivacije. PCS MORA ostvarivati samo kombinacije načina i ograničenja iz tablice 1.

**FCC-010 — Odabir ograničenja.** Kada su sve odluke o spremnosti istinite i PCS je aktiviran, L MORA biti jednak trenutnoj gornjoj granici dopuštenja unutar njegova intervala valjanosti; inače L MORA biti jednak F. Ako se zahtijeva zaštitni zahtjev, logički prag ostaje F, ali taj izlaz ne utvrđuje električno stanje. PCS MORA spriječiti da optimizacijski, nadzorni ili zahtjev resursa poveća L. Unutarnja ciljna vrijednost MORA uzeti u obzir konfiguriranu marginu i deklarirana pogonska ograničenja; ciljna vrijednost nije dokaz usklađenosti.

**FCC-011 — Postupanje u slučaju kvara.** Gubitak bilo koje potrebne odluke o spremnosti MORA deaktivirati PCS i odbaciti trenutno dopuštenje prije nego što ono može dodijeliti daljnja fleksibilna prava. PCS MORA zatražiti zasebno ocijenjen zaštitni odziv ako su valjanost konfiguracije/rednog broja, mjerenje, sposobnost izvršnih članova, zaštitna funkcija, vlasništvo nad regulacijom ili održivo zamjensko stanje nedostupni. Kada je netočna samo spremnost veze ili sata, a svi preduvjeti zamjenskog stanja vrijede, PCS MORA zatražiti ograničavanje na zamjensko stanje. Detekcija gubitka MORA zadovoljiti proračun detekcije iz profila. Neovisni fizički odziv MORA zadovoljiti puni proračun odziva mjeren od pojave kvara definirane ispitivanjem, a ne samo od alarma regulacijskog uređaja.

**FCC-012 — Oporavak.** Oporavak komunikacije, vremenske sinkronizacije ili drugog preduvjeta NE SMIJE vratiti odbačeno dopuštenje niti automatski ponovno aktivirati sustav. PCS MORA zahtijevati novu valjanu naredbu i izričitu ovlaštenu ponovnu aktivaciju nakon povratka spremnosti. Gornja oznaka MORA preživjeti kvar. PCS MORA odbijati naredbe dok je bilo koja odluka o spremnosti netočna. Uobičajeni istek dopuštenja bez kvara ne deaktivira PCS; kasnija prihvaćena valjana dopuštenja mogu postati primjenjiva dok on ostaje aktiviran.

**FCC-013 — Vlasništvo i primopredaja.** Ocijenjena instalacija MORA osigurati da samo ovlašteni put regulacije može dodijeliti ili zadržati fleksibilni pogon. Prijenos regulacije, planirano održavanje i isključenje MORAJU deaktivirati sustav ili ga prenijeti na provjereni ograničeni put provedbe prije otpuštanja ovlasti; primatelj i njegovo djelotvorno ograničenje MORAJU biti provjereni. Odgođene radnje prijašnjeg vlasnika NE SMIJU povećati prihvaćeno ograničenje. Instalacija MORA ocijeniti zajedničke ovisnosti i stvarni odziv završnih elemenata.

**Tablica 1 — Uređen odabir načina pri svakom vrednovanju.** Vrednuje se od vrha prema dnu. Strožija zaštitna funkcija ostaje mjerodavna neovisno o tim načinima. Nepromjenjiv F je logički prag čak i ako fizička provedba nije dostupna.

| Uvjet | Način | L | Aktivirano / dopuštenje |
|---|---|---|---|
| Spremnost konfiguracije/rednog broja, mjerenja, izvršnih članova, zaštitne funkcije, vlasništva ili zamjenskog stanja netočna | PROTECTIVE_REQUESTED | F | Netočno / obrisano |
| Inače veza ili sat netočni | FALLBACK | F | Netočno / obrisano |
| Sve spremno; nije aktivirano | INHIBITED | F | Netočno / zadržano samo ako je novo prihvaćeno |
| Sve spremno; aktivirano; dopuštenje aktivno | ENFORCING | Gornja granica dopuštenja | Istinito / zadržano |
| Sve spremno; aktivirano; nema aktivnog dopuštenja | FALLBACK | F | Istinito / zadržano do isteka |

6.1 U jednom trenutku vrednovanja primjenjuje se redom: najprije ponovno pokretanje; zatim spremnost i istek; zatim provjera naredbe i atomarna zamjena; zatim ovlaštena ponovna aktivacija; zatim odabir načina i L. Kvar u tom trenutku ima prednost pred naredbom ili ponovnom aktivacijom. Spremnost se vrednuje prije omogućivanja bilo kojeg fizičkog fleksibilnog tereta. Logički referentni model uzima provjerene odluke o spremnosti i sintetičke vremenske oznake; ne ostvaruje stvarni pristupnik, nadzorni sklop niti zaštitni izvršni član.

## 7 Fizička izvedba i održivo prihvaćanje

**FCC-014 — Slučaj prihvaćanja.** Prije omogućivanja fleksibilnog pogona instalacija MORA dokazati izvediv ograničen odziv za dogovoreno trajanje i najnepovoljnije ocijenjene uvjete, koristeći stvarne upravljive resurse, iskoristivu energiju, snagu, odziv i pričuve. Zamjenski slučaj MORA utvrditi održivo konačno stanje nakon što se ograničeni spremnik isprazni. Nepoznata ili nedostatna sposobnost MORA inhibirati fleksibilni pogon. Sama nazivna snaga s natpisne pločice ili optimizacijska prognoza NE SMIJU se smatrati dokazom sposobnosti.

**FCC-015 — Izmjereni odziv.** PCS i njegove ocijenjene vanjske funkcije MORAJU postići neovisno utvrđenu električnu ovojnicu iz GP-FCC-02. Puno vrijeme odziva uključuje detekciju kvara, komunikaciju, regulaciju, kretanje izvršnog člana i smirivanje. Profil MORA definirati referentni događaj, proračun detekcije, potpuni proračun odziva i dopuštenu prijelaznu ovojnicu. Svaka promjena ograničenja prema dolje MORA se razmatrati neovisno; kasnija promjena prema dolje NE SMIJE produljiti raniji rok odziva. Ovlašteno povećanje može zamijeniti samo primjenjivu raniju obvezu kada novo dopuštenje doista postane valjano. Ako nije izričito prihvaćeno nikakvo prijelazno dopuštenje (`transition_allowed=false`), ono se ne zaključuje.

**FCC-016 — Osiguranje mjerenja.** Lokacija MORA osigurati neovisno referentno mjerenje za provjeru na PoC-u. Obuhvat mjerenja, predznak, omjeri strujnih/naponskih mjernih transformatora, nesigurnost, vremensko usklađivanje, interval, kvaliteta i postupanje s nedostajućim podacima MORAJU biti provjereni. Potvrda, zatražena snaga resursa i izračunana snaga baterije NE SMIJU zamijeniti izmjereno preuzimanje na PoC-u. Ne smije se pretpostaviti da je mjerni instrument točan samo zato što se dva programska procesa slažu.

**FCC-017 — Završna radnja.** Instalacija MORA provjeriti potpuni ograničeni odziv, uključujući djelomično ili neuspjelo djelovanje, gubitak izvršavanja regulacijskog uređaja ili napajanja regulacije, gubitak potrebnog mjerenja i relevantne zajedničke ovisnosti. Zaštitni zahtjev ili alarm NE SMIJU se smatrati postignutom električnom usklađenošću. Zaštitno rješenje MORA poštovati primjenjive zahtjeve za sigurnost osoba, električnu zaštitu i kritične terete. Ako se oni ne mogu uskladiti, instalacija ne ispunjava uvjete za ovaj profil.

**FCC-018 — Obnova i kvaliteta usluge.** PCS MORA poštovati trenutno djelotvorno ograničenje tijekom obnove i ponovnog punjenja. Profil MORA navesti dopuštenu brzinu obnove i zasebno ocijenjenu politiku obnove. Naloženo povećanje unutarnje ciljne snage NE SMIJE premašiti najveću rampu oporavka iz profila; lokacija koja zahtijeva drukčiji način oporavka mora dokumentirati odobreno međudjelovanje i ostati unutar te granice. Instalacija MORA zasebno od usklađenosti s električnim ograničenjem bilježiti iskoristiv dodatni kapacitet, trajanje ograničenja, raspoloživost, energetsku pričuvu i prekide kupaca; tvrdnjom o sukladnosti sa S1 ne podrazumijeva se nikakav najmanji koristan kapacitet.

## 8 Dokazi i odluke

**FCC-019 — Zapisi o događajima.** PCS MORA zadržati ili izvesti vremenski usklađen zapis o identitetu profila i konfiguracije, primljenom dopuštenju i ishodu provjere, prijelazima spremnosti, djelotvornom ograničenju, pogonskom načinu, radnjama naredbi, završnoj povratnoj informaciji, uzorcima brojila i kvaliteti podataka. Izvorni i izvedeni podaci MORAJU biti razlučivi. Neovisna ispitna mjerenja MORAJU se čuvati odvojeno od mjerenja koja prijavljuje regulacijski uređaj.

**FCC-020 — Obuhvat i nesigurnost.** Ocjenjivač MORA primijeniti pravila promatranja iz GP-FCC-02. Nedostajući, zastarjeli, neusklađeni ili nesigurni podaci NE SMIJU utvrditi usklađenost. Uočeno kršenje MORA ostati vidljivo čak i ako su drugi intervali neprovjereni. Usrednjavanje mjerenja NE SMIJE prikriti kršenja unutar prozora promatranja definiranog u profilu.

**FCC-021 — Cjelovitost i dostupnost dokaza.** Dokazi MORAJU biti povezani s točno ispitanom implementacijom, konfiguracijom, podražajem, instrumentom i vremenskom osnovom. Ocjenjivač MORA zabilježiti kontrolne sume i lanac skrbi izvezenih zapisa. Neuspjeh bilježenja MORA se deklarirati i NE SMIJE onemogućiti potrebnu provedbu. Gubitak potrebnih dokaza MORA se rješavati dogovorenom pogonskom politikom; kontrolna suma ne utvrđuje fizičku istinu.

**FCC-022 — Odvojeni ishodi.** Zapis o rezultatu MORA biti sukladan result.schema.json i razlikovati ishod ispitivanja, uočeni električni status, sposobnost, pogonski način i kvalitetu dokaza. Negativno ispitivanje može proći zato što je kvar ispravno odbijen ili obrađen, čak i kada je uočeni električni status NON_COMPLIANT. Nijedna tvrdnja o ispitivanju NE SMIJE se temeljiti na neizvedenom ili blokiranom ispitivanju.

## 9 Ocjenjivanje i životni ciklus

**FCC-023 — Opseg tvrdnje.** Dobavljač MORA deklarirati podržano izdanje i profil, ispitani sklop/programsku opremu/konfiguraciju, sučelje, granicu instalacije, isključenja i dokaze. Rezultat logičkog ispitivanja sukladnosti nije fizičko tipsko ocjenjivanje, prihvaćanje lokacije niti zakonom propisana potvrda. Tvrdnja MORA navesti koja je razina ocjenjivanja iz GP-FCC-02 dovršena.

**FCC-024 — Promjene.** Dobavljač i vlasnik lokacije MORAJU voditi klasifikaciju promjena: A, parametar unutar već ocijenjenog raspona uz dokumentiranu provjeru; B, promjena ponašanja/programske opreme koja zahtijeva regresiju i pogođena fizička ispitivanja; C, promjena lokacije ili resursa/topologije koja zahtijeva pregled instalacije i pogođena ispitivanja puštanja u pogon; D, promjena opsega ocjenjivanja koja zahtijeva odluku neovisnog tijela. Neklasificirane promjene MORAJU obustaviti fleksibilno omogućivanje ili pogođenu tvrdnju do pregleda. Operator i svaki certifikator zadržavaju vlastitu ovlast odobravanja promjena.

**FCC-025 — Operativna odgovornost.** Nositelj priključka MORA zadržati odgovornost za priključak i prihvaćeni pogonski plan lokacije. Dobavljač MORA osigurati dokumentirane postupke puštanja u pogon, periodične provjere, izvješćivanja o incidentima, podrške i oporavka konfiguracije. Mjerodavni operator i neovisno tijelo za ocjenjivanje MORAJU sami odrediti svoje prihvaćanje i priznavanje. Odobrenje lokacije izvan je ovlasti autora.

## 10 Primjena i proširenje

10.1 Implementacije mogu koristiti druge unutarnje prikaze i sučelja ako ostvaruju semantiku S1 i osiguravaju potrebne dokaze. S1 ne određuje komunikacijski protokol, razinu sigurnosne cjelovitosti, nazivne vrijednosti opreme niti znak certifikacije. Stvarni profil daljinskog vođenja i njegovo sigurnosno ocjenjivanje pripadaju postupku odobravanja lokacije. Za implementaciju kanonskih zapisa nije potrebna nikakva vlasnička usluga GridPass.

10.2 Budući profil za raspoređena višeintervalna dopuštenja, dvosmjernu snagu, ograničenja na više PoC-ova ili dinamično zamjensko stanje mora definirati vlastitu shemu, semantiku i ispitivanja. Ne smije se predstavljati kao S1 pod nepromijenjenom verzijom.

## 11 Izjava o sukladnosti

Implementacija MORA navesti koji su primjenjivi zahtjevi FCC ocijenjeni. Izjava o sukladnosti MORA navesti svaki zahtjev i rezultat njegova ispitivanja ili pregleda, uključujući isključenja i blokade, te utvrditi točan profil i granicu ocjenjivanja. Samo potpuno primjenjivo ocjenjivanje može poduprijeti tvrdnju o sukladnosti s tim opsegom. Javni nacrt, provjera sheme ili uspješan prolaz referentnog orakula NE SMIJU se opisivati kao potvrda proizvoda ili dopuštenje za priključenje.

## Informativna bibliografija

Ovi su izvori utjecali na razdvajanje zahtjeva, podatkovnih modela i provjere. Nisu preuzeti u cijelosti, a autorska prava ostaju njihovim vlasnicima. Ne tvrdi se sukladnost s EN točku po točku.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification i https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ i https://www.rfc-editor.org/info/rfc8174/
