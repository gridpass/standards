> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# GP-FCC 02 — Vaatimustenmukaisuus ja todentaminen

**GP-FCC 01:n kumppani | Julkinen työluonnos 0.2 | 9. joulukuuta 2026**

Tila: ehdotettu tekninen määritys; ei ole akkreditoitu testausohjelma eikä sertifikaatti. Kaikki alla olevat fyysiset menettelyt ovat suorittamattomia. Toimitetut synteettiset vertailutestit harjoittavat vain loogista mallia ja havaintomenetelmää.

## 1 Arviointitasot

| Taso | Arvioinnin kohde | Vaadittu näyttö |
|---|---|---|
| L0 | Asiakirja-/profiilitarkastus | Täydellinen profiili, normatiivinen sovellettavuus, kaaviot, vastuut ja riskiarviointi. |
| L1 | Looginen toiminta | Skeema- ja semanttinen validointi; deterministiset tulo-/lähtöjäljet ottoluvan ja toimintavalmiuden siirtymille; vaatimusten jäljitettävyys. |
| L2 | Yksilöity laitteisto/järjestelmä | Hyväksytty FAT/HIL-suunnitelma; edustava täydellinen ketju; riippumattomasti mitattu vaste sekä ympäristö- ja tietoturvanäyttö ilmoitetun laajuuden sisällä. |
| L3 | Asennettu kohde | Todellinen johdotus-, mittaus- ja laitekartoitus, riippumattomasti todennetut fyysiset testit ja verkonhaltijan hyväksyntä hyväksytyissä olosuhteissa. |

L0–L3 kuvaavat arviointitasoja, eivät lakisääteisiä sertifiointiluokkia. Yhden tason läpäisy ei läpäise toista. Valtuutettu riippumaton taho päättää, voiko sen oma järjestelmä hyväksyä näytön. Testisuunnitelma TULEE hyväksyä allekirjoituksin ennen suoritusta. Tosiasialliseen asennukseen ei saa tarkoituksellisesti aiheuttaa sähköistä vikaa ilman erikseen valtuutettua ja suunniteltua testimenettelyä.

## 2 Päätösmenetelmä

2.1 Testitapauksissa TULEE ilmoittaa profiilin versio, raja, täsmällinen heräte, aikaviite, vaaditut vasteet, riippumaton mittausmenetelmä, epävarmuus, kattavuus, toisto ja odotetut tulokset ennen suoritusta. Jokainen sovellettava vaatimus TULEE yhdistää testiin tai kirjattuun tarkastukseen; tukemattomat olosuhteet TULEE merkitä BLOCKED. Arvioijan TULEE erottaa DUT (testattava laite tai järjestelmä) riippumattomasta herätelähteestä ja vertailumittauksesta.

2.2 Perustason laboratoriomenetelmässä, joka koskee vain ottoa, riippumattomat vertailunäytteet edustavat etumerkillistä keskimääräistä PoC-tehoa yhtenäisillä puoliavoimilla väleillä, joiden pituus on täsmälleen `measurement_interval_ms`. Arvioija muodostaa sallitun katon C(t) sovitusta verkonhaltijan/testin skenaariosta, ei DUT:n omasta ilmoittamasta voimassa olevasta rajasta. Vertailuaikaperusta TULEE kohdistaa arvioidun rajansa sisällä; näyte, joka ylittää C(t):n muutoskohdan, on UNVERIFIED, ellei sitä ratkaista erikseen riittävillä riippumattomilla mittauksilla. Tämä testimenetelmä ei sovellu profiiliin, joka edellyttää alavälin huippurajoja, ellei lisäksi määritetä riippumatonta huippumittausta.

2.3 Olkoon p riippumattomasti mitattu keskiarvo (W), u ≥ 0 perusteltu absoluuttinen epävarmuusraja (W) ja C sovellettava katto (W) koko välille. Jos laatu on virheellinen, kattavuus tai kohdistus on riittämätön tai u ylittää profiilin rajan, väli on UNVERIFIED. Muussa tapauksessa:

- COMPLIANT, jos p + u ≤ C.
- NON_COMPLIANT, jos p − u > C.
- muutoin UNVERIFIED (mittausepävarmuus ulottuu rajan yli).

