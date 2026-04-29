import sys
with open("pails.in",'r') as file:
    x,y,m = list(map(int,file.readline().split()))

best = 0

for i in range((m//x)+1):
    fillx = x*i
    if fillx > m:
        break
    for j in range((m//y)+1):
        filly = y*j
        if fillx + filly <= m:
            best = max(best,fillx+filly)
        else:
            break

open("pails.out",'w').write(str(best))