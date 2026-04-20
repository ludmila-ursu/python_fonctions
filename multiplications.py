def afficher_table_multiplication(n, min=1, max=10):
    for i in range (min, max):
        res = i * n 
        print(f"{i} x {n} = {res}")

min = 1
try:
    max = int(input("Insérez le max (>= 1): "))
except ValueError:
    print("ERROR: la valeur est incorrecte")
    exit()

n = int(input("Insérez le n: "))

afficher_table_multiplication(n, min, max)

