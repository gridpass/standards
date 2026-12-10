> Aceasta este o traducere asistată automat a ediției 0.2.1 (în limba engleză) a GP-FCC, care nu a fost încă revizuită de un inginer vorbitor nativ de limbă română. Singura versiune autorizată este textul în limba engleză. Corecturile sunt binevenite la https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control

**Specificație funcțională și de conformitate | Proiect de lucru public 0.2 | 9 decembrie 2026**

Statut: specificație tehnică GridPass propusă. Nu este un EN, un cod de rețea național, o schemă de certificare recunoscută, o aprobare a instalației sau o declarație de conformitate. Prin acest document nu este certificat niciun echipament. Publicat pentru analiză tehnică publică. Analiza externă rămâne deschisă. Textul normativ se află în clauzele 1–11 și în schemele enumerate în clauza 2; contextul și exemplele sunt informative, cu excepția cazului în care sunt desemnate expres altfel.

## 1 Domeniu de aplicare

1.1 Această specificație definește comportamentul observabil al unui sistem de control al puterii (PCS) al clientului, care aplică limite flexibile de import de putere activă la un punct de racordare (PoC) declarat. Ea definește un contract comun de control, un model de date pentru profilul amplasamentului și o metodă de dovedire a conformității. Un PCS poate utiliza controlere locale, comenzi de sarcină sau stocare diferite, cu condiția ca sistemul evaluat să asigure comportamentul cerut.

1.2 Primul profil, **S1**, admite un plafon de import de rezervă fix și o singură permisiune de import, limitată în timp și autorizată de operator. Prin acest profil se controlează numai importul net pozitiv de putere activă. O permisiune nouă acceptată o înlocuiește pe cea precedentă în mod atomic. Programe mai complexe pot fi implementate printr-un profil viitor; această versiune nu pretinde interoperabilitate cu un anumit protocol de transmisie.

1.3 S1 NU TREBUIE să fie utilizat ca unică funcție de control atunci când o racordare impune limitarea exportului, limitarea curentului de fază sau a puterii aparente, reglarea tensiunii sau a puterii reactive, mai multe alimentări constrânse independent ori limite de urgență sub plafonul de rezervă declarat. Aceste restricții TREBUIE să fie acoperite de funcții acceptate separat, iar interacțiunea lor TREBUIE să fie evaluată la instalare. Protecțiile electrice și de personal independente se află în afara protocolului și rămân eficiente. Acest document nu alocă capacitate, nu definește decontarea pe piață și nu autorizează funcționarea în exploatare.

## 2 Documente normative și limbaj

2.1 Următoarele fișiere aparțin acestei ediții: GP-FCC-01.md (comportament funcțional); GP-FCC-02.md (metoda de încercare și evaluare); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Profilul de referință, vectorii de încercare și oracolul offline sunt mijloace explicative de implementare, nu o implementare normativă a unui controler. Dacă aceste mijloace contrazic clauzele sau schemele normative, neconcordanța se raportează; nicio declarație de conformitate nu se poate sprijini pe partea contradictorie până la rezolvare. Dacă textul și o schemă normativă se contrazic, aserțiunea afectată este blocată până la o corectură editorială.

2.2 TREBUIE (SHALL) înseamnă obligatoriu; NU TREBUIE (SHALL NOT) înseamnă interzis; AR TREBUI (SHOULD) înseamnă recomandat, cu motivul abaterii consemnat; POATE (MAY) înseamnă permis. Aceste cuvinte au forță normativă numai când sunt scrise cu majuscule. Identificatorii numerotați ai cerințelor desemnează aserțiuni verificabile. Conformitatea se declară față de această ediție exactă și un profil denumit, nu față de un document fără versiune sau față de o marcă.

2.3 Referințele externe din bibliografia informativă orientează adoptarea. Legea aplicabilă, documentele de racordare ale operatorului și cerințele lor obligatorii de siguranță au prioritate. O incompatibilitate TREBUIE să blocheze o declarație de instalare S1 până la rezolvare; un profil al operatorului nu poate înlocui în tăcere o invariantă.

