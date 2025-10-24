soz = []

for i in range(3):
    vaqtincha = input("Soz kiriting: ").lower()
    soz.append(vaqtincha)

palindromlar = []

for vaqtincha in soz:
    if vaqtincha == vaqtincha[::-1]:
        palindromlar.append(vaqtincha)

print("palindrom sozlar",palindromlar)