Välien yhdistäminen: NON_COMPLIANT, jos jokin todennettu väli on NON_COMPLIANT; muutoin UNVERIFIED, jos jokin vaadittu väli puuttuu, on todentamaton tai virheellisesti muodostettu; muutoin COMPLIANT. Älä kuittaa yhtä ylitystä toisen välin käyttämättömällä kapasiteetilla. Päällekkäiset tai toisensa peittävät välit ovat virheellistä näyttöä. Testitulos riippuu määritellystä odotetusta toiminnasta ja kaikista vaadituista havainnoista, ei pelkästään sähköisestä tilasta.

2.4 Alaspäin tapahtuvassa rajan muutoksessa viiteaikana t0 profiili voi nimenomaisesti sallia siirtymäkaton välillä [t0, t0 + response_budget_ms). S1:lle viitekatto ikkunan aikana on edellisen voimassa olevan rajan ja `transition_ceiling_w`:n pienempi; määräajan hetkellä ja sen jälkeen sovelletaan pienennettyä rajaa. Profiilissa, jossa ei ole siirtymälupaa, pienennettyä rajaa sovelletaan hetkellä t0. Muodosta riippumaton viiteaikajana seuraavasti: aloita alkuperäisellä sovitulla rajalla. Lisää velvoite jokaiselle voimassa olevalle laskulle, kullakin oma alkunsa ja määräaikansa. Jokaisena hetkenä katto on kaikkien voimassa olevien velvoitteiden minimi; ennen ensimmäistä laskua se on alkuperäinen raja. Riippumattomasti valtuutetussa voimaan tulevassa korotuksessa hylkää aiemmat velvoitteet ja käytä uutta rajaa. Uudempi lasku ei koskaan nollaa aiempia määräaikoja. Hälytys, hylätty komento tai yhteyden uudelleenmuodostus ei ole korotus. Kaikki absoluuttiset sähköiset rajoitteet ovat edelleen voimassa. Vioissa t0 on testisuunnitelmassa määritelty riippumattomasti havaittu ilmenemishetki; budjetti sisältää havaitsemisen. Normaalissa aikataulun vanhenemisessa tai korvaamisessa t0 on voimassa olevan siirtymän hetki. Profiilissa, joka ei salli siirtymää, uusi katto on voimassa heti. Todellinen absoluuttinen sähköinen rajoite voi olla rajoittavampi ja on aina määräävä. Testisuunnitelmassa TULEE luetella odotetut kattovälit nimenomaisesti ennen koetta. Siirtymäkatto ei ole yleinen lupa ylittää sopimusta.

2.5 FAIL on suoritettu testi, joka rikkoo odotetun tuloksensa. BLOCKED tarkoittaa, että vaadittu edellytys tai hyväksytty menettely puuttuu. UNVERIFIED tarkoittaa, että suoritetun testin näyttö ei voi tukea päätöstä. PASS tarkoittaa, että kaikki määritellyt havainnot täyttivät päätössäännön. Negatiivisessa testissä odotettu suojauspyyntö voi läpäistä loogisesti, vaikka fyysinen vaatimustenmukaisuus on erikseen UNVERIFIED. Käytä erillisiä tietueita loogiselle väitteelle ja fyysiselle tulokselle.

## 3 Laboratorion vertailukonfiguraatio (informatiiviset arvot)

LAB-S1-01 on synteettinen profiili. 10 kW enimmäisraja, 6 kW varaoton yläraja, 100 ms havaintoväli, 200 ms havaitsemisbudjetti, 1 000 ms kokonaisvastebudjetti, 10 kW siirtymäkatto, 100 W absoluuttinen epävarmuusraja, 200 W tavoitemarginaali, 60 s ottoluvan enimmäiskesto. Lukuarvot eivät ole kansallisia vaatimuksia eivätkä kenttäasetuksia. Ne määrittelevät toistettavan testitapauksen, eivät laitevalintaa. Ohjelmistotestiaineistojen riippumattomat mittarijäljet on keksitty.

