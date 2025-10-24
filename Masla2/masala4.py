def get_grade(score):
    if 90 <= score <= 100:
        return "A"
    if 80 <= score <= 89:
        return "B"
    if 70 <= score <= 79:
        return "C"
    if 60 <= score <= 69:
        return "F" 
        
bal = int(input(" balni kiriting: "))
natija = get_grade(bal)
print(natija)                   
        