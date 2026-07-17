import datetime

t_yil = int(input("Tug'ilgan yilingizni kiriting: "))
bugun = datetime.date.today()
yosh = bugun.year - t_yil
print("Siz", yosh, "yoshdasiz.")
