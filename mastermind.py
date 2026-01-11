import random

# Configuration des couleurs disponibles
COULEURS_DISPONIBLES = ['rouge', 'bleu', 'jaune', 'vert', 'violet', 'orange', 'rose', 'cyan']

def valider_proposition(proposition, couleurs_possibles):
    """
    Vérifie si la proposition est valide
    """
    if len(proposition) != len(set(proposition)):
        return False
    
    for couleur in proposition:
        if couleur not in couleurs_possibles:
            return False
    return True


def comparer_combinaisons(proposition, code_secret):
    """
    Compare la proposition avec le code secret
    Retourne True si identique, False sinon
    """
    return proposition == code_secret


def calculer_indices(proposition, code_secret):
    """
    Calcule le nombre de couleurs bien placées et mal placées
    """
    bien_places = 0
    mal_places = 0
    
    # Copie pour éviter de modifier les listes originales
    code_temp = code_secret.copy()
    prop_temp = proposition.copy()
    
    # Compte les bien placés
    i = len(prop_temp) - 1
    while i >= 0:
        if prop_temp[i] == code_temp[i]:
            bien_places += 1
            code_temp.pop(i)
            prop_temp.pop(i)
        i -= 1
    
    # Compte les mal placés
    for couleur in prop_temp:
        if couleur in code_temp:
            mal_places += 1
            code_temp.remove(couleur)
    
    return bien_places, mal_places


def generer_code_secret(longueur, nombre_couleurs, doublons=False):
    """
    Génère un code secret aléatoire
    """
    couleurs = COULEURS_DISPONIBLES[:nombre_couleurs]
    code = []
    
    if doublons:
        for _ in range(longueur):
            code.append(random.choice(couleurs))
    else:
        code = random.sample(couleurs, longueur)
    
    return code


def afficher_tentative(numero, proposition, bien_places, mal_places):
    """
    Affiche une tentative avec son résultat
    """
    print(f"\nTentative #{numero}: {proposition}")
    print(f"Résultat: {bien_places} bien placé(s), {mal_places} mal placé(s)")


def jouer_partie(longueur_code=4, nb_couleurs=8, nb_essais_max=12, doublons=False):
    """
    Fonction principale qui gère une partie complète
    """
    print("\n" + "="*50)
    print("MASTERMIND")
    print("="*50)
    
    couleurs_jeu = COULEURS_DISPONIBLES[:nb_couleurs]
    print(f"\nCouleurs disponibles: {', '.join(couleurs_jeu)}")
    print(f"Longueur du code: {longueur_code}")
    print(f"Nombre d'essais: {nb_essais_max}")
    print(f"Doublons autorisés: {'Oui' if doublons else 'Non'}")
    
    code_secret = generer_code_secret(longueur_code, nb_couleurs, doublons)
    tentatives = 0
    gagne = False
    
    print("\nLa partie commence !")
    
    while tentatives < nb_essais_max and not gagne:
        tentatives += 1
        print(f"\n--- Essai {tentatives}/{nb_essais_max} ---")
        
        # Saisie de la proposition
        proposition_valide = False
        while not proposition_valide:
            entree = input(f"Entrez {longueur_code} couleurs séparées par des espaces: ").lower().strip()
            proposition = entree.split()
            
            if len(proposition) != longueur_code:
                print(f"Erreur: vous devez proposer exactement {longueur_code} couleurs")
                continue
            
            if not valider_proposition(proposition, couleurs_jeu):
                print(f"Erreur: utilisez uniquement ces couleurs: {', '.join(couleurs_jeu)}")
                if not doublons:
                    print("Et pas de doublons !")
                continue
            
            proposition_valide = True
        
        # Vérification
        if comparer_combinaisons(proposition, code_secret):
            gagne = True
            print(f"\n🎉 BRAVO ! Vous avez trouvé en {tentatives} essai(s) !")
            print(f"Le code était: {code_secret}")
        else:
            bien_places, mal_places = calculer_indices(proposition, code_secret)
            afficher_tentative(tentatives, proposition, bien_places, mal_places)
    
    if not gagne:
        print(f"\n😞 Perdu ! Le code secret était: {code_secret}")
    
    return gagne


def menu_principal():
    """
    Menu pour choisir le niveau de difficulté
    """
    print("\n" + "="*50)
    print("BIENVENUE DANS MASTERMIND !")
    print("="*50)
    print("\nChoisissez votre niveau:")
    print("1. Facile (2 couleurs, 4 choix, 12 essais)")
    print("2. Moyen (4 couleurs, 8 choix, 12 essais)")
    print("3. Difficile (4 couleurs, 8 choix, 10 essais, avec doublons)")
    print("4. Quitter")
    
    choix = input("\nVotre choix (1-4): ").strip()
    
    if choix == '1':
        jouer_partie(2, 4, 12, False)
    elif choix == '2':
        jouer_partie(4, 8, 12, False)
    elif choix == '3':
        jouer_partie(4, 8, 10, True)
    elif choix == '4':
        print("Au revoir !")
        return False
    else:
        print("Choix invalide")
    
    return True


# Point d'entrée du programme
if __name__ == "__main__":
    continuer = True
    while continuer:
        continuer = menu_principal()
        if continuer:
            rejouer = input("\nVoulez-vous rejouer? (o/n): ").lower().strip()
            if rejouer != 'o':
                print("Merci d'avoir joué !")
                continuer = False