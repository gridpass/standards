> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (joustavan liitynnän ohjaus)

**Toiminnallinen määritys ja vaatimustenmukaisuusmääritys | Julkinen työluonnos 0.2 | 9. joulukuuta 2026**

Tila: ehdotettu GridPassin tekninen määritys. Ei ole EN-standardi, kansallinen verkkosäännöstö, tunnustettu sertifiointijärjestelmä, asennuksen hyväksyntä eikä vaatimustenmukaisuusvakuutus. Tämä asiakirja ei sertifioi mitään laitetta. Julkaistu julkiseen tekniseen arviointiin. Ulkopuolinen arviointi on edelleen avoinna. Normatiivinen teksti on luvuissa 1–11 ja luvussa 2 luetelluissa skeemoissa; tausta ja esimerkit ovat informatiivisia, ellei toisin nimenomaisesti ilmoiteta.

## 1 Soveltamisala

1.1 Tämä määritys määrittelee asiakaspuolen tehonohjausjärjestelmän (power control system, PCS) havaittavan toiminnan, kun järjestelmä valvoo joustavia pätötehon ottorajoja yhdessä ilmoitetussa liitäntäpisteessä (point of connection, PoC). Se määrittelee yhteisen ohjaussopimuksen, kohdeprofiilin tietomallin ja vaatimustenmukaisuusnäytön menetelmän. PCS voi käyttää erilaisia paikallisia ohjaimia, kuormanohjauksia tai varastoja, edellyttäen että arvioitu järjestelmä tuottaa vaaditun toiminnan.

1.2 Ensimmäinen profiili, **S1**, tukee kiinteää varaoton ylärajaa ja yhtä määräaikaista, verkonhaltijan valtuuttamaa ottolupaa. Tällä profiililla ohjataan vain positiivista nettopätötehon ottoa. Uusi hyväksytty ottolupa korvaa edellisen ottoluvan atomisesti. Monimutkaisempia aikataulutuksia voidaan toteuttaa tulevalla profiililla; tämä versio ei väitä yhteentoimivuutta minkään tietyn tiedonsiirtoprotokollan kanssa.

1.3 S1:tä EI SAA käyttää ainoana ohjaustoimintona, kun liitäntä edellyttää syötön rajoittamista, vaihevirran tai näennäistehon rajoittamista, jännitteen tai loistehon säätöä, useita toisistaan riippumatta rajoitettuja syöttöjä tai ilmoitetun varaoton ylärajan alapuolisia hätärajoja. Tällaiset rajoitteet TULEE kattaa erikseen hyväksytyillä toiminnoilla, ja niiden yhteisvaikutus TULEE arvioida asennuksessa. Riippumattomat sähkö- ja henkilösuojaukset ovat protokollan ulkopuolella ja pysyvät voimassa. Tämä asiakirja ei jaa kapasiteettia, määrittele markkinaselvitystä eikä valtuuta käyttöä tosiasiallisessa verkossa.

## 2 Normatiiviset asiakirjat ja kieli

2.1 Seuraavat tiedostot kuuluvat tähän painokseen: GP-FCC-01.md (toiminnallinen toiminta); GP-FCC-02.md (testi- ja arviointimenetelmä); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Vertailuprofiili, testivektorit ja offline-testioraakkeli ovat selittäviä toteutusapuvälineitä, eivät normatiivinen ohjaimen toteutus. Jos apuvälineet ovat ristiriidassa normatiivisten lausekkeiden tai skeemojen kanssa, ristiriidasta on ilmoitettava; mikään vaatimustenmukaisuusväite ei saa perustua ristiriitaiseen osaan ennen kuin ristiriita on ratkaistu. Jos teksti ja normatiivinen skeema ovat ristiriidassa, kyseessä oleva väite on estetty (blocked) toimituksellisen korjauksen tekemiseen asti.

