import sys
from collections import defaultdict

Q = int(sys.stdin.readline())

arr = defaultdict(int)

for i in range(Q):
    ins = list(map(str,sys.stdin.readline().split()))
    if ins[0] == "0":
        arr[ins[1]] = ins[2]
    else:
        sys.stdout.write(str(arr[ins[1]])+"\n")