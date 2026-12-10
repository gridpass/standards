> Questa è una traduzione assistita da strumenti automatici dell'edizione 0.2.1 di GP-FCC (inglese), non ancora rivista da un ingegnere madrelingua; il testo inglese è l'unica versione autorevole; le correzioni sono benvenute su https://github.com/gridpass/standards.

# GP-FCC 01 — Flexible Connection Control (controllo della connessione flessibile)

**Specifica funzionale e di conformità | Bozza di lavoro pubblica 0.2 | 9 dicembre 2026**

Stato: specifica tecnica GridPass proposta. Non è una EN, un codice di rete nazionale, uno schema di certificazione riconosciuto, un'approvazione dell'installazione né una dichiarazione di conformità. Nessuna apparecchiatura è certificata dal presente documento. Pubblicata per la revisione tecnica pubblica. La revisione esterna resta aperta. Il testo normativo è contenuto nelle clausole 1–11 e negli schemi elencati nella clausola 2; il materiale di contesto e gli esempi sono informativi, salvo diversa espressa indicazione.

## 1 Ambito di applicazione

1.1 La presente specifica definisce il comportamento osservabile di un sistema di controllo della potenza (PCS) lato cliente che applica limiti flessibili di prelievo di potenza attiva in un unico punto di connessione dichiarato (PoC). Definisce un contratto di controllo comune, un modello di dati del profilo di sito e un metodo di evidenza della conformità. Un PCS può impiegare controllori locali, controlli del carico o accumuli diversi, purché il sistema valutato fornisca il comportamento richiesto.

1.2 Il primo profilo, **S1**, supporta un limite di prelievo di ripiego fisso e un'unica assegnazione di prelievo, limitata nel tempo e autorizzata dal gestore. Questo profilo controlla soltanto il prelievo netto positivo di potenza attiva. Una nuova assegnazione accettata sostituisce in modo atomico l'assegnazione precedente. Programmi più complessi possono essere realizzati da un profilo futuro; la presente versione non dichiara interoperabilità con alcun protocollo di trasmissione particolare.

1.3 S1 NON DEVE (SHALL NOT) essere usato come unica funzione di controllo quando una connessione richiede la limitazione dell'immissione, la limitazione della corrente di fase o della potenza apparente, la regolazione della tensione o della potenza reattiva, più alimentazioni vincolate in modo indipendente, oppure limiti di emergenza inferiori al ripiego dichiarato. Tali vincoli DEVONO (SHALL) essere coperti da funzioni accettate separatamente e la loro interazione DEVE (SHALL) essere valutata all'installazione. Le protezioni elettriche e del personale indipendenti sono esterne al protocollo e restano efficaci. Il presente documento non assegna capacità, non definisce il regolamento dei corrispettivi di mercato e non autorizza l'esercizio in campo.

## 2 Documenti normativi e lingua

2.1 I file seguenti appartengono alla presente edizione: GP-FCC-01.md (comportamento funzionale); GP-FCC-02.md (metodo di prova e di valutazione); schemas/profile.schema.json; schemas/command.schema.json; schemas/result.schema.json. Il profilo di riferimento, i vettori di prova e l'oracolo offline sono ausili esplicativi di implementazione, non un'implementazione normativa di un controllore. Se gli ausili sono in conflitto con le clausole normative o con gli schemi, segnalare la discrepanza; nessuna dichiarazione di conformità può basarsi sulla parte in conflitto finché non è risolta. Se il testo e uno schema normativo sono in conflitto, l'asserzione interessata è bloccata fino a una correzione redazionale.

2.2 DEVE (SHALL) significa obbligatorio; NON DEVE (SHALL NOT) significa vietato; DOVREBBE (SHOULD) significa raccomandato, con una motivazione registrata per ogni scostamento; PUÒ (MAY) significa consentito. Queste parole hanno forza normativa solo se scritte in maiuscolo. Gli identificativi numerati dei requisiti identificano asserzioni verificabili. La conformità è dichiarata rispetto a questa edizione esatta e a un profilo indicato, non rispetto a un documento privo di versione o a una marca.

