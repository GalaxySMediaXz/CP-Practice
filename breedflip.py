import sys

sys.stdin = open("breedflip.in",'r')
sys.stdout = open("breedflip.out",'w')

N = int(sys.stdin.readline())
A = sys.stdin.readline()
B = sys.stdin.readline()

operations = 0
in_mismatch_block = False

for i in range(N):
    if A[i] != B[i]:
        if not in_mismatch_block: in_mismatch_block = True
    else:
        if in_mismatch_block:
            in_mismatch_block = False
            operations += 1
    
if in_mismatch_block: operations += 1

sys.stdout.write(str(operations))