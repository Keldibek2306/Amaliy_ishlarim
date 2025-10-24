def check_guess(secret, guess):
    if secret == guess:
        return "Topdingiz"
    else:
        return "topolmadingiz"    


print(" sonni toping 1 dan toqizgacha son!")
secret = 9

guess = int(input("son kiriting"))

natija = check_guess(secret, guess)
print(natija)