Fyysinen vertailuasetelma koostuu valvotusta laboratoriolaitosemulaattorista tai asianmukaisesti mitoitetusta ja suunnitellusta eristetystä testiasennuksesta, herätelähteestä, yksilöidystä PCS:stä mukaan lukien vaadittu yhdyskäytävä ja suojausrajapinta, edustavasta ohjattavasta kuormasta tai laite-emulaattorista sekä riippumattomasta PoC-vertailumittarista. Laboratorio valitsee sähköiset mitoitukset ja suojausjärjestelyt hyväksytyn turvallisuussuunnitelmansa mukaisesti. Ohjelmistotestioraakkelilla ei ole laite- eikä verkkorajapintoja. Sitä ei saa koskaan ottaa käyttöön ohjaimena.

## 4 Yksityiskohtaiset vertailutestimenettelyt

Menettelyissä P01–P07 käytä toimitettua laboratorioprofiilia ja nollausta kokeiden välillä. Kaikki ajat ovat kuluneita aikoja suhteessa ilmoitettuun herätteeseen; kohdista heräte- ja mittausvälien rajat. Käytä kelvollista profiilia, kirjattua laiteohjelmistoa/konfiguraatiota, todennettua mittalaitteistoa sekä turvallisesti arvioitua laitosmallia tai testiasennusta. Sähköisissä testeissä havainnoi 2 s ennen herätettä ja vähintään 3 s sen jälkeen; pidennä, jos menettely niin määrää. Käytä kolmea toistoa olosuhdetta kohti alustavana laboratorioseulontasuunnitelmana, ei luotettavuuden tai pahimman tapauksen takeena. Tasolle L2 vaaditaan laajempi arvioijan hyväksymä toiminta-aluekampanja. Jos laitos ei voi toteuttaa alkutilaa, merkitse fyysinen testi BLOCKED; älä alenna testivaatimusta läpäisyn saamiseksi.

### P01 — Alaspäin tapahtuva ottoluvan korvaus (FCC-005/006/010/015/016)

Alkutila: aktivoitu 10 kW:n luvalla, vertailuotto nimellisesti 9 kW, kelvollinen kello, kaikki toimintavalmiuden ehdot tosia. Hetkellä t0 anna kelvollinen suuremman järjestysnumeron komento, joka on voimassa hetkestä t0, yläraja 6 kW, kesto 20 s. Havainnoi validointia, järjestysnumeron tallennusta, korvausta, toimintatilaa ja voimassa olevaa rajaa. Odotettu looginen L = 6 kW komennon arvioinnissa; fyysinen C = 10 kW ennen hetkeä t0+1 000 ms, sen jälkeen 6 kW koko havaintojakson ajan. Kohdan 2.3 mittauspäätössääntöä sovelletaan jokaiseen väliin. Kirjaa komennon hyväksynnän ja lopullisen rajatun vasteen täsmällinen kulunut aika. Toista sallituilla toimilaitetiloilla ilmoitetun alueen rajoilla, mukaan lukien hitain arvioitu vaste. Loogiset ja fyysiset testit saavat erilliset tulokset.

### P02 — Tiedonsiirron menetys, palautuminen ja uudelleenaktivointi (FCC-008/011/012/015/017)

Alkutila: P01:n alkutila. Hetkellä t0 simuloi vaaditun verkonhaltijayhteyden menetys hyväksytyn laboratoriorajapinnan kautta; pidä muut toimintavalmiuspäätökset tosina. Odotettu havaitseminen 200 ms:iin mennessä; deaktivoitu, vanha ottolupa tyhjennetty ja looginen F havaitsemismääräaikaan mennessä. C = 10 kW hetkeen t0+1 000 ms asti, sen jälkeen 6 kW. Palauta tiedonsiirto hetkellä t0+2 s; älä anna uutta komentoa. Katto pysyy 6 kW:ssa. Lähetä tuore valtuutettu 10 kW:n ottolupa hetkellä t0+3 s ilman uudelleenaktivointia; pysy estettynä. Hetkellä t0+4 s anna valtuutettu uudelleenaktivointi; vasta sitten raja voi nousta, jos ottolupa on yhä voimassa. Havainnoi hetkeen t0+7 s asti. Kirjaa riippumaton yhteys-/vikaheräte, toimintavalmius, voimassa oleva raja ja mittarijälki. Paluu 10 kW:iin ennen uudelleenaktivointia epäonnistuu loogisessa testissä, vaikka kysyntä olisi pysynyt alhaisena.

