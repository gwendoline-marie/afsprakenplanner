from datetime import datetime
from data.database import get_verbinding
from domain.afspraak import Afspraak

DATUM_FORMAAT = "%Y-%m-%d %H:%M"
KOLOMMEN = "titel, datum_tijd, soort, status, notitie, locatie_id, id"


def _naar_afspraak(rij) -> Afspraak:
    titel, datum_tijd, soort, status, notitie, locatie_id, afspraak_id = rij
    return Afspraak(titel, datetime.strptime(datum_tijd, DATUM_FORMAAT),
                    soort, status, notitie or "", locatie_id, afspraak_id)


def voeg_toe(afspraak: Afspraak) -> Afspraak:
    verbinding = get_verbinding()
    try:
        cursor = verbinding.execute(
            """INSERT INTO afspraak
                (titel, datum_tijd, soort, status, notitie, locatie_id)
                VALUES (?, ?, ?, ?, ?, ?)""",
            (afspraak.titel, afspraak.datum_tijd.strftime(DATUM_FORMAAT),
             afspraak.soort, afspraak.status, afspraak.notitie,
             afspraak.locatie_id),
        )
        verbinding.commit()
        afspraak.id = cursor.lastrowid
        return afspraak
    finally:
        verbinding.close()
        

def haal_alle() -> list[Afspraak]:
    verbinding = get_verbinding()
    try:
        rijen = verbinding.execute(
            f"SELECT {KOLOMMEN} FROM afspraak ORDER BY datum_tijd"
        ).fetchall()
        return [_naar_afspraak(rij) for rij in rijen]
    finally:
        verbinding.close()
        

def haal_komende() -> list[Afspraak]:
    verbinding = get_verbinding()
    try:
        nu = datetime.now().strftime(DATUM_FORMAAT)
        rijen = verbinding.execute(
            f"""SELECT {KOLOMMEN} FROM afspraak
                WHERE status = 'gepland' AND datum_tijd >= ?
                ORDER BY datum_tijd""",
            (nu,),
        ).fetchall()
        return [_naar_afspraak(rij) for rij in rijen]
    finally:
        verbinding.close()


def haal_op_id(afspraak_id: int) -> Afspraak | None:
    verbinding = get_verbinding()
    try:
        rij = verbinding.execute(
            f"SELECT {KOLOMMEN} FROM afspraak WHERE id = ?",
            (afspraak_id,),
        ).fetchone()
        return _naar_afspraak(rij) if rij else None
    finally:
        verbinding.close()
        
        
def wijzig_status(afspraak_id: int, nieuwe_status: str) -> bool:
    verbinding = get_verbinding()
    try:
        cursor = verbinding.execute(
            "UPDATE afspraak SET status = ? WHERE id = ?",
            (nieuwe_status, afspraak_id),
        )
        verbinding.commit()
        return cursor.rowcount > 0
    finally:
        verbinding.close()