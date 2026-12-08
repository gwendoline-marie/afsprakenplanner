from domain.afspraak import SOORTEN, STATUSSEN
from services import afspraak_service as service
from services import rapport_service
from services.afspraak_service import OngeldigeInvoerError

MENU = """
=== Afsprakenplanner ===
1. Alle afspraken tonen
2. Details van een afspraak
3. Komende afspraken tonen
4. Afspraak toevoegen
5. Locatie toevoegen
6. Status van een afspraak wijzigen
7. Rapport maken (csv)
0. Stoppen"""


def vraag_getal(vraag, leeg_mag=False):
    tekst = input(vraag).strip()
    if leeg_mag and tekst == "":
        return None
    if not tekst.isnumeric():
        raise OngeldigeInvoerError("Geef een geldig nummer.")
    return int(tekst)


def toon_lijst(afspraken):
    if not afspraken:
        print("Geen afspraken gevonden.")
    for a in afspraken:
        print(f"{a.id:>3}. {a}")


def toon_details():
    afspraak, locatie = service.details(vraag_getal("Nummer van de afspraak: "))
    print(f"\n{afspraak}")
    print(f"Soort: {afspraak.soort}")
    if afspraak.notitie:
        print(f"Notitie: {afspraak.notitie}")
    if locatie is None:
        print("Locatie: geen")
    elif locatie.soort == "online":
        print(f"Online: {locatie.naam}")
        print(f"Link: {locatie.link}")
        if locatie.vergader_id:
            print(f"Vergader-ID: {locatie.vergader_id}")
        if locatie.toegangscode:
            print(f"Toegangscode: {locatie.toegangscode}")
    else:
        print(f"Locatie: {locatie.naam}")
        print(f"Adres: {locatie.adres}")
        if locatie.contact:
            print(f"Contact: {locatie.contact}")


def voeg_afspraak_toe():
    titel = input("Titel: ")
    datum = input("Datum en uur (DD/MM/JJJJ UU:MM): ")
    soort = input(f"Soort ({'/'.join(SOORTEN)}): ").strip().lower()
    for locatie in service.alle_locaties():
        print(f"  {locatie.id}. {locatie}")
    locatie_id = vraag_getal("Nummer van de locatie (Enter = geen): ", leeg_mag=True)
    notitie = input("Notitie (optioneel): ")
    afspraak = service.maak_afspraak(titel, datum, soort, locatie_id, notitie)
    print(f"[OK] Afspraak toegevoegd: {afspraak}")


def voeg_locatie_toe():
    naam = input("Naam: ")
    soort = input("Soort (fysiek/online): ").strip().lower()
    if soort == "online":
        link = input("Link: ")
        vergader_id = input("Vergader-ID (optioneel): ")
        toegangscode = input("Toegangscode (optioneel): ")
        locatie = service.maak_locatie(naam, soort, link=link,
                                       vergader_id=vergader_id,
                                       toegangscode=toegangscode)
    else:
        adres = input("Adres: ")
        contact = input("Contact (optioneel): ")
        locatie = service.maak_locatie(naam, soort, adres=adres, contact=contact)
    print(f"[OK] Locatie toegevoegd: {locatie}")


def wijzig_status():
    afspraak_id = vraag_getal("Nummer van de afspraak: ")
    status = input(f"Nieuwe status ({'/'.join(STATUSSEN)}): ").strip().lower()
    service.wijzig_status(afspraak_id, status)
    print("[OK] Status gewijzigd.")


def maak_rapport():
    try:
        bestand = rapport_service.maak_rapport()
        print(f"[OK] Rapport gemaakt: {bestand}")
    except PermissionError:
        print("[FOUT] Het rapport staat nog open (Excel?). Sluit het en probeer opnieuw.")
    
    
def start():
    acties = {
        "1": lambda: toon_lijst(service.alle_afspraken()),
        "2": toon_details,
        "3": lambda: toon_lijst(service.komende_afspraken()),
        "4": voeg_afspraak_toe,
        "5": voeg_locatie_toe,
        "6": wijzig_status,
        "7": maak_rapport,
    }
    while True:
        print(MENU)
        keuze = input("Maak je keuze: ").strip()
        if keuze == "0":
            print("Tot ziens!")
            break
        actie = acties.get(keuze)
        if actie is None:
            print("Ongeldige keuze.")
            continue
        try:
            actie()
        except OngeldigeInvoerError as fout:
            print(f"[FOUT] {fout}")