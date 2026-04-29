import sys

sys.stdin = open("shell.in",'r')
sys.stdout = open("shell.out",'w')

shell = [1,2,3]
scores = [0,0,0]


swaps = int(sys.stdin.readline())

for i in range(swaps):
    a,b,guess = list(map(int,sys.stdin.readline().split()))
    shell[a-1], shell[b-1] = shell[b-1],shell[a-1]
    
    pebble_at_pos = shell[guess-1]

    scores[pebble_at_pos - 1] += 1

print(max(scores))