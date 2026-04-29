import sys
import itertools

sys.stdin = open("lineup.in",'r')
sys.stdout = open("lineup.out",'w')

N = int(sys.stdin.readline())
constraints = []
for _ in range(N):
    st = sys.stdin.readline().split()
    constraints.append((st[0], st[5]))

cows = sorted(['Beatrice', 'Belinda', 'Bella', 'Bessie', 'Betsy', 'Blue', 'Buttercup', 'Sue'])

def is_valid(p, constraints):
    for cow1, cow2 in constraints:
        if abs(p.index(cow1) - p.index(cow2)) != 1:
            return False
    return True

for p in itertools.permutations(cows):
    if is_valid(p, constraints):
        for cow in p:
            print(cow)
        break