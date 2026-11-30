# Pubblicazioni scientifiche

Esercizio di programmazione Python · MySQL · DAO · Flet · NetworkX

Il database fornito raccoglie informazioni su pubblicazioni scientifiche e autori. Una pubblicazione può avere più autori; uno stesso autore può aver collaborato a più pubblicazioni con lo stesso coautore o con lo stesso gruppo di coautori. Scopo dell'esercizio è rappresentare le collaborazioni fra autori mediante un grafo e individuare gli autori collegati, anche indirettamente, a un autore selezionato.

Il database contiene un numero elevato di record: la scelta delle query ed il fatto di mantenere una complessità maggiore in SQL o in Python è quindi parte dell'esercizio. Sono forniti lo schema MySQL, la struttura dell'applicazione Flet e una query di esempio nel DAO. Completare le funzionalità richieste nel **DAO**, nel **model** e nel **controller**.

## Struttura dei dati

| Tabella | Informazioni principali                                                                                |
| --- |--------------------------------------------------------------------------------------------------------|
| `authors` | Identificativo e nome degli autori.                                                                    |
| `publications` | Identificativo, titolo e anno delle pubblicazioni; sede editoriale.                                    |
| `authorship` | Associazione fra una pubblicazione e uno dei suoi autori.                                              |
| `venues` | Sedi editoriali in cui compaiono le pubblicazioni (conferenze e riviste).                              |
| `topics` | Argomenti di ricerca.                                                                                  |
| `publication_topics` | Associazione fra pubblicazioni e argomenti: ciascuna pubblicazione può avere più argomenti.            |
| `institutions` | Istituzioni di affiliazione degli autori.                                                              |
| `authorship_institutions` | Associazione fra un autore per una pubblicazione e le istituzioni dichiarate per quella pubblicazione. |

Le tabelle su argomenti e istituzioni sono conservate anche per futuri esercizi in cui i nodi del grafo siano, ad esempio, le pubblicazioni, gli argomenti o le istituzioni, anziché gli autori.

## 1. Costruzione del grafo

Alla pressione del pulsante **«Crea grafo»**, costruire un grafo **semplice, non orientato e pesato** con le seguenti caratteristiche:

- I nodi rappresentano **tutti gli autori** presenti in `authors`, inclusi quelli privi di collaborazioni.
- Due autori sono collegati se risultano coautori di almeno una pubblicazione.
- Il peso di un arco rappresenta il **numero di pubblicazioni cui hanno collaborato entrambi gli autori**. Una coppia di autori corrisponde a un solo arco, anche quando ha più pubblicazioni in comune.

Mostrare nell'interfaccia il **numero di nodi** e il **numero di archi**, insieme alle **20 collaborazioni di peso maggiore**. Per ciascuna mostrare i nomi dei due autori e il numero di pubblicazioni in collaborazione. Il limite di 20 riguarda soltanto la visualizzazione: **il grafo deve contenere tutti gli archi** ottenuti dal database.

## 2. Componente connessa

Permettere all'utente di inserire in una casella di testo l'identificativo di un autore (`author_id`). Verificare che il valore sia un numero intero e che identifichi un autore presente nel grafo.

Alla pressione del pulsante **«Componente connessa»**, determinare la componente connessa che contiene l'autore selezionato e mostrare il **numero di autori** che ne fanno parte. Un autore privo di collaborazioni costituisce una componente connessa di un solo nodo.

## Gestione degli errori

Gestire gli errori di inserimento e validazione, gli eventuali problemi di accesso al database e il caso in cui l'utente richieda la componente connessa prima che il grafo sia stato costruito. Mostrare messaggi comprensibili nell'interfaccia, senza lasciare eccezioni non gestite.
