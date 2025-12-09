##2-modul
##1-masala
# def faktorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * faktorial(n - 1)
#
# son = int(input("Son kiriting: "))
# print(f"{son}! = {faktorial(son)}")


##2-masala
# def juft_yigindi(sonlar):
#     juftlar = filter(lambda x: x % 2 == 0, sonlar)
#     return sum(juftlar)
#
# print(juft_yigindi([1, 2, 3, 4, 6]))  # Natija: 12
# def juft_yigindi(sonlar):
#     juftlar = filter(lambda x: x % 2 == 0, sonlar)
#     return sum(juftlar)
#
# matn = input("Sonlar ro'yxatini kiriting (masalan: 1 2 3 4 6): ")
#
# sonlar = list(map(int, matn.split()))
#
# print(f"Juft sonlar yig'indisi: {juft_yigindi(sonlar)}")

##3-masala
# def unlilar_soni(matn):
#     if not matn:
#         return 0
#     return (matn[0] in "aeiou") + unlilar_soni(matn[1:])
#
# matn = input("Matn kiriting: ")
# print("Unli harflar soni:", unlilar_soni(matn))


##4-masala
# def daraja(a, n):
#     if n == 0:
#         return 1
#     return a * daraja(a, n - 1)
#
# a = int(input("Sonni kiriting: "))
# n = int(input("Darajani kiriting: "))
#
# print("Natija:", daraja(a, n))

##5
# def eng_katta(lst):
#     if len(lst) == 1:
#         return lst[0]
#
#     max_qolgan = eng_katta(lst[1:])
#
#     return lst[0] if lst[0] > max_qolgan else max_qolgan
#
# print(eng_katta([4, 2, 9, 1]))

##6
# def katta_harf(matn):
#     sozlar = matn.split()
#     yangi = []
#
#     for s in sozlar:
#         yangi.append(s[0].upper() + s[1:])
#
#     return " ".join(yangi)
#
# matn = input("Matn kiriting: ")
# print("Natija:", katta_harf(matn))

##7
# def fibonachchi(n):
#     if n == 0:
#         return 0
#     elif n == 1:
#         return 1
#     else:
#         return fibonachchi(n-1) + fibonachchi(n-2)
#
# natija = fibonachchi(6)


