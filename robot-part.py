import sys
from collections import defaultdict

inventory = list(map(int,sys.stdin.readline().split()))

invFrequency = defaultdict(int)

max_freq = (0,0)

for value in inventory:
    invFrequency[value] += 1

for key, value in invFrequency.items():
    if value == max_freq[0]:
        max_freq = (value,min(max_freq[1],key))
    else: 
        max_freq = max((value,key), max_freq)

print(max_freq[1])