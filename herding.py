import sys

# sys.stdin = open("herding.in",'r')
# sys.stdout = open("herding.out",'w')

arr = sorted(list(map(int,sys.stdin.readline().split())))

A,B,C = arr[0],arr[1],arr[2]

if C-A == 2:
    sys.stdout.write("0\n0\n")
else:
    
    minimumMethod = 0
    maximumMethod = 0
    
    if B-A == 2 or C-B == 2:
        minimumMethod = 1
    else:
        minimumMethod = 2
    
    if C-B >= B-A:
        maximumMethod = C-B-1
    else:
        maximumMethod = B-A-1
    sys.stdout.write(f"{minimumMethod}\n{maximumMethod}")