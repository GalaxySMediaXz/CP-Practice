import sys

def solve():
    N,Q = list(map(int,sys.stdin.readline().split()))
    arr = list(map(int,sys.stdin.readline().split()))
    queries = [ tuple(map(int,sys.stdin.readline().split())) for _ in range(Q)]

    sumArray = [0] * (N + 1)
    for i in range(1,N+1):
        sumArray[i] = sumArray[i-1] + arr[i-1] 
    for A,B in queries:
        sys.stdout.write(str(sumArray[B+1]-sumArray[A]))
    pass

if __name__ == "__main__":
    solve()