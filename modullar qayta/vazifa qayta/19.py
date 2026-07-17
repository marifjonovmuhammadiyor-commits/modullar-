try:
    yosh = int(input("Yoshingizni kiriting: "))
    if yosh < 0 or yosh > 120:
        raise ValueError("Noto'g'ri yosh kiritildi!")
    print("Yosh qabul qilindi:", yosh)
except ValueError as xato:
    print("Xato:", xato)
finally:
    print("Tekshiruv tugadi")
