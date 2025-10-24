ismlar = []

while True:
    ism = input("Ism kiriting (toxtatish uchun 'ikkita' probel tashlang): ")
    if ism.lower() == '  ':
        break
    ismlar.append(ism)

print("Kiritilgan ismlar:", ismlar)
print("Ismlar soni:", len(ismlar))
