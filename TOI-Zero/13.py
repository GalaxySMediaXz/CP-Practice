correctChar = "H"
correctPin = 4567

inputChar = input("")
inputPin = int(input(""))

if correctChar != inputChar and correctPin != inputPin:
    print("safe locked")
elif correctChar == inputChar and correctPin != inputPin:
    print("safe locked - change digit")
elif correctChar != inputChar and correctPin == inputPin:
    print("safe locked - change char")
else:
    print("safe unlocked")