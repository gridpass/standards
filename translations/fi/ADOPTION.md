> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# Maan siirtäminen joustaviin liittymissopimuksiin

**Opas ministeriöille, sääntelyviranomaisille ja verkonhaltijoille | Informatiivinen | Painos 0.2.1 | 10. joulukuuta 2026**

Tämä opas ei ole oikeudellinen neuvonta. Oikeudelliset ja kansalliset tiedot on luettu mainituista lähteistä 10. joulukuuta 2026, ja ne voivat muuttua; tarkista lähde ennen kuin luotat johonkin riviin.

## 1 Aukko, jonka tämä määritys täyttää

Verkkokapasiteetti uusille tehtaille, datakeskuksille, latauspisteille ja varastoille on riittämätöntä suuressa osassa Eurooppaa. Joustava liittymissopimus mahdollistaa kohteen liittämisen heti sillä ehdolla, että kohde rajoittaa tehoaan verkon ollessa ruuhkautunut.

EU-lainsäädäntö edellyttää tätä jo nyt. Direktiivillä (EU) 2024/1711 direktiiviin (EU) 2019/944 lisättiin 6 a artikla. Sääntelyviranomaisen tai muun toimivaltaisen viranomaisen "on luotava kehys siirtoverkonhaltijoille ja jakeluverkonhaltijoille, jotta ne voivat tehdä joustavia liittymissopimuksia [...] alueilla, joilla verkkokapasiteettia on saatavilla uusia liitäntöjä varten rajoitetusti tai ei lainkaan". Artikla päättyy yhteen tekniseen virkkeeseen:

> "Verkonkäyttäjän, joka käyttää liittymiseen joustavaa verkkoliitäntää, on asennettava valtuutetun todentajan sertifioima tehonohjausjärjestelmä."

Direktiivi ei määrittele käsitteitä "tehonohjausjärjestelmä" eikä "valtuutettu todentaja". Lukemistamme kansallisista teksteistä vain Alankomaiden toimeenpanoa koskeva lakiehdotus ja Tanskan asetus joustavista liittymissopimuksista toistavat vaatimuksen sertifioidusta ohjaimesta, eikä yksikään kerro, mitä ohjaimen on tehtävä, kuinka nopeasti, mitä tapahtuu kun yhteys verkonhaltijaan katkeaa tai miten vaatimustenmukaisuus mitataan. Siksi jokainen verkonhaltija kirjoittaa oman vastauksensa, jokainen valmistaja rakentaa useiden vastausten mukaan, eikä yhden maan sertifikaatti merkitse mitään seuraavassa.

GP-FCC on valmis vastaus tähän virkkeeseen: toimintatapasopimus tehonohjausjärjestelmälle (GP-FCC 01) ja menetelmä sen arvioimiseksi (GP-FCC 02). Se on avoin, vapaasti käytettävissä eikä sidottu mihinkään toimittajaan tai protokollaan.

## 2 Kuka päättää mistä

| Kysymys | Päättäjä | Missä määrätään |
|---|---|---|
| Saako verkonhaltija tarjota joustavia liitäntöjä, kenelle, ja milloin niistä tulee kiinteitä? | Lainsäätäjä ja sääntelyviranomainen | Kansallinen kehys 6 a artiklan nojalla |
| Kuinka suuri osa kapasiteetista on kiinteää ja kuinka suuri joustavaa, missä aikalohkoissa ja millä verkkomaksulla? | Verkonhaltija ja asiakas kehyksen puitteissa | Liittymissopimus |
| Mitä asiakkaan ohjaimen on tehtävä, kun se vastaanottaa rajan, menettää yhteyden, käynnistyy uudelleen tai vikaantuu? | **GP-FCC 01** | Vaatimukset FCC-001 – FCC-025 |
| Kuinka nopeasti, kuinka tarkasti, minkä rajapinnan kautta ja millä mittarilla? | Sääntelyviranomainen tai verkonhaltija | Kansallinen liite (ks. `NATIONAL_ANNEX_TEMPLATE.md`) |
| Miten ohjain arvioidaan, ja mikä näyttö osoittaa rajan pidetyn? | **GP-FCC 02** | Tasot L0–L3, menettelyt P01–P07 |
| Kuka saa arvioida ja sertifioida? | Jäsenvaltio | Kansallinen liite, kohdat NA-41 ja NA-42 |
| Mitä rikkomus maksaa? | Verkonhaltija ja asiakas | Liittymissopimus, GP-FCC:n ulkopuolella |

