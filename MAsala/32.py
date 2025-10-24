sozlar = []
kiritish = int(input("nechta soz kiritasiz: "))

for i in range(kiritish):
    soz = input(f"{i + 1} sozni kiriting: ")
    sozlar.append(soz)

kop_sozlar =[]

for soz in sozlar:
    if len(soz) > 5:
        kop_sozlar.append(soz)

print("uzunligi 5 tadan kop sozlar: ",kop_sozlar)        


    