## 3 Termeni și mărimi

| Termen | Definiție |
|---|---|
| PoC | Singura frontieră electrică identificată în profilul amplasamentului, care include contorul și toți conductorii aflați în acoperirea de măsurare evaluată. |
| Putere de import P | Putere activă cu semn la PoC, pozitivă spre amplasamentul clientului; o valoare negativă indică export. Unitate: W, număr întreg, pentru comenzi. |
| F | Plafonul superior de import de rezervă convenit, în W. Acest plafon nu este o promisiune de alimentare și nici permisiunea de a pune în funcțiune alte echipamente electrice. |
| M | Plafonul superior maxim de import contractat, în W, în cadrul S1; F ≤ M. |
| Permisiune | Un plafon validat, emis de operator, și un interval de valabilitate UTC semideschis [from, until). |
| Limită efectivă L | Limita logică superioară de import, calculată din permisiunea acceptată, din pregătire și din regimul de funcționare. |
| Țintă de reglare | Obiectiv intern de reglare a elementelor de execuție. Poate fi mai restrictivă decât L, pentru a ține seama de incertitudine și de dinamică. |
| Fereastră de tranziție | O perioadă delimitată, acceptată explicit, pentru atingerea unui plafon redus, care nu autorizează niciodată o depășire a limitei absolute aplicabile separat. |
| Cerere de protecție | Cerere adresată funcției de protecție evaluate separat. Nu constituie dovada că a avut loc separarea electrică sau o stare de import delimitat. |
| Pregătire | Configurația verificată, măsurările, capabilitatea activelor, capabilitatea de rezervă, titularul controlului, disponibilitatea dispozitivului de gardă și intrările de autoritate necesare. |
| Verdictul încercării | PASS, FAIL, BLOCKED sau UNVERIFIED pentru o aserțiune denumită, în condiții de încercare precizate. |
| Starea electrică | COMPLIANT, NON_COMPLIANT sau UNVERIFIED față de un domeniu electric admis, definit independent. Nu este echivalentă cu verdictul încercării. |

## 4 Limita sistemului și profilul amplasamentului

**FCC-001 — Limita.** Furnizorul TREBUIE să identifice PCS, gateway-ul, PoC măsurat, elementele finale de comandă, interfețele de protecție, firmware-ul, configurația și dependențele externe. Profilul amplasamentului TREBUIE să identifice titularul racordării, operatorul și documentul de racordare obligatoriu. Furnizorul TREBUIE să declare separat funcțiile evaluate separat, cerute de 1.3.

**FCC-002 — Validarea profilului.** Un profil TREBUIE să respecte schema profilului și regulile semantice din 4.1. Câmpurile obligatorii NU TREBUIE să fie deduse din date lipsă. Un profil de laborator TREBUIE să fie desemnat LAB; el NU TREBUIE să fie utilizat pentru a autoriza o racordare instalată. Un profil operațional TREBUIE să fie desemnat SITE și să includă evidențe de aprobare identificate. Un simplu șir de referință la o aprobare nu dovedește aprobarea.

**FCC-003 — Unități și limită.** PCS TREBUIE să interpreteze plafoanele ca numere întregi nenegative în W la PoC denumit, cu semnul pozitiv pentru import. Un gateway TREBUIE să convertească exact alte unități sau să respingă o valoare care nu poate fi reprezentată ori este ambiguă. MVA, curentul și puterea activă NU TREBUIE să fie tratate ca interschimbabile. Toate câmpurile de timp din comenzi TREBUIE să fie milisecunde Unix UTC, numere întregi; intervalul include începutul și exclude sfârșitul. Temporizările de durată TREBUIE să utilizeze o bază de timp monotonă.