2.2 TULEE (SHALL) tarkoittaa pakollista; EI SAA (SHALL NOT) tarkoittaa kiellettyä; PITÄISI (SHOULD) tarkoittaa suositeltua, ja poikkeamiselle on kirjattava syy; SAA (MAY) tarkoittaa sallittua. Näillä sanoilla on normatiivinen vaikutus vain isoin kirjaimin kirjoitettuina. Numeroidut vaatimustunnukset yksilöivät testattavissa olevat väitteet. Vaatimustenmukaisuus todetaan täsmälleen tätä painosta ja nimettyä profiilia vastaan, ei versioimatonta asiakirjaa eikä tuotemerkkiä vastaan.

2.3 Informatiivisen lähdeluettelon ulkoiset viitteet ohjaavat käyttöönottoa. Sovellettava laki, verkonhaltijan liittymisasiakirjat ja niiden sitovat turvallisuusvaatimukset ovat etusijalla. Yhteensopimattomuuden TULEE estää S1-asennusta koskeva väite, kunnes se on ratkaistu; verkonhaltijan profiili ei voi huomaamatta ohittaa invarianttia.

## 3 Termit ja suureet

| Termi | Määritelmä |
|---|---|
| PoC | Kohdeprofiilissa yksilöity yksittäinen sähköinen raja, joka sisältää mittarin ja kaikki sen arvioidun mittauskattavuuden sisällä olevat johtimet. |
| Ottoteho P | Etumerkillinen pätöteho liitäntäpisteessä, positiivinen asiakkaan kohteeseen päin; negatiivinen tarkoittaa syöttöä. Yksikkö: kokonaisluku W komennoissa. |
| F | Sovittu varaoton yläraja watteina. Tämä raja ei ole lupaus sähkön toimituksesta eikä lupa käyttää muuta sähkölaitteistoa. |
| M | Sopimuksen mukainen oton enimmäisyläraja watteina S1:n sisällä; F ≤ M. |
| Ottolupa | Validoitu verkonhaltijalta peräisin oleva yläraja ja puoliavoin UTC-voimassaoloväli [from, until). |
| Voimassa oleva raja L | Looginen oton yläraja, joka lasketaan hyväksytystä ottoluvasta, toimintavalmiudesta ja toimintatilasta. |
| Ohjaustavoite | Sisäinen toimilaitteen ohjaustavoite. Se voi olla rajoittavampi kuin L epävarmuuden ja dynamiikan huomioon ottamiseksi. |
| Siirtymäjakso | Nimenomaisesti hyväksytty, rajattu ajanjakso pienennetyn rajan saavuttamiseksi; se ei koskaan valtuuta ylitystä erikseen sovellettavan absoluuttisen rajan yli. |
| Suojauspyyntö | Pyyntö erikseen arvioidulle suojaustoiminnolle. Se ei ole näyttöä siitä, että sähköinen erotus tai rajattu ottotila olisi toteutunut. |
| Toimintavalmius | Todennettu konfiguraatio, mittaukset, laitteiden kyvykkyys, varatoiminnon kyvykkyys, ohjauksen omistajuus, suojatoiminnon saatavuus ja vaaditut valtuutustulot. |
| Testitulos | PASS, FAIL, BLOCKED tai UNVERIFIED nimetylle väitteelle ilmoitetuissa testiolosuhteissa. |
| Sähköinen tila | COMPLIANT, NON_COMPLIANT tai UNVERIFIED riippumattomasti määriteltyyn sähköiseen toiminta-alueeseen nähden. Ei ole sama kuin testitulos. |

## 4 Järjestelmän raja ja kohdeprofiili

**FCC-001 — Rajaus.** Toimittajan TULEE yksilöidä PCS, yhdyskäytävä, mitattu PoC, loppuohjauselimet, suojausrajapinnat, laiteohjelmisto, konfiguraatio ja ulkoiset riippuvuudet. Kohdeprofiilissa TULEE yksilöidä liitynnän haltija, verkonhaltija ja sitova liittymisasiakirja. Toimittajan TULEE ilmoittaa erikseen arvioidut toiminnot, joita kohta 1.3 edellyttää.

