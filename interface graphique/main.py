#main.py
import tkinter as tk
import json
import os
from tkinter import messagebox, filedialog
from core.logger import log, ecrire_log
from extension_categorie import charger_categories, executer_raccourci
import extensions.applis as applis
print("Programme lancé")

SAVE_PATH = "save_categorie.json"

root = tk.Tk()
root.title("Test fenêtre")
root.geometry("500x700")

frame_contenu = tk.Frame(root, bg="white")
frame_contenu.pack(fill="both", expand=True)

def charger_sauvegarde(categorie):
    if os.path.exists(SAVE_PATH):
        with open(SAVE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get(categorie, [])
    return []

def sauvegarder(categorie, raccourcis):
    data = {}
    if os.path.exists(SAVE_PATH):
        with open(SAVE_PATH, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                data = {}
    data[categorie] = raccourcis
    with open(SAVE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
# ---------- Chargement catégories ----------
categories = {}
charger_categories(frame_contenu, categories, charger_sauvegarde, sauvegarder)


# Affiche la première catégorie automatiquement si elle existe
if categories:
    premiere = list(categories.values())[0]
    premiere["frame"].pack(fill="both", expand=True)
    premiere["frame"].tkraise()
if "Applis" in categories:
    frame_applis = categories["Applis"]["frame"]
    raccourcis = sauvegarder,charger_sauvegarde("Applis")
    applis.charger_et_afficher_raccourcis(frame_applis, charger_sauvegarde, raccourcis, sauvegarder)


log("Interface initialisée")
ecrire_log("Application démarrée")
print("Interface prête")

root.mainloop()

