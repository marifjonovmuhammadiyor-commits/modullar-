import datetime

bugun = datetime.date.today()
hafta_kuni = bugun.strftime("%A")

if hafta_kuni == "Monday":
    print("Bugun dushanba, dam olish vaqti emas!")
elif hafta_kuni == "Saturday":
    print("Bugun shanba, dam oling!")
elif hafta_kuni == "Sunday":
    print("Bugun yakshanba, dam oling!")
else:
    print("Bugun ish kuni:", hafta_kuni)
