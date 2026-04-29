inp = list(map(int,input().split()))
s = set()

for c in inp: 
    if not c in s:
        print(c, end=" ")
        s.add(c)
