import os

os.system("cls")

def reverse_string(chaine):
    # chaine_inversee_liste = []
    # index = 0
    # for i in range(len(chaine)):
    #     index -= 1
    #     chaine_inversee_liste.append(chaine[index])
    # chaine_inversee_str = "".join(chaine_inversee_liste)
    # print(chaine_inversee_str)
    print(chaine[::-1])


def get_min_and_max_words(phrase):
    mots = phrase.split(" ")
    # index_min = 0
    # index_max = 0
    # for i in range(len(mots)):
    #     if len(mots[i]) < len(mots[index_min]):
    #         index_min = i
    #     if len(mots[i]) > len(mots[index_max]):
    #         index_max = i
    # print(f"mot le plus court: {mots[index_min]}")
    # print(f"mot le plus long: {mots[index_max]}")   
    minimum = str(min(mots, key=len))
    maximum = str(max(mots, key=len))
    return (minimum, maximum)


def get_min_and_max_words_sorted(phrase):
    phrase_list = phrase.split(" ")
    phrase_list.sort()
    print(get_min_and_max_words(" ".join(phrase_list)))

reverse_string("Bonjour toto")
minimum, maximum = get_min_and_max_words("Un sachant chasser sait chasser sans son chien")

get_min_and_max_words_sorted("Un sachant chasser sait chasser sans son chien")