4.1 Următoarele verificări semantice completează schema JSON. `fallback_w` TREBUIE să fie ≤ `max_import_w`. `margin_w` TREBUIE să fie ≤ `fallback_w`. Incertitudinea maximă declarată TREBUIE să fie ≤ `margin_w`. Intervalul de măsurare TREBUIE să fie ≤ bugetele de detecție și de răspuns. Perioada de evaluare și vârstele maxime ale măsurării și ale stării de sănătate a operatorului TREBUIE să fie ≤ bugetul de detecție. Eroarea maximă a ceasului și eroarea de aliniere în timp TREBUIE să fie mai mici decât intervalul de măsurare; evaluatorul TREBUIE să le ia în considerare la rezolvarea eșantioanelor de la limită. Bugetul de detecție TREBUIE să fie ≤ bugetul total de răspuns. Plafonul absolut de tranziție TREBUIE să fie ≤ `max_import_w` și ≥ `fallback_w`. Identificatorul autorității și epoca TREBUIE să corespundă profilului pus în funcțiune. Un profil SITE TREBUIE să specifice referințe documentare pentru tranziția admisă, metoda de măsurare, fezabilitatea regimului de rezervă, coordonarea protecțiilor și domeniul evaluării independente. Dacă oricare dintre aceste condiții este nerezolvată, funcționarea flexibilă TREBUIE să rămână inhibată.

4.2 Profilurile stabilesc valori pentru o încercare sau un amplasament anume. Nu există limite universale S1 pentru timpul de răspuns sau pentru abatere. Valorile LAB-S1-01 furnizate sunt sintetice și NU TREBUIE să fie tratate drept cerințe de cod de rețea.

## 5 Contractul permisiunii operatorului

**FCC-004 — Autoritate.** Un PCS TREBUIE să accepte o permisiune numai prin autoritatea și corespondența de racordare puse în funcțiune în profilul său. Adaptorul de transport TREBUIE să furnizeze un rezultat al validării originii, justificat independent. Câmpurile JSON sunt identificatori, nu autentificare. Furnizorul TREBUIE să documenteze stabilirea încrederii, ciclul de viață al securității, calitatea ceasului și detectarea pierderii pentru interfața reală.

**FCC-005 — Comandă validă.** Comanda canonică TREBUIE să respecte command.schema.json; să corespundă racordării, autorității și epocii din profil; să aibă o secvență mai mare decât pragul de secvență acceptat și păstrat; să aibă from < until; să aibă until > UTC curent; să aibă durata ≤ `max_allowance_ms`; și să aibă F ≤ plafon ≤ M. Un PCS TREBUIE să respingă o comandă care nu trece o verificare și să consemneze motivul. Nicio comandă invalidă NU TREBUIE să relaxeze o limită existentă. O modificare de profil sau de epocă a autorității TREBUIE să utilizeze un proces de punere în funcțiune autorizat separat, cât timp funcționarea flexibilă este inhibată; o comandă nu poate cere o resetare a epocii.

**FCC-006 — Înlocuire atomică.** Acceptarea TREBUIE să consemneze durabil pragul de secvență înainte de utilizarea flexibilă a comenzii. Acceptarea TREBUIE să înlocuiască integral permisiunea anterioară; nu există îmbinare, coadă sau continuare implicită. O comandă care începe în viitor retrage imediat permisiunea flexibilă anterioară; amplasamentul utilizează F până la începutul noului interval. Emitenții TREBUIE să țină seama de această regulă de înlocuire. Respingerea TREBUIE să lase neschimbată permisiunea acceptată anterior, sub rezerva propriilor reguli de expirare și de defect.

