n = int(input())
li = sorted(list(map(int,input().split())))

counter = 1

for i in range(1,n):
    if li[i] != li[i-1]:
        counter += 1

print(counter)