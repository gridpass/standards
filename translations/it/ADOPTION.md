> Questa è una traduzione assistita da strumenti automatici dell'edizione 0.2.1 di GP-FCC (inglese), non ancora rivista da un ingegnere madrelingua; il testo inglese è l'unica versione autorevole; le correzioni sono benvenute su https://github.com/gridpass/standards.

# Portare un paese agli accordi di connessione flessibile

**Una guida per ministeri, autorità di regolazione e gestori del sistema | Informativo | Edizione 0.2.1 | 10 dicembre 2026**

La presente guida non costituisce consulenza legale. I fatti giuridici e nazionali sono stati letti dalle fonti citate il 10 dicembre 2026 e possono cambiare; verificare la fonte prima di fare affidamento su una riga.

## 1 La lacuna che questa specifica colma

La capacità di rete per nuovi stabilimenti, data centre, colonnine di ricarica e sistemi di accumulo scarseggia in gran parte dell'Europa. Un accordo di connessione flessibile consente a un sito di connettersi subito, a condizione che limiti la propria potenza quando la rete è congestionata.

Il diritto dell'UE lo chiede già. La direttiva (UE) 2024/1711 ha aggiunto l'articolo 6 bis alla direttiva (UE) 2019/944. L'autorità di regolazione, o un'altra autorità competente, «elabora un quadro che consenta ai gestori dei sistemi di trasmissione e ai gestori dei sistemi di distribuzione di offrire la possibilità di stabilire accordi di connessione flessibile nelle zone in cui la capacità di rete disponibile per nuove connessioni è limitata o nulla». Lo stesso articolo si chiude con una frase tecnica:

> «L’utente del sistema che si connette attraverso una connessione flessibile alla rete è tenuto a installare un sistema di controllo della potenza certificato da un certificatore autorizzato.»

La direttiva non definisce né il «sistema di controllo della potenza» né il «certificatore autorizzato». Nei testi nazionali che abbiamo letto, solo il disegno di legge di attuazione olandese e il decreto danese sugli accordi di connessione flessibile ripetono il requisito del controllore certificato, e nessuno dice che cosa il controllore debba fare, con quale rapidità, che cosa accada quando il collegamento con il gestore cade o come si misuri la conformità. Ogni gestore scrive quindi la propria risposta, ogni costruttore realizza il prodotto secondo più risposte e un certificato rilasciato in un paese non vale nulla in quello successivo.

GP-FCC è una risposta pronta a quella frase: un contratto di comportamento per il sistema di controllo della potenza (GP-FCC 01) e un metodo per valutarlo (GP-FCC 02). È aperto, libero da utilizzare e non legato ad alcun fornitore o protocollo.

## 2 Chi decide che cosa

| Questione | Decisa da | Dove è scritta |
|---|---|---|
| I gestori possono offrire connessioni flessibili, a chi, e quando diventano continue? | Legislatore e autorità di regolazione | Quadro nazionale ai sensi dell'articolo 6 bis |
| Quanta capacità è continua e quanta flessibile, in quali blocchi temporali, con quale corrispettivo di rete? | Gestore e cliente, nell'ambito del quadro | Accordo di connessione |
| Che cosa deve fare il controllore del cliente quando riceve un limite, perde il collegamento, si riavvia o si guasta? | **GP-FCC 01** | Requisiti da FCC-001 a FCC-025 |
| Con quale rapidità, con quale accuratezza, su quale interfaccia, con quale contatore? | Autorità di regolazione o gestore | Allegato nazionale (vedere `NATIONAL_ANNEX_TEMPLATE.md`) |
| Come si valuta un controllore e quali evidenze mostrano che un limite è stato rispettato? | **GP-FCC 02** | Livelli da L0 a L3, procedure da P01 a P07 |
| Chi può valutare e certificare? | Stato membro | Allegato nazionale, voci NA-41 e NA-42 |
| Quanto costa una violazione? | Gestore e cliente | Accordo di connessione, al di fuori di GP-FCC |

La specifica resta di proposito estranea all'assegnazione della capacità, alle tariffe e ai mercati. Un paese può adottarla senza modificare nulla di tutto ciò.

