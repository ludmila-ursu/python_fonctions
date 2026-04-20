import os
os.system('cls')

'''
Exercice 1 - Facile
Voici une fonction normale. Réécris chaque appel à sorted() 
en remplaçant la callback par un lambda directement, 
sans définir de fonction séparée.
def par_age(p):
    return p["age"]

def par_nom(p):
    return p["nom"]

personnes = [
    {"nom": "Alice", "age": 30},
    {"nom": "Bob",   "age": 25},
    {"nom": "Clara", "age": 35}
]

print(sorted(personnes, key=par_age))
print(sorted(personnes, key=par_nom))
'''
'''personnes = [
    {"nom": "Alice", "age": 30},
    {"nom": "Clara", "age": 35},
    {"nom": "Bob",   "age": 25}
]

print(sorted(personnes, key=lambda p : p["age"]))
print(sorted(personnes, key=lambda p: p["nom"]))
'''

'''
Exercice 3 - Facile
Trie cette liste de produits par prix croissant, puis par prix décroissant, 
sans modifier la liste originale. 
Vérifie avec id() ou is que la liste originale n'a pas changé.
produits = [
    {"nom": "clavier", "prix": 49.99},
    {"nom": "souris",  "prix": 29.99},
    {"nom": "écran",   "prix": 299.99},
    {"nom": "webcam",  "prix": 79.99}
]
'''
'''
produits = [
    {"nom": "clavier", "prix": 49.99},
    {"nom": "souris",  "prix": 29.99},
    {"nom": "écran",   "prix": 299.99},
    {"nom": "webcam",  "prix": 79.99}
]

produits_new = produits[:]
print(f"Liste initiale: {produits}, id: {id(produits)}\n")
print(f"Nouvelle liste: {produits_new}, id: {id(produits_new)}\n")
print(f"La liste initiale pointe vers le même objet en mémoire: {produits is produits_new}\n")

produits_asc = sorted(produits_new, key = lambda prd : prd["prix"])
print(f"Liste triée par prix croissant: {produits_asc}\n")
#produits_desc = sorted(produits_new, reverse=True, key = lambda prd :prd["prix"])
produits_new.sort(reverse=True, key = lambda prd :prd["prix"])
print(f"Liste triée par prix décroissant: {produits_new}\n")
'''

'''
Exercice 4 - Intermédiaire
Trie cette liste d'élèves d'abord par note décroissante, 
et en cas d'égalité de note, par nom alphabétique. 
Fais-le en une seule ligne avec sorted() et un lambda.
eleves = [
    {"nom": "Marc",  "note": 14},
    {"nom": "Alice", "note": 17},
    {"nom": "Bob",   "note": 14},
    {"nom": "Clara", "note": 19},
    {"nom": "Anna",  "note": 17}
]
'''
'''eleves = [
    {"nom": "Marc",  "note": 14},
    {"nom": "Alice", "note": 17},
    {"nom": "Bob",   "note": 14},
    {"nom": "Clara", "note": 19},
    {"nom": "Anna",  "note": 17}
]

print(sorted(eleves, key = lambda eleve : (-eleve["note"], eleve["nom"])))
'''

'''
Exercice 5 - Avancé
Tu as des résultats de courses sous forme de listes. 
Trie-les par temps au tour (3ème élément), 
puis affiche uniquement les noms des pilotes dans cet ordre. 
Fais tout avec des lambdas, sans définir de fonction séparée.
courses = [
    ["Hamilton",  "Mercedes", 87.3],
    ["Verstappen","Red Bull",  86.1],
    ["Leclerc",  "Ferrari",   88.7],
    ["Norris",   "McLaren",   86.8],
    ["Alonso",   "Aston",     89.2]
]
'''

courses = [
    ["Hamilton",  "Mercedes", 87.3],
    ["Verstappen","Red Bull",  86.1],
    ["Leclerc",  "Ferrari",   88.7],
    ["Norris",   "McLaren",   86.8],
    ["Alonso",   "Aston",     89.2]
]

# version 1, sorted(l)
print(sorted(courses, key = lambda course : course[-1]))
print()

# version 2, sort()
courses.sort(key = lambda course : course[-1])
for course in courses:
    print(course[0])
