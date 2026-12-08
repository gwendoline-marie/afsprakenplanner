import csv
from config.settings import RAPPORT_BESTAND
from data import afspraak_repository, locatie_repository


def maak_rapport() -> str:
    locatie_namen = {l.id: l.naam for l in locatie_repository.haal_alle()}
    with open(RAPPORT_BESTAND, "w", newline="", encoding="utf-8-sig") as bestand:
        schrijver = csv.writer(bestand, delimiter=";")
        schrijver.writerow(["id", "titel", "datum", "uur", "soort", 
                            "status", "locatie", "notitie"])
        for a in afspraak_repository.haal_alle():
            schrijver.writerow([
                a.id,
                a.titel,
                a.datum_tijd.strftime("%d/%m/%Y"),
                a.datum_tijd.strftime("%H:%M"),
                a.soort,
                a.status,
                locatie_namen.get(a.locatie_id, ""),
                a.notitie,
            ])
    return RAPPORT_BESTAND
