> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC 01 — Flexible Connection Control (fleksibel tilslutningsstyring)

**Funktionel specifikation og overensstemmelsesspecifikation | Offentligt arbejdsudkast 0.2 | 9. december 2026**

Status: foreslået teknisk specifikation fra GridPass. Ikke en EN, en national netkodeks, en anerkendt certificeringsordning, en godkendelse af en installation eller en overensstemmelseserklæring. Intet udstyr er certificeret ved dette dokument. Offentliggjort til offentlig teknisk gennemgang. Ekstern gennemgang er stadig åben. Den normative tekst findes i afsnit 1–11 og i de skemaer, der er opregnet i afsnit 2; baggrund og eksempler er informative, medmindre andet udtrykkeligt er angivet.

## 1 Anvendelsesområde

1.1 Denne specifikation definerer den observerbare adfærd for et kundesidigt effektreguleringssystem (PCS), der håndhæver fleksible grænser for import af aktiv effekt i ét erklæret tilslutningspunkt (PoC). Den definerer en fælles reguleringskontrakt, en datamodel for anlægsprofilen og en metode til dokumentation af overensstemmelse. Et PCS kan anvende forskellige lokale styringsenheder, belastningsstyringer eller lagre, forudsat at det vurderede system leverer den krævede adfærd.

1.2 Den første profil, **S1**, understøtter et fast tilbagefaldsloft for import og én tidsbegrænset importtildeling, der er autoriseret af operatøren. Kun positiv nettoimport af aktiv effekt styres af denne profil. En ny accepteret tildeling erstatter den foregående tildeling atomart. Mere komplekse planer kan implementeres i en fremtidig profil; denne version gør ikke krav på interoperabilitet med nogen bestemt kommunikationsprotokol.

1.3 S1 MÅ IKKE anvendes som eneste styrefunktion, hvor en tilslutning kræver eksportbegrænsning, begrænsning af faseström eller tilsyneladende effekt, spændings- eller reaktiv effektregulering, flere uafhængigt begrænsede indfødninger eller nødgrænser under det erklærede tilbagefald. Sådanne begrænsninger SKAL dækkes af særskilt accepterede funktioner, og deres samspil SKAL vurderes ved installationen. Uafhængige elektriske beskyttelser og personbeskyttelse ligger uden for protokollen og forbliver virksomme. Dette dokument fordeler ikke kapacitet, definerer ikke markedsafregning og autoriserer ikke drift.

## 2 Normative dokumenter og sprog

2.1 Følgende filer hører til denne udgave: GP-FCC-01.md (funktionel adfærd); GP-FCC-02.md (test- og vurderingsmetode); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Referenceprofilen, testvektorerne og orakelet til brug uden for drift er forklarende implementeringshjælpemidler, ikke en normativ implementering af en styringsenhed. Hvis hjælpemidlerne strider mod de normative afsnit eller skemaer, skal uoverensstemmelsen indberettes; intet overensstemmelseskrav må støtte sig til den stridende del, før sagen er afklaret. Hvis teksten og et normativt skema strider mod hinanden, er den berørte påstand blokeret, indtil en redaktionel rettelse foreligger.

2.2 SKAL (SHALL) betyder obligatorisk; MÅ IKKE (SHALL NOT) betyder forbudt; BØR (SHOULD) betyder anbefalet, med en registreret begrundelse for afvigelse; MÅ (MAY) betyder tilladt. Disse ord har kun normativ gyldighed, når de skrives med store bogstaver. Nummererede krav-ID'er identificerer testbare påstande. Overensstemmelse hævdes i forhold til netop denne udgave og en navngiven profil, ikke i forhold til et uversioneret dokument eller et mærke.

2.3 De eksterne henvisninger i den informative litteraturliste vejleder ved indførelsen. Gældende lov, operatørens tilslutningsdokumenter og de bindende sikkerhedskrav i dem har forrang. En uforenelighed SKAL blokere et krav om S1-installation, indtil den er løst; en operatørprofil kan ikke i det skjulte tilsidesætte en invariant.

