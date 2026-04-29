import sys
sys.stdin = open("mixmilk.in",'r')
sys.stdout = open("mixmilk.out",'w')

bucket = {}

for i in range(3):
    c,m = list(map(int, sys.stdin.readline().split()))
    bucket[i] = [c,m]

for i in range(100):
    
    buc = i % 3
    nexbuc = (buc+1) % 3
    amountcantake = bucket[nexbuc][0] - bucket[nexbuc][1]
    amounttopour = amountcantake if bucket[buc][1] > amountcantake else bucket[buc][1]
    bucket[buc][1] -= amounttopour
    bucket[nexbuc][1] += amounttopour

sys.stdout.write(str(f"{bucket[0][1]}\n"))
sys.stdout.write(str(f"{bucket[1][1]}\n"))
sys.stdout.write(str(f"{bucket[2][1]}\n"))