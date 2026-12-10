> Tämä on GP-FCC-määrityksen englanninkielisen painoksen 0.2.1 koneavusteinen käännös, jota äidinkielinen insinööri ei ole vielä tarkastanut. Ainoa määräävä versio on englanninkielinen teksti. Korjaukset ovat tervetulleita osoitteessa https://github.com/gridpass/standards.

# GP-FCC:n kansallisen liitteen pohja

**Informatiivinen | Painos 0.2.1 | 10. joulukuuta 2026**

GP-FCC 01 määrittää joustavan liitynnän ohjaimen toiminnan ja jättää luvut profiilille (GP-FCC 01, 4.2: "S1:lle ei ole yleisiä vasteaika- tai ylitysrajoja"). Kansallinen liite on paikka, jossa sääntelyviranomainen, verkonhaltija tai kansallinen standardointikomitea asettaa nämä luvut ja nimeää sovellettavat kansalliset säännöt. Yksi liite maata kohti tai verkonhaltijaa kohti, jos kansalliset säännöt jättävät valinnan verkonhaltijoille.

Kopioi tämä tiedosto polkuun `national/<country code>/ANNEX.md`, täytä jokainen rivi ja lähetä se pull requestina tai julkaise se itse. Tyhjä rivi tarkoittaa "ei päätetty"; kohdeprofiili ei voi tukeutua päättämättömään parametriin.

## A. Tunnistetiedot

| Kohta | Merkintä |
|---|---|
| Maa ja tarvittaessa verkonhaltija tai alue | |
| Antava elin ja sen toimivalta antaa tämä liite | |
| Viitattu GP-FCC:n painos ja profiili (esimerkiksi 0.2, S1) | |
| Liitteen versio, päivämäärä ja tila (luonnos, kuuleminen, voimassa) | |
| Yhteystieto kommentteja varten | |
| Sitovan tekstin kieli | |

## B. Oikeusperusta ja soveltamisala

| Tunnus | Päätös | Merkintä |
|---|---|---|
| NA-01 | Kansallinen säädös, joka sallii joustavat liittymissopimukset (laki, verkkosäännöstö, tariffipäätös, verkonhaltijan sääntö), viitteineen | |
| NA-02 | Asiakasluokat, jännitetasot ja liittymiskapasiteetit, joihin liitettä sovelletaan | |
| NA-03 | Kuka on GP-FCC 01:n FCC-004:n "verkonhaltija" ja "valtuuttava taho" (jakeluverkonhaltija, siirtoverkonhaltija, valtuutettu alusta) | |
| NA-04 | Kansalliset säännöt, jotka ovat etusijalla GP-FCC:hen nähden (GP-FCC 01, 2.3), lueteltuina viitteittäin | |
| NA-05 | S1:n ulkopuoliset toiminnot, joita kansalliset säännöt edellyttävät lisäksi (syötön rajoittaminen, loisteho, vaihevirta; GP-FCC 01, 1.3), ja niitä ohjaavat asiakirjat | |

## C. Kansallisesti määritettävät parametrit

Jokainen parametri on kohdeprofiilin kenttä (`schemas/profile.schema.json`). Anna kiinteä arvo, sallittu vaihteluväli tai sääntö, jonka mukaan verkonhaltija asettaa sen kohteelle. Ilmoita säännön lähde.

| Tunnus | Profiilin kenttä | Merkitys | Kansallinen arvo, vaihteluväli tai sääntö |
|---|---|---|---|
| NA-10 | `fallback_w` | Miten varaoton yläraja F johdetaan (esimerkiksi liittymissopimuksen kiinteä kapasiteetti) | |
| NA-11 | `max_import_w` | Miten enimmäisyläraja M johdetaan | |
| NA-12 | `max_allowance_ms` | Yhden ottoluvan pisin voimassaoloaika | |
| NA-13 | `detection_budget_ms` | Pisin aika toimintavalmiuden ehdon menetyksen havaitsemiseen | |
| NA-14 | `response_budget_ms` | Pisin aika tapahtumasta siihen, että otto on pienennetyn rajan tasolla tai sen alapuolella, havaitseminen mukaan lukien | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Saako otto pysyä pienennetyn rajan yläpuolella vastebudjetin aikana, ja mikä katto silloin on voimassa | |
| NA-16 | `measurement_interval_ms` | Vertailumittauksen keskiarvoistusväli | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Sallittu mittausepävarmuus ja pienin ohjausmarginaali | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Arviointijakso sekä mittauksen ja verkonhaltijayhteyden kunnon enimmäisiät | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Ajan laatu | |
| NA-20 | `max_recovery_ramp_w_per_s` | Nopein sallittu oton kasvu rajoituksen päätyttyä | |

