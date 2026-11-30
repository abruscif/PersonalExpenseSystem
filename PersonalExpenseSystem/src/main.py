import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, 'spese_personali.db')

# Funzione per la connessione al database, con relativi vincoli di integrità attivi'
def connetti_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

# MODULO 1
# Gestione delle Categorie
def gestione_categorie():
    print("\n--- GESTIONE CATEGORIE ---")
    nome = input("Inserisci il nome della categoria: ").strip()

    # Verifica che il campo del nome non sia vuoto
    if not nome:
        print("Errore: il nome della categoria non può essere vuoto.")
        return

    conn = connetti_db()
    cursor = conn.cursor()

    # Controllo dell'esistenza della categoria (SQL SELECT)
    cursor.execute("SELECT id_categoria FROM Categorie WHERE nome = ?", (nome,))
    if cursor.fetchone() is not None:
        print("La categoria esiste già.")
        conn.close()
        return

    # Inserimento della categoria se valida (SQL INSERT)
    cursor.execute("INSERT INTO Categorie (nome) VALUES (?)", (nome,))
    conn.commit()
    print("Categoria inserita correttamente.")
    conn.close()

# MODULO 2
# Inserimento di una Spesa
def inserisci_spesa():
    print("\n--- INSERISCI SPESA ---")
    # Acquisizione degli input
    data = input("Data (YYYY-MM-DD): ").strip()
    importo_str = input("Importo: ").strip()
    cat_nome = input("Nome della categoria: ").strip()
    desc = input("Descrizione (facoltativa): ").strip()

    # Controllo sul valore dell'importo
    try:
        importo = float(importo_str)
    except ValueError:
        print("Errore: l'importo deve essere maggiore di zero.")
        return

    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di zero.")
        return

    # Controllo sul corretto formato della data
    if len(data) != 10 or data[4] != '-' or data[7] != '-':
        print("Errore: la data deve essere nel formato YYYY-MM-DD.")
        return

    conn = connetti_db()
    cursor = conn.cursor()

    # Verifica dell'esistenza della categoria (SQL SELECT)
    cursor.execute("SELECT id_categoria FROM Categorie WHERE nome = ?", (cat_nome,))
    res = cursor.fetchone()

    if not res:
        print("Errore: la categoria non esiste.")
    else:
        # Inserimento di una nuova spesa (SQL INSERT)
        descrizione_db = desc if desc else None
        cursor.execute(
            "INSERT INTO Spese (data, importo, id_categoria, descrizione) VALUES (?, ?, ?, ?)",
            (data, importo, res[0], descrizione_db)
        )
        conn.commit()
        print("Spesa inserita correttamente.")

    conn.close()

# MODULO 3
# Definizione Budget Mensile
def definisci_budget():
    print("\n--- DEFINISCI BUDGET MENSILE ---")
    mese = input("Mese (YYYY-MM): ").strip()
    cat_nome = input("Nome della categoria: ").strip()
    limite_str = input("Importo del budget: ").strip()

    # Controllo sul valore del budget
    try:
        limite = float(limite_str)
    except ValueError:
        print("Errore: il budget deve essere maggiore di zero.")
        return

    if limite <= 0:
        print("Errore: il budget deve essere maggiore di zero.")
        return

    # Controllo sul corretto formato della data
    if len(mese) != 7 or mese[4] != '-':
        print("Errore: il mese deve essere nel formato YYYY-MM.")
        return

    conn = connetti_db()
    cursor = conn.cursor()

    # Controllo dell'esistenza della categoria
    cursor.execute("SELECT id_categoria FROM Categorie WHERE nome = ?", (cat_nome,))
    res = cursor.fetchone()

    if not res:
        print("Errore: la categoria non esiste.")
    else:
        # 3. Inserimento/aggiornamento del record di budget
        cursor.execute(
            "SELECT id_budget FROM Budget WHERE mese = ? AND id_categoria = ?",
            (mese, res[0])
        )
        if cursor.fetchone():
            cursor.execute(
                "UPDATE Budget SET importo_limite = ? WHERE mese = ? AND id_categoria = ?",
                (limite, mese, res[0])
            )
        else:
            cursor.execute(
                "INSERT INTO Budget (mese, id_categoria, importo_limite) VALUES (?, ?, ?)",
                (mese, res[0], limite)
            )
        conn.commit()
        print("Budget mensile salvato correttamente.")

    conn.close()

