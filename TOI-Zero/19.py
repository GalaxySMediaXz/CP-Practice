in1 = int(input(""))
in2 = int(input(""))
in3 = int(input(""))

guess = (in1,in1,in1)
structured = (in1,in2,in3)

if guess == structured:
    print("all the same")
else:
    c = 0
    for i in range(2):
        if structured[i+1] != in1:
            c+=1 
    print("neither" if c == 1 else "all different")