import sys
k,n,w = list(map(int,sys.stdin.readline().split()))

sn = (w*(1+w))//2

sys.stdout.write(str(max(0,(k*sn)-n)))