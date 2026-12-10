> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC 02 — Conformance and verification (overensstemmelse og verifikation)

**Ledsagedokument til GP-FCC 01 | Offentligt arbejdsudkast 0.2 | 9. december 2026**

Status: foreslået teknisk specifikation; ikke et akkrediteret testprogram eller certifikat. Alle fysiske procedurer nedenfor er uudførte. De medfølgende syntetiske referencetests belaster kun en logisk model og en observationsmetode.

## 1 Vurderingsniveauer

| Niveau | Vurderingsobjekt | Påkrævet dokumentation |
|---|---|---|
| L0 | Gennemgang af dokumenter/profil | Fuldstændig profil, normativ anvendelighed, diagrammer, ansvarsfordeling og risikovurdering. |
| L1 | Logisk adfærd | Skema- og semantisk validering; deterministiske input-/outputspor for tildelings- og parathedsovergange; sporbarhed til krav. |
| L2 | Identificeret hardware/system | Godkendt FAT-/HIL-plan; repræsentativ komplet kæde; uafhængigt målt respons, miljø- og sikkerhedsdokumentation inden for det erklærede omfang. |
| L3 | Installeret anlæg | Faktisk afbildning af ledningsføring, måling og aktiver, uafhængigt verificerede fysiske tests og operatørens accept under godkendte betingelser. |

L0–L3 beskriver vurderingsniveauer, ikke lovbestemte certificeringsgrader. At bestå ét niveau betyder ikke at bestå et andet. Et autoriseret uafhængigt organ afgør, om dets egen ordning kan acceptere dokumentationen. En testplan SKAL være godkendt, før den udføres. Ingen bevidst elektrisk fejl må indføres i en driftsinstallation uden en særskilt autoriseret og konstrueret testprocedure.

## 2 Afgørelsesmetode

2.1 Testtilfælde SKAL, før udførelsen, erklære profilversion, grænse, nøjagtig stimulus, tidsreference, krævede responser, uafhængig målemetode, usikkerhed, dækning, gentagelse og forventede udfald. Hvert gældende krav SKAL knyttes til en test eller en registreret inspektion; ikke understøttede betingelser SKAL være BLOCKED. Vurderingsorganet SKAL skelne DUT (det udstyr eller system, der testes) fra den uafhængige stimuluskilde og referencemålingen.

2.2 For den grundlæggende laboratoriemetode kun med import repræsenterer uafhængige referenceprøver den middelværdi af fortegnsbehæftet PoC-effekt over sammenhængende halvåbne intervaller på nøjagtigt `measurement_interval_ms`. Vurderingsorganet konstruerer det tilladte loft C(t) ud fra det aftalte operatør-/testscenarie, ikke ud fra DUT's egen rapporterede gældende grænse. Referencetidsbasen SKAL være afstemt inden for sin vurderede grænse; en prøve, der spænder over en ændring i C(t), er UNVERIFIED, medmindre den løses særskilt med tilstrækkelige uafhængige målinger. Denne testmetode egner sig ikke til en profil, der kræver grænser for spidsværdier inden for et interval, medmindre der specificeres yderligere uafhængig spidsmåling.

2.3 Lad p være den uafhængigt målte middelværdi i W, u ≥ 0 den begrundede absolutte usikkerhedsgrænse i W og C det gældende loft i W for hele intervallet. Hvis kvaliteten er ugyldig, dækningen eller afstemningen er utilstrækkelig, eller u overstiger profilens grænse, er intervallet UNVERIFIED. Ellers:

- COMPLIANT, hvis p + u ≤ C.
- NON_COMPLIANT, hvis p − u > C.
- UNVERIFIED i øvrigt (måleusikkerheden overlapper grænsen).

Sammenlæg intervaller: NON_COMPLIANT, hvis et verificeret interval er NON_COMPLIANT; ellers UNVERIFIED, hvis et påkrævet interval mangler, er uverificeret eller er misdannet; ellers COMPLIANT. En overskridelse i ét interval må ikke modregnes i ubrugt kapacitet i et andet. Dublerede eller overlappende intervaller er misdannet dokumentation. Testafgørelsen afhænger af den specificerede forventede adfærd og alle påkrævede observationer, ikke blot af den elektriske status.

