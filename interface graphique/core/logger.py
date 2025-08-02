import datetime
import os

LOG_FILE = os.path.join(os.path.dirname(__file__), "..", "actions.log")

def ecrire_log(message: str):
    horodatage = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"[{horodatage}] {message}\n"
    try:
        with open(LOG_FILE, "a", encoding="utf-8") as f:
            f.write(ligne)
    except Exception as e:
        print(f"[LOGGING ERREUR] {e}")

def log(message: str):
    print(f"[LOG] {message}")