2.3 I riferimenti esterni della bibliografia informativa orientano l'adozione. Prevalgono la legge applicabile, i documenti di connessione del gestore e i relativi requisiti di sicurezza vincolanti. Un'incompatibilità DEVE (SHALL) bloccare una dichiarazione di installazione S1 finché non è risolta; un profilo del gestore non può sovrascrivere in silenzio un invariante.

## 3 Termini e grandezze

| Termine | Definizione |
|---|---|
| PoC | L'unico confine elettrico identificato nel profilo di sito, comprendente il contatore e tutti i conduttori compresi nella copertura di misura valutata. |
| Potenza di prelievo P | Potenza attiva con segno nel PoC, positiva verso il sito del cliente; un valore negativo indica immissione. Unità: W, intero, per i comandi. |
| F | Limite superiore di prelievo di ripiego concordato, in W. Tale limite non è una promessa di fornitura né un'autorizzazione a far funzionare altre apparecchiature elettriche. |
| M | Limite superiore di prelievo massimo contrattuale, in W, entro S1; F ≤ M. |
| Assegnazione | Un limite validato, di origine dal gestore, e un intervallo di validità UTC semiaperto [from, until). |
| Limite effettivo L | Limite superiore logico di prelievo calcolato a partire dall'assegnazione accettata, dalla prontezza e dalla modalità di funzionamento. |
| Obiettivo di controllo | Obiettivo interno di controllo degli attuatori. Può essere più restrittivo di L per tener conto dell'incertezza e della dinamica. |
| Finestra di transizione | Un periodo limitato, esplicitamente accettato, per raggiungere un limite ridotto, che non autorizza mai uno scostamento oltre il limite assoluto applicabile separatamente. |
| Richiesta di protezione | Richiesta alla funzione di protezione valutata separatamente. Non è evidenza che si sia verificato un isolamento elettrico o uno stato di prelievo limitato. |
| Prontezza | Configurazione, misure, capacità degli asset, capacità di ripiego, titolarità del controllo, disponibilità del dispositivo di guardia e ingressi di autorità richiesti, tutti verificati. |
| Esito della prova | PASS, FAIL, BLOCKED o UNVERIFIED per un'asserzione indicata in condizioni di prova dichiarate. |
| Stato elettrico | COMPLIANT, NON_COMPLIANT o UNVERIFIED rispetto a un inviluppo elettrico definito in modo indipendente. Non equivale all'esito della prova. |

## 4 Confine del sistema e profilo di sito

**FCC-001 — Confine.** Il fornitore DEVE identificare il PCS, il gateway, il PoC misurato, gli elementi finali di controllo, le interfacce di protezione, il firmware, la configurazione e le dipendenze esterne. Il profilo di sito DEVE identificare il titolare della connessione, il gestore e il documento di connessione vincolante. Il fornitore DEVE dichiarare separatamente le funzioni valutate a parte richieste da 1.3.

**FCC-002 — Validazione del profilo.** Un profilo DEVE essere conforme allo schema del profilo e alle regole semantiche di 4.1. I campi richiesti NON DEVONO essere dedotti da dati assenti. Un profilo di laboratorio DEVE essere designato LAB; NON DEVE essere usato per autorizzare una connessione installata. Un profilo operativo DEVE essere designato SITE e includere registrazioni di approvazione identificate. Una semplice stringa di riferimento a un'approvazione non dimostra l'approvazione.

**FCC-003 — Unità e confine.** Il PCS DEVE interpretare i limiti come W interi non negativi nel PoC indicato, con segno positivo per il prelievo. Un gateway DEVE convertire esattamente le altre unità oppure rifiutare un valore non rappresentabile o ambiguo. MVA, corrente e potenza attiva NON DEVONO essere trattati come intercambiabili. Tutti i campi temporali nei comandi DEVONO essere millisecondi Unix UTC interi; l'intervallo include il proprio inizio ed esclude la propria fine. I temporizzatori di durata DEVONO usare una base dei tempi monotona.

