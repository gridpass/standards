> Ovo je strojno potpomognut prijevod izdanja 0.2.1 specifikacije GP-FCC (engleski izvornik), koji još nije pregledao inženjer čiji je materinski jezik hrvatski; jedina mjerodavna verzija je engleski tekst, a ispravci su dobrodošli na https://github.com/gridpass/standards.

# Kontrolni popis za popunjavanje i prihvaćanje profila lokacije

Informativni obrazac za popunjavanje profila SITE. Sintetičke vrijednosti LAB ne smiju se kopirati u stvarnu instalaciju. Svaki unos mora imati referencu na izvor, reviziju, vlasnika i rezultat provjere. Privremena vrijednost ili procjena nije odobrena ovlast.

| Stavka | Potreban zapis | Vlasnik prihvaćanja |
|---|---|---|
| Granica priključka i prava | Jednopolna shema PoC-a, identifikator priključka, nositelj ugovora, operator, napon, najveće/zamjenske gornje granice, opseg i trajanje prava | Operator i nositelj priključka |
| Druga električna ograničenja | Primjenjiva ograničenja zaštite, struje, prividne snage, jalove snage, isporuke, faze i napajanja te ocjena međudjelovanja | Projektant električnih instalacija lokacije i operator |
| Ovlast i vrijeme | Odobreno preslikavanje daljinskog vođenja, opseg provjere podrijetla, postupak epohe/rednog broja pri puštanju u pogon, granica kvalitete UTC-a, starost ispravnosti i politika gubitka sata | Operator/vlasnik sučelja |
| Mjerenje | Neovisni referentni instrument, točnost/nesigurnost, omjeri strujnih/naponskih mjernih transformatora, vremensko usklađivanje, interval, latencija, obuhvat i politika kvalitete | Stručnjak za mjerenja / ocjenjivač |
| Ugovor o prijelazu | Dogovorena dopuštena ovojnica, apsolutni gornji prag, proračuni detekcije i punog odziva, referentni događaj i rampa oporavka | Operator i inženjer lokacije |
| Održivo zamjensko stanje | Stvarni teret koji se ne može smanjiti, iskoristivi spremnik/pričuve, ovlast nad resursima, održano trajanje, scenariji gubitka i održivo odredište | Pogon objekta i projektant električnih instalacija |
| Zaštita i vlasništvo | Potrebna neovisna funkcija, ovisnosti, odobrena završna radnja, vlasništvo nad regulacijom, prijenos i zaštite kritičnih tereta | Projektant električnih instalacija/zaštite lokacije |
| Upravljanje promjenama | Ocijenjene verzije, dopušteni rasponi parametara, promjene koje zahtijevaju regresiju ili ponovno ocjenjivanje, interval probnog ispitivanja, politika bilježenja | Dobavljač, operator i tijelo za ocjenjivanje |
| Ocjenjivanje | Ispitni plan, zapisi instrumenata, identitet ocjenjivača i opseg akreditacije/ovlaštenja prema potrebi, potpisi FAT i SAT | Neovisno tijelo za ocjenjivanje i operator |
| Vrijednost za kupca (zasebno) | Dogovoreni iskoristivi dodatni kapacitet po intervalima, prekidi, ograničenja, pričuve i trošak oporavka; osnovica i uvjeti komercijalnog prihvaćanja | Kupac i dobavljač |

Svaku stavku zabilježiti kao VERIFIED, OPEN, REJECTED ili NOT APPLICABLE uz obrazloženje. Potrebna polja profila SITE, odobreni sigurnosni i pogonski uvjeti te primjenjivi dokazi ocjenjivanja moraju biti provjereni prije terenskog omogućivanja. Shema profila i semantički validator ne provjeravaju pravnu ni inženjersku istinitost referenciranih dokumenata.