## 3 Termer og størrelser

| Term | Definition |
|---|---|
| PoC | Den enkelte elektriske grænse, der er angivet i anlægsprofilen, inklusive måleren og alle ledere inden for dens vurderede målingsdækning. |
| Importeffekt P | Fortegnsbehæftet aktiv effekt i PoC, positiv ind i kundens anlæg; negativ angiver eksport. Enhed: heltal W for kommandoer. |
| F | Aftalt øvre tilbagefaldsloft for import i W. Dette loft er hverken et løfte om forsyning eller en tilladelse til at drive andet elektrisk udstyr. |
| M | Maksimalt kontraheret øvre importloft i W inden for S1; F ≤ M. |
| Tildeling | Et valideret loft, der stammer fra operatøren, og et halvåbent UTC-gyldighedsinterval [from, until). |
| Gældende grænse L | Logisk øvre importgrænse, beregnet ud fra den accepterede tildeling, paratheden og driftstilstanden. |
| Reguleringsmål | Internt reguleringsmål for aktuatorerne. Det kan være strengere end L for at tage højde for usikkerhed og dynamik. |
| Overgangsvindue | En udtrykkeligt accepteret, afgrænset periode til at nå et reduceret loft, der aldrig giver ret til en overskridelse af den særskilt gældende absolutte grænse. |
| Beskyttelsesanmodning | Anmodning til den særskilt vurderede beskyttelsesfunktion. Den er ikke dokumentation for, at elektrisk adskillelse eller en afgrænset importtilstand er indtrådt. |
| Parathed | Verificeret konfiguration, målinger, aktivernes ydeevne, tilbagefaldsevne, styreejerskab, værns rådighed og nødvendige myndighedsinput. |
| Testafgørelse | PASS, FAIL, BLOCKED eller UNVERIFIED for en navngiven påstand under angivne testbetingelser. |
| Elektrisk status | COMPLIANT, NON_COMPLIANT eller UNVERIFIED i forhold til en uafhængigt defineret elektrisk kurve. Svarer ikke til testafgørelsen. |

## 4 Systemgrænse og anlægsprofil

**FCC-001 — Grænse.** Leverandøren SKAL identificere PCS, gateway, målt PoC, endelige reguleringselementer, beskyttelsesgrænseflader, firmware, konfiguration og eksterne afhængigheder. Anlægsprofilen SKAL identificere tilslutningshaveren, operatøren og det bindende tilslutningsdokument. Leverandøren SKAL erklære de særskilt vurderede funktioner, som 1.3 kræver.

**FCC-002 — Profilvalidering.** En profil SKAL være i overensstemmelse med profilskemaet og de semantiske regler i 4.1. Påkrævede felter MÅ IKKE udledes af manglende data. En laboratorieprofil SKAL betegnes LAB; den MÅ IKKE bruges til at autorisere en installeret tilslutning. En driftsprofil SKAL betegnes SITE og indeholde identificerede godkendelsesregistre. En henvisningsstreng til en godkendelse alene viser ikke, at der foreligger en godkendelse.

**FCC-003 — Enheder og grænse.** PCS SKAL fortolke lofter som ikke-negative hele tal i W i det angivne PoC med positivt fortegn for import. En gateway SKAL omregne andre enheder nøjagtigt eller afvise en værdi, der ikke kan repræsenteres eller er flertydig. MVA, strøm og aktiv effekt MÅ IKKE behandles som indbyrdes ombyttelige. Alle tidsfelter i kommandoer SKAL være hele UTC-Unix-millisekunder; intervallet omfatter sin start og udelukker sin slutning. Varighedstimere SKAL bruge et monotont tidsgrundlag.