## D. Rajapinta, mittaus ja suojaus

| Tunnus | Päätös | Merkintä |
|---|---|---|
| NA-30 | Kaukokäyttörajapinta, joka välittää ottoluvan (protokolla, painos, verkonhaltijan profiili), ja sen vastaavuus kanoniseen komentoon (`schemas/command.schema.json`) | |
| NA-31 | Miten komennon alkuperä validoidaan ja mitä tietoturvavaatimuksia sovelletaan (FCC-004) | |
| NA-32 | Hyväksytyt aikalähteet ja kellon menetyksen käytäntö (FCC-007) | |
| NA-33 | Vertailumittari: vaadittu tarkkuusluokka, omistus ja voiko laskutusmittaria käyttää (FCC-016) | |
| NA-34 | Milloin riippumaton suojaustoiminto vaaditaan ja mitkä lopulliset toimenpiteet ovat sallittuja (FCC-011, FCC-017) | |
| NA-35 | Uudelleenaktivointi: kuka sen saa valtuuttaa ja millä keinoin (FCC-009, FCC-012) | |

## E. Arviointi ja elinkaari

| Tunnus | Päätös | Merkintä |
|---|---|---|
| NA-40 | GP-FCC 02:n arviointitasot (L0–L3), jotka vaaditaan ennen käyttöä, asiakasluokittain | |
| NA-41 | Arviointiin tunnustetut tahot ja tunnustamisen perusta | |
| NA-42 | Hyväksytäänkö toisessa maassa tunnustetun tahon tekemä tyyppiarviointi (L2) | |
| NA-43 | Määräaikaistarkastuksen väli ja uudelleenarvioinnin laukaisevat tekijät (FCC-024) | |
| NA-44 | Näytön säilytysaika, kuka saa käyttää tietueita ja tietosuojan oikeusperusta (FCC-019, FCC-021) | |
| NA-45 | Tapahtumien ja vaatimusten vastaisten välien ilmoittaminen: kenelle ja kuinka nopeasti (FCC-025) | |
| NA-46 | Vaatimusten vastaisen välin seuraus liittymissopimuksen nojalla (vain viite; kaupalliset ehdot pysyvät GP-FCC:n ulkopuolella) | |

## F. Mitä liite ei voi muuttaa

Liite asettaa arvoja ja nimeää toimivaltaisia tahoja. Se ei muuta toimintaa, joka tekee kahdesta toteutuksesta vaihdettavissa olevat. Seuraavat pätevät jokaisessa maassa (GP-FCC 01, 2.3):

1. Virheellinen, myöhästynyt, uudelleentoistettu tai todentamaton komento ei koskaan höllennä rajaa (FCC-005).
2. Uusi hyväksytty ottolupa korvaa edellisen kokonaan (FCC-006).
3. Ilman kelvollista, voimassa olevaa ottolupaa ja täyttä toimintavalmiutta raja on varaoton yläraja F (FCC-007, FCC-010).
4. Toimintavalmiuden ehdon menetys deaktivoi ohjaimen ja mitätöi ottoluvan (FCC-011).
5. Mitään ei palauteta automaattisesti: tarvitaan uusi komento ja valtuutettu uudelleenaktivointi (FCC-012).
6. Vaatimustenmukaisuus arvioidaan riippumattomasta mittauksesta liitäntäpisteessä siten, että epävarmuus luetaan kohteen vahingoksi (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Testitulos, sähköinen tila ja näytön laatu kirjataan erikseen (FCC-022).

Kansallinen tarve, joka on ristiriidassa jonkin näistä kanssa, on kommentti määritykseen, ei liitteen merkintä. Nosta se esiin issuena, jotta seuraava painos voi ratkaista asian kaikille.

## G. Poikkeamat ja avoimet kohdat

| Lauseke tai kenttä | Kansallinen poikkeama tai avoin kysymys | Peruste | Viety ylävirtaan (issuen linkki) |
|---|---|---|---|
| | | | |
