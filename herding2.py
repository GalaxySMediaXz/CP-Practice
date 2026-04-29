input = open("herding.in",'r')
print = open("herding.out",'w')

N = int(input.readline())
arr = sorted([int(input.readline()) for _ in range(N)])

totalGaps = (arr[N-1] - arr[0] + 1) - N
leftGap = totalGaps - (arr[1] - arr[0] - 1)
rightGap = totalGaps - (arr[N-1] - arr[N-2] - 1)

maxGap = max(leftGap,rightGap)

minGap = 0

left = 0

maxCowsGroup = 0

if arr[N-2] - arr[0] == N - 2 and arr[N-1] - arr[N-2] > 2:
    minGap = 2
elif arr[N-1] - arr[1] == N - 2 and arr[1] - arr[0] > 2:
    minGap = 2
else:
    for right in range(N):
        while arr[right] - arr[left] + 1 > N:
            left += 1

        currentGroup = right - left + 1
        maxCowsGroup = max(currentGroup,maxCowsGroup)

    minGap += N - maxCowsGroup

print.write(str(minGap)+"\n")
print.write(str(maxGap))