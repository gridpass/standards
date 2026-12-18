> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# Et land på vej mod fleksible tilslutningsaftaler

**En vejledning til ministerier, regulatorer og systemoperatører | Informativ | Udgave 0.2.1 | 10. december 2026**

Denne vejledning er ikke juridisk rådgivning. Juridiske og nationale forhold er læst i de anførte kilder den 10. december 2026 og kan ændre sig; kontrollér kilden, før du støtter dig til en række.

## 1 Det hul, denne specifikation udfylder

Netkapacitet til nye fabrikker, datacentre, ladestationer og lagre er knap i store dele af Europa. En fleksibel tilslutningsaftale lader et anlæg tilslutte sig nu på den betingelse, at det begrænser sin effekt, når nettet er overbelastet.

EU-retten kræver allerede dette. Direktiv (EU) 2024/1711 indsatte artikel 6a i direktiv (EU) 2019/944. Den regulerende myndighed eller en anden kompetent myndighed »udarbejder en ramme med henblik på at transmissionssystemoperatører og distributionssystemoperatører giver muligheden for at indgå fleksible tilslutningsaftaler i områder, hvor der er begrænset eller ingen netkapacitet til nye tilslutninger«. Den samme artikel slutter med én teknisk sætning:

> »Systembrugere, der tilslutter sig gennem en fleksibel nettilslutning, er forpligtet til at installere et effektreguleringssystem, der er certificeret af et godkendt certificeringsorgan.«

Direktivet definerer hverken »effektreguleringssystem« eller »godkendt certificeringsorgan«. I de nationale tekster, vi har læst, gentager kun det nederlandske gennemførelsesforslag og den danske bekendtgørelse om fleksible tilslutningsaftaler kravet om en certificeret styringsenhed, og ingen angiver, hvad styringsenheden skal gøre, hvor hurtigt, hvad der sker, når forbindelsen til operatøren svigter, eller hvordan overensstemmelse måles. Hver operatør skriver derfor sit eget svar, hver producent bygger efter flere, og et certifikat fra ét land betyder intet i det næste.

GP-FCC er et færdigt svar på den sætning: en adfærdskontrakt for effektreguleringssystemet (GP-FCC 01) og en metode til at vurdere det (GP-FCC 02). Den er åben, gratis at bruge og ikke bundet til nogen leverandør eller protokol.

## 2 Hvem afgør hvad

| Spørgsmål | Afgøres af | Hvor det er skrevet |
|---|---|---|
| Må operatører tilbyde fleksible tilslutninger, til hvem, og hvornår bliver de faste? | Lovgiver og regulator | National ramme under artikel 6a |
| Hvor stor en del af kapaciteten er fast og hvor stor fleksibel, i hvilke tidsblokke og til hvilket nettarif? | Operatør og kunde, inden for rammen | Tilslutningsaftale |
| Hvad skal kundens styringsenhed gøre, når den modtager en grænse, mister forbindelsen, genstarter eller svigter? | **GP-FCC 01** | Kravene FCC-001 til FCC-025 |
| Hvor hurtigt, hvor nøjagtigt, over hvilken grænseflade, med hvilken måler? | Regulator eller operatør | National bilagstekst (se `NATIONAL_ANNEX_TEMPLATE.md`) |
| Hvordan vurderes en styringsenhed, og hvilken dokumentation viser, at en grænse blev overholdt? | **GP-FCC 02** | Niveauerne L0 til L3, procedurerne P01 til P07 |
| Hvem må vurdere og certificere? | Medlemsstaten | National bilagstekst, punkterne NA-41 og NA-42 |
| Hvad koster et brud? | Operatør og kunde | Tilslutningsaftale, uden for GP-FCC |

Specifikationen holder sig bevidst uden for kapacitetstildeling, tariffer og markeder. Et land kan indføre den uden at ændre noget af det.

## 3 Overgangen i seks trin

