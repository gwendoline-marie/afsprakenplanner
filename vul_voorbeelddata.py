from datetime import datetime, timedelta

from data.database import maak_tabellen
from services import afspraak_service as service

# Mijn examens: (titel, datum en uur, op afstand?, notitie)
EXAMENS = [
    ("Examen Problem Solving 1 (deel 1)", "11/12/2026 09:00", True,
     "Digitaal, 2 uur, met wxMaxima (voorbeeldbestanden toegelaten). "
     "Oplossing in Word of op papier (scan of foto doormailen voor het einde). "
     "Mee: schrijfgerief, kladpapier, rekentoestel."),
    ("Examen Programming in Python", "16/12/2026 18:00", False,
     "Digitaal, 3 uur, op eigen laptop met Proctorio. "
     "Toegelaten: Spyder, terminal, cursus en officiële documentatie. Geen AI."),
    ("Presentatie Introduction to AI", "15/01/2027 14:30", False,
     "Mondeling, 15 minuten."),
    ("Examen Problem Solving 1 (deel 2)", "05/02/2027 09:00", True,
     "Digitaal, 2 uur, met wxMaxima. Mee: schrijfgerief, rekentoestel."),
    ("Examen Excel", "19/02/2027 09:00", True, "Digitaal, 2 uur."),
    ("Examen Business Management", "26/02/2027 09:00", True, "Digitaal, 2 uur."),
    ("Examen Introduction to Linux", "12/03/2027 09:00", True, "Digitaal, 2 uur."),
    ("Examen Advanced Programming (module 3)", "19/03/2027 09:00", True,
     "Digitaal, 2,5 uur."),
    ("Examen Data Analysis", "16/04/2027 09:00", True,
     "Schriftelijk, 2,5 uur. Statistische tabellen zelf meebrengen, "
     "formularium zit in de examenbundel. Mee: rekentoestel, schrijf- en tekengerief."),
    ("Examen Advanced Programming (module 4)", "21/05/2027 09:00", True,
     "Digitaal, duur nog na te kijken."),
    ("Examen Machine Learning Fundamentals", "02/06/2027 13:00", False,
     "Schriftelijk, 3 uur. Plus opdracht."),
    ("Presentatie Business Process Modelling", "11/06/2027 13:40", False,
     "Mondeling, 20 minuten. Plus opdracht."),
]

# Hoeveel dagen voor elk examen ik een studieblok inplan
STUDIEDAGEN_VOOR_EXAMEN = (14, 7, 2)


def main():
    maak_tabellen()

    # Niet twee keer vullen: anders krijg je dubbele gegevens
    if service.alle_afspraken():
        print("[FOUT] De databank bevat al gegevens. Gebruik een lege databank.")
        return

    # Locaties (fictieve namen, adressen en links)
    campus = service.maak_locatie("VIVES campus (niet in examencentrum)", "fysiek",
                                  adres="Lokaal: zie Toledo")
    thuis = service.maak_locatie("Examen op afstand (thuis)", "online",
                                 link="https://example.com/examen-op-afstand")
    teams = service.maak_locatie("Teams-vergadering werk", "online",
                                 link="https://teams.example.com/meet/123",
                                 vergader_id="123 456 789", toegangscode="ABC123")
    tandarts = service.maak_locatie("Tandartspraktijk Janssens", "fysiek",
                                    adres="Voorbeeldstraat 1, 8500 Kortrijk",
                                    contact="000 00 00 00")
    ziekenhuis = service.maak_locatie("Ziekenhuis Voorbeeld", "fysiek",
                                      adres="Ziekenhuislaan 10, 8900 Ieper")
    school = service.maak_locatie("Basisschool De Regenboog", "fysiek",
                                  adres="Schoolstraat 5, 8940 Wervik")
    dierenarts = service.maak_locatie("Dierenartspraktijk Peeters", "fysiek",
                                      adres="Dierenstraat 3, 8940 Wervik")

    # Examens + studieblokken ervoor
    for titel, datum_tekst, op_afstand, notitie in EXAMENS:
        if op_afstand:
            locatie_id = thuis.id
        else:
            locatie_id = campus.id
        service.maak_afspraak(titel, datum_tekst, "examen", locatie_id, notitie)

        examen_datum = datetime.strptime(datum_tekst, service.INVOER_FORMAAT)
        for dagen in STUDIEDAGEN_VOOR_EXAMEN:
            studiedag = (examen_datum - timedelta(days=dagen)).replace(hour=19, minute=30)
            studieblok = service.maak_afspraak(f"Studeren: {titel}",
                                               studiedag.strftime(service.INVOER_FORMAAT),
                                               "afspraak")
            # Studieblokken in het verleden zijn al gedaan
            if studiedag < datetime.now():
                service.wijzig_status(studieblok.id, "nagekomen")

    # Deadlines
    service.maak_afspraak("Opdracht Python indienen", "09/12/2026 23:59", "deadline",
                          notitie="Via Toledo")
    vergeten = service.maak_afspraak("Verslag inleveren", "01/12/2026 12:00", "deadline")

    # Persoonlijke afspraken (fictief)
    nagekomen = service.maak_afspraak("Controle tandarts", "02/12/2026 10:00",
                                      "afspraak", tandarts.id)
    verplaatst = service.maak_afspraak("Teamoverleg API", "07/12/2026 14:00",
                                       "afspraak", teams.id)
    service.maak_afspraak("Teamoverleg API (nieuwe datum)", "21/12/2026 14:00",
                          "afspraak", teams.id)
    service.maak_afspraak("Dierenarts: vaccin puppy en hond", "28/12/2026 17:00",
                          "afspraak", dierenarts.id)
    service.maak_afspraak("Tandarts", "14/01/2027 16:30", "afspraak", tandarts.id)
    service.maak_afspraak("Oudercontact", "21/01/2027 18:00", "afspraak", school.id)
    service.maak_afspraak("Controle bij specialist", "17/02/2027 10:00",
                          "afspraak", ziekenhuis.id)
    service.maak_afspraak("Tandarts kinderen (paasvakantie)", "07/04/2027 10:00",
                          "afspraak", tandarts.id)
    geannuleerd = service.maak_afspraak("Kapper", "19/12/2026 11:00", "afspraak")

    # Elke status een voorbeeld geven
    service.wijzig_status(nagekomen.id, "nagekomen")
    service.wijzig_status(verplaatst.id, "verplaatst")
    service.wijzig_status(vergeten.id, "vergeten")
    service.wijzig_status(geannuleerd.id, "geannuleerd")

    aantal = len(service.alle_afspraken())
    print(f"[OK] {aantal} voorbeeldafspraken toegevoegd.")


if __name__ == "__main__":
    main()