4.1 I controlli semantici seguenti integrano lo schema JSON. `fallback_w` DEVE essere ≤ `max_import_w`. `margin_w` DEVE essere ≤ `fallback_w`. L'incertezza massima dichiarata DEVE essere ≤ `margin_w`. L'intervallo di misura DEVE essere ≤ i tempi massimi di rilevamento e di risposta. Il periodo di valutazione e le età massime della misura e dello stato di salute del gestore DEVONO essere ≤ il tempo massimo di rilevamento. L'errore massimo dell'orologio e l'errore di allineamento temporale DEVONO essere inferiori all'intervallo di misura; il valutatore DEVE tenerne conto nel risolvere i campioni di confine. Il tempo massimo di rilevamento DEVE essere ≤ il tempo massimo totale di risposta. Il limite assoluto di transizione DEVE essere ≤ `max_import_w` e ≥ `fallback_w`. L'identificativo dell'autorità e l'epoca DEVONO corrispondere al profilo messo in servizio. Un profilo SITE DEVE specificare i riferimenti documentali per la transizione ammessa, il metodo di misura, la fattibilità del ripiego, il coordinamento delle protezioni e l'ambito della valutazione indipendente. Se una qualsiasi di tali condizioni non è risolta, l'esercizio flessibile DEVE restare inibito.

4.2 I profili stabiliscono valori per una particolare prova o per un particolare sito. Non esistono limiti universali di tempo di risposta o di scostamento per S1. I valori LAB-S1-01 forniti sono sintetici e NON DEVONO essere trattati come requisiti di un codice di rete.

## 5 Contratto di assegnazione del gestore

**FCC-004 — Autorità.** Un PCS DEVE accettare un'assegnazione solo attraverso l'autorità e la mappatura di connessione messe in servizio nel proprio profilo. L'adattatore di trasporto DEVE fornire un risultato di validazione dell'origine giustificato in modo indipendente. I campi JSON sono identificativi, non autenticazione. Il fornitore DEVE documentare per l'interfaccia effettiva l'instaurazione della fiducia, il ciclo di vita della sicurezza, la qualità dell'orologio e il rilevamento delle perdite.

**FCC-005 — Comando valido.** Il comando canonico DEVE soddisfare command.schema.json; corrispondere alla connessione, all'autorità e all'epoca del profilo; avere una sequenza maggiore del massimo accettato conservato; avere from < until; avere until > UTC corrente; avere durata ≤ `max_allowance_ms`; e avere F ≤ limite ≤ M. Un PCS DEVE rifiutare un comando che non supera uno qualsiasi dei controlli e registrarne il motivo. Nessun comando non valido DEVE allentare un limite esistente. Una modifica del profilo o dell'epoca dell'autorità DEVE seguire un processo di messa in servizio autorizzato separatamente mentre l'esercizio flessibile è inibito; un comando non può richiedere un azzeramento dell'epoca.

**FCC-006 — Sostituzione atomica.** L'accettazione DEVE registrare in modo durevole il massimo di sequenza prima dell'uso flessibile del comando. L'accettazione DEVE sostituire l'intera assegnazione precedente; non vi sono fusione, accodamento né continuazione implicita. Un comando con inizio futuro rimuove immediatamente il consenso flessibile precedente; il sito usa F fino all'inizio del nuovo intervallo. Gli emittenti DEVONO tener conto di questa regola di sostituzione. Il rifiuto DEVE lasciare invariata l'assegnazione accettata in precedenza, fatte salve le sue regole di scadenza e di guasto.

**FCC-007 — Validità temporale.** All'istante esatto di inizio di un intervallo valido l'assegnazione diventa ammissibile; all'istante esatto di fine cessa di esserlo. Un consenso mancante, non valido, scaduto o non ancora attivo NON DEVE implicare l'accesso a M. Il PCS DEVE inibire l'uso flessibile quando la qualità dell'orologio non è valida e NON DEVE ripristinare un consenso superato a seguito di una correzione dell'ora. Un riavvio DEVE conservare la soglia minima di sequenza accettata ma DEVE scartare la vecchia assegnazione e richiedere un nuovo comando e un riarmo. Se la soglia minima di sequenza non può essere stabilita, il PCS DEVE inibire l'uso flessibile finché non si conclude un nuovo processo di messa in servizio autorizzato.

## 6 Comportamento in esercizio

