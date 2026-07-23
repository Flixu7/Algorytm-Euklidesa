def nwd(a, b):
    if a == 0:
        return b
    return nwd(b % a, a)

licznik = 0
a, b = 135, 17
print("NWD is", nwd(a, b))
print(f"powtorzenie: {licznik}")