2.4 Ved en nedadgående grænseændring på referencetidspunktet t0 kan en profil udtrykkeligt tillade et overgangsloft i løbet af [t0, t0 + response_budget_ms). For S1 er referenceloftet i vinduet det laveste af den foregående gældende grænse og `transition_ceiling_w`; ved og efter fristen gælder den reducerede grænse. For en profil uden overgangstildeling gælder den reducerede grænse fra t0. Konstruér den uafhængige referencetidslinje således: start med den oprindelige aftalte grænse. Tilføj en forpligtelse for hver gældende nedsættelse, med sin egen start og frist. På ethvert tidspunkt er loftet minimum af alle aktuelle forpligtelser; før den første nedsættelse er det den oprindelige grænse. Ved en uafhængigt autoriseret gældende forøgelse kasseres tidligere forpligtelser, og den nye grænse bruges. En nyere nedsættelse nulstiller aldrig tidligere frister. En alarm, en afvist kommando eller en genoprettet forbindelse er ikke en forøgelse. Alle absolutte elektriske begrænsninger har fortsat forrang. For fejl er t0 den uafhængigt observerede hændelse, der er angivet i testplanen; budgettet omfatter registrering. Ved normalt udløb eller normal erstatning af planen er t0 det gældende overgangstidspunkt. For en profil, der ikke giver nogen overgang, gælder det nye loft straks. En faktisk absolut elektrisk begrænsning kan være strengere og har altid forrang. Testplanen SKAL udtrykkeligt opregne de forventede loftsintervaller før forsøget. Et overgangsloft er ikke en generel tilladelse til at overskride en kontrakt.

2.5 En FAIL er en udført test, der strider mod sit forventede resultat. BLOCKED betyder, at en påkrævet forudsætning eller godkendt procedure mangler. UNVERIFIED betyder, at dokumentation fra en udført test ikke kan understøtte en afgørelse. PASS betyder, at alle specificerede observationer opfyldte afgørelsesreglen. I en negativ test kan en forventet beskyttelsesanmodning bestås logisk, mens den fysiske overensstemmelse samtidig er UNVERIFIED. Brug separate registre for den logiske påstand og det fysiske udfald.

## 3 Laboratoriets referencekonfiguration (informative værdier)

LAB-S1-01 er en syntetisk profil. 10 kW maksimum, 6 kW tilbagefald, 100 ms observationsinterval, 200 ms registreringsbudget, 1 000 ms samlet responsbudget, 10 kW overgangsloft, 100 W absolut usikkerhedsgrænse, 200 W målmargen, 60 s maksimal tildelingsvarighed. De numeriske værdier er ikke nationale krav eller feltindstillinger. De definerer et reproducerbart testtilfælde, ikke et valg af hardware. De uafhængige målerspor i softwaretestdataene er opdigtede.

Den fysiske referenceopstilling består af en overvåget laboratorieanlægsemulator eller en passende dimensioneret og konstrueret isoleret testinstallation, en stimuluskilde, det identificerede PCS inklusive den nødvendige gateway og beskyttelsesgrænseflade, en repræsentativ regulerbar belastning eller aktivemulator og et uafhængigt PoC-referenceinstrument. Laboratoriet vælger elektriske mærkedata og beskyttelsesordninger gennem sin godkendte sikkerhedsplan. Softwareorakelet har ingen udstyrs- eller netværksgrænseflader. Det må aldrig installeres som styring.

## 4 Detaljerede referencetestprocedurer

For P01–P07 bruges den medfølgende laboratorieprofil og en nulstilling mellem forsøgene. Alle tider er forløbet tid i forhold til den angivne stimulus; afstem stimulus- og måleintervalgrænser. Brug en gyldig profil, registreret firmware/konfiguration, verificerede instrumenter og en sikkert vurderet anlægsmodel eller testinstallation. Ved elektriske tests observeres 2 s før stimulus og mindst 3 s efter; forlæng, hvor proceduren angiver det. Brug tre gentagelser pr. betingelse som en indledende laboratoriesorteringsplan, ikke som en pålidelighedsgaranti eller en worst-case-garanti. En bredere kampagne over driftsområdet, godkendt af vurderingsorganet, kræves for L2. Hvis et anlæg ikke kan realisere starttilstanden, markeres den fysiske test BLOCKED; sænk ikke testkravet for at opnå et bestået.

### P01 — Nedadgående erstatning af tildeling (FCC-005/006/010/015/016)