Määritys pysyy tarkoituksella erillään kapasiteetin jaosta, tariffeista ja markkinoista. Maa voi ottaa sen käyttöön muuttamatta mitään näistä.

## 3 Siirtymä kuudessa vaiheessa

1. **Luo kehys.** Saata 6 a artikla osaksi kansallista lainsäädäntöä: kenelle joustavaa liitäntää voidaan tarjota, kiinteäksi muuttamisen perusteet ja milloin joustava sopimus voi olla pysyvä.
2. **Viittaa toimintatapamääritykseen.** Nimeä kehyksessä tai verkonhaltijoiden liittymisehdoissa tekninen määritys, jonka tehonohjausjärjestelmän on täytettävä. Osassa 4 on mallitekstiä.
3. **Täytä kansallinen liite.** Määritä kansallisesti määritettävät arvot: vasteaika, mittaustarkkuus, rajan välittävä rajapinta ja varaoton sääntö. Pohjassa luetellaan kaikki päätökset, yhteensä 29. Ensimmäinen versio voi kattaa yhden asiakasluokan yhdellä jännitetasolla.
4. **Nimeä arvioijat.** Päätä, mitkä tahot saavat arvioida ohjaimen ja hyväksytäänkö toisen jäsenvaltion tekemä arviointi. Tyyppiarvioinnin (taso L2) vastavuoroinen hyväksyntä tekee yhteisestä määrityksestä arvokkaan.
5. **Pilotoi.** Toteuta pieni määrä todellisia liitäntöjä yhden tai kahden verkonhaltijan kanssa. Julkaise kansallinen liite, arviointitulokset ja havaitut ongelmat. Vie ongelmat eteenpäin kommentteina määritykseen.
6. **Tee siitä oletus.** Sisällytä viittaus vakioliittymisehtoihin, aseta päivämäärä, josta alkaen uudet joustavat liitännät noudattavat sitä, ja tarkista liite vuosittain.

Vaiheet 2–4 eivät useimmissa järjestelmissä vaadi uutta lainsäädäntöä; ne sisältyvät sääntelyviranomaisen hyväksymiin verkonhaltijan ehtoihin.

## 4 Malliviittausteksti

Havainnollistava sanamuoto sääntelyviranomaisen kehykseen tai verkonhaltijan liittymisehtoihin. Mukauta se kansalliseen säädösvalmistelukäytäntöön.

> **Tehonohjausjärjestelmä.** (1) Joustavan liittymissopimuksen nojalla liitetyn verkonkäyttäjän TULEE asentaa ja ylläpitää tehonohjausjärjestelmä, joka on GP-FCC:n painoksen [edition] ja profiilin [profile] mukainen sellaisena kuin kansallinen liite [reference] sen täydentää.
>
> (2) Vaatimustenmukaisuus TULEE osoittaa arvioinnilla kansallisen liitteen edellyttämillä tasoilla, ja sen TULEE suorittaa [national rule] -säännön nojalla hyväksytty taho. Toisessa jäsenvaltiossa samalle painokselle ja profiilille annettu tyyppiarviointi TULEE hyväksyä niiltä osin kuin kansallinen liite ei muuta sitä.
>
> (3) Verkonhaltijan TULEE ilmoittaa raja, sen voimassaoloaika ja varakapasiteetti GP-FCC:n määrittelemässä muodossa. Rajan noudattaminen TULEE todeta liitäntäpisteen mittauksesta GP-FCC 02:n menetelmällä.
>
> (4) Tämä lauseke ei korvaa liitäntään sovellettavia suojaus-, turvallisuus- ja sähkön laatua koskevia vaatimuksia.

Viittauksen on nimettävä tarkka painos. GP-FCC on nykyisin työluonnos; pilotti voi viitata siihen, mutta sitovien yleisten ehtojen on odotettava vakaata painosta (osa 7).

