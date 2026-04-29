import sys
from collections import defaultdict
import random

N,K = list(map(int,sys.stdin.readline().split()))
arr = list(map(int,sys.stdin.readline().split()))
 
indexDict = defaultdict(list)
 
for i in range(N):
    indexDict[str(arr[i])].append(i+1)
 
found = False
 
for key, item in indexDict.items():
    if str(K-int(key)) in indexDict:
        if str(K-int(key)) == key:
            if len(item) >= 2:
                sys.stdout.write(f"{item[0]} {item[1]}")
                found = True
                break
            else: continue
        else:
            sys.stdout.write(f"{item[0]} {indexDict[str(K-int(key))][0]}")
            found = True
            break
 
if not found: sys.stdout.write("IMPOSSIBLE")