**FCC-002 — Profiilin validointi.** Profiilin TULEE vastata profiiliskeemaa ja kohdan 4.1 semanttisia sääntöjä. Pakollisia kenttiä EI SAA päätellä puuttuvista tiedoista. Laboratorioprofiili TULEE merkitä LAB:ksi; sitä EI SAA käyttää asennetun liitynnän valtuuttamiseen. Käyttöprofiili TULEE merkitä SITE:ksi, ja siihen TULEE sisältyä yksilöidyt hyväksyntätiedot. Pelkkä hyväksyntäviitteen merkkijono ei osoita hyväksyntää.

**FCC-003 — Yksiköt ja raja.** PCS:n TULEE tulkita rajat ei-negatiivisina kokonaislukuwatteina nimetyssä PoC:ssa positiivisella ottoetumerkillä. Yhdyskäytävän TULEE muuntaa muut yksiköt tarkasti tai hylätä esittämiskelvoton tai moniselitteinen arvo. MVA:ta, virtaa ja pätötehoa EI SAA käsitellä keskenään vaihdettavina. Kaikkien komentojen aikakenttien TULEE olla kokonaislukuja UTC Unix -millisekunteina; väli sisältää alkunsa ja jättää loppunsa pois. Kestoajastimien TULEE käyttää monotonista aikaperustaa.

4.1 Seuraavat semanttiset tarkistukset täydentävät JSON-skeemaa. `fallback_w` TULEE olla ≤ `max_import_w`. `margin_w` TULEE olla ≤ `fallback_w`. Ilmoitetun enimmäisepävarmuuden TULEE olla ≤ `margin_w`. Mittausvälin TULEE olla ≤ havaitsemis- ja vastebudjetit. Arviointijakson sekä mittauksen ja verkonhaltijayhteyden kunnon enimmäisikien TULEE olla ≤ havaitsemisbudjetti. Kellovirheen ja aikakohdistusvirheen enimmäisarvon TULEE olla pienempi kuin mittausväli; arvioijan TULEE ottaa ne huomioon ratkaistessaan rajahetkien näytteitä. Havaitsemisbudjetin TULEE olla ≤ kokonaisvastebudjetti. Siirtymän absoluuttisen katon TULEE olla ≤ `max_import_w` ja ≥ `fallback_w`. Valtuuttavan tahon tunnisteen ja aikakauden (epoch) TULEE vastata käyttöönotettua profiilia. SITE-profiilissa TULEE määrittää asiakirjaviitteet sallitulle siirtymälle, mittausmenetelmälle, varatoiminnon toteutettavuudelle, suojauksen koordinaatiolle ja riippumattoman arvioinnin laajuudelle. Jos jokin näistä ehdoista on ratkaisematta, joustavan toiminnan TULEE pysyä estettynä.

4.2 Profiilit määrittävät arvot tietylle testille tai kohteelle. S1:lle ei ole yleisiä vasteaika- tai ylitysrajoja. Toimitetut LAB-S1-01-arvot ovat synteettisiä, eikä niitä SAA käsitellä verkkosäännöstön vaatimuksina.

## 5 Verkonhaltijan ottolupasopimus

**FCC-004 — Valtuutus.** PCS:n TULEE hyväksyä ottolupa vain profiilissaan käyttöönotetun valtuutuksen ja liitäntäkohdistuksen kautta. Siirtosovittimen TULEE antaa itsenäisesti perusteltu alkuperän validointitulos. JSON-kentät ovat tunnisteita, eivät todennusta. Toimittajan TULEE dokumentoida luottamuksen muodostaminen, tietoturvan elinkaari, kellon laatu ja katkoksen havaitseminen varsinaiselle rajapinnalle.