**FCC-008 — Prontezza.** Il PCS DEVE monitorare ed esporre le decisioni booleane seguenti: profilo messo in servizio e stato di sequenza durevole validi; canale del gestore in buono stato; orologio in buono stato; misura nel PoC in buono stato; disponibilità degli attuatori sufficiente; dispositivo di guardia indipendente pronto quando richiesto; titolarità esclusiva del controllo valida; ripiego sostenibile fattibile. Ogni decisione DEVE avere una fonte documentata e un periodo di validità. Una decisione richiesta mancante, obsoleta o incerta DEVE essere trattata come falsa. Gli aggiornamenti richiesti dello stato di salute della misura e del canale del gestore DEVONO rientrare nei limiti di età del profilo. Il PCS DEVE valutare la prontezza richiesta e il limite effettivo almeno una volta in ogni periodo di valutazione dichiarato, compreso il confine di programma dichiarato entro la sua tolleranza temporale. L'accuratezza dell'orologio e del tempo di misura deve essere valutata rispetto ai limiti dichiarati. Un dispositivo di guardia richiesto non diventa indipendente per il solo fatto di eseguire un secondo processo.

**FCC-009 — Avvio e armamento.** L'avvio e il riavvio DEVONO iniziare disarmati, senza alcuna assegnazione attiva. Un riarmo locale autorizzato ed esplicito DEVE essere accettato solo se tutte le decisioni di prontezza richieste sono vere e se, dall'avvio o dall'ultimo guasto, è stata accettata un'assegnazione valida e non scaduta. Il riarmo NON DEVE di per sé ampliare il limite. Un riarmo rifiutato NON DEVE alterare lo stato armato esistente. Il PCS DEVE implementare solo le combinazioni modalità/limite della Tabella 1.

**FCC-010 — Selezione del limite.** Quando tutte le decisioni di prontezza sono vere e il PCS è armato, L DEVE essere uguale al limite dell'assegnazione corrente entro il suo intervallo di validità; altrimenti L DEVE essere uguale a F. Se è richiesta una richiesta di protezione, il tetto logico resta F ma lo stato elettrico non è stabilito da quell'uscita. Il PCS DEVE impedire che una richiesta di ottimizzazione, di supervisione o di un asset aumenti L. L'obiettivo interno DEVE tener conto del margine configurato e dei vincoli di funzionamento dichiarati; l'obiettivo non è una prova di conformità.

**FCC-011 — Gestione dei guasti.** La perdita di una qualsiasi decisione di prontezza richiesta DEVE disarmare il PCS e scartare l'assegnazione corrente prima che possa concedere ulteriori diritti flessibili. Il PCS DEVE richiedere una risposta di protezione valutata separatamente se la validità della configurazione o della sequenza, la misura, la capacità degli attuatori, il dispositivo di guardia, la titolarità del controllo o il ripiego sostenibile non sono disponibili. Quando solo la prontezza del collegamento o dell'orologio è falsa e tutti i prerequisiti del ripiego sono soddisfatti, il PCS DEVE richiedere la limitazione al ripiego. Il rilevamento della perdita DEVE rispettare il tempo massimo di rilevamento del profilo. La risposta fisica indipendente DEVE rispettare il tempo massimo di risposta completo, misurato dal verificarsi del guasto definito nella prova e non soltanto dall'allarme del controllore.

**FCC-012 — Ripristino.** Il ripristino della comunicazione, della sincronizzazione temporale o di un altro prerequisito NON DEVE ripristinare un'assegnazione scartata né riarmare automaticamente il sistema. Il PCS DEVE richiedere un nuovo comando valido e un riarmo autorizzato esplicito dopo il ritorno della prontezza. Il massimo di sequenza DEVE sopravvivere al guasto. Il PCS DEVE rifiutare i comandi finché una qualsiasi decisione di prontezza è falsa. La normale scadenza dell'assegnazione senza guasto non disarma il PCS; le assegnazioni valide accettate successivamente possono diventare ammissibili finché esso resta armato.

