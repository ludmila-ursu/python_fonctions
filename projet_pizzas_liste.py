import os

def tri_personnalise(e):
    return len(e)  


def ajouter_pizza_utilisateur(collection):
    pizza = input("Pizza à ajouter: ")
    if len(pizza) != 0:
        if pizza.lower() in collection:
            print("ERREUR: cette pizza existe déjà")
        else:
            collection.append(pizza)

def afficher(collection, nb_pizza_a_afficher = -1):
    nb_pizzas = len(collection)
    if nb_pizzas == 0:
        print(f"-------------AUCUNE PIZZA--------------")    
        return
    print(f"-------------LISTE DES PIZZAS ({nb_pizzas})--------------")    
    collection.sort(reverse=True, key=tri_personnalise)
    if nb_pizza_a_afficher != -1:
        for item in collection[0:nb_pizza_a_afficher]:
            print(item)
    else:
        for item in collection:
            print(item)
        print()
        print(f"Première pizza: {collection[0]}")
        print(f"Dernière pizza: {collection[-1]}")

        
os.system('cls')

pizzas = ["4 fromages", "végétarienne", "hawai", "calzone"]
vide = ()

ajouter_pizza_utilisateur(pizzas)
afficher(pizzas, 4)
print()
print(pizzas)
