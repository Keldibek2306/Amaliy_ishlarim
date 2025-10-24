def number_phone(number):
    return number.isdigit() and len(number) == 9

number = input("Telefon raqamingizni kiriting (faqat 9 ta raqam): ")
result = number_phone(number)

if result:
    print("✅ Togri raqam")
else:
    print("❌ Notogri raqam")
