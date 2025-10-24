name = ["ali", "vali", "g'ani"]
son = ["23.04.2002", "23.12.2003", "23.16.2005"]

print(name)
print(son)
print()

for i in range(len(name)):
    name[i] += " "
    name[i] += son[i]

print(name)   