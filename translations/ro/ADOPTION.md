> Aceasta este o traducere asistată automat a ediției 0.2.1 (în limba engleză) a GP-FCC, care nu a fost încă revizuită de un inginer vorbitor nativ de limbă română. Singura versiune autorizată este textul în limba engleză. Corecturile sunt binevenite la https://github.com/gridpass/standards.

# Trecerea unei țări la acorduri flexibile de racordare

**Ghid pentru ministere, autorități de reglementare și operatori de sistem | Informativ | Ediția 0.2.1 | 10 decembrie 2026**

Acest ghid nu constituie consultanță juridică. Faptele juridice și naționale au fost citite din sursele citate la 10 decembrie 2026 și se pot schimba; verificați sursa înainte de a vă baza pe un rând.

## 1 Lacuna pe care o acoperă această specificație

Capacitatea de rețea pentru fabrici noi, centre de date, stații de încărcare și instalații de stocare este insuficientă în mare parte a Europei. Un acord flexibil de racordare permite unui amplasament să se racordeze acum, cu condiția să își limiteze puterea atunci când rețeaua este congestionată.

Dreptul Uniunii cere deja acest lucru. Directiva (UE) 2024/1711 a introdus articolul 6a în Directiva (UE) 2019/944. Autoritatea de reglementare sau, dacă un stat membru a stabilit astfel, o altă autoritate competentă „elaborează un cadru pentru operatorii de transport și de sistem și operatorii de distribuție pentru a oferi posibilitatea de a încheia acorduri flexibile de racordare în zonele în care capacitatea de rețea pentru noi racordări este limitată sau inexistentă”. Același articol se încheie cu o propoziție tehnică:

> „Utilizatorul sistemului care se racordează printr-o racordare flexibilă la rețea are obligația să instaleze un sistem de control al puterii certificat de un organism de certificare autorizat.”

Directiva nu definește nici „sistem de control al puterii”, nici „organism de certificare autorizat”. În textele naționale citite de noi, numai proiectul de lege neerlandez de punere în aplicare și ordinul danez privind acordurile flexibile de racordare reiau cerința unui controler certificat, iar niciunul nu spune ce trebuie să facă controlerul, cât de repede, ce se întâmplă când legătura cu operatorul cade sau cum se măsoară conformitatea. Prin urmare, fiecare operator își scrie propriul răspuns, fiecare producător construiește după mai multe, iar un certificat dintr-o țară nu înseamnă nimic în următoarea.

GP-FCC este un răspuns gata făcut la această propoziție: un contract de comportament pentru sistemul de control al puterii (GP-FCC 01) și o metodă de evaluare a acestuia (GP-FCC 02). Este deschis, liber de utilizat și nelegat de niciun furnizor sau protocol.

## 2 Cine decide ce

| Întrebare | Decide | Unde se consemnează |
|---|---|---|
| Pot operatorii să ofere racordări flexibile, cui și când devin ferme? | Legiuitorul și autoritatea de reglementare | Cadrul național în temeiul articolului 6a |
| Cât din capacitate este fermă și cât flexibilă, în ce intervale de timp, la ce tarif de rețea? | Operatorul și clientul, în cadrul reglementat | Contractul de racordare |
| Ce trebuie să facă controlerul clientului când primește o limită, pierde legătura, repornește sau cade? | **GP-FCC 01** | Cerințele FCC-001 până la FCC-025 |
| Cât de repede, cu ce precizie, prin ce interfață, cu ce contor? | Autoritatea de reglementare sau operatorul | Anexa națională (vezi `NATIONAL_ANNEX_TEMPLATE.md`) |
| Cum se evaluează un controler și ce dovezi arată că o limită a fost respectată? | **GP-FCC 02** | Nivelurile L0 până la L3, procedurile P01 până la P07 |
| Cine poate evalua și certifica? | Statul membru | Anexa națională, intrările NA-41 și NA-42 |
| Cât costă o încălcare? | Operatorul și clientul | Contractul de racordare, în afara GP-FCC |

Specificația stă intenționat în afara alocării capacității, a tarifelor și a piețelor. O țară o poate adopta fără a schimba nimic din acestea.

## 3 Tranziția în șase etape

