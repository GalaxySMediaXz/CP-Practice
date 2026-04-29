inp = input()
romanNum = { "I": 1,"IV": 4 ,"V": 5, "IX": 9,"X": 10,"XL":40,"L":50,"XC":90,"C":100,"CD":400,"D":500,"CM":900,"M":1000}

i = 0
output = 0

print(inp)

while i < len(inp):
    if len(inp[i:]) >= 2:
        if inp[i:i+2] in romanNum:
            output += romanNum[inp[i:i+2]]
            i += 2
        else:
            output += romanNum[inp[i:i+1]]
            i += 1
    else:
        output += romanNum[inp[i:i+1]]
        i += 1

print(output)