**FCC-013 — Titolarità e passaggio di consegne.** L'installazione valutata DEVE garantire che solo il percorso di controllo autorizzato possa concedere o mantenere l'esercizio flessibile. Il trasferimento del controllo, la manutenzione programmata e lo spegnimento DEVONO disarmare o trasferire a un percorso di applicazione limitato verificato prima di rilasciare l'autorità; il destinatario e il suo limite effettivo DEVONO essere verificati. Le azioni ritardate del precedente titolare NON DEVONO aumentare il limite accettato. L'installazione DEVE valutare le dipendenze comuni e la risposta effettiva degli elementi finali.

**Tabella 1 — Selezione ordinata della modalità a ogni valutazione.** Valutare dall'alto verso il basso. Una funzione di protezione più restrittiva resta determinante indipendentemente da queste modalità. Un F fisso è un tetto logico anche se l'applicazione fisica non è disponibile.

| Condizione | Modalità | L | Armato / assegnazione |
|---|---|---|---|
| Prontezza di configurazione/sequenza, misura, attuatori, dispositivo di guardia, titolarità o ripiego falsa | PROTECTIVE_REQUESTED | F | Falso / cancellata |
| Altrimenti collegamento o orologio falso | FALLBACK | F | Falso / cancellata |
| Tutto pronto; non armato | INHIBITED | F | Falso / conservata solo se appena accettata |
| Tutto pronto; armato; assegnazione attiva | ENFORCING | Limite dell'assegnazione | Vero / conservata |
| Tutto pronto; armato; nessuna assegnazione attiva | FALLBACK | F | Vero / conservata fino alla scadenza |

6.1 In un singolo istante di valutazione applicare, nell'ordine: il riavvio; poi la prontezza e la scadenza; poi la validazione del comando e la sostituzione atomica; poi il riarmo autorizzato; poi la selezione della modalità e di L. Un guasto in quell'istante prevale sul comando o sul riarmo. La prontezza è valutata prima di abilitare qualsiasi carico flessibile fisico. Il modello di riferimento logico elabora decisioni di prontezza validate e marche temporali sintetiche; non implementa un gateway, un watchdog o un attuatore di protezione reali.

## 7 Prestazioni fisiche e ammissione sostenibile

**FCC-014 — Caso di ammissione.** Prima di abilitare l'esercizio flessibile, l'installazione DEVE dimostrare una risposta limitata fattibile per la durata concordata e nelle peggiori condizioni valutate, utilizzando gli asset controllabili effettivi, l'energia utilizzabile, la potenza, la risposta e le riserve. Il caso di ripiego DEVE identificare lo stato finale sostenibile dopo l'esaurimento dell'accumulo finito. Una capacità sconosciuta o insufficiente DEVE inibire l'esercizio flessibile. La sola potenza di targa o una previsione di ottimizzazione NON DEVE essere considerata evidenza di capacità.

**FCC-015 — Risposta misurata.** Il PCS e le sue funzioni esterne valutate DEVONO raggiungere l'inviluppo elettrico stabilito in modo indipendente in GP-FCC-02. Il tempo di risposta completo comprende il rilevamento del guasto, la comunicazione, il controllo, il movimento degli attuatori e l'assestamento. Il profilo DEVE definire l'evento di riferimento, il tempo massimo di rilevamento, il tempo massimo di risposta completa e l'inviluppo di transizione ammesso. Ogni variazione al ribasso del limite DEVE essere trattata in modo indipendente; una successiva variazione al ribasso NON DEVE prolungare la scadenza di una risposta precedente. Un aumento autorizzato può sostituire soltanto l'obbligo precedente applicabile quando il nuovo consenso diventa effettivamente valido. Se non è esplicitamente accettata alcuna transizione (`transition_allowed=false`), nessuna viene dedotta.

**FCC-016 — Garanzia della misura.** Il sito DEVE fornire una misura di riferimento indipendente per la verifica nel PoC. La copertura di misura, il segno, i rapporti TA/TV, l'incertezza, l'allineamento temporale, l'intervallo, la qualità e il trattamento dei dati mancanti DEVONO essere verificati. Un riscontro di ricezione, la potenza richiesta all'asset e la potenza calcolata della batteria NON DEVONO sostituire il prelievo misurato nel PoC. Non si deve presumere che lo strumento sia accurato per il solo fatto che due processi software concordano.