# MODULO 4
# Visualizzazione dei Report
def visualizza_report():
    while True:
        print("\n--- MENU REPORT ---")
        print("1. Totale spese per categoria")
        print("2. Spese mensili vs budget")
        print("3. Elenco completo delle spese ordinate per data")
        print("4. Ritorna al menu principale")

        scelta = input("Inserisci la tua scelta: ").strip()

        if scelta == '4':
            break

        conn = connetti_db()
        cursor = conn.cursor()

        if scelta == '1':
            # Report 1 - Totale delle spese per categoria
            cursor.execute("""
                SELECT c.nome, COALESCE(SUM(s.importo), 0)
                FROM Categorie c
                LEFT JOIN Spese s ON s.id_categoria = c.id_categoria
                GROUP BY c.id_categoria, c.nome
                ORDER BY c.nome
            """)
            print("\nCategoria | Totale Speso")
            for r in cursor.fetchall():
                print(f"{r[0]}.......{r[1]:.2f}")

        elif scelta == '2':
            # Report 2 - Spese mensili vs budget
            cursor.execute("""
                SELECT b.mese, c.nome, b.importo_limite, COALESCE(SUM(s.importo), 0)
                FROM Budget b
                JOIN Categorie c ON b.id_categoria = c.id_categoria
                LEFT JOIN Spese s ON c.id_categoria = s.id_categoria
                AND strftime('%Y-%m', s.data) = b.mese
                GROUP BY b.id_budget, b.mese, c.nome, b.importo_limite
                ORDER BY b.mese, c.nome
            """)
            for r in cursor.fetchall():
                if r[3] > r[2]:
                    stato = "SUPERAMENTO BUDGET"
                else:
                    stato = "ENTRO IL BUDGET"
                print(f"\nMese: {r[0]}")
                print(f"Categoria: {r[1]}")
                print(f"Budget: {r[2]:.2f}")
                print(f"Speso: {r[3]:.2f}")
                print(f"Stato: {stato}")

        elif scelta == '3':
            # Report 3 - Elenco completo delle spese
            cursor.execute("""
                SELECT s.data, c.nome, s.importo, COALESCE(s.descrizione, '')
                FROM Spese s
                JOIN Categorie c ON s.id_categoria = c.id_categoria
                ORDER BY s.data ASC
            """)
            print("\nData | Categoria | Importo | Descrizione")
            for r in cursor.fetchall():
                print(f"{r[0]} | {r[1]} | {r[2]:.2f} | {r[3]}")

        else:
            print("Scelta non valida. Riprovare.")

        conn.close()

# Inizializzazione database
def inizializza_database():
    if os.path.exists(DB_PATH):
        return

    percorsi_sql = [
        os.path.join(BASE_DIR, '..', 'sql', 'database.sql'),
        os.path.join(BASE_DIR, 'database.sql')
    ]

    sql_file = None
    for p in percorsi_sql:
        if os.path.exists(p):
            sql_file = p
            break

    if sql_file is None:
        print("Errore: file database.sql non trovato.")
        exit(1)

    conn = connetti_db()
    with open(sql_file, 'r', encoding='utf-8') as f:
        conn.executescript(f.read())
    conn.close()

# Flusso principale dell'applicazione
def menu_principale():
    inizializza_database()

    print("Benvenuto nel Sistema di Gestione delle Spese Personali e del Budget!")

    while True:
        print("\nSISTEMA SPESE PERSONALI")
        print("1. Gestione Categorie")
        print("2. Inserisci Spesa")
        print("3. Definisci Budget Mensile")
        print("4. Visualizza Report")
        print("5. Esci")

        scelta = input("Inserisci la tua scelta: ").strip()

        if scelta == '1':
            gestione_categorie()
        elif scelta == '2':
            inserisci_spesa()
        elif scelta == '3':
            definisci_budget()
        elif scelta == '4':
            visualizza_report()
        elif scelta == '5':
            break
        else:
            print("Scelta non valida. Riprovare.")

if __name__ == "__main__":
    menu_principale()