import sys

# sys.stdin = open("paint.in","r")
# sys.stdout = open("paint.out","w")


a,b = list(map(int, sys.stdin.readline().split()))
c,d = list(map(int, sys.stdin.readline().split()))

painted = set()

for i in range(a,b):
    painted.add(i)

for i in range(c,d):
    painted.add(i)

sys.stdout.write(str(len(painted)))