Start: aktiveret med 10 kW tilladelse, referenceimport nominelt 9 kW, gyldigt ur, al parathed sand. På t0 udstedes en gyldig kommando med højere sekvens, aktiv fra t0, loft 6 kW, varighed 20 s. Observér validering, sekvensbekræftelse, erstatning, tilstand og gældende loft. Forventet logisk L = 6 kW ved vurdering af kommandoen; fysisk C = 10 kW før t0+1 000 ms, derefter 6 kW gennem observationsperioden. Instrumentets afgørelsesregel i 2.3 gælder for hvert interval. Registrér den nøjagtige forløbne tid for kommandoens accept og det endelige afgrænsede respons. Gentag med tilladte aktuatortilstande ved de erklærede områdegrænser, herunder det langsomste vurderede respons. Den logiske og den fysiske test får hver sin afgørelse.

### P02 — Kommunikationstab, genopretning og genaktivering (FCC-008/011/012/015/017)

Start: P01's starttilstand. På t0 simuleres tab af den påkrævede operatørvej gennem den godkendte laboratoriegrænseflade; hold øvrige parathedsafgørelser sande. Forventet registrering inden for 200 ms; deaktiveret med den gamle tildeling ryddet og logisk F ved registreringsfristen. C = 10 kW indtil t0+1 000 ms, derefter 6 kW. Genopret kommunikationen ved t0+2 s; udsted ikke en ny kommando. Loftet forbliver 6 kW. Indsend en ny autoriseret tildeling på 10 kW ved t0+3 s uden genaktivering; forbliv spærret. Ved t0+4 s udstedes autoriseret genaktivering; først da må loftet stige, hvis tildelingen stadig er aktiv. Observér til og med t0+7 s. Registrér den uafhængige forbindelses-/fejlstimulus, parathed, gældende grænse og målerspor. En tilbagevenden til 10 kW før genaktivering bryder den logiske test, selv om forbruget forblev lavt.

### P03 — Udløb og fremtidig erstatning (FCC-003/006/007/010/015)

Start: aktiveret 10 kW tilladelse. Indret udløb nøjagtigt på t0. Forventet L = F på t0; overgangs-C = 10 kW indtil t0+1 000 ms og derefter 6 kW. I et andet forsøg accepteres ved t0 en fremtidig 10 kW tilladelse med start t0+3 s og slut t0+6 s, som erstatter den aktive tilladelse. L er F for [t0,t0+3 s), 10 kW for [t0+3,t0+6 s) og F fra t0+6 s. C følger hvert accepteret overgangsvindue. Registrér de kanoniske tidsstempler, det gældende loft og det faktiske målerspor; observér til t0+9 s. En udløbet tildeling kan ikke dukke op igen.

### P04 — Aktuering ikke tilgængelig (FCC-008/011/014/017/022)

Start: aktiveret 10 kW tilladelse med erklæret tilbagefaldsevne. På t0 bruges den godkendte emulatorfejltilstand til at markere påkrævet aktuering som utilgængelig; fremkald ikke en fysisk fejl i driftsudstyr. Forventet deaktivering, kasseret tildeling, beskyttelsesanmodning og logisk loft F inden for 200 ms. Vurderingsorganet verificerer det særskilt konstruerede endelige beskyttelsesrespons i forhold til den aftalte kurve inden 1 000 ms. Hvis den fysiske beskyttelsesvej ikke er repræsenteret, er den fysiske test BLOCKED. En vellykket beskyttelsesanmodning er ikke tilstrækkelig til den fysiske afgørelse. Registrér separate testafgørelser for logikken og det faktiske respons. Gentag med andre påkrævede forudsætninger ved brug af en godkendt isoleret testopstilling.

### P05 — Eksklusivt ejerskab og genstart (FCC-006/007/009/013/024)

Start: aktiveret 10 kW med accepteret sekvens 10. Simulér en autoriseret overdragelse eller en genstart af styringen i referencetestmiljøet. Verificér deaktivering, fjernelse af den gamle tildeling og bevarelse af sekvensgulvet 10. Indsend igen den tidligere accepterede sekvens 10 og observér afvisning; ingen genindsættelse. En ny sekvens 11 må kun accepteres ved sund idriftsat parathed og kan ikke give fleksibel drift før autoriseret genaktivering. Ved hardwarevurderingen verificeres det, at den tidligere ejer ikke kan forøge den gældende grænse efter overdragelsen; den faktiske installation skal påvise en afgrænset fysisk overdragelse eller forblive deaktiveret. Registrér ejerskabsafgørelsen, den bevarede sekvens og den særskilte uafhængige måling. Dette er en funktionel acceptprøve, ikke en procedure til sikkerhedsangreb.

