import os
os.system('cls')
noms = ["Jean", "Sophie", "Martin", "Christophe", "Zoe", "Martin"]

# V1. for/len
'''nb_total_caracteres = 0
for nom in noms:
    nb_total_caracteres += len(nom)

print(nb_total_caracteres)'''

# V2. complétion de liste + sum
# print(sum([len(nom) for nom in noms]))

# V3. join , len
noms_joined = "".join(noms) 
print("Nombre total de caractères:", len(noms_joined))
