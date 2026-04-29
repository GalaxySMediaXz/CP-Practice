
n = int(input()) * 2

weights = sorted(list(map(int,input().split())))

min_instability = 1 * (10**10) 

for i in range(n):
    for j in range(i+1,n):
        people = [weights[p] for p in range(n) if p != i and p != j ]
        total_instability = 0
        for k in range(0,n-2,2):
            total_instability += people[k+1] - people[k]
        min_instability = min(min_instability,total_instability)

print(min_instability)