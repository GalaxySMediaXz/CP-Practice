import sys

sys.stdin = open("diamond.in",'r')
sys.stdout = open("diamond.out",'w')

diamonds = []

N,K = list(map(int,sys.stdin.readline().split()))
for i in range(N):
    diamonds.append(int(sys.stdin.readline()))

best = 0
[1,6,4,3,1]

for i in diamonds :
    current = 0
    for j in diamonds:
        if i <= j <= i + K:
            current += 1 
    best = max(best,current)

sys.stdout.write(str(best))