**FCC-017 — Azione finale.** L'installazione DEVE verificare la risposta limitata completa, compresi l'attuazione parziale o fallita, la perdita di esecuzione del controllore o dell'alimentazione di controllo, la perdita della misura richiesta e le dipendenze comuni pertinenti. Una richiesta di protezione o un allarme NON DEVE essere trattato come conformità elettrica raggiunta. Il progetto di protezione DEVE rispettare i requisiti applicabili di sicurezza del personale, di protezione elettrica e dei carichi critici. Se non possono essere conciliati, l'installazione non è ammissibile per questo profilo.

**FCC-018 — Ripristino del servizio e qualità del servizio.** Il PCS DEVE rispettare il limite effettivo corrente durante il ripristino e la ricarica. Il profilo DEVE indicare la velocità di ripristino ammessa e la politica di ripristino valutata separatamente. Un aumento comandato dell'obiettivo interno di potenza NON DEVE superare la rampa massima di recupero del profilo; un sito che richiede un metodo di recupero diverso deve documentare l'interazione approvata e restare entro tale limite. L'installazione DEVE registrare capacità aggiuntiva utilizzabile, durata delle restrizioni, disponibilità, riserva di energia e interruzioni del cliente separatamente dalla conformità al limite elettrico; una dichiarazione di conformità S1 non implica alcuna capacità utile minima.

## 8 Evidenze e decisioni

**FCC-019 — Registri degli eventi.** Il PCS DEVE conservare o esportare un registro allineato nel tempo dell'identità del profilo e della configurazione, dell'assegnazione ricevuta e dell'esito della validazione, delle transizioni di prontezza, del limite effettivo, della modalità di funzionamento, delle azioni di comando, del riscontro finale, dei campioni del contatore e della qualità dei dati. I dati di origine e i dati derivati DEVONO essere distinguibili. Le misure di prova indipendenti DEVONO essere conservate separatamente dalle misure riportate dal controllore.

**FCC-020 — Copertura e incertezza.** Il valutatore DEVE applicare le regole di osservazione di GP-FCC-02. Dati mancanti, obsoleti, non allineati o incerti NON DEVONO stabilire la conformità. Una violazione osservata DEVE restare visibile anche se altri intervalli non sono verificati. La media delle misure NON DEVE nascondere violazioni entro la finestra di osservazione definita nel profilo.

**FCC-021 — Integrità e disponibilità delle evidenze.** Le evidenze DEVONO essere collegate all'esatta implementazione, configurazione, stimolo, strumento e base dei tempi sottoposti a prova. Il valutatore DEVE registrare i checksum e la custodia dei registri esportati. Il guasto della registrazione DEVE essere dichiarato e NON DEVE disabilitare l'applicazione richiesta dei limiti. La perdita delle evidenze richieste DEVE essere gestita dalla politica di esercizio concordata; un checksum non stabilisce la verità fisica.

**FCC-022 — Esiti separati.** Il registro dei risultati DEVE essere conforme a result.schema.json e distinguere esito della prova, stato elettrico osservato, capacità, modalità di funzionamento e qualità delle evidenze. Una prova negativa può essere superata perché un guasto è stato correttamente rifiutato o gestito anche quando lo stato elettrico osservato è NON_COMPLIANT. Nessuna dichiarazione di prova DEVE basarsi su una prova non eseguita o bloccata.

## 9 Valutazione e ciclo di vita

**FCC-023 — Ambito della dichiarazione.** Il fornitore DEVE dichiarare l'edizione e il profilo supportati, l'hardware, il software e la configurazione sottoposti a prova, l'interfaccia, il confine dell'installazione, le esclusioni e le evidenze. L'esito di una prova logica di conformità non è una valutazione di tipo fisica, un'accettazione del sito né un certificato statutario. Una dichiarazione DEVE identificare quale livello di valutazione di GP-FCC-02 è stato completato.

