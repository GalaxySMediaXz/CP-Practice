import sys

sys.stdin = open("promote.in",'r')
sys.stdout = open("promote.out",'w')

bronze = list(map(int,sys.stdin.readline().split()))
silver = list(map(int,sys.stdin.readline().split()))
gold = list(map(int,sys.stdin.readline().split()))
platinum = list(map(int,sys.stdin.readline().split()))

platdiff = platinum[1] - platinum[0]
golddiff = gold[1] - gold[0] + platdiff
sildiff = silver[1] - silver[0] + golddiff

sys.stdout.write(str(sildiff)+"\n"+str(golddiff)+"\n"+str(platdiff))