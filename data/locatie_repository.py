from data.database import get_verbinding
from domain.locatie import Locatie


def voeg_toe(locatie: Locatie) -> Locatie:
    verbinding = get_verbinding()
    try:
        cursor = verbinding.execute(
            """INSERT INTO locatie
                (naam, soort, adres, contact, link, vergader_id, toegangscode)
                VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (locatie.naam, locatie.soort, locatie.adres, locatie.contact, 
             locatie.link, locatie.vergader_id, locatie.toegangscode),
        )
        verbinding.commit()
        locatie.id = cursor.lastrowid
        return locatie
    finally:
        verbinding.close()
        

def haal_alle() -> list[Locatie]:
    verbinding = get_verbinding()
    try:
        rijen = verbinding.execute(
            """SELECT naam, soort, adres, contact, link, vergader_id, toegangscode, id
                FROM locatie ORDER BY naam"""
        ).fetchall()
        return [Locatie(*rij) for rij in rijen]
    finally:
        verbinding.close()


def haal_op_id(locatie_id: int) -> Locatie | None:
    verbinding = get_verbinding()
    try:
        rij = verbinding.execute(
            """SELECT naam, soort, adres, contact, link, vergader_id, toegangscode, id
                FROM locatie WHERE id = ?""",
            (locatie_id,),
        ).fetchone()
        return Locatie(*rij) if rij else None
    finally:
        verbinding.close()
