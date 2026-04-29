inp = int(input())

for i in range(inp-1,0,-1):
    inp *= i

print(max(inp,1))