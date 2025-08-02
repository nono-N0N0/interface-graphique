import os
import importlib.util
import traceback
import json
import subprocess
from core.logger import log, ecrire_log
EXTENSION_FOLDER = "extensions"
FICHIER_SAVE = os.path.join(os.path.dirname(__file__), "save_categorie.json")

def charger_categories(frame_principal, categories, charger_sauvegarde, sauvegarder):
    """
    Charge dynamiquement toutes les extensions (fichiers .py dans /extensions),
    appelle leur fonction 'creer_categorie' en leur fournissant :
    - frame_principal
    - dictionnaire categories
    - fonctions charger_sauvegarde_categorie et sauvegarder_categorie
    """
    dossier_extensions = os.path.join(os.path.dirname(__file__), EXTENSION_FOLDER)
    fichiers = [f for f in os.listdir(dossier_extensions)
               if f.endswith(".py") and f != "__init__.py"]

    log(f"[LOG] Fichiers d’extensions détectés : {fichiers}")

    for fichier in fichiers:
        nom_module = fichier[:-3]
        chemin_module = os.path.join(dossier_extensions, fichier)

        try:
            log(f"[LOG] Chargement extension '{nom_module}'")

            spec = importlib.util.spec_from_file_location(nom_module, chemin_module)
            if spec is not None and spec.loader is not None:
                module = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(module)

                if hasattr(module, "creer_categorie"):
                    log(f"[LOG] Appel creer_categorie dans '{nom_module}'")
                    print('charger')
                    nb_avant = len(categories)

                    module.creer_categorie(frame_principal, categories, charger_sauvegarde_categorie, sauvegarder_categorie)

                    nb_apres = len(categories)

                    if nb_apres == nb_avant:
                        log(f"[AVERTISSEMENT] Aucune catégorie ajoutée par '{nom_module}'")
                    else:
                        nom_categorie_ajoutee = list(categories.keys())[-1]
                        log(f"[LOG] Catégorie créée : {nom_categorie_ajoutee}")
                else:
                    log(f"[LOG] L’extension '{nom_module}' n’a pas de fonction 'creer_categorie'")
            else:
                log(f"[ERREUR] Impossible de charger le module '{nom_module}' : spec est None")

        except Exception as e:
            log(f"[ERREUR] Erreur lors du chargement de '{nom_module}': {e}")
            traceback.print_exc()
            ecrire_log(f"Erreur chargement extension '{nom_module}': {e}")

def charger_sauvegarde_categorie(nom_categorie):
    """Charge la liste des raccourcis d'une catégorie depuis le fichier JSON."""
    if os.path.exists(FICHIER_SAVE):
        try:
            with open(FICHIER_SAVE, "r", encoding="utf-8") as f:
                data = json.load(f)
                return data.get(nom_categorie, [])
        except Exception as e:
            log(f"[ERREUR] Chargement sauvegarde catégorie '{nom_categorie}': {e}")
    return []


def sauvegarder_categorie(nom_categorie, liste_raccourcis):
    """Sauvegarde la liste des raccourcis d'une catégorie dans le fichier JSON."""
    data = {}
    if os.path.exists(FICHIER_SAVE):
        try:
            with open(FICHIER_SAVE, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            log(f"[ERREUR] Lecture fichier sauvegarde : {e}")

    data[nom_categorie] = liste_raccourcis
    try:
        with open(FICHIER_SAVE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
    except Exception as e:
        log(f"[ERREUR] Sauvegarde fichier : {e}")


def executer_raccourci(raccourci):
    """Exécute le raccourci : lance l’exécutable ou ouvre le fichier/dossier."""
    try:
        chemin = raccourci["chemin"]
        args = raccourci.get("args", "")

        if not os.path.exists(chemin):
            raise FileNotFoundError(f"Le fichier '{chemin}' n'existe pas.")

        # Exécuter .exe, .bat, .cmd avec arguments
        if chemin.lower().endswith((".exe", ".bat", ".cmd")):
            subprocess.Popen(f'"{chemin}" {args}', shell=True)
        else:
            # Ouvre avec l'application par défaut (ex : dossier, pdf, url...)
            os.startfile(chemin)

        log(f"[LOG] Exécution : {chemin} {args}")
        ecrire_log(f"Exécution : {chemin} {args}")
    except Exception as e:
        log(f"[ERREUR] Impossible d’exécuter le raccourci : {e}")
        ecrire_log(f"Erreur exécution raccourci : {e}")