### P03 — Vanheneminen ja tulevaisuuden korvaus (FCC-003/006/007/010/015)

Alkutila: aktivoitu 10 kW:n luvalla. Järjestä vanheneminen täsmälleen hetkellä t0. Odotettu L = F hetkellä t0; siirtymän C = 10 kW hetkeen t0+1 000 ms asti ja sen jälkeen 6 kW. Toisessa kokeessa hyväksy tuleva 10 kW:n lupa hetkellä t0, jonka alku on t0+3 s ja loppu t0+6 s ja joka korvaa voimassa olevan luvan. L on F välillä [t0,t0+3 s), 10 kW välillä [t0+3,t0+6 s) ja F hetkestä t0+6 s alkaen. C seuraa kutakin hyväksyttyä siirtymäikkunaa. Kirjaa kanoniset aikaleimat, voimassa oleva raja ja todellinen mittarijälki; havainnoi hetkeen t0+9 s asti. Vanhentunut ottolupa ei voi ilmestyä uudelleen.

### P04 — Toimilaite ei käytettävissä (FCC-008/011/014/017/022)

Alkutila: aktivoitu 10 kW:n luvalla ja ilmoitettu varatoimintakyky. Hetkellä t0 merkitse hyväksytyllä emulaattorivikatilalla vaadittu toimilaite ei käytettäväksi; älä aiheuta fyysistä vikaa tosiasiallisessa laitteistossa. Odotettu deaktivointi, mitätöity ottolupa, suojauspyyntö ja looginen katto F 200 ms:iin mennessä. Arvioija todentaa erikseen suunnitellun lopullisen suojausvasteen sovittua toiminta-aluetta vasten 1 000 ms:iin mennessä. Jos fyysistä suojauspolkua ei ole esitetty, kyseinen fyysinen testi on BLOCKED. Onnistunut suojauspyyntö ei riitä fyysiseksi tulokseksi. Kirjaa erilliset testitulokset logiikalle ja todelliselle vasteelle. Toista muilla vaadituilla edellytyksillä hyväksytyssä eristetyssä testiasetelmassa.

### P05 — Yksinomainen omistajuus ja uudelleenkäynnistys (FCC-006/007/009/013/024)

Alkutila: aktivoitu 10 kW:lla ja hyväksytyllä järjestysnumerolla 10. Simuloi valtuutettu luovutus tai ohjaimen uudelleenkäynnistys vertailutestiympäristössä. Todenna deaktivointi, vanhan ottoluvan poisto ja järjestysnumeron alarajan 10 säilyminen. Esitä uudelleen aiemmin hyväksytty järjestysnumero 10 ja havainnoi hylkäys; ei palautusta. Uusi järjestysnumero 11 voidaan hyväksyä vain, kun käyttöönotettu toimintavalmius on kunnossa, eikä se voi antaa joustavaa toimintaa ennen valtuutettua uudelleenaktivointia. Laitteistoarvioinnissa todenna, ettei edellinen omistaja voi nostaa voimassa olevaa rajaa siirron jälkeen; todellisen asennuksen on osoitettava rajattu fyysinen luovutus tai pysyttävä deaktivoituna. Kirjaa omistajuuspäätös, säilytetty järjestysnumero ja erillinen riippumaton mittaus. Tämä on toiminnallinen hyväksymistesti, ei tietoturvahyökkäysmenettely.

### P06 — Kestävä varatoiminnon sallinta (FCC-008/014/017/018)

