name = input("")
sName = input("")
age = input("")
password = ""

if len(name) > 5:
    password += name[0:2]
    password += sName[-1]
    password += age[-1]
else:
    password += name[0]
    password += age
    password += sName[-1]


print(password)