## 3 La transizione in sei passi

1. **Fissare il quadro.** Recepire l'articolo 6 bis: a chi può essere offerta una connessione flessibile, i criteri per la conversione in connessione continua e quando un accordo flessibile può essere permanente.
2. **Richiamare una specifica di comportamento.** Nel quadro o nelle condizioni di connessione dei gestori, indicare la specifica tecnica che il sistema di controllo della potenza deve soddisfare. La sezione 4 propone un testo modello.
3. **Compilare l'allegato nazionale.** Fissare i valori determinati a livello nazionale: tempo di risposta, accuratezza di misura, interfaccia che trasporta il limite, regola di ripiego. Il modello elenca ogni decisione, 29 in tutto. Una prima versione può riguardare una classe di clienti a un livello di tensione.
4. **Designare i valutatori.** Decidere quali organismi possono valutare un controllore e se una valutazione di un altro Stato membro sia accettata. Il riconoscimento reciproco della valutazione di tipo (livello L2) è ciò che rende utile una specifica comune.
5. **Sperimentare.** Realizzare un piccolo numero di connessioni reali con uno o due gestori. Pubblicare l'allegato nazionale, i risultati delle valutazioni e i problemi riscontrati. Inviare i problemi a monte come commenti alla specifica.
6. **Renderla la norma.** Inserire il riferimento nelle condizioni generali di connessione, fissare una data a partire dalla quale le nuove connessioni flessibili la seguono e riesaminare l'allegato ogni anno.

I passi da 2 a 4 non richiedono nuove leggi nella maggior parte dei sistemi; rientrano nelle condizioni dei gestori approvate dall'autorità di regolazione.

## 4 Testo di riferimento modello

Formulazione illustrativa per il quadro di un'autorità di regolazione o per le condizioni di connessione di un gestore. Adattarla alla prassi redazionale nazionale.

> **Sistema di controllo della potenza.** (1) L'utente del sistema connesso in base a un accordo di connessione flessibile deve installare e mantenere un sistema di controllo della potenza conforme a GP-FCC, edizione [edizione], profilo [profilo], come completato dall'allegato nazionale [riferimento].
>
> (2) La conformità deve essere dimostrata mediante una valutazione ai livelli richiesti dall'allegato nazionale, svolta da un organismo riconosciuto ai sensi di [norma nazionale]. Una valutazione di tipo rilasciata in un altro Stato membro per la stessa edizione e lo stesso profilo deve essere accettata per le parti che l'allegato nazionale non modifica.
>
> (3) Il gestore del sistema deve indicare il limite, il suo periodo di validità e la capacità di ripiego nella forma definita da GP-FCC. Il rispetto di un limite deve essere accertato sulla base della misura nel punto di connessione, con il metodo di GP-FCC 02.
>
> (4) La presente clausola non sostituisce i requisiti di protezione, sicurezza e qualità della potenza che si applicano alla connessione.

Un riferimento deve indicare un'edizione esatta. GP-FCC è oggi una bozza di lavoro; un progetto pilota può richiamarla, mentre le condizioni generali vincolanti dovrebbero attendere un'edizione stabile (sezione 7).

## 5 A che punto è l'Europa

Gli orientamenti della Commissione sulle connessioni alla rete efficienti e tempestive (C/2025/6703, dicembre 2025) contano 15 Stati membri con una qualche forma di accordo di connessione flessibile, in esercizio o in preparazione. La tabella mostra che cosa si richiede alle apparecchiature del cliente, per le connessioni di prelievo, nei testi che abbiamo potuto consultare. I requisiti differiscono per natura, non soltanto per valore.

