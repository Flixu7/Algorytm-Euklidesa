#Algorytm Euklidesa iteracyjnie


def nwd(a, b):
    while a != 0:
        a, b = b, a % b

    return a

print(nwd(48, 18))  # wpisze 6
 