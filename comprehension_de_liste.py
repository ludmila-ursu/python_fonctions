import os 
os.system("cls")
'''noms = ["Jean", "Marie", "Michel", "Aurore"]

noms_lenght = [len(nom) for nom in noms]
print(noms_lenght)

noms_with_e = [nom for nom in noms if "A" in nom]
print(noms_with_e)

noms_with_i = [nom if "i" in nom else 0 for nom in noms if "A" in nom]
print(noms_with_i)
'''

def element_dans_liste(e, l):
    return any([e.lower() == nom.lower() for nom in l])
   
noms = ["Jean", "Sophie", "Martin", "Christophe", "Zoe", "Martin"]

if element_dans_liste("jeAN", noms):
    print("Jean est là")
else:
    print("Jean n'est pas là")