# Afsprakenplanner

Een kleine terminalapplicatie in Python om mijn afspraken, deadlines en examens bij te houden.

## Doel (casus)

Tussen werk, studie en privé heb ik veel afspraken, deadlines en examens. Met deze tool bewaar ik ze
op één plaats, samen met de locatie: een fysiek adres of een online vergadering (link, vergader-ID,
toegangscode). Per afspraak houd ik een status bij: gepland, nagekomen, verplaatst, geannuleerd of vergeten.

## Functionaliteiten

1. Alle afspraken tonen (gesorteerd op datum)
2. Details van een afspraak tonen, met de locatie
3. Komende afspraken tonen (status "gepland" en nog niet voorbij)
4. Een afspraak toevoegen (met controle op titel, datum, soort en locatie)
5. Een locatie toevoegen (fysiek of online)
6. De status van een afspraak wijzigen
7. Een rapport maken in csv (te openen in Excel)

## Installatie

Vereist: Python 3.12 en Git.

```powershell
git clone https://github.com/gwendoline-marie/afsprakenplanner.git
cd afsprakenplanner
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Instellingenbestand (.env)

De instellingen staan in een `.env`-bestand in de hoofdmap. Dit bestand zit niet in Git.
Kopieer het voorbeeld en pas het aan indien nodig:

```powershell
Copy-Item .env.example .env
```

| Instelling        | Betekenis                                   | Voorbeeld              |
|-------------------|---------------------------------------------|------------------------|
| `DB_PATH`         | Pad naar de SQLite-databank                 | `afsprakenplanner.db`  |
| `RAPPORT_BESTAND` | Naam van het csv-rapport (optioneel)        | `rapport.csv`          |

## Databank

- Een relatief pad in `DB_PATH` vertrekt vanuit de map waarin je het programma start.
  Start het programma dus vanuit de hoofdmap.
- Wil je de voorbeelddatabank gebruiken? Plaats `afsprakenplanner.db` in de hoofdmap
  (of zet het juiste pad in `DB_PATH`).
- Bestaat de databank nog niet, dan worden de tabellen automatisch aangemaakt bij de eerste start.
- Een lege databank vullen met voorbeeldgegevens: `python vul_voorbeelddata.py`

Structuur:

- `locatie`: id, naam, soort (fysiek/online), adres, contact, link, vergader_id, toegangscode
- `afspraak`: id, titel, datum_tijd, soort (afspraak/deadline/examen), status, notitie,
  locatie_id (foreign key naar `locatie`)

## Starten

```powershell
python main.py
```

## Projectstructuur

```
afsprakenplanner/
├── main.py              startpunt
├── vul_voorbeelddata.py voorbeeldgegevens toevoegen
├── config/              instellingen (leest .env)
├── domain/              domeinklassen Afspraak en Locatie (dataclasses)
├── data/                databanklaag: alle SQL-code
├── services/            businesslogica, invoercontrole en rapport
└── ui/                  menu in de terminal
```