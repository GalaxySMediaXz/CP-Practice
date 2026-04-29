Ramens = {"S": (60,80), "M": (80,100), "L":(100,120)}
Toppings = {"P": 15, "E": 10}

Ramen, RamenType = input().split()
Topping = input().split()

Price = 0

Price += Ramens[Ramen][0 if RamenType == "R" else 1]

if len(Topping) > 1:
    Price += (Toppings[Topping[0]] * int(Topping[1]))

print(Price)