4.1 Følgende semantiske kontroller supplerer JSON-skemaet. `fallback_w` SKAL være ≤ `max_import_w`. `margin_w` SKAL være ≤ `fallback_w`. Den erklærede maksimale usikkerhed SKAL være ≤ `margin_w`. Måleintervallet SKAL være ≤ registrerings- og responsbudgetterne. Vurderingsperioden og den maksimale alder af måling og operatørtilstand SKAL være ≤ registreringsbudgettet. Den maksimale urfejl og tidsafstemningsfejlen SKAL være mindre end måleintervallet; vurderingsorganet SKAL tage højde for dem, når grænseprøver afgøres. Registreringsbudgettet SKAL være ≤ det samlede responsbudget. Det absolutte overgangsloft SKAL være ≤ `max_import_w` og ≥ `fallback_w`. Myndighedens identifikator og epoke SKAL svare til den idriftsatte profil. En SITE-profil SKAL angive dokumenthenvisninger for den tilladte overgang, målemetoden, tilbagefaldets gennemførlighed, beskyttelseskoordineringen og omfanget af den uafhængige vurdering. Hvis en af disse betingelser er uløst, SKAL fleksibel drift forblive spærret.

4.2 Profiler fastsætter værdier for en bestemt test eller et bestemt anlæg. Der findes ingen universelle grænser for svartid eller overskridelse i S1. De medfølgende værdier i LAB-S1-01 er syntetiske og MÅ IKKE behandles som krav i en netkodeks.

## 5 Kontrakten om operatørens tildeling

**FCC-004 — Myndighed.** Et PCS SKAL kun acceptere en tildeling gennem den myndighed og tilslutningsafbildning, der er idriftsat i dets profil. Transportadapteren SKAL levere et uafhængigt begrundet resultat af oprindelsesvalidering. JSON-felter er identifikatorer, ikke autentificering. Leverandøren SKAL dokumentere etablering af tillid, sikkerhedslivscyklus, urkvalitet og tabsregistrering for den faktiske grænseflade.

**FCC-005 — Gyldig kommando.** Den kanoniske kommando SKAL opfylde command.schema.json; svare til profilens tilslutning, myndighed og epoke; have en sekvens, der er større end det bevarede accepterede højeste sekvensnummer; have from < until; have until > aktuel UTC; have varighed ≤ `max_allowance_ms`; og have F ≤ loft ≤ M. Et PCS SKAL afvise en kommando, der ikke består en af kontrollerne, og registrere årsagen. Ingen ugyldig kommando MÅ lempe en eksisterende grænse. En profilændring eller en ændring af myndighedens epoke SKAL ske ved en særskilt autoriseret idriftsættelsesproces, mens fleksibel drift er spærret; en kommando kan ikke anmode om nulstilling af epoken.

**FCC-006 — Atomar erstatning.** Accept SKAL varigt gemme det højeste sekvensnummer, før kommandoen bruges fleksibelt. Accept SKAL erstatte hele den forrige tildeling; der er ingen sammenlægning, kø eller stiltiende videreførelse. En kommando, der starter i fremtiden, fjerner den tidligere fleksible tilladelse straks; anlægget bruger F, indtil det nye interval begynder. Udstedere SKAL tage højde for denne erstatningsregel. Afvisning SKAL lade den tidligere accepterede tildeling uændret, med forbehold for dens egen udløbs- og fejlregler.

**FCC-007 — Tidsgyldighed.** På det nøjagtige tidspunkt for et gyldigt intervals start bliver tildelingen berettiget; på det nøjagtige tidspunkt for dets slutning ophører den med at være berettiget. En manglende, ugyldig, udløbet eller endnu ikke aktiv tilladelse MÅ IKKE indebære adgang til M. PCS SKAL spærre fleksibel brug, når urkvaliteten er ugyldig, og MÅ IKKE genoprette en afløst tilladelse efter en tidskorrektion. En genstart SKAL bevare det accepterede sekvensgulv, men SKAL kassere den gamle tildeling og kræve en ny kommando og genaktivering. Hvis sekvensgulvet ikke kan fastslås, SKAL PCS spærre fleksibel brug, indtil en ny autoriseret idriftsættelsesproces er gennemført.