**FCC-005 — Kelvollinen komento.** Kanonisen komennon TULEE täyttää command.schema.json; vastata profiilin liitäntää, valtuutusta ja aikakautta; sisältää järjestysnumero, joka on suurempi kuin säilytetty hyväksytty enimmäisarvo; täyttää ehto from < until; täyttää ehto until > nykyinen UTC; olla kestoltaan ≤ `max_allowance_ms`; ja täyttää ehto F ≤ yläraja ≤ M. PCS:n TULEE hylätä komento, joka ei läpäise jotakin tarkistusta, ja kirjata syy. Mikään virheellinen komento EI SAA höllentää voimassa olevaa rajaa. Profiilin tai valtuutuksen aikakauden muutoksessa TULEE käyttää erikseen valtuutettua käyttöönottomenettelyä, kun joustava toiminta on estetty; komento ei voi pyytää aikakauden nollausta.

**FCC-006 — Atominen korvaus.** Hyväksynnässä TULEE tallentaa järjestysnumeron enimmäisarvo pysyvästi ennen komennon joustavaa käyttöä. Hyväksynnän TULEE korvata koko edellinen ottolupa; yhdistämistä, jonotusta tai epäsuoraa jatkumista ei ole. Tulevaisuudessa alkava komento poistaa edellisen joustavan luvan välittömästi; kohde käyttää rajaa F, kunnes uusi väli alkaa. Antajien TULEE ottaa tämä korvaussääntö huomioon. Hylkäyksen TULEE jättää edellinen hyväksytty ottolupa muuttumattomaksi sen oman vanhenemisen ja vikasääntöjen mukaisesti.

**FCC-007 — Aikavoimassaolo.** Kelvollisen välin täsmällisellä alkuhetkellä ottolupa tulee kelpoiseksi; täsmällisellä loppuhetkellä se lakkaa olemasta kelpoinen. Puuttuva, virheellinen, vanhentunut tai vielä aktivoitumaton lupa EI SAA merkitä pääsyä rajaan M. PCS:n TULEE estää joustava käyttö, kun kellon laatu on virheellinen, eikä se SAA palauttaa korvattua lupaa ajan korjauksen jälkeen. Uudelleenkäynnistyksen TULEE säilyttää hyväksytty järjestysnumeron alaraja mutta mitätöidä vanha ottolupa ja edellyttää uusi komento ja uudelleenaktivointi. Jos järjestysnumeron alarajaa ei voida määrittää, PCS:n TULEE estää joustava käyttö, kunnes uusi valtuutettu käyttöönottomenettely on suoritettu.

## 6 Toiminta

**FCC-008 — Toimintavalmius.** PCS:n TULEE valvoa ja tuoda näkyviin seuraavat totuusarvopäätökset: käyttöönotettu profiili ja pysyvä järjestysnumerotila kelvollinen; verkonhaltijayhteys kunnossa; kello kunnossa; PoC-mittaus kunnossa; toimilaitteiden saatavuus riittävä; riippumaton suojatoiminto valmis, kun sitä vaaditaan; yksinomainen ohjauksen omistajuus kelvollinen; kestävä varatoiminto toteutettavissa. Jokaisella päätöksellä TULEE olla dokumentoitu lähde ja voimassaoloaika. Puuttuva, vanhentunut tai epävarma vaadittu päätös TULEE käsitellä epätotena. Vaadittujen mittaus- ja verkonhaltijayhteyden kuntopäivitysten TULEE tapahtua profiilin ikärajojen sisällä. PCS:n TULEE arvioida vaadittu toimintavalmius ja voimassa oleva raja vähintään kerran kunkin ilmoitetun arviointijakson aikana, mukaan lukien ilmoitetulla aikataulun rajahetkellä sen ajoitustoleranssin sisällä. Kellon ja mittausajan tarkkuus on arvioitava ilmoitettuja rajoja vasten. Vaadittua suojatoimintoa ei tehdä riippumattomaksi pelkästään ajamalla toista prosessia.

**FCC-009 — Käynnistys ja aktivointi.** Käynnistyksen ja uudelleenkäynnistyksen TULEE alkaa deaktivoituna ilman voimassa olevaa ottolupaa. Nimenomainen paikallinen valtuutettu uudelleenaktivointi TULEE hyväksyä vain, jos kaikki vaaditut toimintavalmiuspäätökset ovat tosia ja kelvollinen, voimassa oleva ottolupa on hyväksytty käynnistyksen tai viimeisen vian jälkeen. Uudelleenaktivointi EI SAA sellaisenaan suurentaa rajaa. Hylätty uudelleenaktivointi EI SAA muuttaa olemassa olevaa aktivointitilaa. PCS:n TULEE toteuttaa vain taulukon 1 tila- ja rajayhdistelmät.

