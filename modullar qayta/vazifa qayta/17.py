sonlar = []
while len(sonlar) < 3:
    try:
        son = int(input(f"{len(sonlar)+1}-sonni kiriting: "))
        sonlar.append(son)
    except ValueError:
        print("Xato, son kiriting!")
print("Ro'yxat:", sonlar)
