import sys
from collections import defaultdict

# sys.stdin = open("lineup.in",'r')
# sys.stdout = open("lineup.out",'w')

graph = defaultdict(list)
N = int(sys.stdin.readline())

for i in range(N):
    st = list(sys.stdin.readline().split())
    graph[st[0]].append(st[5])
    graph[st[5]].append(st[0])

cows = ['Beatrice', 'Belinda', 'Bella', 'Bessie', 'Betsy', 'Blue', 'Buttercup', 'Sue']
visited = set()
lineup = []

def processCow(cow):
    if not cow in visited:
        lineup.append(cow)
        visited.add(cow)
        for neighbor in graph[cow]:
            processCow(neighbor)

for cow in cows:
    if len(graph[cow]) <= 1:   
        processCow(cow)
        
for cow in lineup: sys.stdout.write(cow+"\n") 