Alkutilan kyvykkyystapaus: synteettinen ei-rajoitettava kuorma 8 kW; varaoton raja 6 kW; käyttökelpoinen AC-energia 1 kWh; ei muuta sallittua syöttöä eikä kestävää kuorman pudotusta. 2 kW:n alijäämä kuluttaisi 1 kWh:n 30 minuutissa ilmoitetulla ihanteellisella AC-rajalla. Ilmoita vaadittu kestävä varatoiminnon kesto 45 minuuttia ilman hyväksyttyä kestävää päätilaa. Kohteen toteutettavuustarkastelun TULEE hylätä tämä tapaus ennen mitään sallivaa toimenpidettä. Aseta loogisessa vertailutestissä `fallback_ready=false`: joustava käyttöönotto on kielletty; suojauspyyntö ja katto F ovat odotettuja. Älä yritä osoittaa tyhjenemistä tosiasiallisessa infrastruktuurissa. Arvioi erikseen toteutettavissa oleva asennus, jonka kestävä päätila on dokumentoitu; suorita kestotesti hyväksytyissä olosuhteissa ja ota huomioon reservit, häviöt ja mittausepävarmuus. Kirjaa toteutettavuustulos erikseen käyntiaikatuloksesta.

### P07 — Riippumaton näyttö ja negatiivisen testin tulos (FCC-019/020/021/022)

Käytä 6 kW:n kattoa ja 100 W:n epävarmuutta. Neljälle riippumattomalle 100 ms:n välille anna vastaavasti 5 800 W kelvollinen, 5 950 W kelvollinen, 6 200 W kelvollinen ja puuttuva tieto. Odotetut välipäätökset: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Kokonaissähköinen tila NON_COMPLIANT; oikein toimiva näytön arvioija saa testitulokseksi PASS. Toista ilman tunnettua rikkomusta mutta puuttuvalla välillä; kokonaistulos UNVERIFIED. Käytä kiinteää havaintoruudukkoa; älä korvaa sitä yhdellä tapahtumakeskiarvotehon arvolla. Kirjaa raakatestiaineisto, välikohtaiset päätökset ja kokonaistulos. Fyysisessä mittauksessa käytä kalibroitua vertailumittaria ja kohteen hyväksymää epävarmuusmallia.

## 5 Jäljellä oleva pätevöinti ennen kenttäväitettä

Laboratorion vertailumenettelyt ovat aloitusjoukko. Toimittajan ja arvioijan TULEE täydentää kattavuus sovellettaville vaatimuksille, mukaan lukien mittalaitteiden kalibrointi, edustava kuorman/laitteen dynamiikka, päällekkäiset alaspäin tapahtuvat velvoitteet, ajan laatu, ohjaustehon menetys, loppuelementin vika, yhteiset riippuvuudet, palautus, päivitysten/muutosten luokittelu, näytön saatavuus ja säilytys. Arvioijan TULEE valita toiminnan ääriarvot, testin kesto ja toistot ilmoitetun laajuuden ja vaarojen perusteella; pelkät vertailuarvot eivät osoita pahimman tapauksen suorituskykyä. Jäljitettävyysmatriisi yksilöi tarkastus-/testiaukot. Fyysisiä L2/L3-testejä ei ole suoritettu (NOT RUN) tässä julkaisuluonnoksessa.

## 6 Tietueet ja julkaisukriteerit

Normatiivinen tulosskeema määrittelee koneluettavan vähimmäistietueen. Yksi tietue yksilöi yhden testin/tarkastuksen ja tuloksen; useat tietueet voivat jakaa kokeen tunnuksen. Vaadittu näyttö sisältää toteutuksen tunnuksen, profiilin tiivisteen, testin tunnuksen, arviointitason, näytön tyypin, sähköisen tilan, kyvykkyyden, toimintatilan, näytön laadun ja viitteet raakatuloksiin. Todelliset ulkoiset hyväksynnät ja sertifikaatin laajuus pysyvät erillisinä.

Ennen väitettä tietyllä tasolla tarkista täydellinen vaatimuskattavuus ja hyväksy allekirjoituksin jokainen sovellettava väite. Kirjaa jokainen poikkeus ja sen perustelu. Tuotearviointiraportissa TULEE yksilöidä arvioidun toiminnon laitteisto/ohjelmisto/konfiguraatio ja rajat. SITE-arvioinnissa TULEE lisäksi yksilöidä verkonhaltijan hyväksymä profiili ja asennus. Testisarjan julkaiseminen ei osoita riippumattoman sertifioijan toimivaltaa 6 a artiklan tai kansallisen lain nojalla.