## 6 Driftsadfærd

**FCC-008 — Parathed.** PCS SKAL overvåge og udstille følgende boolske afgørelser: idriftsat profil og varig sekvenstilstand gyldig; operatørvej i orden; ur i orden; PoC-måling i orden; aktuatorernes rådighed tilstrækkelig; uafhængigt værn klart, når det kræves; eksklusivt styreejerskab gyldigt; bæredygtigt tilbagefald gennemførligt. Hver afgørelse SKAL have en dokumenteret kilde og gyldighedsperiode. En manglende, forældet eller usikker påkrævet afgørelse SKAL behandles som falsk. Påkrævede opdateringer af målingens og operatørvejens tilstand SKAL ske inden for profilens aldersgrænser. PCS SKAL vurdere den krævede parathed og den gældende grænse mindst én gang inden for hver erklæret vurderingsperiode, herunder ved den erklærede planmæssige grænse inden for dens tidstolerance. Ur- og måletidsnøjagtighed skal vurderes i forhold til de erklærede grænser. Et påkrævet værn bliver ikke uafhængigt blot ved at køre en anden proces.

**FCC-009 — Opstart og aktivering.** Opstart og genstart SKAL begynde deaktiveret, uden aktiv tildeling. En udtrykkelig lokal autoriseret genaktivering SKAL kun accepteres, hvis alle påkrævede parathedsafgørelser er sande, og en gyldig, ikke udløbet tildeling er accepteret siden opstarten eller den seneste fejl. Genaktivering MÅ IKKE i sig selv forøge loftet. En afvist genaktivering MÅ IKKE ændre den eksisterende aktiverede tilstand. PCS SKAL kun implementere de kombinationer af tilstand og grænse, der fremgår af tabel 1.

**FCC-010 — Valg af grænse.** Når alle parathedsafgørelser er sande, og PCS er aktiveret, SKAL L svare til den aktuelle tildelings loft inden for dens gyldighedsinterval; ellers SKAL L svare til F. Hvis en beskyttelsesanmodning er påkrævet, forbliver det logiske loft F, men den elektriske tilstand er ikke fastslået af dette output. PCS SKAL forhindre, at en optimerings-, overordnet styrings- eller aktivanmodning forøger L. Det interne mål SKAL tage højde for den konfigurerede margen og de erklærede driftsbegrænsninger; målet er ikke et bevis for overensstemmelse.

**FCC-011 — Fejlhåndtering.** Tab af en påkrævet parathedsafgørelse SKAL deaktivere PCS og kassere den aktuelle tildeling, før den kan give yderligere fleksible rettigheder. PCS SKAL anmode om et særskilt vurderet beskyttelsesindgreb, hvis konfigurations-/sekvensgyldighed, måling, aktuatorernes ydeevne, værn, styreejerskab eller bæredygtigt tilbagefald ikke er tilgængeligt. Når kun forbindelses- eller urparathed er falsk, og alle forudsætninger for tilbagefald er opfyldt, SKAL PCS anmode om tilbagefaldsbegrænsning. Registrering af tab SKAL overholde profilens registreringsbudget. Det uafhængige fysiske respons SKAL overholde det fulde responsbudget, målt fra den testdefinerede fejlhændelse, ikke blot fra styringsenhedens alarm.

**FCC-012 — Genopretning.** Genoprettelse af kommunikation, tidssynkronisering eller en anden forudsætning MÅ IKKE genindsætte en kasseret tildeling eller automatisk genaktivere systemet. PCS SKAL kræve en ny gyldig kommando og en udtrykkelig autoriseret genaktivering, når paratheden er vendt tilbage. Det højeste sekvensnummer SKAL overleve fejlen. PCS SKAL afvise kommandoer, så længe en parathedsafgørelse er falsk. Normalt udløb af en tildeling uden fejl deaktiverer ikke PCS; senere accepterede gyldige tildelinger kan blive berettigede, mens det forbliver aktiveret.

