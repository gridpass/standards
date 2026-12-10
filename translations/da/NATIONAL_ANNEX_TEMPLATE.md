> Toto je strojovo podporovaný preklad vydania GP-FCC 0.2.1 (anglicky), ktorý zatiaľ neskontroloval inžinier, ktorého materinským jazykom je slovenčina. Jediným autoritatívnym znením je anglický text. Opravy sú vítané na https://github.com/gridpass/standards.


# GP-FCC: skabelon til national bilagstekst

**Informativ | Udgave 0.2.1 | 10. december 2026**

GP-FCC 01 fastlægger adfærden for en styring til fleksibel tilslutning og overlader tallene til en profil (GP-FCC 01, 4.2: »Der findes ingen universelle grænser for svartid eller overskridelse i S1«). En national bilagstekst er stedet, hvor en regulator, en systemoperatør eller et nationalt standardiseringsudvalg fastsætter disse tal og angiver de nationale regler, der gælder. Én bilagstekst pr. land, eller pr. operatør, hvor nationale regler overlader valget til operatørerne.

Kopiér denne fil til `national/<country code>/ANNEX.md`, udfyld hver række, og indsend den som pull request eller offentliggør den selv. En tom række betyder »ikke afgjort«; en anlægsprofil kan ikke støtte sig til en uafgjort parameter.

## A. Identitet

| Punkt | Angivelse |
|---|---|
| Land og, hvor det er relevant, operatør eller region | |
| Udstedende organ og dets beføjelse til at udstede denne bilagstekst | |
| Henvist GP-FCC-udgave og -profil (for eksempel 0.2, S1) | |
| Bilagstekstens version, dato og status (udkast, høring, i kraft) | |
| Kontaktperson for kommentarer | |
| Sprog for den bindende tekst | |

## B. Retsgrundlag og anvendelsesområde

| ID | Beslutning | Angivelse |
|---|---|---|
| NA-01 | Nationalt instrument, der tillader fleksible tilslutningsaftaler (lov, netkodeks, tarifafgørelse, operatørregel), med henvisning | |
| NA-02 | Kundeklasser, spændingsniveauer og tilslutningskapaciteter, som bilagsteksten gælder for | |
| NA-03 | Hvem er »operatøren« og »myndigheden« i GP-FCC 01 FCC-004 (distributionsoperatør, transmissionsoperatør, en delegeret platform) | |
| NA-04 | Nationale regler, der har forrang over GP-FCC (GP-FCC 01, 2.3), opregnet med henvisning | |
| NA-05 | Funktioner uden for S1, som de nationale regler kræver derudover (eksportbegrænsning, reaktiv effekt, faseström; GP-FCC 01, 1.3), og de dokumenter, der styrer dem | |

## C. Nationalt bestemte parametre

Hver parameter er et felt i anlægsprofilen (`schemas/profile.schema.json`). Angiv en fast værdi, et tilladt interval eller den regel, hvorefter operatøren fastsætter den for et anlæg. Angiv reglens kilde.

| ID | Profilfelt | Betydning | National værdi, interval eller regel |
|---|---|---|---|
| NA-10 | `fallback_w` | Hvordan tilbagefaldsloftet F udledes (for eksempel den faste kapacitet i tilslutningsaftalen) | |
| NA-11 | `max_import_w` | Hvordan det maksimale loft M udledes | |
| NA-12 | `max_allowance_ms` | Længste gyldighed af én tildeling | |
| NA-13 | `detection_budget_ms` | Længste tid til at registrere tab af en parathedsbetingelse | |
| NA-14 | `response_budget_ms` | Længste tid fra hændelsen til import på eller under den reducerede grænse, inklusive registrering | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Om importen må forblive over den reducerede grænse i løbet af responsbudgettet, og hvilket loft der så gælder | |
| NA-16 | `measurement_interval_ms` | Middelværdiinterval for referencemålingen | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Tilladt måleusikkerhed og den mindste reguleringsmargen | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Vurderingsperiode og største alder af måling og af operatørvejens tilstand | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Tidskvalitet | |
| NA-20 | `max_recovery_ramp_w_per_s` | Hurtigste tilladte stigning i import, efter en begrænsning ophører | |

