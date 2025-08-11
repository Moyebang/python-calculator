# Définition des fonctions pour les opérations
def addition(x, y):
    """Effectue une addition."""
    return x + y

def soustraction(x, y):
    """Effectue une soustraction."""
    return x - y

def multiplication(x, y):
    """Effectue une multiplication."""
    return x * y

def division(x, y):
    """Effectue une division, gère le cas de la division par zéro."""
    if y == 0:
        return "Erreur ! Division par zéro."
    else:
        return x / y

# Fonction principale pour l'interface utilisateur
def calculatrice():
    """Lance la calculatrice et gère les entrées de l'utilisateur."""
    print("Sélectionnez l'opération.")
    print("1. Addition")
    print("2. Soustraction")
    print("3. Multiplication")
    print("4. Division")

    while True:
        # Demande à l'utilisateur de choisir une opération
        choix = input("Entrez votre choix (1/2/3/4) : ")

        # Vérifie si le choix est valide
        if choix in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Entrez le premier nombre : "))
                num2 = float(input("Entrez le deuxième nombre : "))
            except ValueError:
                print("Entrée invalide. Veuillez entrer un nombre.")
                continue

            if choix == '1':
                print(f"{num1} + {num2} = {addition(num1, num2)}")
            elif choix == '2':
                print(f"{num1} - {num2} = {soustraction(num1, num2)}")
            elif choix == '3':
                print(f"{num1} * {num2} = {multiplication(num1, num2)}")
            elif choix == '4':
                resultat = division(num1, num2)
                print(f"{num1} / {num2} = {resultat}")
        else:
            print("Choix invalide. Veuillez choisir parmi 1, 2, 3 ou 4.")

        # Demande si l'utilisateur veut continuer
        continuer = input("Voulez-vous faire un autre calcul ? (oui/non) : ")
        if continuer.lower() != 'oui':
            break

# Exécution de la calculatrice
if __name__ == "__main__":
    calculatrice()