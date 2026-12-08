from environs import Env

env = Env()
env.read_env() # leest het .env-bestand

DB_PATH = env.str("DB_PATH")
RAPPORT_BESTAND = env.str("RAPPORT_BESTAND", "rapport.csv")