| Paese | Strumento | Che cosa deve fare l'apparecchiatura del cliente | Fonte |
|---|---|---|---|
| Paesi Bassi | Decisioni dell'autorità di regolazione sul codice relative ai diritti di trasporto non continui; disegno di legge di attuazione 36 990 | Disegno di legge: un sistema di controllo della potenza certificato a valle del punto di consegna. Prassi attuale: diritto di trasporto per almeno l'85% delle ore, restrizione annunciata il giorno prima, nessuna specifica del dispositivo | [ACM](https://www.acm.nl/nl/publicaties/codebesluit-non-firm-ato) |
| Germania | Legge sull'industria energetica, articolo 17(2b), accordo di connessione flessibile; articolo 14a per i piccoli carichi controllabili | L'accordo contiene requisiti tecnici per la limitazione del prelievo o dell'immissione, fissati per gestore | [EnWG](https://www.gesetze-im-internet.de/enwg_2005/__17.html) |
| Austria | Legge sull'industria elettrica 2025, articoli 103 e 104 | Setpoint statico o dinamico per la potenza netta nel punto di connessione, segnalato dal gestore | [ElWG](https://ris.bka.gv.at/Dokumente/BgblAuth/BGBLA_2025_I_91/BGBLA_2025_I_91.pdf) |
| Belgio, Fiandre | Prodotto del gestore per connessioni in media tensione da 100 kVA | Armadio di telecontrollo, segnale di riduzione in tempo reale, risposta entro 3 minuti, relè di minima tensione, prova annuale | [Fluvius](https://www.fluvius.be/en/connections/grid-congestion/what-is-fall-back-flex) |
| Belgio, Vallonia | Contratti tipo in media tensione approvati nel giugno 2026 | Capacità continua più flessibile; la parte flessibile è inattiva finché i gestori non dispongono del controllo in tempo reale | [CWaPE](https://www.cwape.be/sites/default/files/cwape-documents/2026.06.30-Dossier%20de%20presse%20contrats-types%20raccordement%20flexible.pdf) |
| Danimarca | Decreto 890/2026 sugli accordi di connessione flessibile; condizioni del gestore per la connessione con accesso limitato alla rete | Decreto: un sistema di controllo della potenza certificato, le cui proprietà e prestazioni sono fissate nei metodi dei gestori. Condizioni del gestore: il gestore può scollegare o ridurre l'impianto; la perdita del segnale remoto lo scollega; misura separata. Metodo notificato del gestore del sistema di trasmissione per i prelievi nelle reti di distribuzione: riduzione entro 12,5 minuti, una prova al massimo una volta per anno civile | [BEK 890/2026](https://www.retsinformation.dk/eli/lta/2026/890), [Forsyningstilsynet](https://cdn1.gopublic.dk/forsyningstilsynet/Media/638344292036522200/Vilk%C3%A5r%20og%20betingelser%20for%20tilslutning%20med%20begr%C3%A6nset%20netadgang%20for%20forbrugsanl%C3%A6g%20UDEN%20%C3%86NDRINGSMARKERING.pdf), [Energinet](https://energinet.dk/media/wygl11tm/metodeanmeldelse-begr%C3%A6nset-netadgang-for-forbrug-i-dso-nettet.pdf) |
| Polonia | Legge sull'energia come modificata nel 2026, accordo di connessione flessibile | Non specificato nella legge; lasciato alle condizioni di connessione | [Dz.U. 2026 poz. 516](https://eli.gov.pl/api/acts/DU/2026/516/text/U/D20260516Lj.pdf) |
| Francia | Offerta di connessione ottimizzata del gestore di trasmissione | Un calendario stagionale di ore in cui l'immissione o il prelievo non sono ammessi; nessun segnale in tempo reale | [CRE](https://www.cre.fr/fileadmin/Documents/Deliberations/2026/260204_2026-32_Procedure_raccordement_RTE.pdf) |
| Finlandia | Accordo di connessione condizionato del gestore di trasmissione, in preparazione | Segnali di controllo del gestore, collegamento di controllo diretto, misure in tempo reale | [Fingrid](https://www.fingrid.fi/globalassets/dokumentit/fi/yhtio/toimikunnat/kantaverkkotoimikunta/kantaverkkotoimikunnan-kokous-2-2026-materiaalit.pdf) |
| Irlanda | Politica di connessione per i grandi utenti di energia, dicembre 2025 | I gestori possono ridurre la capacità di prelievo o spostarla a uno stato non continuo; nessuna specifica del controllore | [CRU](https://cruie-live-96ca64acab2247eca8a850a7e54b-5b34f62.divio-media.com/documents/CRU2025236_Large_Energy_User_connection_policy_decision_paper.pdf) |
| Svezia | Studio del gestore di trasmissione sugli accordi condizionati, giugno 2025 | Riduzione del carico quando incombe un sovraccarico; nessuna specifica di segnale o dispositivo | [Svenska kraftnät](https://www.svk.se/49e907/contentassets/be2d277e4bc6404d877bbf0c9e3d24ff/rapport-villkorade-anslutningsavtal-20250623.pdf) |
| Gran Bretagna (fuori dall'UE) | Raccomandazione tecnica G100, schemi di limitazione del prelievo e dell'immissione | Scostamento corretto entro 1 minuto per impostazione predefinita; stato di sicurezza intrinseca entro 15 s da un guasto; prove di tipo | [ENA G100](https://www.enwl.co.uk/globalassets/get-connected/apply-for-a-new-connection/generation/micro-generation/g100_a2_457461.pdf) |

Spagna, Italia, Portogallo e Ungheria dispongono a loro volta di strumenti o li stanno preparando; non abbiamo ancora letto i loro testi primari per le connessioni di prelievo e li omettiamo. Correzioni e integrazioni sono benvenute come issue.

## 6 Rapporto con le norme esistenti

GP-FCC non sostituisce un codice di rete, una norma di protezione o un protocollo di comunicazione. Definisce il comportamento tra di essi.

- **Protocolli di comunicazione** (IEC 60870-5-104, IEC 61850, OpenADR 3, interfacce nazionali in tempo reale) trasportano il limite. L'allegato nazionale indica il protocollo e lo mappa sull'assegnazione GP-FCC (voce NA-30).
- **prEN 50763** (CENELEC, in inchiesta nel 2026) riguarda la valutazione dei servizi di flessibilità dal punto di vista della rete. Riguarda i servizi, non il controllore di una connessione flessibile. Un confronto clausola per clausola è lavoro ancora aperto.
- **CLC/prTS 50783-1** (requisiti per i carichi dispacciabili, nuovo progetto) è l'attività europea più vicina sul controllo lato carico. Il suo testo non è ancora pubblico.
- **ENA EREC G100** è la regola nazionale esistente più completa per la limitazione del prelievo. GP-FCC ne adotta la separazione degli stati di funzionamento, della verifica di tipo e della verifica dell'installazione.

Non abbiamo trovato alcuna attività europea o internazionale sul sistema di controllo della potenza di cui all'articolo 6 bis o sulla sua certificazione. Se ne esiste una, segnalatecela.

## 7 Dalla bozza alla norma

Un governo non dovrebbe dipendere dal documento di una sola impresa. Il percorso previsto:

1. **Revisione pubblica** della presente bozza, aperta fino all'8 gennaio 2027, con la pubblicazione di ogni commento e della relativa disposizione.
2. **Progetti pilota e implementazioni indipendenti.** Un'edizione successiva è definita stabile solo dopo almeno due implementazioni realizzate in modo indipendente e un impianto valutato.
3. **Un CENELEC Workshop Agreement.** Un workshop è aperto a ogni parte interessata, è condotto da un comitato nazionale e produce un documento valido per 3 anni, che può in seguito diventare una specifica tecnica o una norma europea. Un comitato nazionale deve ospitarlo; i gestori e le autorità di regolazione che desiderano questo percorso possono dirlo in una issue.
4. **Passaggio di consegne.** Quando un organismo riconosciuto si fa carico del lavoro, prevale il testo di tale organismo e questo repository diventa la sua suite di prova.

## 8 Che cosa questa bozza non offre ancora

- Il primo profilo, S1, riguarda un punto di connessione, il prelievo di potenza attiva, un'assegnazione limitata nel tempo alla volta e un ripiego fisso. I programmi a blocchi temporali per un intero anno, i limiti di immissione e più alimentazioni richiedono un profilo successivo.
- Nessun hardware né sito è stato valutato rispetto ad essa. I 36 test di riferimento sono offline e sintetici.
- Nessun organismo di valutazione ha accettato di certificare in base ad essa.
- Le traduzioni sono assistite da strumenti automatici e non ancora riviste da ingegneri madrelingua. Prevale il testo inglese.
