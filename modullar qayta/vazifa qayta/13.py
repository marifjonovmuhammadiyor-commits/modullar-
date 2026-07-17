while True:
    try:
        a = int(input("Birinchi sonni kiriting: "))
        b = int(input("Ikkinchi sonni kiriting: "))
        if b == 0:
            print("Nolga bo'lib bo'lmaydi!")
        else:
            print("Natija:", a / b)
        break
    except ValueError:
        print("Son kiriting!")
