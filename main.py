"""Gestionnaire de notes : suivi des notes et calcul de moyennes pondérées."""

import json
from pathlib import Path

FICHIER = Path(__file__).with_name("notes.json")


def lire_nombre(message, mini, maxi):
    """Demande un nombre compris entre mini et maxi, jusqu'à obtenir une saisie valide."""
    while True:
        try:
            valeur = float(input(message).replace(",", "."))
        except ValueError:
            print("Veuillez saisir un nombre.")
            continue
        if mini <= valeur <= maxi:
            return valeur
        print(f"La valeur doit être comprise entre {mini} et {maxi}.")


def ajouter_note(notes):
    matiere = input("Matière : ").strip().capitalize()
    if not matiere:
        print("La matière ne peut pas être vide.")
        return
    note = lire_nombre("Note sur 20 : ", 0, 20)
    coef = lire_nombre("Coefficient : ", 0.1, 100)
    notes.append({"matiere": matiere, "note": note, "coef": coef})
    print("Note ajoutée.")


def afficher_notes(notes):
    if not notes:
        print("Aucune note enregistrée.")
        return
    for i, n in enumerate(notes, start=1):
        print(f"{i}. {n['matiere']} : {n['note']:g}/20 (coef. {n['coef']:g})")


def moyenne(notes):
    """Moyenne pondérée, ou None si la liste est vide."""
    if not notes:
        return None
    total = sum(n["note"] * n["coef"] for n in notes)
    return total / sum(n["coef"] for n in notes)


def afficher_moyennes(notes):
    if not notes:
        print("Aucune note enregistrée.")
        return
    for matiere in sorted({n["matiere"] for n in notes}):
        groupe = [n for n in notes if n["matiere"] == matiere]
        print(f"{matiere} : {moyenne(groupe):.2f}/20")
    print(f"Moyenne générale : {moyenne(notes):.2f}/20")


def charger():
    if not FICHIER.exists():
        return []
    try:
        return json.loads(FICHIER.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        print("Fichier de notes illisible : démarrage avec une liste vide.")
        return []


def sauvegarder(notes):
    texte = json.dumps(notes, ensure_ascii=False, indent=2)
    FICHIER.write_text(texte, encoding="utf-8")


def supprimer_note(notes):
    afficher_notes(notes)
    if not notes:
        return
    numero = lire_nombre("Numéro à supprimer (0 pour annuler) : ", 0, len(notes))
    if numero != int(numero):
        print("Numéro invalide.")
    elif numero:
        notes.pop(int(numero) - 1)
        print("Note supprimée.")


def main():
    notes = charger()
    actions = {
        "1": ajouter_note,
        "2": afficher_notes,
        "3": afficher_moyennes,
        "4": supprimer_note,
    }
    while True:
        print("\n--- Gestionnaire de notes ---")
        print("1. Ajouter une note")
        print("2. Afficher les notes")
        print("3. Afficher les moyennes")
        print("4. Supprimer une note")
        print("0. Quitter")
        choix = input("Votre choix : ").strip()
        if choix == "0":
            break
        if choix in actions:
            actions[choix](notes)
            sauvegarder(notes)
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()
