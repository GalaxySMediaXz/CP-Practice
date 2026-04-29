inp = input()

Y = 0
X = 0

for c in inp:
    if c == "N": Y += 1
    if c == "S": Y -= 1
    if c == "E": X += 1
    if c == "W": X -= 1

D = abs(0-X) + abs(0-Y)

print(X,Y,D)