1. **Fastlæg rammen.** Gennemfør artikel 6a: hvem der kan tilbydes en fleksibel tilslutning, kriterierne for overgang til fast og hvornår en fleksibel aftale kan være permanent.
2. **Henvis til en adfærdsspecifikation.** Angiv i rammen eller i operatørernes tilslutningsvilkår den tekniske specifikation, som effektreguleringssystemet skal opfylde. Afsnit 4 giver en model for ordlyden.
3. **Udfyld den nationale bilagstekst.** Fastsæt de nationalt bestemte værdier: svartid, målenøjagtighed, den grænseflade, der bærer grænsen, og tilbagefaldsreglen. Skabelonen opregner alle beslutninger, 29 i alt. En første version kan omfatte én kundeklasse på ét spændingsniveau.
4. **Udpeg vurderingsorganerne.** Afgør, hvilke organer der må vurdere en styringsenhed, og om en vurdering fra en anden medlemsstat accepteres. Gensidig anerkendelse af typevurderingen (niveau L2) er det, der gør en fælles specifikation værd at have.
5. **Gennemfør en pilot.** Kør et lille antal rigtige tilslutninger med en eller to operatører. Offentliggør den nationale bilagstekst, vurderingsresultaterne og de problemer, der er fundet. Send problemerne videre til specifikationen som kommentarer.
6. **Gør den til standard.** Skriv henvisningen ind i de almindelige tilslutningsvilkår, fastsæt en dato, fra hvilken nye fleksible tilslutninger følger den, og gennemgå bilagsteksten hvert år.

Trin 2 til 4 kræver i de fleste systemer ingen ny lov; de ligger i operatørvilkår, som regulatoren godkender.

## 4 Model for henvisningstekst

Vejledende ordlyd til en regulators ramme eller en operatørs tilslutningsvilkår. Tilpas den til national lovteknisk praksis.

> **Effektreguleringssystem.** (1) En systembruger, der er tilsluttet i henhold til en fleksibel tilslutningsaftale, skal installere og vedligeholde et effektreguleringssystem, der er i overensstemmelse med GP-FCC, udgave [udgave], profil [profil], som suppleret af den nationale bilagstekst [henvisning].
>
> (2) Overensstemmelse skal påvises ved en vurdering på de niveauer, som den nationale bilagstekst kræver, udført af et organ, der er anerkendt efter [national regel]. En typevurdering, der er udstedt i en anden medlemsstat efter samme udgave og profil, skal accepteres for de dele, som den nationale bilagstekst ikke ændrer.
>
> (3) Systemoperatøren skal angive grænsen, dens gyldighedsperiode og tilbagefaldskapaciteten i den form, der er defineret af GP-FCC. Overholdelse af en grænse skal bestemmes ud fra måling i tilslutningspunktet efter metoden i GP-FCC 02.
>
> (4) Denne bestemmelse erstatter ikke de krav til beskyttelse, sikkerhed og elkvalitet, der gælder for tilslutningen.

En henvisning skal angive en nøjagtig udgave. GP-FCC er i dag et arbejdsudkast; en pilot kan henvise til det, og bindende almindelige vilkår bør vente på en stabil udgave (afsnit 7).

## 5 Hvor Europa står

Kommissionens vejledning om effektive og rettidige nettilslutninger (C/2025/6703, december 2025) opgør 15 medlemsstater med en eller anden form for fleksibel tilslutningsaftale, i drift eller under forberedelse. Tabellen viser, hvad kundens udstyr skal gøre ved forbrugstilslutninger i de tekster, vi har kunnet åbne. Kravene adskiller sig i art, ikke blot i værdi.

| Land | Instrument | Hvad kundens udstyr skal gøre | Kilde |
|---|---|---|---|
| Nederlandene | Regulatorens kodeafgørelser om ikke-faste transportrettigheder; gennemførelsesforslag 36 990 | Forslag: et certificeret effektreguleringssystem bag overdragelsespunktet. Gældende praksis: transportret i mindst 85 % af timerne, begrænsning varslet en dag i forvejen, ingen specifikation af udstyret | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Tyskland | Energiwirtschaftsgesetz, § 17, stk. 2b, fleksibel nettilslutningsaftale; § 14a for små styrbare forbrugere | Aftalen indeholder tekniske krav til begrænsning af udtag eller indfødning, fastsat for hver operatør | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Østrig | Elektrizitätswirtschaftsgesetz 2025, § 103 og § 104 | Statisk eller dynamisk setpunkt for nettoeffekten i tilslutningspunktet, signaleret af operatøren | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgien, Flandern | Operatørprodukt til mellemspændingstilslutninger fra 100 kVA | Fjernstyringsskab, reduktionssignal i realtid, svar inden for 3 minutter, underspændingsrelæ, årlig prøvning | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgien, Vallonien | Standardkontrakter for mellemspænding godkendt i juni 2026 | Fast plus fleksibel kapacitet; den fleksible del er inaktiv, indtil operatørerne har styring i realtid | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danmark | Bekendtgørelse 890/2026 om fleksible tilslutningsaftaler; operatørvilkår for tilslutning med begrænset netadgang | Bekendtgørelse: et certificeret effektreguleringssystem, hvis egenskaber og ydeevne fastlægges i operatørernes metoder. Operatørvilkår: operatøren kan afbryde eller reducere anlægget; tab af fjernsignalet afbryder det; særskilt måling. Transmissionssystemoperatørens anmeldte metode for forbrug i distributionsnettet: reduktion inden for 12,5 minutter, afprøvning højst én gang pr. kalenderår | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polen | Energiloven som ændret i 2026, fleksibel tilslutningsaftale | Ikke angivet i loven; overladt til tilslutningsbetingelserne | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Frankrig | Transmissionsoperatørens optimerede tilslutningstilbud | En sæsonbestemt tidsplan over timer, hvor indfødning eller udtag ikke er tilladt; intet levende signal | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finland | Transmissionsoperatørens betingede tilslutningsaftale, under forberedelse | Operatørens styresignaler, direkte styreforbindelse, målinger i realtid | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irland | Politik for tilslutning af store energibrugere, december 2025 | Operatører kan reducere importkapaciteten eller flytte den til ikke-fast status; ingen specifikation af styringsenhed | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Sverige | Transmissionsoperatørens undersøgelse af betingede aftaler, juni 2025 | Belastningsreduktion, når overbelastning truer; ingen specifikation af signal eller udstyr | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Storbritannien (uden for EU) | Engineering Recommendation G100, begrænsningsordninger for import og eksport | Afvigelse rettet inden for 1 minut som standard; fejlsikker tilstand inden for 15 s efter en fejl; typeprøvning | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spanien, Italien, Portugal og Ungarn har eller forbereder også instrumenter; vi har endnu ikke læst deres primære tekster for forbrugstilslutninger og udelader dem. Rettelser og tilføjelser modtages gerne som issues.

