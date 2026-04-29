inp = int(input("")) 
print("yes" if inp % 4 == 0 and inp % 100 != 0 or inp % 400 == 0 or inp <= 1582 and inp % 4 == 0 else "no")