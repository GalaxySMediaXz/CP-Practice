stNum, passThre = list(map(int,input().split()))
scores = list(map(int,input().split()))
passedCount = 0

for score in scores:
    if score >= passThre:
        passedCount += 1

print(passedCount)