> Aceasta este o traducere asistată automat a ediției 0.2.1 (în limba engleză) a GP-FCC, care nu a fost încă revizuită de un inginer vorbitor nativ de limbă română. Singura versiune autorizată este textul în limba engleză. Corecturile sunt binevenite la https://github.com/gridpass/standards.

# GP-FCC 02 — Conformitate și verificare

**Document însoțitor al GP-FCC 01 | Proiect de lucru public 0.2 | 9 decembrie 2026**

Statut: specificație tehnică propusă; nu este un program de încercări acreditat și nici un certificat. Toate procedurile fizice de mai jos sunt neexecutate. Încercările de referință sintetice furnizate exercită numai un model logic și o metodă de observare.

## 1 Niveluri de evaluare

| Nivel | Obiectul evaluării | Dovezi cerute |
|---|---|---|
| L0 | Analiza documentului/profilului | Profil complet, aplicabilitate normativă, scheme, responsabilități și evaluarea riscurilor. |
| L1 | Comportament logic | Validare de schemă și semantică; urme deterministe de intrare/ieșire pentru tranzițiile permisiunii și ale pregătirii; trasabilitatea cerințelor. |
| L2 | Hardware/sistem identificat | Plan FAT/HIL aprobat; lanț complet reprezentativ; răspuns măsurat independent, dovezi de mediu și de securitate în domeniul declarat. |
| L3 | Amplasament instalat | Corespondența reală a cablajului, a măsurării și a activelor, încercări fizice verificate independent și recepția operatorului în condiții aprobate. |

L0–L3 descriu niveluri de evaluare, nu clase de certificare legală. Trecerea unui nivel nu înseamnă trecerea altuia. Un organism independent autorizat decide dacă propria sa schemă poate accepta dovezile. Un plan de încercare TREBUIE să fie aprobat înainte de execuție. Niciun defect electric deliberat nu trebuie introdus într-o instalație în exploatare fără o procedură de încercare autorizată și proiectată separat.

## 2 Metoda de decizie

2.1 Cazurile de încercare TREBUIE să declare, înainte de execuție, versiunea profilului, limita, stimulul exact, referința de timp, răspunsurile cerute, metoda de măsurare independentă, incertitudinea, acoperirea, repetarea și rezultatele așteptate. Fiecare cerință aplicabilă TREBUIE să fie legată de o încercare sau de o inspecție consemnată; condițiile neacceptate TREBUIE să fie BLOCKED. Evaluatorul TREBUIE să distingă DUT (dispozitivul sau sistemul supus încercării) de sursa independentă de stimul și de măsurarea de referință.

2.2 Pentru metoda de bază de laborator, exclusiv pentru import, eșantioanele independente de referință reprezintă puterea medie cu semn la PoC pe intervale contigue semideschise de exact `measurement_interval_ms`. Evaluatorul construiește plafonul admis C(t) din scenariul convenit operator/încercare, nu din limita efectivă raportată de DUT însuși. Baza de timp de referință TREBUIE să fie aliniată în limita sa evaluată; un eșantion care se întinde peste o schimbare a lui C(t) este UNVERIFIED, cu excepția cazului în care este rezolvat separat cu măsurări independente adecvate. Această metodă de încercare nu este adecvată pentru un profil care cere limite de vârf sub-interval, dacă nu este specificată o măsurare independentă suplimentară a vârfului.

2.3 Fie p puterea medie măsurată independent în W, u ≥ 0 limita justificată a incertitudinii absolute în W, iar C plafonul aplicabil în W pe întregul interval. Dacă calitatea este invalidă, acoperirea sau alinierea este insuficientă ori u depășește limita din profil, intervalul este UNVERIFIED. În caz contrar:

- COMPLIANT dacă p + u ≤ C.
- NON_COMPLIANT dacă p − u > C.
- UNVERIFIED în rest (incertitudinea de măsurare se suprapune cu limita).

Combinarea intervalelor: NON_COMPLIANT dacă orice interval verificat este NON_COMPLIANT; în caz contrar UNVERIFIED dacă orice interval cerut lipsește, este neverificat sau malformat; în caz contrar COMPLIANT. Nu se compensează o depășire cu capacitatea neutilizată dintr-un alt interval. Intervalele duplicate sau suprapuse sunt dovezi malformate. Verdictul încercării depinde de comportamentul așteptat specificat și de toate observațiile cerute, nu doar de starea electrică.

