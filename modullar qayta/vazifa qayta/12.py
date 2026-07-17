while True:
    try:
        son = int(input("Son kiriting: "))
        print("Siz kiritgan son:", son)
        break
    except ValueError:
        print("Iltimos, son kiriting!")
