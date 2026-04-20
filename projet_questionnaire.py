def poser_question(question:str, r1:str, r2:str, r3:str, r4:str, choix_bonne_question:str):
    global score
    print(f"Question: {question}")
    print(f"a) {r1}")
    print(f"b) {r2}")
    print(f"c) {r3}")
    print(f"d) {r4}")
    print()
    choix_user = input("Votre réponse: ")
    if choix_bonne_question == choix_user:
        print("Bonne réponse")
        score += 1
    else:
        print("Mauvaise réponse")

score = 0
poser_question("Quelle est la capitale de la France ?", "Marseille", "Nice", "Paris", "Nantes", "c")
poser_question("Quelle est la capitale de l'Italie ?", "Venise", "Rome", "Florence", "Madrid", "b")
poser_question("Quelle est la capitale de la Pologne ?", "Krakow", "Poznan", "Varsovie", "Katowice", "c")
poser_question("Quelle est la capitale des Etats Unis ?", "Chicago", "Los Angeles", "New York", "Washington DC", "d")

print("Score final:", score)