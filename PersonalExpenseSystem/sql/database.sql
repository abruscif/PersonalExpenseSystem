-- Abilitazione vincoli di integrità referenziale
PRAGMA foreign_keys = ON;

-- Posso eliminare le tabelle create in una precedente sessione tramite il comando DROP TABLE
DROP TABLE IF EXISTS Budget;
DROP TABLE IF EXISTS Spese;
DROP TABLE IF EXISTS Categorie;

-- Creazione del database tramite il comando CREATE TABLE con vincoli espliciti 
-- (PRIMARY KEY, FOREIGN KEY, CHECK, UNIQUE, NOT NULL)
CREATE TABLE IF NOT EXISTS Categorie (
    id_categoria INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT UNIQUE NOT NULL CHECK (LENGTH(TRIM(nome)) > 0)
);

CREATE TABLE IF NOT EXISTS Spese (
    id_spesa INTEGER PRIMARY KEY AUTOINCREMENT,
    data TEXT NOT NULL CHECK (LENGTH(data) = 10),
    importo REAL NOT NULL CHECK (importo > 0),
    id_categoria INTEGER NOT NULL,
    descrizione TEXT,
    FOREIGN KEY (id_categoria) REFERENCES Categorie(id_categoria)
);

CREATE TABLE IF NOT EXISTS Budget (
    id_budget INTEGER PRIMARY KEY AUTOINCREMENT,
    mese TEXT NOT NULL CHECK (LENGTH(mese) = 7),
    id_categoria INTEGER NOT NULL,
    importo_limite REAL NOT NULL CHECK (importo_limite > 0),
    FOREIGN KEY (id_categoria) REFERENCES Categorie(id_categoria),
    UNIQUE (mese, id_categoria)
);

-- Inserimento di dati d'esempio
INSERT INTO Categorie (nome) VALUES ('Alimentari'), ('Trasporti'), ('Svago');
INSERT INTO Spese (data, importo, id_categoria, descrizione) VALUES ('2026-11-28', 19.99, 3, 'Netflix');
INSERT INTO Budget (mese, id_categoria, importo_limite) VALUES ('2026-11', 3, 100.00);
