cows = list(map(int,input().split()))
N = len(cows)

contiguousLength = 1

for i in range(N-1,0,-1):
    if cows[i] >= cows[i-1]:
        contiguousLength += 1
    else:
        break

print(N-contiguousLength)