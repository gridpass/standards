> Questa è una traduzione assistita da strumenti automatici dell'edizione 0.2.1 di GP-FCC (inglese), non ancora rivista da un ingegnere madrelingua; il testo inglese è l'unica versione autorevole; le correzioni sono benvenute su https://github.com/gridpass/standards.

# Modello di allegato nazionale GP-FCC

**Informativo | Edizione 0.2.1 | 10 dicembre 2026**

GP-FCC 01 fissa il comportamento di un controllore di connessione flessibile e lascia i valori numerici a un profilo (GP-FCC 01, 4.2: "Non esistono limiti universali di tempo di risposta o di scostamento per S1"). Un allegato nazionale è la sede in cui un'autorità di regolazione, un gestore del sistema o un comitato nazionale di normazione fissa tali valori e indica le regole nazionali applicabili. Un allegato per ciascun paese, oppure per ciascun gestore se le regole nazionali lasciano la scelta ai gestori.

Copiare questo file in `national/<country code>/ANNEX.md`, compilare ogni riga e inviarlo come pull request oppure pubblicarlo autonomamente. Una riga vuota significa "non deciso"; un profilo di sito non può basarsi su un parametro non deciso.

## A. Identità

| Voce | Indicazione |
|---|---|
| Paese e, se del caso, gestore o regione | |
| Organismo emittente e sua competenza a emanare il presente allegato | |
| Edizione e profilo GP-FCC di riferimento (ad esempio 0.2, S1) | |
| Versione, data e stato dell'allegato (bozza, consultazione, in vigore) | |
| Referente per i commenti | |
| Lingua del testo vincolante | |

## B. Base giuridica e ambito