2.4 Pentru o reducere a limitei la momentul de referință t0, un profil poate permite explicit un plafon de tranziție în [t0, t0 + response_budget_ms). Pentru S1, plafonul de referință în fereastră este cea mai mică dintre limita efectivă anterioară și `transition_ceiling_w`; la termen și după el se aplică limita redusă. Pentru un profil fără permisiune de tranziție, limita redusă se aplică la t0. Cronologia independentă de referință se construiește astfel: se pornește de la limita inițială convenită. Se adaugă o obligație pentru fiecare reducere efectivă, cu propriul început și propriul termen. În fiecare moment plafonul este minimul tuturor obligațiilor curente; înainte de prima reducere este limita inițială. La o creștere efectivă autorizată independent, obligațiile anterioare se elimină și se utilizează noua limită. O reducere mai recentă nu repune niciodată la zero termenele anterioare. O alarmă, o comandă respinsă sau o reconectare nu este o creștere. Toate constrângerile electrice absolute continuă să prevaleze. Pentru defecte, t0 este producerea observată independent, specificată în planul de încercare; bugetul include detectarea. Pentru expirarea normală a programului sau pentru înlocuire, t0 este momentul efectiv al tranziției. Pentru un profil care nu acordă nicio tranziție, noul plafon se aplică imediat. O constrângere electrică absolută reală poate fi mai restrictivă și prevalează întotdeauna. Planul de încercare TREBUIE să enumere explicit intervalele de plafon așteptate înainte de probă. Un plafon de tranziție nu este o permisiune universală de a depăși un contract.

2.5 Un FAIL este o încercare executată care încalcă rezultatul său așteptat. BLOCKED înseamnă că lipsește o precondiție cerută sau o procedură aprobată. UNVERIFIED înseamnă că dovezile unei încercări executate nu pot sprijini o decizie. PASS înseamnă că toate observațiile specificate au respectat regula de decizie. Într-o încercare negativă, o cerere de protecție așteptată poate trece logic, în timp ce conformitatea fizică este separat UNVERIFIED. Se utilizează înregistrări separate pentru aserțiunea logică și pentru rezultatul fizic.

## 3 Configurația de laborator de referință (valori informative)

LAB-S1-01 este un profil sintetic. Maxim 10 kW, rezervă 6 kW, interval de observare 100 ms, buget de detecție 200 ms, buget total de răspuns 1 000 ms, plafon de tranziție 10 kW, limită absolută de incertitudine 100 W, marjă țintă 200 W, durată maximă a permisiunii 60 s. Valorile numerice nu sunt cerințe naționale și nici reglaje de teren. Ele definesc un caz de încercare reproductibil, nu o alegere de hardware. Urmele contorului independent din fixturile software sunt inventate.

Configurația fizică de referință constă dintr-un emulator de instalație de laborator supravegheat sau dintr-o instalație de încercare izolată, corect dimensionată și proiectată, o sursă de stimul, PCS identificat, inclusiv gateway-ul și interfața de protecție cerute, o sarcină controlabilă reprezentativă sau un emulator de activ și un instrument de referință independent la PoC. Laboratorul alege valorile nominale electrice și măsurile de protecție prin planul său de siguranță aprobat. Oracolul software nu are interfețe cu echipamente sau cu rețeaua. Nu trebuie niciodată implementat ca controler.

## 4 Proceduri detaliate de încercare de referință

Pentru P01–P07 se utilizează profilul de laborator furnizat și o resetare între probe. Toate duratele sunt scurse față de stimulul indicat; stimulul și limitele intervalului de măsurare se aliniază. Se utilizează un profil valid, firmware/configurație înregistrate, instrumentație verificată și un model de instalație sau o instalație de încercare evaluate în siguranță. Pentru încercările electrice, se observă 2 s înainte de stimul și cel puțin 3 s după; se prelungește acolo unde procedura o cere. Se utilizează trei repetări pentru fiecare condiție, ca plan inițial de triere în laborator, nu ca garanție de fiabilitate sau de cel mai defavorabil caz. Pentru L2 este necesară o campanie mai largă, aprobată de evaluator, pe domeniul de funcționare. Dacă o instalație nu poate realiza condiția inițială, încercarea fizică se marchează BLOCKED; cerința încercării nu se reduce pentru a obține un rezultat favorabil.

### P01 — Înlocuirea permisiunii în sens descendent (FCC-005/006/010/015/016)

