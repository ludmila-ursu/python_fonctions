"""def afficher_table(n, operateur_str, operation_cbk):
    for i in range(1, 10):
        print(i, operateur_str, n, "=", operation_cbk(i, n))


def mult_callback(a, b):
    return a * b


def add_callback(a, b):
    return a + b

afficher_table(2, "x", mult_callback)
print()
afficher_table(2, "+", add_callback)"""


'''
Exercice 1 - Facile
Crée une fonction calculer(a, b, operation_cbk) qui prend deux nombres et une callback, 
puis retourne le résultat de la callback appliquée sur ces deux nombres.

Teste-la avec une callback soustraction et une callback puissance (a à la puissance b).
'''

'''
def calculer(a, b, operation_cbk):
    return operation_cbk(a, b)


def soustraction_cbk(a, b):
    return a - b


def puissance_cbk(a, b):
    return pow(a, b)


res_soustraction = calculer(12, 3, soustraction_cbk)
print(res_soustraction)
res_puissance = calculer(2, 4, puissance_cbk)
print(res_puissance)
'''


'''
Exercice 2 - Facile
Crée une fonction filtrer(liste, condition_cbk) qui retourne une nouvelle liste 
ne contenant que les éléments pour lesquels la callback renvoie True.

Teste avec :
une callback est_pair
une callback est_positif

nombres = [3, -1, 8, 0, -4, 7, 12]
'''

'''
def filtrer(liste, operation_cbk):
    nouvelle_liste = []
    for element in liste:
        if operation_cbk(element):
            nouvelle_liste.append(element)
    return nouvelle_liste


def est_pair(nombre):
    return nombre%2==0


def est_positif(nombre):
    return nombre>0

nombres = [3, -1, 8, 0, -4, 7, 12]

liste_filtree_nb_pair = filtrer(nombres, est_pair)
print("Liste avec des nombres pairs:", liste_filtree_nb_pair)

liste_filtree_nb_pos = filtrer(nombres, est_positif)
print("Liste avec des nombres positifs:", liste_filtree_nb_pos)
'''


'''
Exercice 3 - intermédiaire

Crée une fonction transformer(liste, transformation_cbk) qui retourne une nouvelle liste 
où chaque élément a été modifié par la callback.

Teste avec :
une callback qui met en majuscules
une callback qui ajoute " !" à chaque mot
mots = ["bonjour", "monde", "python"]
'''

'''
def transformer(liste, transformation_cbk):
    return [transformation_cbk(element) for element in liste]
    # nouvelle_liste = []
    # for element in liste:
    #     nouvelle_liste.append(transformation_cbk(element))
    # return nouvelle_liste


def transf_majuscule(mot):
    return mot.upper()


def ajout_signe_exclamatif(mot):
    return mot + "!"

mots = ["bonjour", "monde", "python"]
print(transformer(mots, transf_majuscule))
print(transformer(mots, ajout_signe_exclamatif))'''


'''
Exercice 4 - Intermédiaire
Crée une fonction trier(liste, critere_cbk) qui trie une liste de dictionnaires 
selon un critère fourni par la callback.

Teste en triant cette liste par âge, puis par nom.
personnes = [
  {"nom": "Alice", "age": 30},
  {"nom": "Clara",   "age": 25},
  {"nom": "Bob", "age": 35}
]
'''

'''
def trier(liste, critere_cbk):
    new_liste = liste.copy()
    new_liste.sort(key = critere_cbk)
    return new_liste


# ma callback ne trie pas, elle retourne 
# juste le critère sur la base duquel le tri sera ensuite fait par sort()
# exemple: Alice, Bob, Clara
def critere_de_tri_par_age(liste): 
    return liste["age"]   


# ma callback ne trie pas, elle retourne 
# juste le critère sur la base duquel le tri sera ensuite fait par sort()
# exemple: 30, 25, 35
def critere_de_tri_par_nom(liste):
    return liste["nom"]


personnes = [
  {"nom": "Alice", "age": 30},
  {"nom": "Clara",   "age": 25},
  {"nom": "Bob", "age": 35}
]

print(personnes)
liste_triee_par_nom = trier(personnes, critere_de_tri_par_nom)
print(liste_triee_par_nom)
liste_triee_par_age = trier(personnes, critere_de_tri_par_age)
print(liste_triee_par_age)
print(personnes)
'''

'''
Exercice 5 - Avancé
Crée une fonction pipeline(valeur, *etapes_cbk) 
qui prend une valeur de départ et une série de callbacks, 
et applique chaque callback en chaîne — le résultat de l'une devient l'entrée de la suivante.
def doubler(x):   return x * 2
def ajouter_10(x): return x + 10
def mettre_au_carre(x): return x ** 2

resultat = pipeline(3, doubler, ajouter_10, mettre_au_carre)
print(resultat)  # ((3 * 2) + 10) ** 2  =  256
'''

def pipeline(valeur, *etapes_cbk):
    for element in etapes_cbk:
        valeur = element(valeur)
    return valeur

def doubler(valeur):
    return valeur * 2


def ajouter_10(valeur):
    return valeur +10


def mettre_au_carre(valeur):
    return pow(valeur, 2)

resultat = pipeline(3, doubler, ajouter_10, mettre_au_carre)
print(resultat)  # ((3 * 2) + 10) ** 2  =  256


a = print("toto")
print("a", a)