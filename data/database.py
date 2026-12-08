import sqlite3
from config.settings import DB_PATH


def get_verbinding():
    verbinding = sqlite3.connect(DB_PATH)
    verbinding.execute("PRAGMA foreign_keys = ON")
    return verbinding


def maak_tabellen():
    verbinding = get_verbinding()
    try:
        verbinding.execute("""
            CREATE TABLE IF NOT EXISTS locatie (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                naam TEXT NOT NULL,
                soort TEXT NOT NULL CHECK (soort IN ('fysiek', 'online')),
                adres TEXT,
                contact TEXT,
                link TEXT,
                vergader_id TEXT,
                toegangscode TEXT
            )
        """)
        verbinding.execute("""
            CREATE TABLE IF NOT EXISTS afspraakt (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titel TEXT NOT NULL,
                datum_tijd TEXT NOT NULL,
                soort TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'gepland',
                notitie TEXT,
                locatie_id INTEGER,
                FOREIGN KEY (locatie_id) REFERENCES locatie(id)
            )
        """)
        verbinding.commit()
    finally:
        verbinding.close()
