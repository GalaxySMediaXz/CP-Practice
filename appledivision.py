n = int(input())
arr = list(map(int,input().split()))
sumArr = sum(arr)

min_diff = float('inf')

def search(index,li):
    global min_diff
    if index == n: 
        liSum = sum(li)
        min_diff = min(min_diff, abs(liSum-(sumArr-liSum)))
        return

    search(index + 1, li + [arr[index]])
    search(index + 1, li)
search(0,[])

print(min_diff)