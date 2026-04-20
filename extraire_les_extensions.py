import os 

os.system("cls")
'''
V1 - listes
fichiers = ("notepad.exe", "mon.fichier.perso.doc", "notes.TXT", "vacances.jpeg", "planning", "data.dat")

definition_extensions = (("doc", "Document Word"),
                        ("exe", "Executable"),
                        ("txt", "Document Texte"),
                        ("jpeg", "Image JPEG"))

extensions = [definition[0] for definition in definition_extensions]

for fichier in fichiers:
    fichier_split = fichier.split(".")
    # si nous avons un seul élément dans la liste obtenue après split, cela veut dire qu'il n'y a pas d'extension
    if len(fichier_split) <=1:
        print(f"{fichier} (Aucune extension)")

    # vérifier si le dernier élément de la liste obtenue après split est présente dans la liste des extensions
    elif fichier_split[-1].lower() in extensions:
        # récupérer l'index de l'extension
        index_extension = extensions.index(fichier_split[-1].lower())
        # pour pouvoir afficher la description de l'extension 
        print(f"{fichier} ({definition_extensions[index_extension][1]})")
    else:
        print(f"{fichier} (Extension non connue)")

'''


'''
V2 - dictionnaire
'''
fichiers = ("notepad.exe", "mon.fichier.perso.doc", "notes.TXT", "vacances.jpeg", "planning", "data.dat")

definition_extensions_dict = {"doc": "Document Word",
                        "exe": "Executable",
                        "txt": "Document Texte",
                        "jpeg": "Image JPEG"}

for fichier in fichiers:
    parties = fichier.split(".")

    if len(parties) <= 1:
        print(f"{fichier} (Aucune extension)")
    else:
        extension = definition_extensions_dict.get(parties[-1], "Aucune extension connue")
        print(f"{fichier} ({extension})")                   
