# Cas 1:
def saisir_notes():
    notes = []
    n = int(input("Combien de notes ? "))
    for i in range(n):
        note = float(input(f"Note {i+1} : "))
        notes.append(note)
    return notes


def calculer_moyenne(notes):
    return sum(notes) / len(notes)


def decision(moyenne):
    if moyenne >= 10:
        return "Admis"
    else:
        return "Ajourné"


def afficher_resultat(moyenne, decision):
    print("Moyenne :", moyenne)
    print("Décision :", decision)


notes = saisir_notes()
moy = calculer_moyenne(notes)
dec = decision(moy)
afficher_resultat(moy, dec)


# Cas 2:
def afficher_menu():
    print("1. Déposer")
    print("2. Retirer")
    print("3. Afficher le solde")
    print("4. Quitter")


def deposer(solde, montant):
    return solde + montant


def retirer(solde, montant):
    if montant <= solde:
        return solde - montant
    else:
        print("Solde insuffisant !")
        return solde


def afficher_solde(solde):
    print("Solde actuel :", solde)

solde = 0

while True:
    afficher_menu()
    choix = input("Votre choix : ")

    if choix == "1":
        montant = float(input("Montant à déposer : "))
        solde = deposer(solde, montant)

    elif choix == "2":
        montant = float(input("Montant à retirer : "))
        solde = retirer(solde, montant)

    elif choix == "3":
        afficher_solde(solde)

    elif choix == "4":
        print("Au revoir")
        break

    else:
        print("Choix invalide")


# Cas 3:
def saisir_liste():
    liste = []
    n = int(input("Combien de nombres ? "))
    for i in range(n):
        nombre = float(input(f"Nombre {i+1} : "))
        liste.append(nombre)
    return liste


def minimum(liste):
    min_val = liste[0]
    for x in liste:
        if x < min_val:
            min_val = x
    return min_val


def maximum(liste):
    max_val = liste[0]
    for x in liste:
        if x > max_val:
            max_val = x
    return max_val


def moyenne(liste):
    return sum(liste) / len(liste)


liste = saisir_liste()
print("Minimum :", minimum(liste))
print("Maximum :", maximum(liste))
print("Moyenne :", moyenne(liste))