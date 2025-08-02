# extensions/applis.py
import tkinter as tk
from tkinter import messagebox, filedialog
from extension_categorie import executer_raccourci
from core.logger import log, ecrire_log

nom_categorie = "Applis"
liste_raccourcis = []
frame = None
raccourci_selectionne = [None]
fonctions = {}

def creer_categorie(frame_principal, categories, charger_sauvegarde, sauvegarder):
    global frame

    frame = tk.Frame(frame_principal, bg="white")
    categories[nom_categorie] = {"frame": frame, "fonctions": fonctions}
    log(f"Catégorie créée : {nom_categorie}")

def charger_et_afficher_raccourcis(frame,charger_sauvegarde, raccourcis, sauvegarder):
    global liste_raccourcis
    try:
        liste_raccourcis = charger_sauvegarde(nom_categorie)
        log(f"Raccourcis chargés pour '{nom_categorie}': {liste_raccourcis}")
    except Exception as e:
        liste_raccourcis = []
        ecrire_log(f"[ERREUR] Chargement des raccourcis pour '{nom_categorie}': {e}")

    actualiser_affichage(frame,raccourcis, sauvegarder)

def actualiser_affichage(frame,raccourcis, sauvegarder):
    log(f"Actualisation affichage des raccourcis pour '{nom_categorie}'")
    for w in frame.winfo_children():
        w.destroy()

    for idx, racc in enumerate(liste_raccourcis):
        def choisir(index=idx):
            raccourci_selectionne[0] = index
            actualiser_affichage(sauvegarder)

        bg = "#d0f0ff" if raccourci_selectionne[0] == idx else "white"
        bouton = tk.Button(
            frame,
            text=racc["nom"],
            bg=bg,
            anchor="w",
            font=("Segoe UI", 11),
            command=lambda r=racc: executer_raccourci(r)
        )
        bouton.bind("<Button-3>", lambda e, i=idx: choisir(i))
        bouton.pack(fill="x", padx=10, pady=2)

def popup_raccourci(titre, sauvegarder, racc=None):
    popup = tk.Toplevel(frame)
    popup.title(titre)
    popup.geometry("460x300")
    popup.resizable(False, False)
    popup.transient(frame.winfo_toplevel())
    popup.grab_set()
    popup.attributes("-topmost", True)

    tk.Label(popup, text="Nom :", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
    entry_nom = tk.Entry(popup)
    entry_nom.pack(fill="x", padx=10)

    tk.Label(popup, text="Chemin vers .exe :", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
    entry_chemin = tk.Entry(popup)
    entry_chemin.pack(fill="x", padx=10)

    def parcourir():
        fichier = filedialog.askopenfilename(
            title="Choisir un fichier .exe",
            filetypes=[("Executables", "*.exe"), ("Tous les fichiers", "*.*")]
        )
        if fichier:
            entry_chemin.delete(0, tk.END)
            entry_chemin.insert(0, fichier)

    tk.Button(popup, text="📂 Parcourir", command=parcourir).pack(pady=5)

    tk.Label(popup, text="Arguments (optionnel) :", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
    entry_args = tk.Entry(popup)
    entry_args.pack(fill="x", padx=10)

    if racc:
        entry_nom.insert(0, racc["nom"])
        entry_chemin.insert(0, racc["chemin"])
        entry_args.insert(0, racc.get("args", ""))

    def valider():
        nom_val = entry_nom.get().strip()
        chemin_val = entry_chemin.get().strip()
        args_val = entry_args.get().strip()

        if not nom_val or not chemin_val:
            messagebox.showwarning("Attention", "Nom et chemin sont obligatoires.")
            return

        if racc:
            racc["nom"] = nom_val
            racc["chemin"] = chemin_val
            racc["args"] = args_val
        else:
            liste_raccourcis.append({
                "nom": nom_val,
                "chemin": chemin_val,
                "args": args_val
            })

        sauvegarder(nom_categorie, liste_raccourcis)
        actualiser_affichage(sauvegarder)
        popup.destroy()

    tk.Button(popup, text="Valider", command=valider).pack(pady=10)

# Fonctions à injecter dans la catégorie
def ajouter(): popup_raccourci("Ajouter une application", fonctions["sauvegarder"])
def modifier():
    idx = raccourci_selectionne[0]
    if idx is not None:
        popup_raccourci("Modifier une application", fonctions["sauvegarder"], liste_raccourcis[idx])
def supprimer():
    idx = raccourci_selectionne[0]
    if idx is not None:
        rep = messagebox.askyesno("Confirmer", f"Supprimer {liste_raccourcis[idx]['nom']} ?")
        if rep:
            liste_raccourcis.pop(idx)
            raccourci_selectionne[0] = None
            fonctions["sauvegarder"](nom_categorie, liste_raccourcis)
            actualiser_affichage(fonctions["sauvegarder"])

fonctions.update({
    "ajouter": ajouter,
    "modifier": modifier,
    "supprimer": supprimer,
})
