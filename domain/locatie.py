from dataclasses import dataclass


@dataclass
class Locatie:
    naam: str
    soort: str  # "fysiek" of "online"
    adres: str = ""
    contact: str = ""
    link: str = ""
    vergader_id: str = ""
    toegangscode: str = ""
    id: int | None = None
    
    def __str__(self):
        if self.soort == "online":
            return f"{self.naam} (online)"
        return f"{self.naam} - {self.adres}"