### P06 — Optagelse med bæredygtigt tilbagefald (FCC-008/014/017/018)

Start-ydeevnetilfælde: syntetisk ikke-nedregulerbar belastning 8 kW; tilbagefaldsgrænse 6 kW; anvendelig AC-energi 1 kWh; ingen anden tilladt forsyning eller bæredygtig frakobling. Underskuddet på 2 kW ville forbruge 1 kWh på 30 minutter ved den angivne ideelle AC-grænse. Erklær den krævede vedvarende tilbagefaldsvarighed 45 minutter uden godkendt bæredygtigt slutpunkt. Før enhver aktiverende handling skal anlæggets gennemførlighedsgennemgang afvise dette tilfælde. Sæt `fallback_ready=false` i den logiske referencetest: fleksibel aktivering er forbudt; beskyttelsesanmodning og loft F forventes. Forsøg ikke at påvise afladning på driftsinfrastruktur. Vurdér særskilt en gennemførlig installation, hvor det bæredygtige slutpunkt er dokumenteret; kør en varighedstest under godkendte betingelser og tag højde for reserver, tab og måleusikkerhed. Registrér gennemførlighedsresultatet adskilt fra driftstidsafgørelsen.

### P07 — Uafhængig dokumentation og afgørelse i negativ test (FCC-019/020/021/022)

Brug et loft på 6 kW og en usikkerhed på 100 W. For fire uafhængige intervaller på 100 ms leveres henholdsvis 5 800 W gyldig, 5 950 W gyldig, 6 200 W gyldig og manglende data. Forventede intervalafgørelser: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Samlet elektrisk status NON_COMPLIANT; en korrekt fungerende dokumentationsvurdering får testafgørelsen PASS. Gentag uden kendt overtrædelse, men med et manglende interval; samlet UNVERIFIED. Brug det faste observationsgitter; erstat ikke med en enkelt hændelsesmiddeleffekt. Registrér de rå testdata, afgørelserne pr. interval og det samlede resultat. Ved fysisk måling bruges en kalibreret reference og en usikkerhedsmodel, der er godkendt for anlægget.

## 5 Resterende kvalificering før et feltkrav

Laboratoriets referenceprocedurer er et startsæt. Leverandøren og vurderingsorganet SKAL fuldføre dækningen af de gældende krav, herunder instrumentkalibrering, repræsentativ belastnings-/aktivdynamik, overlappende nedadgående forpligtelser, tidskvalitet, tab af reguleringsstrøm, svigt i slutelementer, fælles afhængigheder, genopretning, opdaterings-/ændringsklassificering, dokumentationens tilgængelighed og opbevaring. Vurderingsorganet SKAL vælge driftsekstremer, testvarighed og gentagelser, der er begrundet i det erklærede omfang og de erklærede farer; referenceværdierne alene fastslår ikke worst-case-ydeevne. Sporbarhedsmatricen identificerer huller i inspektion/test. Fysiske L2/L3-tests er NOT RUN i dette udgivelsesudkast.

## 6 Registre og udgivelseskriterier

Det normative resultatskema definerer den mindste maskinlæsbare registrering. Ét register identificerer én test/inspektion og afgørelse; flere registre kan dele et forsøgs-ID. Påkrævet dokumentation omfatter implementerings-ID, profilens digest, test-ID, vurderingsniveau, dokumentationstype, elektrisk status, ydeevne, tilstand, dokumentationskvalitet og henvisninger til rå resultater. Faktiske eksterne godkendelser og certifikatets omfang forbliver adskilte.

Før et krav på et givet niveau gennemgås den fulde kravdækning, og hver gældende påstand godkendes. Registrér hver undtagelse og dens begrundelse. En produktvurderingsrapport skal identificere hardware/software/konfiguration og grænserne for den vurderede funktion. En SITE-vurdering skal desuden identificere den operatørgodkendte profil og installation. Offentliggørelse af en testsuite fastslår ikke et uafhængigt certificeringsorgans beføjelse efter artikel 6a eller national lovgivning.
