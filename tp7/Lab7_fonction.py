def saluer():
    print("Bonjour depuis une fonction !")
    print("Ravi de te voir")
saluer()  # On "appelle" la fonction : Python exécute le bloc indenté.
def bonjour(prenom):
    print(f"Salut {prenom} !")

bonjour("Alice")
bonjour("Mohamed")
def presentation(nom, age):
    print(f"Je m’appelle {nom} et j’ai {age} ans")

# Appels de la fonction avec différentes valeurs
presentation("Alice", 15)
presentation("Mohamed", 17)
presentation("Lina", 14)
def additionner(a, b):
    total = a + b
    print (total)

resultat = additionner(3, 5)
print("Résultat :", resultat)
def calcul_ttc(prix_ht, taux=0.2):
    prix_ttc = prix_ht * (1 + taux)
    return prix_ttc

print(calcul_ttc(100))           # utilise le taux par défaut (20 %)
print(calcul_ttc(100, 0.055))    # nouveau taux
print(calcul_ttc(prix_ht=50, taux=0.1))  # arguments nommés

def afficher_message(message, prefix="[INFO]"):
    print(f"{prefix} {message}")

# Utilisation par défaut
afficher_message("Tout fonctionne")

# Changement du préfixe
afficher_message("Erreur", prefix="[ERREUR]")
afficher_message("Attention batterie faible", prefix="[WARNING]")
def somme(*args):
    total = 0
    for valeur in args:
        total += valeur
    return total

print(somme(1, 2))
print(somme(1, 2, 3, 4))
def produit(*args):
    resultat = 1
    for valeur in args:
        resultat *= valeur
    return resultat
def test_locale():
    message = "Je suis locale"
    print(message)

test_locale()
compteur = 0

def incrementer():
    global compteur
    compteur += 1

incrementer()
incrementer()
print(compteur)  # 2
compteur = 0

def incrementer(valeur):
    return valeur + 1

compteur = incrementer(compteur)
def moyenne(notes):
    """Calcule la moyenne d'une liste de notes (retourne 0 si vide)."""
    if not notes:
        return 0
    return sum(notes) / len(notes)
def appliquer_bonus(notes, bonus=1):
    """Renvoie une nouvelle liste avec un bonus, limité à 20."""
    return [min(note + bonus, 20) for note in notes]
def filtrer_notes(notes, seuil):
    """Conserve uniquement les notes ≥ seuil."""
    return [note for note in notes if note >= seuil]
def rapport(notes, bonus=1, seuil=12, titre="Rapport des notes"):
    """Génère un rapport texte regroupant les infos principales."""
    notes_bonus = appliquer_bonus(notes, bonus)
    notes_valides = filtrer_notes(notes, seuil)

    lignes = [
        f"=== {titre} ===",
        f"Notes originales : {notes}",
        f"Notes bonus (+{bonus}) : {notes_bonus}",
        f"Moyenne initiale : {moyenne(notes):.2f}",
        f"Moyenne bonus : {moyenne(notes_bonus):.2f}",
        f"Notes ≥ {seuil} : {notes_valides} (total {len(notes_valides)})"
    ]
    return "\n".join(lignes)
if __name__ == "__main__":
    notes = [12, 9, 15, 8, 17, 13, 19, 10]
    print(rapport(notes))
    print(rapport(notes, bonus=2, seuil=14, titre="Rapport avancé"))
    def moyenne(notes): """Retourne la moyenne d'une liste, ou 0 si liste vide."""
    def min_max(notes):
     return min(notes), max(notes)
    def normaliser(notes, sur=20):
     return [note * 20 / sur for note in notes]
    notes_20 = normaliser(notes, sur=100)
print("Notes sur 20 :", notes_20)

mini, maxi = min_max(notes_20)
print("Min :", mini)
print("Max :", maxi)