1. **Stabiliți cadrul.** Transpuneți articolul 6a: cui i se poate oferi o racordare flexibilă, criteriile de trecere la racordare fermă și când un acord flexibil poate fi permanent.
2. **Faceți trimitere la o specificație de comportament.** În cadru sau în condițiile de racordare ale operatorilor, numiți specificația tehnică pe care trebuie să o îndeplinească sistemul de control al puterii. Secțiunea 4 oferă o formulare model.
3. **Completați anexa națională.** Stabiliți valorile determinate la nivel național: timpul de răspuns, precizia măsurării, interfața care transmite limita, regula regimului de rezervă. Șablonul enumeră fiecare decizie, în total 29. O primă versiune poate acoperi o singură categorie de clienți la un singur nivel de tensiune.
4. **Numiți evaluatorii.** Decideți ce organisme pot evalua un controler și dacă o evaluare din alt stat membru este acceptată. Acceptarea reciprocă a evaluării de tip (nivelul L2) este ceea ce face ca o specificație comună să merite efortul.
5. **Pilotați.** Rulați un număr mic de racordări reale cu unul sau doi operatori. Publicați anexa națională, rezultatele evaluării și problemele constatate. Trimiteți problemele în amonte, sub formă de comentarii la specificație.
6. **Faceți-o implicită.** Introduceți trimiterea în condițiile standard de racordare, stabiliți o dată de la care noile racordări flexibile o respectă și revizuiți anexa în fiecare an.

Etapele 2–4 nu necesită legi noi în majoritatea sistemelor; ele se regăsesc în condițiile operatorilor aprobate de autoritatea de reglementare.

## 4 Text de referință model

Formulare ilustrativă pentru cadrul unei autorități de reglementare sau pentru condițiile de racordare ale unui operator. Adaptați-o la practica națională de redactare.

> **Sistem de control al puterii.** (1) Un utilizator de sistem racordat în temeiul unui acord flexibil de racordare instalează și întreține un sistem de control al puterii conform cu GP-FCC, ediția [edition], profilul [profile], completat de anexa națională [reference].
>
> (2) Conformitatea se demonstrează printr-o evaluare la nivelurile cerute de anexa națională, efectuată de un organism recunoscut în temeiul [national rule]. O evaluare de tip emisă într-un alt stat membru pentru aceeași ediție și același profil se acceptă pentru părțile pe care anexa națională nu le modifică.
>
> (3) Operatorul de sistem indică limita, perioada sa de valabilitate și capacitatea de rezervă în forma definită de GP-FCC. Respectarea unei limite se determină pe baza măsurării la punctul de racordare, prin metoda din GP-FCC 02.
>
> (4) Această clauză nu înlocuiește cerințele de protecție, de siguranță și de calitate a energiei electrice aplicabile racordării.

O trimitere trebuie să numească o ediție exactă. GP-FCC este în prezent un proiect de lucru; un proiect-pilot îl poate cita, iar condițiile generale obligatorii ar trebui să aștepte o ediție stabilă (secțiunea 7).

## 5 Situația în Europa

Ghidul Comisiei privind racordările eficiente și la timp la rețea (C/2025/6703, decembrie 2025) numără 15 state membre cu o formă de acord flexibil de racordare, în funcțiune sau în pregătire. Tabelul arată ce trebuie să facă echipamentul clientului, pentru racordările de consum, în textele pe care le-am putut deschide. Cerințele diferă ca natură, nu doar ca valoare.