**FCC-010 — Rajan valinta.** Kun kaikki toimintavalmiuspäätökset ovat tosia ja PCS on aktivoitu, L:n TULEE olla yhtä suuri kuin voimassaolovälillä oleva nykyinen ottoluvan yläraja; muuten L:n TULEE olla yhtä suuri kuin F. Jos suojauspyyntö vaaditaan, looginen katto pysyy F:nä, mutta tämä tuloste ei osoita sähköistä tilaa. PCS:n TULEE estää optimointi-, valvonta- tai laitepyyntöä kasvattamasta L:ää. Sisäisen tavoitteen TULEE ottaa huomioon määritetty marginaali ja ilmoitetut toimintarajoitteet; tavoite ei ole todiste vaatimustenmukaisuudesta.

**FCC-011 — Vikojen käsittely.** Minkä tahansa vaaditun toimintavalmiuspäätöksen menetys TULEE deaktivoida PCS ja mitätöidä nykyinen ottolupa ennen kuin se voi antaa lisää joustavia oikeuksia. PCS:n TULEE pyytää erikseen arvioitua suojausvastetta, jos konfiguraation/järjestysnumeron kelvollisuus, mittaus, toimilaitteiden kyvykkyys, suojatoiminto, ohjauksen omistajuus tai kestävä varatoiminto ei ole käytettävissä. Kun vain yhteyden tai kellon toimintavalmius on epätosi ja kaikki varatoiminnon edellytykset täyttyvät, PCS:n TULEE pyytää varatoiminnon mukaista rajoitusta. Menetyksen havaitsemisen TULEE täyttää profiilin havaitsemisbudjetti. Riippumattoman fyysisen vasteen TULEE täyttää koko vastebudjetti mitattuna testissä määritellystä vian ilmenemishetkestä, ei pelkästään ohjaimen hälytyksestä.

**FCC-012 — Palautuminen.** Tiedonsiirron, aikasynkronoinnin tai muun edellytyksen palautuminen EI SAA palauttaa mitätöityä ottolupaa eikä aktivoida järjestelmää automaattisesti. PCS:n TULEE edellyttää uusi kelvollinen komento ja nimenomainen valtuutettu uudelleenaktivointi toimintavalmiuden palattua. Järjestysnumeron enimmäisarvon TULEE säilyä vian yli. PCS:n TULEE hylätä komennot niin kauan kuin jokin toimintavalmiuspäätös on epätosi. Ottoluvan normaali vanheneminen ilman vikaa ei deaktivoi PCS:ää; myöhemmät hyväksytyt kelvolliset ottoluvat voivat tulla kelpoisiksi sen pysyessä aktivoituna.

**FCC-013 — Omistajuus ja luovutus.** Arvioidun asennuksen TULEE varmistaa, että vain valtuutettu ohjauspolku voi antaa tai säilyttää joustavan toiminnan. Ohjauksen siirto, suunniteltu huolto ja sammutus TULEE deaktivoida tai siirtää todennetulle rajatulle valvontapolulle ennen valtuuden luovuttamista; vastaanottaja ja sen voimassa oleva raja TULEE todentaa. Edellisen omistajan viivästyneet toimet EI SAA kasvattaa hyväksyttyä rajaa. Asennuksen TULEE arvioida yhteiset riippuvuudet ja loppuelementin todellinen vaste.

**Taulukko 1 — Järjestetty tilanvalinta kullakin arvioinnilla.** Arvioi ylhäältä alas. Rajoittavampi suojaustoiminto pysyy määräävänä näistä tiloista riippumatta. Kiinteä F on looginen katto, vaikka fyysinen valvonta ei olisi käytettävissä.