**FCC-007 — Valabilitate în timp.** La începutul exact al unui interval valabil permisiunea devine eligibilă; la sfârșitul exact încetează să fie eligibilă. O permisiune lipsă, invalidă, expirată sau încă inactivă NU TREBUIE să implice accesul la M. PCS TREBUIE să inhibe utilizarea flexibilă când calitatea ceasului este invalidă și NU TREBUIE să restabilească o permisiune înlocuită după o corecție de timp. O repornire TREBUIE să păstreze pragul secvenței acceptate, dar să renunțe la vechea permisiune și să ceară o comandă nouă și o rearmare. Dacă pragul de secvență nu poate fi stabilit, PCS TREBUIE să inhibe utilizarea flexibilă până la încheierea unui nou proces autorizat de punere în funcțiune.

## 6 Comportament de funcționare

**FCC-008 — Pregătire.** PCS TREBUIE să monitorizeze și să expună următoarele decizii booleene: profil pus în funcțiune și stare durabilă a secvenței valide; calea către operator în stare bună; ceas în stare bună; măsurarea la PoC în stare bună; disponibilitate suficientă a elementelor de execuție; dispozitiv de gardă independent pregătit, când este cerut; titularul exclusiv al controlului valid; regim de rezervă durabil fezabil. Fiecare decizie TREBUIE să aibă o sursă și o perioadă de valabilitate documentate. O decizie cerută, lipsă, depășită sau incertă TREBUIE să fie tratată ca falsă. Actualizările cerute pentru starea măsurării și a căii către operator TREBUIE să se încadreze în limitele de vârstă din profil. PCS TREBUIE să evalueze pregătirea cerută și limita efectivă cel puțin o dată în fiecare perioadă de evaluare declarată, inclusiv la limita de program declarată, în toleranța sa de temporizare. Precizia ceasului și a timpului măsurării se evaluează față de limitele declarate. Un dispozitiv de gardă cerut nu devine independent doar pentru că rulează un al doilea proces.

**FCC-009 — Pornire și armare.** Pornirea și repornirea TREBUIE să înceapă în stare dezarmată, fără nicio permisiune activă. O rearmare locală autorizată explicit TREBUIE să fie acceptată numai dacă toate deciziile de pregătire cerute sunt adevărate și a fost acceptată, de la pornire sau de la ultimul defect, o permisiune valabilă, neexpirată. Rearmarea NU TREBUIE să mărească prin ea însăși plafonul. O rearmare respinsă NU TREBUIE să modifice starea armată existentă. PCS TREBUIE să implementeze numai combinațiile regim/limită din Tabelul 1.

**FCC-010 — Selectarea limitei.** Când toate deciziile de pregătire sunt adevărate și PCS este armat, L TREBUIE să fie egală cu plafonul permisiunii curente în intervalul său de valabilitate; în caz contrar L TREBUIE să fie egală cu F. Dacă este necesară o cerere de protecție, plafonul logic rămâne F, dar starea electrică nu este stabilită de acea ieșire. PCS TREBUIE să împiedice o cerere de optimizare, de supervizare sau a unui activ să mărească L. Ținta internă TREBUIE să țină seama de marja configurată și de constrângerile de funcționare declarate; ținta nu este o dovadă de conformitate.

**FCC-011 — Tratarea defectelor.** Pierderea oricărei decizii de pregătire cerute TREBUIE să dezarmeze PCS și să anuleze permisiunea curentă înainte ca aceasta să poată acorda alte drepturi flexibile. PCS TREBUIE să ceară un răspuns de protecție evaluat separat dacă validitatea configurației/secvenței, măsurarea, capabilitatea elementelor de execuție, dispozitivul de gardă, titularul controlului sau regimul de rezervă durabil nu este disponibil. Când numai pregătirea legăturii sau a ceasului este falsă și toate premisele regimului de rezervă sunt îndeplinite, PCS TREBUIE să ceară limitarea la plafonul de rezervă. Detectarea pierderii TREBUIE să respecte bugetul de detecție din profil. Răspunsul fizic independent TREBUIE să respecte bugetul complet de răspuns, măsurat de la producerea defectului definită în încercare, nu doar de la alarma controlerului.

