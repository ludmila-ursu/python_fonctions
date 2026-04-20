import os 

nom = ["Jean", "Marie", "Michel", "Anne-Sophie"]
nom_slice = nom[:]

os.system("cls")
print(id(nom))       # ex: 2085432891584
print(id(nom_slice)) # ex: 2085432891648  ← différent !
print(id(nom) == id(nom_slice))  # False

print(nom is nom_slice)