| Ehto | Tila | L | Aktivoitu / ottolupa |
|---|---|---|---|
| Konfiguraation/järjestysnumeron, mittauksen, toimilaitteen, suojatoiminnon, omistajuuden tai varatoiminnon valmius epätosi | PROTECTIVE_REQUESTED | F | Epätosi / tyhjennetty |
| Muutoin yhteys tai kello epätosi | FALLBACK | F | Epätosi / tyhjennetty |
| Kaikki valmiina; ei aktivoitu | INHIBITED | F | Epätosi / säilytetään vain, jos juuri hyväksytty |
| Kaikki valmiina; aktivoitu; ottolupa voimassa | ENFORCING | Ottoluvan yläraja | Tosi / säilytetty |
| Kaikki valmiina; aktivoitu; ei voimassa olevaa ottolupaa | FALLBACK | F | Tosi / säilytetty vanhenemiseen asti |

6.1 Yksittäisellä arviointihetkellä sovelletaan ensin uudelleenkäynnistystä; sitten toimintavalmiutta ja vanhenemista; sitten komennon validointia ja atomista korvausta; sitten valtuutettua uudelleenaktivointia; sitten tilan ja L:n valintaa. Tuolla hetkellä ilmenevä vika on etusijalla komentoon tai uudelleenaktivointiin nähden. Toimintavalmius arvioidaan ennen minkään fyysisen joustavan kuorman sallimista. Looginen vertailumalli käyttää validoituja toimintavalmiuspäätöksiä ja synteettisiä aikaleimoja; se ei toteuta todellista yhdyskäytävää, vartiopiiriä (watchdog) eikä suojaustoimilaitetta.

## 7 Fyysinen suorituskyky ja kestävä sallinta

**FCC-014 — Sallintatapaus.** Ennen joustavan toiminnan sallimista asennuksen TULEE osoittaa toteutettavissa oleva rajattu vaste sovitulle kestolle ja pahimmille arvioiduille olosuhteille käyttäen todellisia ohjattavia laitteita, käyttökelpoista energiaa, tehoa, vastetta ja reservejä. Varatoimintatapauksessa TULEE yksilöidä kestävä lopputila rajallisen varaston tyhjennyttyä. Tuntematon tai riittämätön kyvykkyys TULEE estää joustavan toiminnan. Pelkkä nimellisteho tai optimointiennuste EI SAA lukeutua kyvykkyyden näytöksi.

**FCC-015 — Mitattu vaste.** PCS:n ja sen arvioitujen ulkoisten toimintojen TULEE saavuttaa riippumattomasti määritetty sähköinen toiminta-alue asiakirjassa GP-FCC-02. Täysi vasteaika sisältää vian havaitsemisen, tiedonsiirron, ohjauksen, toimilaitteen liikkeen ja asettumisen. Profiilissa TULEE määritellä tapahtumaviite, havaitsemisbudjetti, täydellinen vastebudjetti ja sallittu siirtymäalue. Jokainen alaspäin tapahtuva rajan muutos TULEE käsitellä erikseen; myöhempi alaspäin tapahtuva muutos EI SAA pidentää aiemman vasteen määräaikaa. Valtuutettu korotus voi korvata vain sovellettavan aiemman velvoitteen, kun uusi lupa todella tulee voimaan. Jos siirtymälupaa ei ole nimenomaisesti hyväksytty (`transition_allowed=false`), sitä ei päätellä.

**FCC-016 — Mittauksen varmistus.** Kohteen TULEE tarjota riippumaton vertailumittaus todentamista varten PoC:ssa. Mittauskattavuus, etumerkki, virta- ja jännitemuuntajien suhteet, epävarmuus, aikakohdistus, väli, laatu ja puuttuvan tiedon käsittely TULEE todentaa. Kuittaus, pyydetty laitteen teho ja laskettu akun teho EI SAA korvata mitattua PoC:n ottoa. Mittarin ei ole oletettava olevan tarkka pelkästään siksi, että kaksi ohjelmistoprosessia ovat yhtä mieltä.

