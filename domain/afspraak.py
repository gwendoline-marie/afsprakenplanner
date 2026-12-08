from dataclasses import dataclass
from datetime import datetime

SOORTEN = ("afspraak", "deadline", "examen")
STATUSSEN = ("gepland", "nagekomen", "verplaatst", "geannuleerd", "vergeten")


@dataclass
class Afspraak:
    titel: str
    datum_tijd: datetime
    soort: str = "afspraak"
    status: str = "gepland"
    notitie: str = ""
    locatie_id: int | None = None
    id: int | None = None
    
    def __str__(self):
        return f"{self.datum_tijd:%d/%m/%Y %H:%M} | {self.titel} [{self.status}]"