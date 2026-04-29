N = int(input())
Heights = [0] + list(map(int,input().split())) + [0]

Counter = 0

for i in range(1,N+1):
    if Heights[i-1] < Heights[i] and Heights[i+1] < Heights[i]: Counter += 1

print(Counter)