import os
import random
os.system("cls")

def generate_random_list(n, min, max):
    random_list = []
    for i in range(0, n):
        random_list.append(random.randint(min, max))
    return random_list


def selection_sort(list):
    for unsorted_index in range(0, len(list)-1):
        min_value = list[unsorted_index]
        min_index = unsorted_index
        for i in range(unsorted_index+1, len(list)):
            if list[i] < min_value:
                min_value = list[i] # 2
                min_index = i    # 3
        list[min_index] = list[unsorted_index]
        list[unsorted_index] = min_value


l = generate_random_list(3, 1, 10)
print(l)
selection_sort(l)
print(l)