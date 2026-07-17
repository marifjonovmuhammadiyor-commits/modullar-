try:
    parol = input("Parol kiriting: ")
    if len(parol) < 6:
        raise ValueError("Parol juda qisqa!")
    print("Parol qabul qilindi.")
except ValueError as xato:
    print("Xato:", xato)
