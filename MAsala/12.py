son = [12, 23, 34, 45, 5, 2, 37, 8, 98, 10]
qismi = son[1:10]
juft = []
for son in qismi:
    if son % 2 == 0:
        juft.append(son)

print("Juft sonlar: ",juft)