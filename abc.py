import sys

li = sorted(list(map(int,sys.stdin.readline().split())))

ABC = max(li)

A = li[0]
B = li[1]
C = ABC - A - B

sys.stdout.write(f"{A} {B} {C}")