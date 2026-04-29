bobas = {"H": 5, "O": 3, "J": 2}
teas = {"R": (12,18,25), "T": (15,20,30), "M": (10,15,20)}

B, BQ = input().split()
T, TS, TQ = input().split()

BQ = int(BQ)
TS = int(TS)-1
TQ = int(TQ)

Cal = 0

Cal += bobas[B] * BQ
Cal += teas[T][TS] * TQ

print(Cal)