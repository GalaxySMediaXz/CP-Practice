n = int(input())
counter = 0

for i in range(n):
    counter += sum((map(int,input().split()))) >= 2 and 1 or 0

print(counter)
