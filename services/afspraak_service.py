from datetime import datetime
from data import afspraak_repository, locatie_repository
from domain.afspraak import Afspraak, SOORTEN, STATUSSEN
from domain.locatie import Locatie

INVOER_FORMAAT = "%d/%m/%Y %H:%M"


class OngeldigeInvoerError(Exception):
    pass


def maak_locatie(naam, soort, adres="", contact="", link="",
                 vergader_id="", toegangscode=""):
    if not naam.strip():
        raise OngeldigeInvoerError("De naam mag niet leeg zijn.")
    if soort not in ("fysiek", "online"):
        raise OngeldigeInvoerError("Soort moet 'fysiek' of 'online' zijn.")
    locatie = Locatie(naam.strip(), soort, adres, contact, link,
                      vergader_id, toegangscode)
    return locatie_repository.voeg_toe(locatie)


def maak_afspraak(titel, datum_tekst, soort, locatie_id=None, notitie=""):
    if not titel.strip():
        raise OngeldigeInvoerError("De titel mag niet leeg zijn.")
    if soort not in SOORTEN:
        raise OngeldigeInvoerError(f"Soort moet een van {', '.join(SOORTEN)} zijn.")
    try:
        datum_tijd = datetime.strptime(datum_tekst, INVOER_FORMAAT)
    except ValueError:
        raise OngeldigeInvoerError("Datum moet DD/MM/JJJJ UU:MM zijn, bv. 16/12/2026 18:00.")
    if locatie_id is not None and locatie_repository.haal_op_id(locatie_id) is None:
        raise OngeldigeInvoerError(f"Locatie {locatie_id} bestaat niet.")
    afspraak = Afspraak(titel.strip(), datum_tijd, soort,
                        notitie=notitie, locatie_id=locatie_id)
    return afspraak_repository.voeg_toe(afspraak)


def wijzig_status(afspraak_id, nieuwe_status):
    if nieuwe_status not in STATUSSEN:
        raise OngeldigeInvoerError(f"Status moet een van {', '.join(STATUSSEN)} zijn.")
    if not afspraak_repository.wijzig_status(afspraak_id, nieuwe_status):
        raise OngeldigeInvoerError(f"Afspraak {afspraak_id} bestaat niet.")
        

def details(afspraak_id):
    afspraak = afspraak_repository.haal_op_id(afspraak_id)
    if afspraak is None:
        raise OngeldigeInvoerError(f"Afspraak {afspraak_id} bestaat niet.")
    locatie = None
    if afspraak.locatie_id is not None:
        locatie = locatie_repository.haal_op_id(afspraak.locatie_id)
    return afspraak, locatie


def alle_afspraken():
    return afspraak_repository.haal_alle()


def komende_afspraken():
    return afspraak_repository.haal_komende()


def alle_locaties():
    return locatie_repository.haal_alle()