| ID | Decisione | Indicazione |
|---|---|---|
| NA-01 | Strumento nazionale che consente gli accordi di connessione flessibile (legge, codice di rete, decisione tariffaria, regola del gestore), con riferimento | |
| NA-02 | Classi di clienti, livelli di tensione e capacità di connessione cui si applica l'allegato | |
| NA-03 | Chi è il "gestore" e l'"autorità" di cui a GP-FCC 01 FCC-004 (gestore di distribuzione, gestore di trasmissione, una piattaforma delegata) | |
| NA-04 | Regole nazionali che prevalgono su GP-FCC (GP-FCC 01, 2.3), elencate per riferimento | |
| NA-05 | Funzioni esterne a S1 che le regole nazionali richiedono in aggiunta (limitazione dell'immissione, potenza reattiva, corrente di fase; GP-FCC 01, 1.3) e documenti che le disciplinano | |

## C. Parametri determinati a livello nazionale

Ogni parametro è un campo del profilo di sito (`schemas/profile.schema.json`). Indicare un valore fisso, un intervallo ammesso oppure la regola con cui il gestore lo fissa per un sito. Indicare la fonte della regola.

| ID | Campo del profilo | Significato | Valore, intervallo o regola nazionale |
|---|---|---|---|
| NA-10 | `fallback_w` | Come si ricava il limite di ripiego F (ad esempio la capacità continua nell'accordo di connessione) | |
| NA-11 | `max_import_w` | Come si ricava il limite massimo M | |
| NA-12 | `max_allowance_ms` | Validità massima di una singola assegnazione | |
| NA-13 | `detection_budget_ms` | Tempo massimo per rilevare la perdita di una condizione di prontezza | |
| NA-14 | `response_budget_ms` | Tempo massimo dall'evento al prelievo pari o inferiore al limite ridotto, comprensivo del rilevamento | |
| NA-15 | `transition_allowed`, `transition_ceiling_w` | Se il prelievo può restare superiore al limite ridotto durante il tempo di risposta e quale limite si applica in tal caso | |
| NA-16 | `measurement_interval_ms` | Intervallo di media della misura di riferimento | |
| NA-17 | `max_uncertainty_w`, `margin_w` | Incertezza di misura ammessa e margine minimo di controllo | |
| NA-18 | `max_evaluation_period_ms`, `max_measurement_age_ms`, `max_operator_health_age_ms` | Periodo di valutazione ed età massime della misura e dello stato di salute del canale del gestore | |
| NA-19 | `max_clock_error_ms`, `max_alignment_error_ms` | Qualità del tempo | |
| NA-20 | `max_recovery_ramp_w_per_s` | Aumento più rapido ammesso del prelievo al termine di una restrizione | |

## D. Interfaccia, misura e protezione

| ID | Decisione | Indicazione |
|---|---|---|
| NA-30 | Interfaccia di telecontrollo che trasporta l'assegnazione (protocollo, edizione, profilo del gestore) e relativa mappatura sul comando canonico (`schemas/command.schema.json`) | |
| NA-31 | Come si valida l'origine di un comando e quali requisiti di sicurezza si applicano (FCC-004) | |
| NA-32 | Sorgenti di tempo accettate e politica in caso di perdita dell'orologio (FCC-007) | |
| NA-33 | Strumento di riferimento: classe di accuratezza richiesta, proprietà e se possa servire il contatore di fatturazione (FCC-016) | |
| NA-34 | Quando è richiesta una funzione di protezione indipendente e quali azioni finali sono ammesse (FCC-011, FCC-017) | |
| NA-35 | Riarmo: chi può autorizzarlo e con quali mezzi (FCC-009, FCC-012) | |

## E. Valutazione e ciclo di vita

| ID | Decisione | Indicazione |
|---|---|---|
| NA-40 | Livelli di valutazione di GP-FCC 02 (da L0 a L3) richiesti prima dell'esercizio, per classe di cliente | |
| NA-41 | Organismi riconosciuti per la valutazione e base di tale riconoscimento | |
| NA-42 | Se sia accettata una valutazione di tipo (L2) di un organismo riconosciuto in un altro paese | |
| NA-43 | Intervallo di verifica periodica e cosa determina una nuova valutazione (FCC-024) | |
| NA-44 | Periodo di conservazione delle evidenze, chi può accedere ai registri e base per la protezione dei dati (FCC-019, FCC-021) | |
| NA-45 | Segnalazione di incidenti e di intervalli non conformi: a chi e con quale rapidità (FCC-025) | |
| NA-46 | Conseguenza di un intervallo non conforme ai sensi dell'accordo di connessione (solo riferimento; le condizioni commerciali restano esterne a GP-FCC) | |

## F. Che cosa un allegato non può modificare

Un allegato fissa valori e indica autorità. Non altera il comportamento che rende intercambiabili due implementazioni. Quanto segue vale in ogni paese (GP-FCC 01, 2.3):

1. Un comando non valido, tardivo, riprodotto o non autenticato non allenta mai un limite (FCC-005).
2. Una nuova assegnazione accettata sostituisce completamente la precedente (FCC-006).
3. In assenza di un'assegnazione valida e attiva e della piena prontezza, il limite è il limite di ripiego F (FCC-007, FCC-010).
4. La perdita di una condizione di prontezza disarma il controllore e scarta l'assegnazione (FCC-011).
5. Nulla viene ripristinato automaticamente: servono un nuovo comando e un riarmo autorizzato (FCC-012).
6. La conformità è giudicata sulla base di una misura indipendente nel punto di connessione, con l'incertezza a carico del sito (FCC-016, FCC-020; GP-FCC 02, 2.3).
7. Esito della prova, stato elettrico e qualità delle evidenze sono registrati separatamente (FCC-022).

Un'esigenza nazionale in conflitto con uno di questi punti è un commento alla specifica, non una voce dell'allegato. Segnalarla come issue, affinché la prossima edizione possa risolverla per tutti.

## G. Deviazioni e punti aperti

| Clausola o campo | Deviazione nazionale o questione aperta | Motivo | Segnalato a monte (link all'issue) |
|---|---|---|---|
| | | | |
