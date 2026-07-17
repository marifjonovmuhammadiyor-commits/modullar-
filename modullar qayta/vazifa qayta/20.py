import random

son = random.randint(1, 100)
print("Kompyuter 1 dan 100 gacha son o'yladi. Topishga harakat qiling!")

urinish = 0
while urinish < 5:
    try:
        taxmin = int(input(f"{urinish+1}-urinish: "))
        urinish += 1
        if taxmin == son:
            print(f"Tabriklaymiz! {urinish} ta urinishda topdingiz!")
            break
        elif taxmin > son:
            print("Kichikroq!")
        else:
            print("Kattaroq!")
    except ValueError:
        print("Iltimos, son kiriting!")
else:
    print(f"Imkoniyat tugadi. Son {son} edi.")
