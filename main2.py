# 1.—————————————————————
# son = int(input("Son kiriting: "))

# if son % 2 == 0:
#     print("Juft son")
# else:
#     print("Toq son")

# if son > 0:
#     print("Musbat son")
# elif son < 0:
#     print("Manfiy son")
# else:
#     print("Nol")

# print("Kvadrati:", son ** 2)

# if son % 3 == 0:
#     print("3 ga bo'linadi")
# else:
#     print("3 ga bo'linmaydi")

# 2.——————————————————————
# son = int(input("Son kiriting: "))

# yigindi = 0

# print("Sonlar:")

# for i in range(1, son + 1):
#     print(i, end=" ")
#     yigindi += i'

# print("\nYig'indi:", yigindi)

# print("Juft sonlar:")

# for i in range(1, son + 1):
#     if i % 2 == 0:
#         print(i, end=" ")

# print("\nKo'paytirish jadvali:")

# for i in range(1, son + 1):
#     print(son, "x", i, "=", son * i)

# 3.——————————————————————-
# ismlar = []

# for i in range(5):
#     ism = input("Ism kiriting: ")
#     ismlar.append(ism)

# print("O'quvchilar:", ismlar)

# yangi_ism = input("Yangi ism kiriting: ")
# ismlar.append(yangi_ism)

# print("Yangi ro'yxat:", ismlar)

# ochirish = input("O'chiriladigan ismni kiriting: ")

# if ochirish in ismlar:
#     ismlar.remove(ochirish)
# else:
#     print("Bunday ism topilmadi")

# print("O'quvchilar soni:", len(ismlar))

# ismlar.sort()

# print("Saralangan ro'yxat:", ismlar)

# 4.————————————————————————-
# son1 = float(input("Birinchi sonni kiriting: "))
# son2 = float(input("Ikkinchi sonni kiriting: "))

# amal = input("Amalni kiriting (+, -, *, /): ")

# if amal == "+":
#     print("Natija:", son1 + son2)

# elif amal == "-":
#     print("Natija:", son1 - son2)

# elif amal == "*":
#     print("Natija:", son1 * son2)

# elif amal == "/":
#     if son2 != 0:
#         print("Natija:", son1 / son2)
#     else:
#         print("Nolga bo'lish mumkin emas!")

# else:
#     print("Noto'g'ri amal kiritildi!")

# 5.————————————————————-
ism = input("O'quvchi ismini kiriting: ")

matematika = int(input("Matematika bahosi: "))
ingliz_tili = int(input("Ingliz tili bahosi: "))
informatika = int(input("Informatika bahosi: "))

if 0 <= matematika <= 100 and 0 <= ingliz_tili <= 100 and 0 <= informatika <= 100:

    ortacha = (matematika + ingliz_tili + informatika) / 3

    print("\nO'quvchi:", ism)
    print("O'rtacha baho:", round(ortacha, 2))

    if ortacha >= 86:
        print("Natija: A'lo")

    elif ortacha >= 71:
        print("Natija: Yaxshi")

    elif ortacha >= 56:
        print("Natija: Qoniqarli")

    else:
        print("Natija: Qoniqarsiz")

else:
    print("Baho 0 dan 100 gacha bo'lishi kerak!")