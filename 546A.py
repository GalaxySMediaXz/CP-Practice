k,n,w = list(map(int,input().split()))

sum = round(k * (w/2)*(1+w))

print(0 if n - sum >= 0 else sum - n )