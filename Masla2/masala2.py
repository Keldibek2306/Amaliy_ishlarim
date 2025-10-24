def to_calculate(hepi_boizdey,current_year):
    result = current_year - hepi_boizdey
    return result

hepi_boizdey = int(input("Tugilgan yilingizni kiriting: "))
current_year = int(input("Joriy yilni kiriting: "))


print(to_calculate(hepi_boizdey,current_year))