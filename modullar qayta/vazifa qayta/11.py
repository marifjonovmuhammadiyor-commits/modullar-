import random

son = random.randint(1, 100)
print("Kompyuter 1 dan 100 gacha son o'yladi. Topishga harakat qiling!")

for urinish in range(1, 6):
    taxmin = int(input(f"{urinish}-urinish: "))
    if taxmin == son:
        print(f"Tabriklaymiz! {urinish} ta urinishda topdingiz!")
        break
    elif taxmin > son:
        print("Kichikroq!")
    else:
        print("Kattaroq!")
else:
    print(f"Imkoniyat tugadi. Son {son} edi.")