**FCC-012 — Revenire.** Revenirea comunicației, a sincronizării orare sau a altei premise NU TREBUIE să restabilească o permisiune anulată și nici să rearmeze automat sistemul. PCS TREBUIE să ceară o comandă nouă valabilă și o rearmare autorizată explicit după revenirea pregătirii. Pragul de secvență TREBUIE să supraviețuiască defectului. PCS TREBUIE să respingă comenzile cât timp o decizie de pregătire este falsă. Expirarea normală a permisiunii, fără defect, nu dezarmează PCS; permisiunile valabile acceptate ulterior pot deveni eligibile cât timp acesta rămâne armat.

**FCC-013 — Titularul controlului și predarea.** Instalația evaluată TREBUIE să asigure că numai calea de control autorizată poate acorda sau păstra funcționarea flexibilă. Transferul controlului, mentenanța planificată și oprirea TREBUIE să dezarmeze sau să transfere către o cale de impunere delimitată verificată, înainte de cedarea autorității; destinatarul și limita sa efectivă TREBUIE să fie verificați. Acțiunile întârziate ale fostului titular NU TREBUIE să mărească limita acceptată. Instalația TREBUIE să evalueze dependențele comune și răspunsul real al elementelor finale.

**Tabelul 1 — Selectarea ordonată a regimului la fiecare evaluare.** Se evaluează de sus în jos. O funcție de protecție mai restrictivă rămâne determinantă indiferent de aceste regimuri. Un F fix este un plafon logic chiar dacă impunerea fizică nu este disponibilă.

| Condiție | Regim | L | Armat / permisiune |
|---|---|---|---|
| Pregătirea configurației/secvenței, a măsurării, a elementelor de execuție, a dispozitivului de gardă, a titularului controlului sau a regimului de rezervă este falsă | PROTECTIVE_REQUESTED | F | Fals / anulată |
| În rest, legătura sau ceasul este fals | FALLBACK | F | Fals / anulată |
| Totul pregătit; nearmat | INHIBITED | F | Fals / păstrată numai dacă este nou acceptată |
| Totul pregătit; armat; permisiune activă | ENFORCING | Plafonul permisiunii | Adevărat / păstrată |
| Totul pregătit; armat; nicio permisiune activă | FALLBACK | F | Adevărat / păstrată până la expirare |

6.1 La un singur moment de evaluare se aplică întâi repornirea; apoi pregătirea și expirarea; apoi validarea comenzii și înlocuirea atomică; apoi rearmarea autorizată; apoi selectarea regimului și a lui L. Un defect la acel moment are prioritate față de comandă sau rearmare. Pregătirea se evaluează înainte de a activa orice sarcină flexibilă fizică. Modelul logic de referință consumă decizii de pregătire validate și marcaje de timp sintetice; el nu implementează un gateway real, un watchdog sau un element de protecție real.

## 7 Performanță fizică și admitere durabilă

**FCC-014 — Cazul de admitere.** Înainte de a activa funcționarea flexibilă, instalația TREBUIE să demonstreze un răspuns delimitat fezabil pentru durata convenită și pentru cele mai defavorabile condiții evaluate, utilizând activele controlabile reale, energia utilizabilă, puterea, răspunsul și rezervele. Cazul regimului de rezervă TREBUIE să identifice starea finală durabilă după epuizarea stocării finite. O capabilitate necunoscută sau insuficientă TREBUIE să inhibe funcționarea flexibilă. O putere nominală de pe plăcuță sau o predicție de optimizare, luate singure, NU TREBUIE să fie considerate dovadă de capabilitate.