**FCC-013 — Ejerskab og overdragelse.** Den vurderede installation SKAL sikre, at kun den autoriserede styrevej kan give eller bevare fleksibel drift. Overdragelse af styringen, planlagt vedligeholdelse og nedlukning SKAL deaktivere eller overdrage til en verificeret afgrænset håndhævelsesvej, før myndigheden frigives; modtageren og dens gældende grænse SKAL verificeres. Forsinkede handlinger fra den tidligere ejer MÅ IKKE forøge den accepterede grænse. Installationen SKAL vurdere fælles afhængigheder og det faktiske respons i slutelementerne.

**Tabel 1 — Ordnet valg af tilstand ved hver vurdering.** Vurdér oppefra og ned. En strengere beskyttelsesfunktion forbliver afgørende uanset disse tilstande. Et fast F er et logisk loft, selv om fysisk håndhævelse ikke er tilgængelig.

| Betingelse | Tilstand | L | Aktiveret / tildeling |
|---|---|---|---|
| Parathed for konfiguration/sekvens, måling, aktuator, værn, ejerskab eller tilbagefald falsk | PROTECTIVE_REQUESTED | F | Falsk / ryddet |
| Ellers forbindelse eller ur falsk | FALLBACK | F | Falsk / ryddet |
| Alt klart; ikke aktiveret | INHIBITED | F | Falsk / bevaret kun hvis nyligt accepteret |
| Alt klart; aktiveret; tildeling aktiv | ENFORCING | Tildelingens loft | Sand / bevaret |
| Alt klart; aktiveret; ingen aktiv tildeling | FALLBACK | F | Sand / bevaret indtil udløb |

6.1 På et enkelt vurderingstidspunkt anvendes først genstart; dernæst parathed og udløb; dernæst kommandovalidering og atomar erstatning; dernæst autoriseret genaktivering; dernæst valg af tilstand og L. En fejl på dette tidspunkt har forrang over kommando eller genaktivering. Paratheden vurderes, før nogen fysisk fleksibel belastning aktiveres. Den logiske referencemodel anvender validerede parathedsafgørelser og syntetiske tidsstempler; den implementerer ikke en rigtig gateway, vagthund eller beskyttelsesaktuator.

## 7 Fysisk ydeevne og bæredygtig optagelse

**FCC-014 — Optagelsesgrundlag.** Før fleksibel drift aktiveres, SKAL installationen påvise et gennemførligt afgrænset respons for den aftalte varighed og de værste vurderede forhold, ved brug af de faktiske regulerbare aktiver, anvendelig energi, effekt, respons og reserver. Tilbagefaldstilfældet SKAL identificere den bæredygtige sluttilstand, efter at et endeligt lager er opbrugt. Ukendt eller utilstrækkelig ydeevne SKAL spærre fleksibel drift. En mærkepladeeffekt eller en optimeringsprognose alene MÅ IKKE gælde som dokumentation for ydeevne.

**FCC-015 — Målt respons.** PCS og dets vurderede eksterne funktioner SKAL opnå den uafhængigt fastlagte elektriske kurve i GP-FCC-02. Den fulde svartid omfatter fejlregistrering, kommunikation, regulering, aktuatorbevægelse og indsvingning. Profilen SKAL definere hændelsesreference, registreringsbudget, fuldt responsbudget og tilladt overgangskurve. Hver nedadgående grænseændring SKAL behandles uafhængigt; en senere nedadgående ændring MÅ IKKE forlænge en tidligere responsfrist. En autoriseret forøgelse kan kun erstatte den gældende tidligere forpligtelse, når den nye tilladelse faktisk bliver gyldig. Hvis ingen overgangstildeling er udtrykkeligt accepteret (`transition_allowed=false`), udledes ingen.

