'''noms = []

while True:
    nom = input("Quel est votre nom ? ")
    if nom == "":
        break
    noms.append(nom)


print(noms)'''

'''
nom_chauffeur = ["Patrick", "Paul", "Marc", "Jean", "Pierre", "Marie", "Maxime"]
distance_chauffeur_km = [1.5, 2.2, 0.4, 0.9, 7.1, 1.1, 0.6]

distance_min = distance_chauffeur_km[0]

index_min = 0
for i in range(len(distance_chauffeur_km)):
    if distance_chauffeur_km[i] < distance_min:
        distance_min = distance_chauffeur_km[i]
        index_min = i

print("Distance minimale:",  distance_min, "chauffeur:", nom_chauffeur[index_min])
'''

nom_et_distance_chauffeur = [("Patrick", 1.5), ("Paul", 2.2), ("Marc", 0.4), ("Jean", 0.9), ("Pierre", 7.1),
                             ("Marie", 1.1), ("Maxime", 0.6)]
nom_et_distance_min = nom_et_distance_chauffeur[0]

for nom_et_distance in nom_et_distance_chauffeur:
    if nom_et_distance[1] < nom_et_distance_min[1]:
        nom_et_distance_min = nom_et_distance

print(nom_et_distance_min)



