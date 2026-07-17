amount = int(input("Enter your amount: "))

if amount < 0:
    print("Ivvalid amount")
elif amount < 50:
    print("Gorib!😒")    
elif 50 <= amount <= 100:
    print("Your following budget you can get: ")
    items = ["Cha", "Ruti"]
    for item in items:
        print(item)
elif 101 <= amount <= 300:
    print("Your following budget you can get: ")
    items = ["Fuchka", "Chotpoti", "Meatbox"]
    for item in items:
        print(item)
elif 301 <= amount <= 500:
    print("Your following budget you can get: ")
    items = ["Burger", "Chicken Fry", "Rice Bowl"]
    for item in items:
        print(item)
elif 501 <= amount <= 700:
    print("Your following budget you can get: ")
    items = ["Kacchi", "Sushi", "Platter", "Ramen"]
    for item in items:
        print(item)
elif 701 <= amount <= 1000:
    print("Your following budget you can get: ")
    items = ["Steak", "Nihari", "Sea Food"]
    for item in items:
        print(item)
else:
    print("Rich Kid!🩻")

    