**FCC-015 — Răspuns măsurat.** PCS și funcțiile sale externe evaluate TREBUIE să atingă domeniul electric admis stabilit independent în GP-FCC-02. Timpul complet de răspuns include detectarea defectului, comunicația, controlul, mișcarea elementului de execuție și stabilizarea. Profilul TREBUIE să definească evenimentul de referință, bugetul de detecție, bugetul complet de răspuns și domeniul de tranziție permis. Fiecare reducere a limitei TREBUIE să fie tratată independent; o reducere ulterioară NU TREBUIE să prelungească termenul unui răspuns anterior. O creștere autorizată poate înlocui numai obligația anterioară aplicabilă, atunci când noua permisiune devine efectiv valabilă. Dacă nu este acceptată explicit nicio permisiune de tranziție (`transition_allowed=false`), nu se deduce niciuna.

**FCC-016 — Asigurarea măsurării.** Amplasamentul TREBUIE să asigure o măsurare de referință independentă pentru verificare la PoC. Acoperirea măsurării, semnul, rapoartele CT/VT, incertitudinea, alinierea în timp, intervalul, calitatea și tratarea datelor lipsă TREBUIE să fie verificate. Confirmarea, puterea cerută a activului și puterea calculată a bateriei NU TREBUIE să înlocuiască importul măsurat la PoC. Instrumentul nu trebuie presupus exact doar pentru că două procese software concordă.

**FCC-017 — Acțiunea finală.** Instalația TREBUIE să verifice răspunsul delimitat complet, inclusiv acționarea parțială sau eșuată, pierderea execuției controlerului sau a alimentării de control, pierderea măsurării cerute și dependențele comune relevante. O cerere de protecție sau o alarmă NU TREBUIE să fie tratată ca o conformitate electrică atinsă. Proiectul de protecție TREBUIE să respecte cerințele aplicabile privind siguranța personalului, protecția electrică și sarcinile critice. Dacă acestea nu pot fi conciliate, instalația nu este eligibilă pentru acest profil.

**FCC-018 — Restabilirea și calitatea serviciului.** PCS TREBUIE să respecte limita efectivă curentă în timpul restabilirii și al reîncărcării. Profilul TREBUIE să precizeze viteza de restabilire permisă și politica de restabilire evaluată separat. O creștere comandată a țintei interne de putere NU TREBUIE să depășească rampa maximă de revenire din profil; un amplasament care cere o altă metodă de revenire trebuie să documenteze interacțiunea aprobată și să rămână în această limită. Instalația TREBUIE să înregistreze separat de conformitatea cu limita electrică capacitatea suplimentară utilizabilă, durata restricției, disponibilitatea, rezerva de energie și întreruperile clienților; o declarație de conformitate S1 nu implică nicio capacitate utilă minimă.

## 8 Dovezi și decizii

**FCC-019 — Înregistrări de evenimente.** PCS TREBUIE să păstreze sau să exporte o înregistrare aliniată în timp a identității profilului și a configurației, a permisiunii primite și a rezultatului validării, a tranzițiilor de pregătire, a limitei efective, a regimului de funcționare, a acțiunilor de comandă, a reacției finale, a eșantioanelor contorului și a calității datelor. Datele sursă și cele derivate TREBUIE să poată fi deosebite. Măsurările independente de încercare TREBUIE să fie păstrate separat de măsurările raportate de controler.

**FCC-020 — Acoperire și incertitudine.** Evaluatorul TREBUIE să aplice regulile de observare din GP-FCC-02. Datele lipsă, depășite, nealiniate sau incerte NU TREBUIE să stabilească conformitatea. O încălcare observată TREBUIE să rămână vizibilă chiar dacă alte intervale sunt neverificate. Medierea măsurărilor NU TREBUIE să ascundă încălcări în fereastra de observare definită în profil.

**FCC-021 — Integritatea și disponibilitatea dovezilor.** Dovezile TREBUIE să fie legate de implementarea, configurația, stimulul, instrumentul și baza de timp exacte care au fost încercate. Evaluatorul TREBUIE să consemneze sumele de control și custodia înregistrărilor exportate. Defectarea înregistrării TREBUIE să fie declarată și NU TREBUIE să dezactiveze impunerea cerută. Pierderea dovezilor cerute TREBUIE să fie tratată conform politicii de funcționare convenite; o sumă de control nu stabilește adevărul fizic.