**FCC-017 — Lopullinen toimenpide.** Asennuksen TULEE todentaa täydellinen rajattu vaste, mukaan lukien osittainen tai epäonnistunut toimilaitteen käyttö, ohjaimen suorituksen tai ohjausjännitteen menetys, vaaditun mittauksen menetys ja olennaiset yhteiset riippuvuudet. Suojauspyyntöä tai hälytystä EI SAA käsitellä saavutettuna sähköisenä vaatimustenmukaisuutena. Suojaussuunnittelun TULEE kunnioittaa sovellettavia henkilöturvallisuus-, sähkösuojaus- ja kriittisen kuorman vaatimuksia. Jos niitä ei voida sovittaa yhteen, asennus ei kelpaa tälle profiilille.

**FCC-018 — Palautus ja palvelun laatu.** PCS:n TULEE noudattaa voimassa olevaa rajaa palautuksen ja uudelleenlatauksen aikana. Profiilissa TULEE ilmoittaa sallittu palautusnopeus ja erikseen arvioitu palautuskäytäntö. Sisäisen tehotavoitteen komennettu kasvu EI SAA ylittää profiilin palautusramppia; kohteen, jolla on erilainen vaadittu palautustapa, on dokumentoitava hyväksytty vuorovaikutus ja pysyttävä tämän rajan sisällä. Asennuksen TULEE kirjata käyttökelpoinen lisäkapasiteetti, rajoituksen kesto, käytettävyys, energiareservi ja asiakkaan keskeytykset erikseen sähköisen rajan noudattamisesta; S1-vaatimustenmukaisuusväite ei merkitse mitään vähimmäiskäyttökapasiteettia.

## 8 Näyttö ja päätökset

**FCC-019 — Tapahtumatallenteet.** PCS:n TULEE säilyttää tai viedä aikakohdistettu tallenne profiilin ja konfiguraation identiteetistä, vastaanotetusta ottoluvasta ja validoinnin tuloksesta, toimintavalmiuden siirtymistä, voimassa olevasta rajasta, toimintatilasta, komentotoimista, lopullisesta palautteesta, mittarinäytteistä ja tietojen laadusta. Lähde- ja johdetut tiedot TULEE voida erottaa toisistaan. Riippumattomat testimittaukset TULEE säilyttää erillään ohjaimen raportoimista mittauksista.

**FCC-020 — Kattavuus ja epävarmuus.** Arvioijan TULEE soveltaa asiakirjan GP-FCC-02 havaintosääntöjä. Puuttuva, vanhentunut, kohdistamaton tai epävarma tieto EI SAA osoittaa vaatimustenmukaisuutta. Havaitun rikkomuksen TULEE pysyä näkyvissä, vaikka muita välejä olisi todentamatta. Mittauksen keskiarvoistus EI SAA peittää rikkomuksia profiilissa määritellyn havaintoikkunan sisällä.

**FCC-021 — Näytön eheys ja saatavuus.** Näyttö TULEE yhdistää täsmälleen testattuun toteutukseen, konfiguraatioon, herätteeseen, mittariin ja aikaperustaan. Arvioijan TULEE kirjata viedyn tallenteen tarkistussummat ja säilytysketju. Lokituksen vika TULEE ilmoittaa, ja se EI SAA poistaa vaadittua valvontaa käytöstä. Vaaditun näytön menetys TULEE käsitellä sovitun käyttökäytännön mukaan; tarkistussumma ei osoita fyysistä totuutta.

**FCC-022 — Erilliset tulokset.** Tulostietueen TULEE vastata result.schema.json-skeemaa ja erottaa testitulos, havaittu sähköinen tila, kyvykkyys, toimintatila ja näytön laatu. Negatiivinen testi voi läpäistä, koska vika hylättiin tai käsiteltiin oikein, vaikka havaittu sähköinen tila olisi NON_COMPLIANT. Mikään testiväite EI SAA perustua suorittamattomaan tai estettyyn testiin.

## 9 Arviointi ja elinkaari

