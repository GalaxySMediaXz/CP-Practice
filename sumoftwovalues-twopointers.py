import sys

N, X = map(int,input().split())

originalArr = (list(map(int,input().split())))
arr = []

for i, v in enumerate(originalArr):
    arr.append((v,i))

arr.sort()

leftPointer = 0
rightPointer = N-1

while arr[leftPointer][0] + arr[rightPointer][0] != X:
    
    if leftPointer == rightPointer: 
        print("IMPOSSIBLE")
        sys.exit()

    currentSum = arr[leftPointer][0] + arr[rightPointer][0]
    if currentSum < X:
        leftPointer += 1
    elif currentSum > X:
        rightPointer -= 1
    elif currentSum == X:
        break

if leftPointer == rightPointer: 
        print("IMPOSSIBLE")
        sys.exit()
else: print(f"{arr[leftPointer][1]+1} {arr[rightPointer][1]+1}")