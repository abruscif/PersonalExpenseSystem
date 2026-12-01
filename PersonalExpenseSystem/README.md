# PersonalExpenseSystem
Sistema di gestione delle spese e del budget sviluppato in **Python** con relativo database relazionale **SQLite**.

L'applicazione consente all'utente di registrare le spese giornaliere, organizzarle per categoria, definire i budget mensili e visualizzare report riepilogativi.

## Requisiti per l'esecuzione
L'interprete necessario è Python versione 3.6 o superiore. Sono state utilizzate le librerie **sqlite3** per la gestione e l'interpretazione del database relazionale SQLite e **os** per la gestione di percorsi dei file e il controllo dell'esistenza del database. Non è richiesta l'installazione di nessuna libreria esterna.

## Istruzioni per l'esecuzione del programma
### Inizializzazione del Database
Al primo avvio, viene verifica l'esistenza del file **spese_personali.db** all'interno della cartella **src/**. Nel caso in cui non esista, verrà generato automaticamente. Nel caso in cui si voglia resettare il database, basta eliminare il file generato o inserire delle query di DROP TABLE per ogni tabella.

### Avvio del programma
Per avviare l'appicazione, bisogna posizionarsi nella cartella principale **PersonalExpenseSystem**, eseguire il comando **python src/main.py** su Windows e **python3 src/main.py** su macOS e Linux. In alternativa, possimo aprire direttamente il file **main.py**. 

## Funzionalità del sistema
1. **Gestione Categorie**: inserimento di categorie con relativo controllo di non vuotezza e unicità.
2. **Inserisci Spesa**: registrazione di una nuova spesa con data in formato YYYY-MM-DD, importo >0,categoria d'appartenenza (con controllo di esistenza di quest'ultima) e descrizione facoltativa della spesa.
3. **Definisci budget Mensile**: definizione del limite di spesa di una determinata categoria del mese indicato in formato YYYY-MM.
4. **Visualizza Report**:
    * 1) Totale spese per categoria
    * 2) Spese mensili vs budget (con controllo e relativo avviso dell'eventuale superamento del budget)
    * 3) Elenco completo delle spese ordinate per data.