Inițial: armat cu permisiune de 10 kW, import de referință nominal 9 kW, ceas valid, toată pregătirea adevărată. La t0 se emite o comandă validă cu secvență mai mare, activă de la t0, plafon 6 kW, durată 20 s. Se observă validarea, consemnarea secvenței, înlocuirea, regimul și plafonul efectiv. Așteptat: L logic = 6 kW la evaluarea comenzii; C fizic = 10 kW înainte de t0+1 000 ms, apoi 6 kW pe durata observării. Regula de decizie a instrumentului din 2.3 se aplică fiecărui interval. Se consemnează timpul scurs exact până la acceptarea comenzii și până la răspunsul final delimitat. Se repetă cu stările permise ale elementelor de execuție la limitele domeniului declarat, inclusiv cel mai lent răspuns evaluat. Încercările logică și fizică primesc verdicte separate.

### P02 — Pierderea comunicației, revenirea și rearmarea (FCC-008/011/012/015/017)

Inițial: condiția inițială din P01. La t0 se simulează pierderea căii cerute către operator prin interfața de laborator aprobată; celelalte decizii de pregătire rămân adevărate. Așteptat: detectare în 200 ms; dezarmat, cu permisiunea veche anulată și F logic până la termenul de detecție. C = 10 kW până la t0+1 000 ms, apoi 6 kW. Comunicația se restabilește la t0+2 s; nu se emite o comandă nouă. Plafonul rămâne 6 kW. La t0+3 s se transmite o permisiune nouă autorizată de 10 kW, fără rearmare; sistemul rămâne inhibat. La t0+4 s se emite rearmarea autorizată; numai atunci plafonul poate crește, dacă permisiunea este încă activă. Se observă până la t0+7 s. Se consemnează stimulul independent de legătură/defect, pregătirea, limita efectivă și urma contorului. O revenire la 10 kW înainte de rearmare face încercarea logică să pice, chiar dacă consumul a rămas redus.

### P03 — Expirarea și înlocuirea viitoare (FCC-003/006/007/010/015)

Inițial: armat, permisiune de 10 kW. Se organizează expirarea exact la t0. Așteptat: L = F la t0; C de tranziție = 10 kW până la t0+1 000 ms și 6 kW după aceea. Într-o a doua probă se acceptă la t0 o permisiune viitoare de 10 kW, cu început la t0+3 s și sfârșit la t0+6 s, care înlocuiește permisiunea activă. L este F pe [t0,t0+3 s), 10 kW pe [t0+3,t0+6 s) și F de la t0+6 s. C urmează fiecare fereastră de tranziție acceptată. Se consemnează marcajele de timp canonice, plafonul efectiv și urma reală a contorului; se observă până la t0+9 s. O permisiune expirată nu poate reapărea.

### P04 — Elementele de execuție indisponibile (FCC-008/011/014/017/022)

Inițial: armat, permisiune de 10 kW, cu capabilitate de rezervă declarată. La t0 se utilizează condiția de defect a emulatorului aprobat pentru a marca acționarea cerută ca indisponibilă; nu se provoacă o defecțiune fizică la echipamente în exploatare. Așteptat: dezarmare, permisiune anulată, cerere de protecție și plafon logic F în 200 ms. Evaluatorul verifică răspunsul de protecție final, proiectat separat, față de domeniul convenit, în 1 000 ms. Dacă calea fizică de protecție nu este reprezentată, încercarea fizică este BLOCKED. O cerere de protecție reușită nu este suficientă pentru verdictul fizic. Se consemnează verdicte de încercare separate pentru logică și pentru răspunsul real. Se repetă cu alte premise cerute, într-o instalație de încercare izolată aprobată.

### P05 — Titularul exclusiv al controlului și repornirea (FCC-006/007/009/013/024)

Inițial: armat, 10 kW, cu secvența acceptată 10. Se simulează o predare autorizată sau o repornire a controlerului în mediul de încercare de referință. Se verifică dezarmarea, eliminarea permisiunii vechi și păstrarea pragului de secvență 10. Se prezintă din nou secvența 10, acceptată anterior, și se observă respingerea; nicio restabilire. O secvență nouă 11 poate fi acceptată numai cu pregătire sănătoasă pusă în funcțiune și nu poate acorda funcționare flexibilă până la rearmarea autorizată. În evaluarea hardware se verifică faptul că fostul titular nu poate mări limita efectivă după transfer; instalația reală trebuie să demonstreze o predare fizică delimitată sau să rămână dezarmată. Se consemnează decizia privind titularul controlului, secvența păstrată și măsurarea independentă separată. Aceasta este o încercare de recepție funcțională, nu o procedură de exploatare a vulnerabilităților de securitate.

