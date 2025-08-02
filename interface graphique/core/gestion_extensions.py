# core/gestion_extensions.py

import os
import importlib.util
from core.logger import log, ecrire_log

def charger_extensions(dossier_extensions, ajouter_categorie, frame_parent):
    """Charge dynamiquement les fichiers Python dans le dossier des extensions."""
    try:
        fichiers = [f for f in os.listdir(dossier_extensions) if f.endswith(".py") and f != "__init__.py"]
        log(f"[INFO] Extensions détectées : {fichiers}")
    except Exception as e:
        ecrire_log(f"[ERREUR] Lecture du dossier des extensions : {e}")
        return

    for fichier in fichiers:
        nom_module = fichier[:-3]
        chemin = os.path.join(dossier_extensions, fichier)

        try:
            log(f"[INFO] Chargement de l’extension : {nom_module}")

            spec = importlib.util.spec_from_file_location(nom_module, chemin)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            if hasattr(module, "creer_categorie"):
                log(f"[INFO] Appel de la fonction 'creer_categorie' dans : {nom_module}")
                module.creer_categorie(ajouter_categorie, frame_parent)
            else:
                log(f"[AVERTISSEMENT] L’extension '{nom_module}' ne contient pas de fonction 'creer_categorie'")

        except Exception as e:
            ecrire_log(f"[ERREUR] Erreur lors du chargement de '{nom_module}' : {e}")
            log(f"[ERREUR] Erreur lors du chargement de '{nom_module}' : {e}")
