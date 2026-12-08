from data.database import maak_tabellen
from ui import menu


def main():
    maak_tabellen()
    menu.start()
    
    
if __name__ == "__main__":
    main()