## 6 Forholdet til eksisterende standarder

GP-FCC erstatter ikke en netkodeks, en beskyttelsesstandard eller en kommunikationsprotokol. Den definerer adfærden mellem dem.

- **Kommunikationsprotokoller** (IEC 60870-5-104, IEC 61850, OpenADR 3, nationale grænseflader i realtid) bærer grænsen. Den nationale bilagstekst angiver protokollen og afbilleder den på GP-FCC-tildelingen (punkt NA-30).
- **prEN 50763** (CENELEC, i offentlig høring i 2026) omhandler vurdering af fleksibilitetsydelser ud fra netperspektivet. Den angår ydelser, ikke styringsenheden i en fleksibel tilslutning. En sammenligning punkt for punkt er åbent arbejde.
- **CLC/prTS 50783-1** (krav til regulerbare belastninger, nyt projekt) er det nærmeste europæiske arbejdspunkt om styring på belastningssiden. Teksten er endnu ikke offentlig.
- **ENA EREC G100** er den mest fuldstændige eksisterende nationale regel om importbegrænsning. GP-FCC overtager dens adskillelse af driftstilstande, typeverifikation og installationsverifikation.

Vi har ikke fundet noget europæisk eller internationalt arbejdspunkt om effektreguleringssystemet i artikel 6a eller om dets certificering. Hvis et sådant findes, så fortæl os det.

## 7 Fra udkast til standard

En regering bør ikke være nødt til at afhænge af ét selskabs dokument. Den planlagte vej:

1. **Offentlig høring** af dette udkast, åben til 8. januar 2027, med offentliggørelse af hver kommentar og dens disposition.
2. **Piloter og uafhængige implementeringer.** En senere udgave kaldes først stabil efter mindst to uafhængigt byggede implementeringer og ét vurderet anlæg.
3. **En CENELEC Workshop Agreement.** En workshop er åben for alle interesserede parter, ledes af et nationalt udvalg og giver et dokument med en gyldighed på 3 år, som senere kan blive en teknisk specifikation eller en europæisk standard. Et nationalt udvalg skal være vært; operatører og regulatorer, der ønsker denne vej, kan sige det i en issue.
4. **Overdragelse.** Når et anerkendt organ overtager arbejdet, har dette organs tekst forrang, og dette arkiv bliver dets testsuite.

## 8 Hvad dette udkast endnu ikke giver dig

- Den første profil, S1, omfatter ét tilslutningspunkt, import af aktiv effekt, én tidsbegrænset tildeling ad gangen og et fast tilbagefald. Tidsblokplaner for et helt år, eksportgrænser og flere afgange kræver en senere profil.
- Intet udstyr og intet anlæg er vurderet efter den. De 36 referencetests kører uden for drift og er syntetiske.
- Intet vurderingsorgan har indvilget i at certificere efter den.
- Oversættelserne er maskinassisterede og endnu ikke gennemgået af ingeniører med det pågældende sprog som modersmål. Den engelske tekst har forrang.
