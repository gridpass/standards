> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# Kohdeprofiilin täyttö- ja hyväksymistarkistuslista

Informatiivinen täyttölomake SITE-profiilille. Älä kopioi synteettisiä LAB-arvoja todelliseen asennukseen. Jokaisella merkinnällä TULEE olla lähdeviite, versio, vastuuhenkilö ja todentamistulos. Paikkamerkki tai arvio ei ole hyväksytty valtuutus.

| Kohta | Vaadittu tietue | Hyväksynnän vastuutaho |
|---|---|---|
| Liitäntäraja ja oikeudet | PoC:n yksiviivakaavio, liitäntätunnus, sopimuksen haltija, verkonhaltija, jännite, enimmäis-/varayläraja, oikeuksien laajuus ja kesto | Verkonhaltija ja liitynnän haltija |
| Muut sähköiset rajoitteet | Sovellettavat suojaus-, virta-, näennäisteho-, loisteho-, syöttö-, vaihe- ja syöttölähtörajoitteet sekä yhteisvaikutusten arviointi | Kohteen sähkösuunnittelija ja verkonhaltija |
| Valtuutus ja aika | Hyväksytty kaukokäyttökartoitus, alkuperän validoinnin laajuus, käyttöönoton aikakausi-/järjestysnumeromenettely, UTC-laadun raja, kunnon ikä ja kellon menetyksen käytäntö | Verkonhaltija/rajapinnan omistaja |
| Mittaus | Riippumaton vertailumittari, tarkkuus/epävarmuus, virta- ja jännitemuuntajien suhteet, aikakohdistus, väli, viive, kattavuus ja laatukäytäntö | Mittausasiantuntija / arvioija |
| Siirtymäsopimus | Sovittu sallittu toiminta-alue, absoluuttinen katto, havaitsemis- ja täydet vastebudjetit, viitetapahtuma ja palautusramppi | Verkonhaltija ja kohteen insinööri |
| Kestävä varatoiminto | Todellinen ei-rajoitettava kuorma, käyttökelpoinen varasto/reservit, laitteiden valtuutus, kestävä kesto, menetysskenaariot ja kestävä päätila | Kiinteistön käyttö ja sähkösuunnittelija |
| Suojaus ja omistajuus | Vaadittu riippumaton toiminto, riippuvuudet, hyväksytty lopullinen toimenpide, ohjauksen omistajuus, siirto ja kriittisen kuorman suojaukset | Kohteen sähkö-/suojaussuunnittelija |
| Muutoksenhallinta | Arvioidut versiot, sallitut parametrialueet, regressiota tai uudelleenarviointia vaativat muutokset, kokeen toistoväli, lokituskäytäntö | Toimittaja, verkonhaltija ja arviointilaitos |
| Arviointi | Testisuunnitelma, mittalaitetiedot, arvioijan identiteetti ja akkreditoinnin/valtuutuksen laajuus soveltuvin osin, FAT- ja SAT-hyväksyntä | Riippumaton arviointilaitos ja verkonhaltija |
| Asiakasarvo (erillinen) | Sovittu käyttökelpoinen lisäkapasiteetti väleittäin, keskeytykset, rajoitukset, reservit ja palautuskustannus; lähtötaso ja kaupalliset hyväksymisehdot | Asiakas ja toimittaja |

Kirjaa jokainen kohta tilalla VERIFIED, OPEN, REJECTED tai NOT APPLICABLE perusteluineen. Vaaditut SITE-profiilin kentät, hyväksytyt turvallisuus- ja käyttöolosuhteet ja sovellettava arviointinäyttö TULEE todentaa ennen kenttäkäyttöönottoa. Profiiliskeema ja semanttinen validaattori eivät todenna viitattujen asiakirjojen oikeudellista tai teknistä totuutta.
