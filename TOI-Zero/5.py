month = int(input(""))
day = int(input(""))

if (month, day) >= (12, 21) or (month, day) < (3, 21):
    season = "winter"
elif (month, day) < (6, 21):
    season = "spring"
elif (month, day) < (9, 21):
    season = "summer"
else:
    season = "fall"

print(season)