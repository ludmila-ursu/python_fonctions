import os

def lancer_questionnaire(questionnaire):
    score = 0
    for question in questionnaire:
        bonne_reponse = poser_question(question)
        if bonne_reponse:
            score += 1
    print("Score final:", score, "/", len(questionnaire))

def demander_reponse_numerique_user(min, max):
    while True:
        choix_user_str = input(f"Votre réponse (entre {min} et {max}): ")
        try:
            choix_user_int = int(choix_user_str)
            if min <= choix_user_int <= max:
                return choix_user_int
            print(f"Veuillez saisir un nombre entre {min} et {max}")
        except ValueError:
            print("Veuillez saisir un nombre valide")
       

def poser_question(question):
    texte_question = question[0]
    choix = question[1]
    bonne_reponse = question[2]
    print(f"Question: {texte_question}")
    for i in range(len(choix)):
        print(f"{i+1}. {choix[i]}")
    print()
    choix_user_int = demander_reponse_numerique_user(1, len(choix))
    user_repondu_correctement = False
    if bonne_reponse.lower() == choix[choix_user_int-1].lower():
        print("Bonne réponse\n")
        user_repondu_correctement = True
    else:
        print("Mauvaise réponse\n")
    return user_repondu_correctement

os.system('cls')

questionnaire = (
    ("Quelle est la capitale de la France ?", ( "Marseille", "Nice", "Paris", "Nantes"), "Paris"),
    ("Quelle est la capitale de l'Italie ?", ("Venise", "Rome", "Florence", "Madrid"), "Rome"),
    ("Quelle est la capitale de la Pologne ?", ("Krakow", "Poznan", "Varsovie", "Katowice"), "Varsovie"),
    ("Quelle est la capitale des Etats Unis ?", ("Chicago", "Los Angeles", "New York", "Washington DC"), "Washington DC")
)

lancer_questionnaire(questionnaire)