**FCC-016 — Målesikring.** Anlægget SKAL levere en uafhængig referencemåling til verifikation i PoC. Målingens dækning, fortegn, CT/VT-omsætningsforhold, usikkerhed, tidsafstemning, interval, kvalitet og håndtering af manglende data SKAL verificeres. Kvittering, anmodet aktiveffekt og beregnet batterieffekt MÅ IKKE træde i stedet for målt PoC-import. Instrumentet skal ikke antages at være nøjagtigt blot fordi to softwareprocesser er enige.

**FCC-017 — Slutindgreb.** Installationen SKAL verificere det fulde afgrænsede respons, herunder delvis eller mislykket aktuering, tab af styringsenhedens udførelse eller styreforsyning, tab af påkrævet måling og relevante fælles afhængigheder. En beskyttelsesanmodning eller en alarm MÅ IKKE behandles som opnået elektrisk overensstemmelse. Beskyttelseskonstruktionen SKAL respektere gældende krav til personsikkerhed, elektrisk beskyttelse og kritiske belastninger. Hvis de ikke kan forenes, er installationen ikke berettiget til denne profil.

**FCC-018 — Genopretning af belastning og servicekvalitet.** PCS SKAL overholde den aktuelle gældende grænse under genopretning og genopladning. Profilen SKAL angive den tilladte genopretningshastighed og den særskilt vurderede genopretningspolitik. En kommanderet forøgelse af det interne effektmål MÅ IKKE overstige profilens maksimale genopretningsrampe; et anlæg med en anden påkrævet genopretningsmetode skal dokumentere det godkendte samspil og forblive inden for denne grænse. Installationen SKAL registrere anvendelig ekstra kapacitet, begrænsningens varighed, tilgængelighed, energireserve og kundeafbrydelser adskilt fra overholdelsen af den elektriske grænse; ingen mindste nyttekapacitet er underforstået af et S1-overensstemmelseskrav.

## 8 Dokumentation og afgørelser

**FCC-019 — Hændelsesregistre.** PCS SKAL bevare eller eksportere et tidsafstemt register over profilens og konfigurationens identitet, modtaget tildeling og valideringsresultat, parathedsovergange, gældende grænse, driftstilstand, kommandohandlinger, endelig tilbagemelding, målerprøver og datakvalitet. Kilde- og afledte data SKAL kunne skelnes. Uafhængige testmålinger SKAL opbevares adskilt fra styringsenhedens rapporterede målinger.

**FCC-020 — Dækning og usikkerhed.** Vurderingsorganet SKAL anvende observationsreglerne i GP-FCC-02. Manglende, forældede, uafstemte eller usikre data MÅ IKKE fastslå overensstemmelse. En observeret overtrædelse SKAL forblive synlig, selv om andre intervaller er uverificerede. Middelværdidannelse af målinger MÅ IKKE skjule overtrædelser inden for det observationsvindue, der er defineret i profilen.

**FCC-021 — Dokumentationens integritet og tilgængelighed.** Dokumentation SKAL knyttes til den præcist testede implementering, konfiguration, stimulus, instrument og tidsbasis. Vurderingsorganet SKAL registrere kontrolsummer og opbevaring af eksporterede optegnelser. Svigt i logning SKAL erklæres og MÅ IKKE deaktivere påkrævet håndhævelse. Tab af påkrævet dokumentation SKAL håndteres efter den aftalte driftspolitik; en kontrolsum fastslår ikke den fysiske sandhed.

**FCC-022 — Adskilte afgørelser.** Resultatregistret SKAL være i overensstemmelse med result.schema.json og skelne mellem testafgørelse, observeret elektrisk status, ydeevne, driftstilstand og dokumentationskvalitet. En negativ test kan bestås, fordi en fejl blev korrekt afvist eller håndteret, selv om den observerede elektriske status er NON_COMPLIANT. Intet testkrav MÅ støttes på en test, der ikke er udført eller er blokeret.

