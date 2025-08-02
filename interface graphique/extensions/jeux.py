import tkinter as tk
from tkinter import messagebox, filedialog
from typing import Optional
from extension_categorie import executer_raccourci
from core.logger import log, ecrire_log

def creer_categorie(frame_principal, categories, charger_sauvegarde, sauvegarder):
    nom = "Jeux"
    frame = tk.Frame(frame_principal, bg="white")

    liste_raccourcis = charger_sauvegarde(nom)
    raccourci_selectionne = [None]  # type: list[Optional[int]]

    def actualiser_affichage():
        for w in frame.winfo_children():
            w.destroy()

        for idx, racc in enumerate(liste_raccourcis):
            def choisir(index=idx):
                raccourci_selectionne[0] = index
                log(f"Sélection raccourci index {index} dans catégorie {nom}")
                ecrire_log(f"Raccourci sélectionné : {racc['nom']} (index {index}) dans {nom}")
                actualiser_affichage()

            bg = "#d0ffd0" if raccourci_selectionne[0] == idx else "white"
            bouton = tk.Button(frame, text=racc["nom"], bg=bg, anchor="w", font=("Segoe UI", 11),
                               command=lambda r=racc: executer_raccourci(r))
            bouton.pack(fill="x", padx=10, pady=2)

        log(f"Actualisation affichage catégorie : {nom}")
        ecrire_log(f"Affichage de la liste des raccourcis dans {nom} actualisé")

    def popup_raccourci(titre, racc=None):
        log(f"Ouverture popup : {titre}")
        ecrire_log(f"Popup ouverte : {titre} dans {nom}")
        popup = tk.Toplevel(frame)
        popup.title(titre)
        popup.geometry("460x300")  # Agrandi pour plus de confort
        popup.resizable(False, False)
        popup.transient(frame.winfo_toplevel())
        popup.grab_set()
        popup.attributes("-topmost", True)

        tk.Label(popup, text="Nom :", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
        entry_nom = tk.Entry(popup)
        entry_nom.pack(fill="x", padx=10)

        tk.Label(popup, text="Chemin vers l'exécutable :", anchor="w").pack(fill="x", padx=10, pady=(10, 0))
        entry_chemin = tk.Entry(popup)
        entry_chemin.pack(fill="x", padx=10)

        def parcourir():
            fichier = filedialog.askopenfilename(
                title="Choisir un fichier exécutable",
                filetypes=[("Executables", "*.exe"), ("Tous les fichiers", "*.*")]
            )
            if fichier:
                entry_chemin.delete(0, tk.END)
                entry_chemin.insert(0, fichier)

        btn_parcourir = tk.Button(popup, text="📂 Parcourir", command=parcourir)
        btn_parcourir.pack(pady=5)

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
                log(f"Modification raccourci '{racc['nom']}' -> '{nom_val}'")
                ecrire_log(f"Modification du raccourci '{racc['nom']}' en '{nom_val}' dans {nom}")
                racc["nom"] = nom_val
                racc["chemin"] = chemin_val
                racc["args"] = args_val
            else:
                log(f"Ajout nouveau raccourci '{nom_val}' dans {nom}")
                ecrire_log(f"Ajout du raccourci '{nom_val}' dans {nom}")
                liste_raccourcis.append({
                    "nom": nom_val,
                    "chemin": chemin_val,
                    "args": args_val
                })

            sauvegarder(nom, liste_raccourcis)
            actualiser_affichage()
            popup.destroy()

        tk.Button(popup, text="Valider", command=valider).pack(pady=10)

    def ajouter():
        log(f"Action Ajouter déclenchée dans {nom}")
        ecrire_log(f"Mode ajout activé dans {nom}")
        popup_raccourci("Ajouter un jeu")

    def modifier():
        idx = raccourci_selectionne[0]
        if idx is None:
            messagebox.showinfo("Info", "Aucun raccourci sélectionné.")
            return
        log(f"Action Modifier déclenchée sur index {idx} dans {nom}")
        ecrire_log(f"Mode modification activé sur raccourci index {idx} dans {nom}")
        popup_raccourci("Modifier un jeu", liste_raccourcis[idx])

    def supprimer():
        idx = raccourci_selectionne[0]
        if idx is None:
            messagebox.showinfo("Info", "Aucun raccourci sélectionné.")
            return
        racc = liste_raccourcis[idx]
        rep = messagebox.askyesno("Confirmer", f"Supprimer {racc['nom']} ?")
        if rep:
            log(f"Suppression raccourci '{racc['nom']}' dans {nom}")
            ecrire_log(f"Raccourci '{racc['nom']}' supprimé dans {nom}")
            liste_raccourcis.pop(idx)
            raccourci_selectionne[0] = None
            sauvegarder(nom, liste_raccourcis)
            actualiser_affichage()

    fonctions = {
        "ajouter": ajouter,
        "modifier": modifier,
        "supprimer": supprimer
    }
    categories[nom] = {"frame": frame, "fonctions": fonctions}
    log(f"Catégorie créée : {nom}")
    ecrire_log(f"Catégorie créée : {nom}")
    actualiser_affichage()