## 5 Euroopan tilanne

Komission opastus tehokkaista ja oikea-aikaisista verkkoliitynnöistä (C/2025/6703, joulukuu 2025) laskee 15 jäsenvaltiota, joilla on jonkinlainen joustava liittymissopimus joko käytössä tai valmisteilla. Taulukko osoittaa, mitä asiakkaan laitteilta vaaditaan kulutusliitynnöissä avaamiemme tekstien perusteella. Vaatimukset eroavat laadultaan, eivät vain arvoiltaan.

| Maa | Säädös tai väline | Mitä asiakkaan laitteiden on tehtävä | Lähde |
|---|---|---|---|
| Alankomaat | Sääntelyviranomaisen koodipäätökset ei-kiinteistä siirto-oikeuksista; toimeenpanolakiehdotus 36 990 | Lakiehdotus: sertifioitu tehonohjausjärjestelmä luovutuspisteen takana. Nykykäytäntö: siirto-oikeus vähintään 85 % tunneista, rajoitus ilmoitetaan päivää etukäteen, ei laitemääritystä | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Saksa | Energiatalouslaki (Energy Industry Act), 17 §:n 2b momentti, joustava verkkoliittymissopimus; 14a § pienille ohjattaville kuormille | Sopimus sisältää tekniset vaatimukset oton tai syötön rajoittamiselle, määritetty verkonhaltijakohtaisesti | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Itävalta | Sähkötalouslaki (Electricity Industry Act) 2025, 103 ja 104 § | Staattinen tai dynaaminen asetusarvo nettoteholle liitäntäpisteessä, verkonhaltijan antama | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgia, Flanderi | Verkonhaltijan tuote keskijänniteliitynnöille alkaen 100 kVA | Kaukokäyttökaappi, reaaliaikainen rajoitussignaali, vaste 3 minuutin kuluessa, alijännitesuojarele, vuosittainen koe | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgia, Vallonia | Kesäkuussa 2026 hyväksytyt keskijännitteen vakiosopimukset | Kiinteä ja joustava kapasiteetti; joustava osa ei ole käytössä, ennen kuin verkonhaltijoilla on reaaliaikainen ohjaus | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Tanska | Asetus 890/2026 joustavista liittymissopimuksista; verkonhaltijan ehdot rajoitetun verkkoyhteyden liitynnälle | Asetus: sertifioitu tehonohjausjärjestelmä, jonka ominaisuudet ja suorituskyky määritellään verkonhaltijoiden menetelmissä. Verkonhaltijan ehdot: verkonhaltija voi kytkeä laitoksen irti tai pienentää sen tehoa; etäsignaalin menetys kytkee sen irti; erillinen mittaus. Siirtoverkonhaltijan ilmoittama menetelmä jakeluverkkojen kulutukselle: rajoitus 12,5 minuutin kuluessa, koe enintään kerran kalenterivuodessa | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Puola | Energialaki (Energy Law) vuoden 2026 muutoksineen, joustava liittymissopimus | Ei määritelty laissa; jätetty liittymisehtojen varaan | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Ranska | Siirtoverkonhaltijan optimoitu liittymistarjous | Kausiluonteinen aikataulu tunneista, joina syöttö tai otto ei ole sallittu; ei reaaliaikaista signaalia | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Suomi | Siirtoverkonhaltijan ehdollinen liittymissopimus, valmisteilla | Verkonhaltijan ohjaussignaalit, suora ohjausyhteys, reaaliaikaiset mittaukset | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlanti | Suurten energiankäyttäjien liittymispolitiikka, joulukuu 2025 | Verkonhaltija voi pienentää ottokapasiteettia tai siirtää sen ei-kiinteäksi; ei ohjainmääritystä | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Ruotsi | Siirtoverkonhaltijan selvitys ehdollisista sopimuksista, kesäkuu 2025 | Kuorman pienentäminen ylikuormituksen uhatessa; ei signaali- tai laitemääritystä | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Iso-Britannia (EU:n ulkopuolella) | Suositus Engineering Recommendation G100, oton ja syötön rajoitusjärjestelmät | Poikkeama korjataan oletuksena 1 minuutin kuluessa; vikaturvallinen tila 15 s kuluessa viasta; tyyppikoe | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Espanjalla, Italialla, Portugalilla ja Unkarilla on myös säädöksiä tai niitä valmistellaan; emme ole vielä lukeneet niiden kulutusliitynnöille koskevia alkuperäistekstejä ja jätämme ne pois. Korjaukset ja lisäykset ovat tervetulleita issueina.

