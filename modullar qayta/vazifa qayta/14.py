sonlar = [10, 20, 30, 40, 50]

try:
    indeks = int(input("Indeks kiriting: "))
    print("Natija:", sonlar[indeks])
except IndexError:
    print("Bunday indeks yo'q!")
except ValueError:
    print("Son kiriting!")
