def recuperer_et_afficher_infos_personne(nb):
    nom = input(f"Nom de la personne {nb}:")
    age = input(f"Age de la personne {nb}:")
    print("La personne", nb, "est", nom, "son age est", age, "ans")
    print("Le nom comporte", len(nom), "characteres")
    print()



recuperer_et_afficher_infos_personne(1)
recuperer_et_afficher_infos_personne(2)
recuperer_et_afficher_infos_personne(3)



""" nom = "nom"
age = "age"
nom_custom = nom + str(nb)
nom_custom_str = input(f"Nom de la personne {nb}:")
age_custom = age + str(nb)

print(f"La personne {nb} est ", nom_custom_str, "son age est", )
age_"""