**FCC-024 — Modifiche.** Il fornitore e il proprietario del sito DEVONO mantenere una classificazione delle modifiche: A, parametro entro un intervallo già valutato con validazione documentata; B, modifica di comportamento o di software che richiede regressione e le prove fisiche interessate; C, modifica del sito o dell'asset/della topologia che richiede un riesame dell'installazione e le prove di messa in servizio interessate; D, modifica dell'ambito di valutazione che richiede la decisione dell'organismo indipendente. Le modifiche non classificate DEVONO sospendere l'abilitazione flessibile o la dichiarazione interessata fino al riesame. Il gestore e ogni certificatore conservano la propria autorità di approvazione delle modifiche.

**FCC-025 — Responsabilità operativa.** Il titolare della connessione DEVE mantenere la responsabilità della connessione e del piano di esercizio del sito accettato. Il fornitore DEVE fornire procedure documentate di messa in servizio, verifica periodica, segnalazione degli incidenti, assistenza e ripristino della configurazione. Il gestore applicabile e l'organismo di valutazione indipendente DEVONO determinare la propria accettazione e il proprio riconoscimento. L'approvazione del sito esula dall'autorità dell'autore.

## 10 Adozione ed estensione

10.1 Le implementazioni possono usare altre rappresentazioni e interfacce interne se riproducono la semantica di S1 e forniscono le evidenze richieste. S1 non specifica un protocollo di trasmissione, un livello di integrità di sicurezza, valori nominali delle apparecchiature né un marchio di certificazione. L'effettivo profilo di telecontrollo e la sua valutazione di sicurezza appartengono al processo di approvazione del sito. Per implementare i registri canonici non è richiesto alcun servizio proprietario di GridPass.

10.2 Un profilo futuro per concessioni programmate su più intervalli, potenza bidirezionale, vincoli su più PoC o ripiego dinamico deve definire il proprio schema, la propria semantica e le proprie prove. Non deve essere presentato come S1 con una versione invariata.

## 11 Dichiarazione di conformità

Un'implementazione DEVE indicare quali requisiti FCC applicabili sono stati valutati. La dichiarazione di conformità DEVE elencare ogni requisito e il relativo esito di prova o di ispezione, comprese le esclusioni e i blocchi, e identificare il profilo esatto e il confine di valutazione. Solo una valutazione completa applicabile può sostenere una dichiarazione di conformità a quell'ambito. Una bozza pubblica, la validazione degli schemi o il superamento di una suite con oracolo di riferimento NON DEVONO essere descritti come un certificato di prodotto o un'autorizzazione alla connessione.

## Bibliografia informativa

Queste fonti hanno ispirato la separazione tra requisiti, modelli di dati e verifica. Non sono adottate integralmente e il loro diritto d'autore resta ai rispettivi titolari. Non si dichiara alcuna conformità EN clausola per clausola.

- ENA EREC G100 Issue 2 Amendment 2 (April 2023), Technical Requirements for Customers' Export and Import Limitation Schemes: https://www.ena-eng.org/ena-docs/Index?Action=ViewDetail&EID=101469&tab=introduction
- Netbeheer Nederland, Realtime Interface v1.1 technical package and verification plan (2025): https://www.netbeheernederland.nl/realtime-interface/realtime-interface-verdieping
- OpenADR Alliance, OpenADR 3 specifications and certification: https://www.openadr.org/specification and https://www.openadr.org/openadr-3-certification
- W3C, A Method for Writing Testable Conformance Requirements: https://www.w3.org/TR/test-methodology/
- BSI/CENELEC, prEN 50763:2026 project record (draft): https://standardsdevelopment.bsigroup.com/projects/2026-03014
- Directive (EU) 2024/1711, amendment inserting Article 6a: https://eur-lex.europa.eu/eli/dir/2024/1711/oj
- ANSI/CAN/UL 3141, Power Control Systems, edition 1 (18 November 2026), official public scope (North American reference only): https://www.shopulstandards.com/ProductDetail.aspx?productId=UL3141_1_S_20261118
- ISO/IEC Directives, Part 2 (structure and drafting): https://www.iso.org/directives-and-policies.html
- RFC 2119 and RFC 8174, requirement-level terminology: https://www.rfc-editor.org/info/rfc2119/ and https://www.rfc-editor.org/info/rfc8174/