**FCC-022 — Verdicte separate.** Înregistrarea rezultatului TREBUIE să respecte result.schema.json și să distingă verdictul încercării, starea electrică observată, capabilitatea, regimul de funcționare și calitatea dovezilor. O încercare negativă poate trece cu succes pentru că un defect a fost respins sau tratat corect, chiar dacă starea electrică observată este NON_COMPLIANT. Nicio afirmație privind o încercare NU TREBUIE să se bazeze pe o încercare neexecutată sau blocată.

## 9 Evaluare și ciclu de viață

**FCC-023 — Domeniul declarației.** Furnizorul TREBUIE să declare ediția și profilul admise, hardware-ul/software-ul/configurația încercate, interfața, limita instalației, excluderile și dovezile. Rezultatul unei încercări logice de conformitate nu este o evaluare fizică de tip, o recepție a amplasamentului sau un certificat legal. O declarație TREBUIE să indice ce nivel de evaluare din GP-FCC-02 a fost încheiat.

**FCC-024 — Modificări.** Furnizorul și proprietarul amplasamentului TREBUIE să mențină o clasificare a modificărilor: A, parametru într-un domeniu deja evaluat, cu validare documentată; B, modificare de comportament/software care necesită regresie și încercări fizice afectate; C, modificare de amplasament sau de activ/topologie care necesită analiza instalației și încercări de punere în funcțiune afectate; D, modificare a domeniului evaluării, care necesită decizia organismului independent. Modificările neclasificate TREBUIE să suspende activarea flexibilă sau declarația afectată până la analiză. Operatorul și orice organism de certificare își păstrează propria autoritate de aprobare a modificărilor.

**FCC-025 — Responsabilitate operațională.** Titularul racordării TREBUIE să păstreze responsabilitatea pentru racordare și pentru planul de funcționare acceptat al amplasamentului. Furnizorul TREBUIE să asigure proceduri documentate de punere în funcțiune, verificare periodică, raportare a incidentelor, asistență și recuperare a configurației. Operatorul aplicabil și organismul de evaluare independent TREBUIE să își stabilească propria acceptare și recunoaștere. Aprobarea amplasamentului se află în afara competenței autorului.

## 10 Adoptare și extindere

10.1 Implementările pot utiliza alte reprezentări și interfețe interne dacă reproduc semantica S1 și furnizează dovezile cerute. S1 nu specifică un protocol de transmisie, un nivel de integritate a siguranței, valori nominale ale echipamentelor sau o marcă de certificare. Profilul real de telecontrol și evaluarea sa de securitate țin de procesul de aprobare a amplasamentului. Nu este necesar niciun serviciu GridPass proprietar pentru a implementa înregistrările canonice.

10.2 Un profil viitor pentru acordări programate pe mai multe intervale, putere bidirecțională, restricții cu mai multe PoC sau regim de rezervă dinamic trebuie să definească propria schemă, semantică și încercări. El nu trebuie prezentat ca S1 sub o versiune neschimbată.

## 11 Declarația de conformitate

O implementare TREBUIE să declare care cerințe FCC aplicabile au fost evaluate. Declarația de conformitate TREBUIE să enumere fiecare cerință și rezultatul încercării sau al inspecției sale, inclusiv excluderile și blocajele, și să identifice profilul exact și limita evaluării. Numai o evaluare completă aplicabilă poate sprijini o declarație de conformitate cu acel domeniu. Un proiect public, validarea schemei sau o suită de oracol de referință trecută cu succes NU TREBUIE să fie descrise ca un certificat de produs sau o permisiune de racordare.

## Bibliografie informativă

Aceste surse au stat la baza separării cerințelor, a modelelor de date și a verificării. Ele nu sunt adoptate integral, iar drepturile de autor aparțin titularilor respectivi. Nu se pretinde nicio conformitate EN clauză cu clauză.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