| Țara | Instrument | Ce trebuie să facă echipamentul clientului | Sursa |
|---|---|---|---|
| Țările de Jos | Decizii ale autorității de reglementare privind codul pentru drepturile de transport neferme; proiect de lege de punere în aplicare 36 990 | Proiect de lege: un sistem de control al puterii certificat în spatele punctului de transfer. Practica actuală: drept de transport pentru cel puțin 85 % din ore, restricție anunțată cu o zi înainte, nicio specificație a dispozitivului | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Germania | Legea industriei energetice, secțiunea 17 alin. (2b), acord flexibil de racordare la rețea; secțiunea 14a pentru sarcini mici controlabile | Acordul conține cerințe tehnice pentru limitarea consumului sau a injecției, stabilite pentru fiecare operator | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Legea industriei energiei electrice 2025, secțiunile 103 și 104 | Valoare de consemn statică sau dinamică pentru puterea netă la punctul de racordare, semnalizată de operator | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgia, Flandra | Produs al operatorului pentru racordări la medie tensiune de la 100 kVA | Dulap de telecomandă, semnal de reducere în timp real, răspuns în 3 minute, releu de subtensiune, încercare anuală | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgia, Valonia | Contracte-tip la medie tensiune aprobate în iunie 2026 | Capacitate fermă plus flexibilă; partea flexibilă este inactivă până când operatorii dispun de control în timp real | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danemarca | Ordinul 890/2026 privind acordurile flexibile de racordare; condițiile operatorului pentru racordare cu acces limitat la rețea | Ordin: un sistem de control al puterii certificat, ale cărui proprietăți și performanțe sunt stabilite în metodele operatorilor. Condițiile operatorului: operatorul poate deconecta sau reduce instalația; pierderea semnalului la distanță o deconectează; măsurare separată. Metoda notificată a operatorului de transport și de sistem pentru consumul din rețelele de distribuție: reducere în 12,5 minute, o încercare cel mult o dată pe an calendaristic | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polonia | Legea energiei, astfel cum a fost modificată în 2026, acord flexibil de racordare | Nu este specificat în lege; lăsat la condițiile de racordare | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Franța | Oferta optimizată de racordare a operatorului de transport | Un program sezonier al orelor în care injecția sau consumul nu sunt permise; fără semnal în timp real | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlanda | Acordul de racordare condiționat al operatorului de transport, în pregătire | Semnale de control ale operatorului, legătură directă de control, măsurări în timp real | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlanda | Politica de racordare a marilor consumatori de energie, decembrie 2025 | Operatorii pot reduce capacitatea de import sau o pot trece în regim neferm; nicio specificație a controlerului | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Suedia | Studiul operatorului de transport privind acordurile condiționate, iunie 2025 | Reducerea sarcinii când amenință o suprasarcină; nicio specificație de semnal sau de dispozitiv | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Marea Britanie (în afara UE) | Recomandarea de inginerie G100, scheme de limitare a importului și a exportului | Abaterea corectată în 1 minut în mod implicit; stare de siguranță la defect în 15 s de la o defecțiune; încercări de tip | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spania, Italia, Portugalia și Ungaria au, de asemenea, instrumente sau le pregătesc; nu le-am citit încă textele primare pentru racordările de consum și le lăsăm deoparte. Corecturile și completările sunt binevenite sub formă de issues.

## 6 Relația cu standardele existente

GP-FCC nu înlocuiește un cod de rețea, un standard de protecție sau un protocol de comunicație. El definește comportamentul dintre acestea.

- **Protocoalele de comunicație** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfețe naționale în timp real) transmit limita. Anexa națională numește protocolul și îl pune în corespondență cu permisiunea GP-FCC (intrarea NA-30).
- **prEN 50763** (CENELEC, în anchetă în 2026) acoperă evaluarea serviciilor de flexibilitate din perspectiva rețelei. Se referă la servicii, nu la controlerul unei racordări flexibile. O comparație clauză cu clauză este o activitate rămasă deschisă.
- **CLC/prTS 50783-1** (cerințe pentru sarcini dispecerizabile, proiect nou) este cea mai apropiată activitate europeană privind controlul pe partea sarcinii. Textul său nu este încă public.
- **ENA EREC G100** este cea mai completă regulă națională existentă pentru limitarea importului. GP-FCC preia separarea stărilor de funcționare, verificarea de tip și verificarea instalației.

Nu am găsit nicio activitate europeană sau internațională privind sistemul de control al puterii din articolul 6a sau certificarea acestuia. Dacă există una, spuneți-ne.

## 7 De la proiect la standard

Un guvern nu ar trebui să depindă de documentul unei singure companii. Calea planificată:

1. **Analiza publică** a acestui proiect, deschisă până la 8 ianuarie 2027, cu publicarea fiecărui comentariu și a soluționării sale.
2. **Proiecte-pilot și implementări independente.** O ediție ulterioară este numită stabilă numai după cel puțin două implementări construite independent și o instalație evaluată.
3. **Un acord de atelier CENELEC (CWA).** Un atelier este deschis oricărei părți interesate, este condus de un comitet național și produce un document valabil 3 ani, care poate deveni ulterior o specificație tehnică sau un standard european. Un comitet național trebuie să îl găzduiască; operatorii și autoritățile de reglementare care doresc această cale o pot spune într-un issue.
4. **Predarea.** Odată ce un organism recunoscut preia lucrarea, textul acelui organism prevalează, iar acest depozit devine suita sa de încercări.

## 8 Ce nu vă oferă încă acest proiect

- Primul profil, S1, acoperă un punct de racordare, importul de putere activă, o singură permisiune limitată în timp la un moment dat și un regim de rezervă fix. Programele pe intervale de timp pentru un an întreg, limitele de export și mai multe linii de alimentare necesită un profil ulterior.
- Niciun echipament sau amplasament nu a fost evaluat față de el. Cele 36 de încercări de referință sunt offline și sintetice.
- Niciun organism de evaluare nu a convenit să certifice față de el.
- Traducerile sunt asistate automat și nu au fost încă revizuite de ingineri vorbitori nativi. Textul în limba engleză prevalează.