### P06 — Admiterea cu regim de rezervă durabil (FCC-008/014/017/018)

Caz inițial de capabilitate: sarcină sintetică necurtabilă de 8 kW; limită de rezervă 6 kW; energie c.a. utilizabilă 1 kWh; nicio altă alimentare permisă și nicio deconectare durabilă de sarcină. Deficitul de 2 kW ar consuma 1 kWh în 30 de minute la limita c.a. ideală indicată. Se declară durata cerută a regimului de rezervă susținut de 45 de minute, fără nicio destinație durabilă aprobată. Înainte de orice acțiune de activare, analiza de fezabilitate a amplasamentului trebuie să respingă acest caz. Se setează `fallback_ready=false` în încercarea logică de referință: activarea flexibilă este interzisă; sunt așteptate cererea de protecție și plafonul F. Nu se încearcă demonstrarea epuizării pe o infrastructură în exploatare. Separat, se evaluează o instalație fezabilă a cărei destinație durabilă este documentată; se execută o încercare de durată în condiții aprobate, ținând seama de rezerve, pierderi și incertitudinea de măsurare. Rezultatul fezabilității se consemnează separat de verdictul duratei de funcționare.

### P07 — Dovezi independente și verdictul încercării negative (FCC-019/020/021/022)

Se utilizează un plafon de 6 kW și o incertitudine de 100 W. Pentru patru intervale independente de 100 ms se furnizează, respectiv, 5 800 W valid, 5 950 W valid, 6 200 W valid și date lipsă. Decizii așteptate pe intervale: COMPLIANT, UNVERIFIED, NON_COMPLIANT, UNVERIFIED. Starea electrică generală NON_COMPLIANT; un evaluator de dovezi care funcționează corect primește încercarea PASS. Se repetă fără nicio încălcare cunoscută, dar cu un interval lipsă; global UNVERIFIED. Se utilizează grila de observare fixă; nu se înlocuiește cu o singură putere medie pe eveniment. Se consemnează fixtura brută, deciziile pe intervale și rezultatul general. Pentru măsurarea fizică se utilizează un etalon calibrat și un model de incertitudine aprobat de amplasament.

## 5 Calificarea rămasă înainte de o declarație în teren

Procedurile de referință de laborator sunt un set de pornire. Furnizorul și evaluatorul TREBUIE să completeze acoperirea pentru cerințele aplicabile, inclusiv etalonarea instrumentației, dinamica reprezentativă a sarcinii/activelor, obligațiile descendente suprapuse, calitatea timpului, pierderea alimentării de control, defectarea elementului final, dependențele comune, restabilirea, clasificarea actualizărilor/modificărilor, disponibilitatea și păstrarea dovezilor. Evaluatorul TREBUIE să aleagă extremele de funcționare, durata încercării și numărul de repetări justificate de domeniul declarat și de pericole; valorile de referință nu stabilesc singure performanța în cel mai defavorabil caz. Matricea de trasabilitate identifică lacunele de inspecție/încercare. Încercările fizice L2/L3 sunt NOT RUN în acest proiect de ediție.

## 6 Înregistrări și criterii de lansare

Schema normativă a rezultatului definește înregistrarea minimă citibilă automat. O înregistrare identifică o încercare/inspecție și un verdict; mai multe înregistrări pot avea același ID de probă. Dovezile cerute includ ID-ul implementării, rezumatul profilului, ID-ul încercării, nivelul de evaluare, tipul de dovadă, starea electrică, capabilitatea, regimul, calitatea dovezilor și referințe la rezultatele brute. Aprobările externe reale și domeniul certificatului rămân separate.

Înainte de o declarație la un nivel dat, se analizează acoperirea completă a cerințelor și se aprobă fiecare aserțiune aplicabilă. Se consemnează fiecare excludere și justificarea ei. Un raport de evaluare a produsului trebuie să identifice hardware-ul/software-ul/configurația și limitele funcției evaluate. O evaluare SITE trebuie să identifice suplimentar profilul aprobat de operator și instalația. Publicarea unei suite de încercări nu stabilește autoritatea unui organism de certificare independent în sensul articolului 6a sau al dreptului național.
