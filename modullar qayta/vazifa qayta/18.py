import math

try:
    son = float(input("Son kiriting: "))
    if son < 0:
        raise ValueError("Manfiy sonning ildizi yo'q!")
    print("Kvadrat ildiz:", math.sqrt(son))
except ValueError as xato:
    print("Xato:", xato)
