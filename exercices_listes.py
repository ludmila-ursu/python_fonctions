import os
os.system("cls")
'''
Exercice 1 
À partir de cette liste, affiche : 
la température minimale, maximale, la moyenne, et si 0 est présent dans la liste. 
Sans boucle — uniquement avec les fonctions natives.
temperatures = [12, -3, 7, 0, 18, -1, 24, 9, 3, 15]
'''

'''
temperatures = [12, -3, 7, 0, 18, -1, 24, 9, 3, 15]
print(f"La température minimale est de {min(temperatures)} degrées")
print(f"La température maximale est de {max(temperatures)} degrées")
print(f"La température moyenne est de {round(sum(temperatures)/len(temperatures), 2)} degrées")
if 0 in temperatures:
    print("La température de 0 degrées a été enregistrée")
else:
    print("La température de 0 degrées n'a pas été enregistrée")
'''


'''
Exercice 2
Swapper sans variable intermédiaire
Voici une liste de scores mal ordonnés. 
Échange le 1er et le dernier élément, 
puis le 2ème et l'avant-dernier, en utilisant le swap pythonique (sans variable temporaire).
scores = [5, 12, 3, 98, 47, 66, 1]
'''
'''
scores = [5, 12, 3, 98, 47, 66, 1]
print("Liste initiale:", scores)
scores[0], scores[-1] = scores[-1], scores[0]
scores[1], scores[-2] = scores[-2], scores[1]
print("Liste finale:", scores)
'''

'''
Exercice 3:
Tu reçois une ligne de données séparées par des ;. 
Sépare-la en liste, mets chaque élément en majuscules, 
puis réassemble avec " | " comme séparateur.
ligne = "alice;paris;développeuse;python"
'''

'''
ligne = "alice;paris;développeuse;python"
mots = ligne.split(";")
mots_majuscule = [mot.upper() for mot in mots]
mots_avec_separateur = " | ".join(mots_majuscule)
print("Données formatées:", mots_avec_separateur)
'''

'''
Exercice 4:
À partir de ce texte, affiche le nombre total de mots, 
puis le nombre de mots uniques (sans doublons, insensible à la casse).
texte = "le chat mange le poisson le chat dort et le poisson nage"
'''
'''
texte = "le chat mange le poisson le chat dort et le poisson nage"
texte_minuscule = texte.lower()
mots = texte_minuscule.split()
print("Nombre total de mots:", len(mots))
mots_uniques = set(mots)
print("Nombre de mots uniques, insensible à la casse:", len(mots_uniques))'''

'''
Exercice 5
Valider une liste de codes:
Tu reçois une liste de codes. 
Vérifie : est-ce que tous les codes sont uniquement composés de chiffres ? 
Est-ce qu'au moins un code contient uniquement des chiffres ?
codes = ["1234", "AB12", "5678", "9000", "XYZ"]
'''

'''
codes = ["1234", "AB12", "5678", "9000", "XYZ"]

codes_all_digits = all(code.isdigit() for code in codes)
if codes_all_digits:
    print("Tous les codes sont uniquement composés de chiffres")
else:
    print("Certains codes ne sont pas composés uniquement de chiffres")

codes_digits_only = any(code.isdigit() for code in codes)
if codes_digits_only:
    print("Au moins un code contient uniquement des chiffres")
else:
    print("Aucun code ne contient uniquement des chiffres")

'''


'''
Exercice 6:
Trouve tous les prénoms qui apparaissent plus d'une fois dans la liste, 
et affiche leur première position. Sans utiliser de dictionnaire.
prenoms = ["Alice", "Bob", "Alice", "Clara", "Bob", "Alice", "David"]
'''
'''prenoms = ["Alice", "Bob", "Alice", "Clara", "Bob", "Alice", "David"]
# créer une nouvelle liste avec tous les prénoms qui apparaissent plus d'une fois dans la liste d'origine
prenoms_doublons = [p for p in prenoms if prenoms.count(p)>1]

# créer un set, pour ne garder qu'une seule apparition de chaque prénom en double dans la liste d'origine
prenoms_doublons_set = set(prenoms_doublons)

for p in prenoms_doublons_set:
    index = prenoms.index(p)
    print(f"Doublon: prénom {p}, situé à l'index {index}")
    '''


'''
Exercice 7
Associe chaque produit à son prix avec zip(), 
puis affiche uniquement les produits dont le prix est supérieur à 50€.
Utilise une liste en compréhension.
produits = ["stylo", "clavier", "cahier", "écran", "souris"]
prix     = [2.5, 79.99, 4.99, 249.99, 34.99]
'''

'''
produits = ["stylo", "clavier", "cahier", "écran", "souris"]
prix     = [2.5, 79.99, 4.99, 249.99, 34.99]

# associer les 2 listes ensemble
produit_et_prix = list(zip(produits, prix))

# créer une nouvelle liste pour les produits répondant au critère de prix spécifié
filtered_price = [(p, v) for p, v in produit_et_prix if v > 50]
print(filtered_price)
'''

'''
Exercice 8
Nettoyer et dédoublonner
Tu reçois une phrase avec des doublons et des mots contenant des chiffres. 
Supprime les doublons (insensible à la casse), retire les mots qui contiennent au moins un chiffre, 
et réassemble le résultat en une phrase propre.
phrase = "Le chat3 mange le POISSON et le chat dort poisson2 et mange"

'''

"""phrase = "Le chat3 mange le POISSON et le chat dort poisson2 et mange"
mots = phrase.split()

# filtrer les mots contenant un chiffre:
liste_alpha = []

for mot in mots:
    if mot.isalpha():
        liste_alpha.append(mot)

# supprimer les doublons 
mots_vus = []
for mot in liste_alpha:
    if mot not in mots_vus:
        mots_vus.append(mot)

# changer l'ordre des mots
mots_vus[1], mots_vus[5] = mots_vus[5], mots_vus[1] 
mots_vus[2], mots_vus[5] = mots_vus[5], mots_vus[2] 
mots_vus[3], mots_vus[5] = mots_vus[5], mots_vus[3] 
mots_vus[4], mots_vus[5] = mots_vus[5], mots_vus[4] 

# mettre en minuscule tous les mots
liste_finale = [mot.lower() for mot in mots_vus]

# transformer en chaine de caractères
phrase = ""
for mot in liste_finale:
    phrase += mot + " "
print(liste_finale)
print(phrase)"""

phrase = "Le chat3 mange le POISSON et le chat dort poisson2 et mange"
mots = phrase.split()

mot_alpha = ""
liste_alpha = []
for mot in mots:
    for i in range(len(mot)):
        if mot[i].isalpha():
            mot_alpha += mot[i]
    liste_alpha.append(mot_alpha)
    mot_alpha = ""

mot_capitalize_list = [mot for mot in liste_alpha if mot.istitle()]
mot_capitalize_str = " ".join(mot_capitalize_list)


mots_vus = []
for mot in liste_alpha:
    if mot.lower() not in mots_vus and mot != mot_capitalize_str:
        mots_vus.append(mot.lower())

mot_capitalize_list.extend(mots_vus)

phrase_finale = " ".join(mot_capitalize_list)
print(phrase_finale)  # "Le chat mange poisson et dort"