## 9 Vurdering og livscyklus

**FCC-023 — Kravets omfang.** Leverandøren SKAL erklære den understøttede udgave og profil, testet hardware/software/konfiguration, grænseflade, installationsgrænse, undtagelser og dokumentation. Et logisk overensstemmelsestestresultat er ikke en fysisk typevurdering, anlægsaccept eller et lovbestemt certifikat. Et krav SKAL angive, hvilket vurderingsniveau i GP-FCC-02 der er gennemført.

**FCC-024 — Ændringer.** Leverandøren og anlægsejeren SKAL vedligeholde en ændringsklassificering: A, parameter inden for et allerede vurderet interval med dokumenteret validering; B, adfærds-/softwareændring, der kræver regressionsprøvning og berørte fysiske tests; C, ændring af anlæg eller aktiv/topologi, der kræver installationsgennemgang og berørte idriftsættelsestests; D, ændring af vurderingens omfang, der kræver det uafhængige organs afgørelse. Uklassificerede ændringer SKAL suspendere fleksibel aktivering eller det berørte krav, indtil de er gennemgået. Operatøren og ethvert certificeringsorgan bevarer deres egen ændringsgodkendelsesbeføjelse.

**FCC-025 — Driftsansvar.** Tilslutningshaveren SKAL bevare ansvaret for tilslutningen og den accepterede driftsplan for anlægget. Leverandøren SKAL levere dokumenterede procedurer for idriftsættelse, periodisk verifikation, hændelsesrapportering, support og konfigurationsgenopretning. Den gældende operatør og det uafhængige vurderingsorgan SKAL selv afgøre deres accept og anerkendelse. Anlægsgodkendelse ligger uden for forfatterens beføjelse.

## 10 Indførelse og udvidelse

10.1 Implementeringer kan bruge andre interne repræsentationer og grænseflader, hvis de gengiver S1-semantikken og leverer den krævede dokumentation. S1 specificerer ikke en kommunikationsprotokol, et sikkerhedsintegritetsniveau, udstyrets mærkedata eller et certificeringsmærke. Den faktiske fjernstyringsprofil og dens sikkerhedsvurdering hører under anlæggets godkendelsesproces. Ingen proprietær GridPass-tjeneste er nødvendig for at implementere de kanoniske registre.

10.2 En fremtidig profil for planlagte tildelinger over flere intervaller, tovejs effekt, begrænsninger for flere PoC eller dynamisk tilbagefald skal definere sit eget skema, sin egen semantik og sine egne tests. Den må ikke præsenteres som S1 under en uændret version.

## 11 Overensstemmelseserklæring

En implementering SKAL angive, hvilke gældende FCC-krav der er vurderet. Overensstemmelseserklæringen SKAL opregne hvert krav og dets test- eller inspektionsresultat, herunder undtagelser og hindringer, og identificere den nøjagtige profil og vurderingsgrænse. Kun en fuldstændig gældende vurdering kan støtte et krav om overensstemmelse inden for dette omfang. Et offentligt udkast, skemavalidering eller en bestået referenceorakelsuite MÅ IKKE beskrives som et produktcertifikat eller en tilladelse til tilslutning.

## Informativ litteraturliste

Disse kilder har ligget til grund for adskillelsen af krav, datamodeller og verifikation. De er ikke overtaget i sin helhed, og ophavsretten til dem tilhører deres respektive ejere. Der gøres ikke krav på EN-overensstemmelse punkt for punkt.

- ENA EREC G100 Issue 2 Amendment 2 (april 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification og https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Direktiv (EU) 2024/1711, ændring, der indsætter artikel 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18. november 2026), officielt offentligt anvendelsesområde (kun nordamerikansk reference): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ og https://www.rfc-editor.org/info/rfc8174/