## 6 Suhde olemassa oleviin standardeihin

GP-FCC ei korvaa verkkosäännöstöä, suojausstandardia eikä tietoliikenneprotokollaa. Se määrittelee toimintatavan niiden välissä.

- **Tietoliikenneprotokollat** (IEC 60870-5-104, IEC 61850, OpenADR 3, kansalliset reaaliaikarajapinnat) välittävät rajan. Kansallinen liite nimeää protokollan ja kuvaa sen vastaavuuden GP-FCC:n ottolupaan (kohta NA-30).
- **prEN 50763** (CENELEC, lausuntokierroksella vuonna 2026) kattaa joustopalvelujen arvioinnin verkon näkökulmasta. Se koskee palveluja, ei joustavan liitynnän ohjainta. Lauseke lausekkeelta -vertailu on avointa työtä.
- **CLC/prTS 50783-1** (vaatimukset ohjattaville kuormille, uusi hanke) on lähin eurooppalainen työkohde kuormapuolen ohjauksessa. Sen teksti ei ole vielä julkinen.
- **ENA EREC G100** on kattavin nykyinen kansallinen sääntö oton rajoittamiselle. GP-FCC omaksuu siitä toimintatilojen erottelun, tyyppitarkastuksen ja asennustarkastuksen.

Emme löytäneet eurooppalaista tai kansainvälistä työkohdetta, joka koskisi 6 a artiklan tehonohjausjärjestelmää tai sen sertifiointia. Jos sellainen on olemassa, kertokaa meille.

## 7 Luonnoksesta standardiksi

Hallituksen ei pitäisi joutua riippumaan yhden yrityksen asiakirjasta. Suunniteltu reitti:

1. **Julkinen kommentointi** tästä luonnoksesta 8. tammikuuta 2027 asti, ja jokainen kommentti sekä sen käsittely julkaistaan.
2. **Pilotit ja riippumattomat toteutukset.** Myöhempi painos kutsutaan vakaaksi vasta, kun on vähintään kaksi toisistaan riippumatta rakennettua toteutusta ja yksi arvioitu asennus.
3. **CENELEC Workshop Agreement.** Työpaja on avoin kaikille asianosaisille, sitä johtaa kansallinen komitea, ja se tuottaa asiakirjan, joka on voimassa 3 vuotta ja josta voi myöhemmin tulla tekninen määritys (Technical Specification) tai eurooppalainen standardi. Kansallisen komitean on isännöitävä sitä; verkonhaltijat ja sääntelyviranomaiset, jotka haluavat tämän reitin, voivat ilmoittaa siitä issuessa.
4. **Luovutus.** Kun tunnustettu taho ottaa työn hoitaakseen, sen teksti on ensisijainen ja tämä arkisto muuttuu sen testisarjaksi.

## 8 Mitä tämä luonnos ei vielä tarjoa

- Ensimmäinen profiili, S1, kattaa yhden liitäntäpisteen, pätötehon oton, yhden määräaikaisen ottoluvan kerrallaan ja kiinteän varaoton ylärajan. Koko vuoden aikalohkoaikataulut, syötön rajat ja useat syöttölähdöt vaativat myöhemmän profiilin.
- Mitään laitteistoa tai kohdetta ei ole arvioitu sitä vasten. 36 vertailutestiä ovat offline-testejä ja synteettisiä.
- Mikään arviointilaitos ei ole sitoutunut sertifioimaan sitä vasten.
- Käännökset ovat koneavusteisia, eikä äidinkieliset insinöörit ole vielä tarkastaneet niitä. Englanninkielinen teksti on ensisijainen.
