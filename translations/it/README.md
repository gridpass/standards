> Questa è una traduzione assistita da strumenti automatici dell'edizione 0.2.1 di GP-FCC (inglese), non ancora rivista da un ingegnere madrelingua; il testo inglese è l'unica versione autorevole; le correzioni sono benvenute su https://github.com/gridpass/standards.

# GP-FCC: Flexible Connection Control (controllo della connessione flessibile)

**Una specifica aperta che consente a un paese di passare da connessioni di rete solo continue ad accordi di connessione flessibile.**

Edizione 0.2.1 · Bozza di lavoro pubblica, richiesta di commenti · 10 dicembre 2026

[English](https://github.com/gridpass/standards/blob/main/README.md) · [Български](https://github.com/gridpass/standards/blob/main/translations/bg/README.md) · [Čeština](https://github.com/gridpass/standards/blob/main/translations/cs/README.md) · [Dansk](https://github.com/gridpass/standards/blob/main/translations/da/README.md) · [Deutsch](https://github.com/gridpass/standards/blob/main/translations/de/README.md) · [Ελληνικά](https://github.com/gridpass/standards/blob/main/translations/el/README.md) · [Español](https://github.com/gridpass/standards/blob/main/translations/es/README.md) · [Eesti](https://github.com/gridpass/standards/blob/main/translations/et/README.md) · [Suomi](https://github.com/gridpass/standards/blob/main/translations/fi/README.md) · [Français](https://github.com/gridpass/standards/blob/main/translations/fr/README.md) · [Gaeilge](https://github.com/gridpass/standards/blob/main/translations/ga/README.md) · [Hrvatski](https://github.com/gridpass/standards/blob/main/translations/hr/README.md) · [Magyar](https://github.com/gridpass/standards/blob/main/translations/hu/README.md) · [Italiano](https://github.com/gridpass/standards/blob/main/translations/it/README.md) · [Lietuvių](https://github.com/gridpass/standards/blob/main/translations/lt/README.md) · [Latviešu](https://github.com/gridpass/standards/blob/main/translations/lv/README.md) · [Malti](https://github.com/gridpass/standards/blob/main/translations/mt/README.md) · [Nederlands](https://github.com/gridpass/standards/blob/main/translations/nl/README.md) · [Polski](https://github.com/gridpass/standards/blob/main/translations/pl/README.md) · [Português](https://github.com/gridpass/standards/blob/main/translations/pt/README.md) · [Română](https://github.com/gridpass/standards/blob/main/translations/ro/README.md) · [Slovenčina](https://github.com/gridpass/standards/blob/main/translations/sk/README.md) · [Slovenščina](https://github.com/gridpass/standards/blob/main/translations/sl/README.md) · [Svenska](https://github.com/gridpass/standards/blob/main/translations/sv/README.md)

## Perché esiste

Industrie, data centre, colonnine di ricarica e sistemi di accumulo attendono anni per la capacità di rete. Un accordo di connessione flessibile consente a un sito di connettersi subito, a condizione che limiti la propria potenza quando la rete è congestionata. Il diritto dell'UE chiede a ogni Stato membro un quadro per tali accordi e impone al sito connesso di installare «un sistema di controllo della potenza certificato da un certificatore autorizzato» (direttiva (UE) 2019/944, articolo 6 bis).

Nessuna norma dice che cosa debba fare questo sistema di controllo. GP-FCC lo fa. Offre a autorità di regolazione e gestori del sistema un unico testo cui fare riferimento, ai costruttori un unico comportamento da realizzare e ai valutatori un unico metodo di prova.

## Che cosa contiene il pacchetto

| Documento | Per chi | Contenuto |
|---|---|---|
| [Guida alla transizione](ADOPTION.md) | Ministeri, autorità di regolazione, gestori del sistema | I passi dalle connessioni solo continue agli accordi flessibili, un testo di riferimento modello e la situazione di 12 sistemi europei |
| [Modello di allegato nazionale](NATIONAL_ANNEX_TEMPLATE.md) | Autorità di regolazione, gestori del sistema | Le 29 decisioni che un paese o un gestore prende: valori, interfaccia, valutatori |
| [GP-FCC 01](GP-FCC-01.md) | Costruttori, ingegneri di sito | Specifica funzionale: 25 requisiti su limiti, ripiego, guasti, riavvio ed evidenze |
| [GP-FCC 02](GP-FCC-02.md) | Organismi di valutazione, laboratori | Livelli di valutazione da L0 a L3, la regola di decisione sulla misura e 7 procedure di riferimento |
| [Elenco di controllo del profilo di sito](SITE_PROFILE_CHECKLIST.md) | Gestori, proprietari dei siti | Che cosa deve essere noto e approvato prima che un sito sia abilitato |
| [Schemi](https://github.com/gridpass/standards/tree/main/schemas), [test](https://github.com/gridpass/standards/tree/main/tests), [profili](https://github.com/gridpass/standards/tree/main/profiles) | Implementatori | 3 schemi JSON, un modello di riferimento offline e 36 scenari di prova |

## Come funziona, in cinque regole

1. Il sito ha un limite di ripiego che può sempre prelevare e un massimo che può prelevare solo con consenso.
2. Il consenso è un'assegnazione del gestore: un limite, un inizio e una fine. Una nuova assegnazione sostituisce la precedente.
3. In assenza di un'assegnazione valida, o quando il collegamento, l'orologio, il contatore o gli attuatori non sono in buono stato, il limite è il limite di ripiego.
4. Dopo un guasto nulla ritorna da solo. Servono una nuova assegnazione e un riarmo autorizzato.
5. La conformità è giudicata da un contatore indipendente nel punto di connessione e l'incertezza di misura va a sfavore del sito.

Un paese fissa i valori (con quale rapidità, con quale accuratezza, su quale interfaccia) nel proprio allegato nazionale. Le regole restano le stesse ovunque, cosicché un controllore valutato in un paese possa essere accettato in un altro.

## Stato

Questa è una bozza di lavoro pubblicata per la revisione. Non è una norma europea, un certificato, un codice di rete né un'autorizzazione all'esercizio.

- Periodo di consultazione: dal 9 dicembre 2026 all'8 gennaio 2027. Commentare tramite le [issue di GitHub](https://github.com/gridpass/standards/issues).
- I 36 scenari di riferimento sono superati. Sono offline e sintetici.
- Nessun hardware né impianto installato è stato valutato. Non esiste ancora alcuna implementazione indipendente.
- L'edizione 0.2.1 aggiunge la guida alla transizione, il modello di allegato nazionale, i documenti di governance e le traduzioni. Il testo normativo, gli schemi e i test sono invariati rispetto alla 0.2.
- Il primo profilo, S1, riguarda un punto di connessione, il prelievo di potenza attiva, un'assegnazione alla volta e un ripiego fisso.

## Utilizzo

Leggere per primo la [guida alla transizione](ADOPTION.md) se si redigono regole, e [GP-FCC 01](GP-FCC-01.md) se si costruiscono apparecchiature.

Eseguire i controlli di riferimento con Python 3.10 o successivo:

```sh
python -m pip install -r tests/requirements.txt
python tests/run_reference_tests.py
```

Il modello di riferimento è un oracolo di prova. Non deve essere usato per controllare apparecchiature.

## Partecipare

Chiunque può commentare, proporre modifiche e partecipare alle decisioni a parità di condizioni. Vedere la [governance](https://github.com/gridpass/standards/blob/main/GOVERNANCE.md) e il [contributo al progetto](https://github.com/gridpass/standards/blob/main/CONTRIBUTING.md). Ogni commento riceve una risposta pubblicata nel [registro delle disposizioni](https://github.com/gridpass/standards/blob/main/DISPOSITIONS.md).

Le traduzioni sono assistite da strumenti automatici e non ancora riviste da ingegneri madrelingua. Prevale il testo inglese. Per correggerne o rivederne una, vedere la [politica di traduzione](https://github.com/gridpass/standards/blob/main/translations/README.md).

## Licenza

Testo della specifica, schemi ed esempi: CC BY 4.0. Codice di prova di riferimento: Apache-2.0. Vedere le [condizioni di licenza](https://github.com/gridpass/standards/blob/main/LICENSE.md).
