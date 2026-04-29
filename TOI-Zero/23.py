temp = int(input(""))
unit = input().lower()

if unit == "c":
    print("solid" if temp <= 0 else "liquid" if temp <= 100 else "gas")
elif unit == "f":
    print("solid" if temp <= 32 else "liquid" if temp <= 212 else "gas")