## D. Grænseflade, måling og beskyttelse

| ID | Beslutning | Angivelse |
|---|---|---|
| NA-30 | Fjernstyringsgrænseflade, der bærer tildelingen (protokol, udgave, operatørprofil), og dens afbildning på den kanoniske kommando (`schemas/command.schema.json`) | |
| NA-31 | Hvordan en kommandos oprindelse valideres, og hvilke sikkerhedskrav der gælder (FCC-004) | |
| NA-32 | Godkendte tidskilder og politikken ved tab af ur (FCC-007) | |
| NA-33 | Referenceinstrument: krævet nøjagtighedsklasse, ejerskab, og om afregningsmåleren må anvendes (FCC-016) | |
| NA-34 | Hvornår en uafhængig beskyttelsesfunktion er påkrævet, og hvilke slutindgreb der er tilladt (FCC-011, FCC-017) | |
| NA-35 | Genaktivering: hvem der må autorisere den, og hvordan (FCC-009, FCC-012) | |

## E. Vurdering og livscyklus

| ID | Beslutning | Angivelse |
|---|---|---|
| NA-40 | Vurderingsniveauer i GP-FCC 02 (L0 til L3), der kræves før drift, pr. kundeklasse | |
| NA-41 | Organer, der er anerkendt til at vurdere, og grundlaget for anerkendelsen | |
| NA-42 | Om en typevurdering (L2) fra et anerkendt organ i et andet land accepteres | |
| NA-43 | Interval for periodisk verifikation, og hvad der udløser fornyet vurdering (FCC-024) | |
| NA-44 | Opbevaringsperiode for dokumentation, hvem der må have adgang til optegnelserne, og databeskyttelsesgrundlaget (FCC-019, FCC-021) | |
| NA-45 | Indberetning af hændelser og af intervaller i strid med kravene: til hvem og hvor hurtigt (FCC-025) | |
| NA-46 | Følgen af et interval i strid med kravene i henhold til tilslutningsaftalen (kun henvisning; kommercielle vilkår forbliver uden for GP-FCC) | |

## F. Hvad en bilagstekst ikke kan ændre

En bilagstekst fastsætter værdier og udpeger myndigheder. Den ændrer ikke den adfærd, der gør to implementeringer udskiftelige. Følgende gælder i alle lande (GP-FCC 01, 2.3):

1. En ugyldig, forsinket, genafspillet eller ikke-autentificeret kommando lemper aldrig en grænse (FCC-005).
2. En ny accepteret tildeling erstatter den forrige fuldstændigt (FCC-006).
3. Uden en gyldig, aktiv tildeling og fuld parathed er grænsen tilbagefaldsloftet F (FCC-007, FCC-010).
4. Tab af en parathedsbetingelse deaktiverer styringen og kasserer tildelingen (FCC-011).
5. Intet genoprettes automatisk: der kræves en ny kommando og en autoriseret genaktivering (FCC-012).
6. Overensstemmelse vurderes ud fra en uafhængig måling i tilslutningspunktet, hvor usikkerheden tæller imod anlægget (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Testafgørelse, elektrisk status og dokumentationskvalitet registreres hver for sig (FCC-022).

Et nationalt behov, der strider mod et af disse punkter, er en kommentar til specifikationen, ikke en post i bilagsteksten. Rejs den som en issue, så den næste udgave kan afgøre sagen for alle.

## G. Afvigelser og åbne punkter

| Afsnit eller felt | National afvigelse eller åbent spørgsmål | Begrundelse | Rejst opstrøms (link til issue) |
|---|---|---|---|
| | | | |
