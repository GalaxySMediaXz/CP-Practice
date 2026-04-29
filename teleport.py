import sys

sys.stdin = open("teleport.in","r")
sys.stdout = open("teleport.out","w")

start,end,tpx,tpy = list(map(int, sys.stdin.readline().split()))

def solve():
    
    routea = abs(start - end)
    routeb = abs(start - tpx) + abs(tpy - end)
    routec = abs(start - tpy) + abs(tpx - end)
    return min(routea,routeb,routec)

sys.stdout.write(str(solve()))
