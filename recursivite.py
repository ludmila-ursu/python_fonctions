"""def a(n, limit):
    if n > limit:
        return
    print("n:", n)
    a(n+1, limit)


a(2, 500)
"""

def choix_utilisateur(min, max):
    reponse_str = input(f"Choisissez un nombre entre {min} et {max}:")
    try: 
        reponse_int = int(reponse_str)
    except ValueError:
        print("ERREUR: Le nombre n'est pas valide")
        return choix_utilisateur(min, max)
    
    if not min < reponse_int < max:
        print(f"Le nombre doit être entre {min} et {max}")
        return choix_utilisateur(min, max)
    return reponse_int


choix = choix_utilisateur(1, 4)
print(f"Le nombre choisi est {choix}")