**FCC-023 — Väitteen laajuus.** Toimittajan TULEE ilmoittaa tuettu painos ja profiili, testattu laitteisto/ohjelmisto/konfiguraatio, rajapinta, asennusraja, poikkeukset ja näyttö. Looginen vaatimustenmukaisuustestin tulos ei ole fyysinen tyyppiarviointi, kohteen hyväksyntä eikä lakisääteinen sertifikaatti. Väitteessä TULEE yksilöidä, mikä GP-FCC-02:n arviointitaso on suoritettu.

**FCC-024 — Muutokset.** Toimittajan ja kohteen omistajan TULEE ylläpitää muutosluokitusta: A, jo arvioidun alueen sisällä oleva parametri dokumentoidulla validoinnilla; B, toiminnallinen/ohjelmistomuutos, joka vaatii regressiotestit ja vaikutuksen piirissä olevat fyysiset testit; C, kohteen tai laitteen/topologian muutos, joka vaatii asennuksen tarkastuksen ja vaikutuksen piirissä olevat käyttöönottotestit; D, arviointilaajuuden muutos, joka vaatii riippumattoman tahon päätöksen. Luokittelemattomien muutosten TULEE keskeyttää joustavan toiminnan salliminen tai kyseinen väite, kunnes muutokset on tarkastettu. Verkonhaltijalla ja sertifioijalla säilyy oma muutoshyväksyntätoimivaltansa.

**FCC-025 — Toiminnallinen vastuu.** Liitynnän haltijan TULEE säilyttää vastuu liitynnästä ja hyväksytystä kohteen käyttösuunnitelmasta. Toimittajan TULEE tarjota dokumentoidut käyttöönotto-, määräaikaistarkastus-, tapahtumailmoitus-, tuki- ja konfiguraation palautusmenettelyt. Sovellettavan verkonhaltijan ja riippumattoman arviointilaitoksen TULEE päättää oma hyväksyntänsä ja tunnustamisensa. Kohteen hyväksyntä on laatijan toimivallan ulkopuolella.

## 10 Käyttöönotto ja laajennus

10.1 Toteutukset voivat käyttää muita sisäisiä esitystapoja ja rajapintoja, jos ne toistavat S1:n semantiikan ja tuottavat vaaditun näytön. S1 ei määrittele tiedonsiirtoprotokollaa, turvallisuuden eheystasoa, laitteiden nimellisarvoja eikä sertifiointimerkkiä. Varsinainen kaukokäyttöprofiili ja sen tietoturva-arviointi kuuluvat kohteen hyväksyntäprosessiin. Kanonisten tietueiden toteuttaminen ei edellytä mitään GridPassin omaa palvelua.

10.2 Tulevan profiilin aikataulutetuille monivälisille luvuille, kaksisuuntaiselle teholle, usean PoC:n rajoitteille tai dynaamiselle varatoiminnolle on määriteltävä oma skeemansa, semantiikkansa ja testinsä. Sitä ei saa esittää S1:nä muuttumattoman version alla.

## 11 Vaatimustenmukaisuusvakuutus

Toteutuksen TULEE ilmoittaa, mitkä sovellettavat FCC-vaatimukset on arvioitu. Vaatimustenmukaisuusvakuutuksessa TULEE luetella jokainen vaatimus ja sen testin tai tarkastuksen tulos, mukaan lukien poikkeukset ja esteet, sekä yksilöidä täsmällinen profiili ja arviointiraja. Vain täydellinen sovellettava arviointi voi tukea vaatimustenmukaisuusväitettä kyseisessä laajuudessa. Julkista luonnosta, skeemavalidointia tai läpäistyä vertailuoraakkelisarjaa EI SAA kuvata tuotesertifikaatiksi tai liittymisluvaksi.

## Informatiivinen lähdeluettelo

Nämä lähteet ovat ohjanneet vaatimusten, tietomallien ja todentamisen erottelua. Niitä ei ole omaksuttu sellaisenaan, ja tekijänoikeudet säilyvät niiden omistajilla. Lauseke lausekkeelta -EN-vaatimustenmukaisuutta ei väitetä.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
